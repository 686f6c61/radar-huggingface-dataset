# DeepLense/Astreon-Roman-22M

## Resumen

Astreon-Roman-22M es un encoder de imágenes auto-supervisado desarrollado por DeepLense para recortes astronómicos multibanda. Está preentrenado desde cero con 1.495.159 recortes del Wide Field Instrument (WFI) del telescopio espacial Roman de la NASA, y su objetivo es producir representaciones reutilizables para segmentación, clasificación y regresión de propiedades galácticas sin necesidad de etiquetas durante el preentrenamiento.

El modelo combina bloques ConvNeXt con un transformer de ocho capas y atención entre bandas, procesando cada banda con una red compartida condicionada por longitud de onda e identidad del filtro. La arquitectura sigue la línea de JEPA/LeJEPA, con un encoder de 15,8 millones de parámetros y 22,6 millones totales si se incluyen las cabezas de proyección y predicción de catálogo usadas solo durante el preentrenamiento.

Su relevancia actual reside en que ofrece un backbone específico para imagen astronómica multibanda con licencia MIT, pesos en safetensors y soporte explícito de filtros ausentes, lo que facilita su transferencia a otros surveys como DECaLS o Pan-STARRS1 mediante interpolación de embeddings de filtro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida ConvNeXt + transformer de 8 capas con atencion entre bandas y encoder compartido condicionado por filtro |
| Parametros totales | 22.575.825 (15,8 M en el encoder; el resto en cabezas de proyeccion y prediccion de catalogo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de 8 x 128 x 128 pixeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

Astreon-Roman-22M es un encoder auto-supervisado de tipo JEPA/LeJEPA para recortes astronómicos multibanda. Cada banda se procesa con una red compartida condicionada por la longitud de onda y la identidad del filtro; a continuación, una atención entre bandas combina las bandas disponibles en cada posición espacial. Después, bloques ConvNeXt y un transformer de ocho capas codifican la estructura espacial y devuelven un mapa de características de forma (B, 192, 32, 32), además de tokens por banda de forma (B, 8, 96, 32, 32). Tras un pooling gaussiano alrededor del objeto se obtiene un vector de 192 dimensiones.

El preentrenamiento se realizó desde cero sobre 1.495.159 recortes del Wide Field Instrument del telescopio Roman, con una escala de píxel de 0,055 arcsegundos por píxel. Las entradas nativas son tensores float32 de forma (B, 8, 128, 128) en el orden de filtros F062, F087, F106, F129, F146, F158, F184 y F213, normalizados con asinh((flux - sky) / noise) tras estimar el cielo con la mediana de píxeles libres de fuentes y el ruido como 1,4826 veces la MAD. Los filtros ausentes se codifican poniendo a cero el plano completo, de modo que el modelo aprende a operar con subconjuntos incompletos de bandas. No se dispone de información sobre el uso de RLHF, DPO ni sobre la composición detallada del dataset más allá del identificador MaxRonce/MMU_Roman_WFI.

## Capacidades

- Extracción de características de imagen astronómica multibanda en ocho filtros Roman WFI, con mapa espacial de 192 canales a 32 x 32.
- Generación de un vector global de 192 dimensiones mediante pooling gaussiano para clasificación o regresión.
- Segmentación a nivel de píxel mediante cabezas de decodificación convolucional entrenadas sobre las características congeladas.
- Robustez ante filtros ausentes: acepta subconjuntos de bandas y mantiene las ranuras vacías a cero.
- Transferencia entre surveys mediante interpolación de embeddings de filtro en log longitud de onda y reescalado de bandas por ruido fijo.
- Clasificación de morfología galáctica y detección de estructuras (brazos espirales, barras).
- Regresión de propiedades físicas de galaxias (cinco objetivos en PROVABGS).
- Extracción de tokens por banda (band_tokens) para análisis por filtro.
- No es un modelo generativo ni lingüístico: no realiza generación de texto, código, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación morfológica de galaxias en catálogos Roman: congelar el encoder y entrenar una regresión logística o un MLP sobre los vectores de 192 dimensiones permite obtener etiquetas morfológicas (por ejemplo, Galaxy10) con un coste de anotación muy bajo, como muestra el resultado de 76,0 % de precisión con regresión logística.
- Segmentación de estructuras galácticas (brazos espirales y barras): el mapa espacial de 192 x 32 x 32 se alimenta a un decodificador convolucional que produce máscaras por píxel, útil para estudios de morfología automatizados a gran escala (IoU medio de 0,694 en brazos espirales y 0,509 en barras sobre Galaxy Zoo 3D).
- Regresión de propiedades astrofísicas: a partir del vector global de 192 dimensiones se predicen propiedades como masa estelar o tasa de formación estelar (0,513 de R² medio en los cinco objetivos de PROVABGS), lo que permite estimar parámetros sin ajuste de plantillas por objeto.
- Búsqueda por similitud en catálogos: los vectores de 192 dimensiones sirven para indexar galaxias y recuperar vecinos morfológicamente similares, facilitando la selección de muestras raras o el control de calidad visual.
- Transferencia a otros surveys (DECaLS, Pan-STARRS1, Rubin): reutilizando el encoder con embeddings de filtro interpolados y normalización adaptada, se obtienen clasificadores que generalizan entre surveys; la evaluación muestra una caída controlada de AUROC (por ejemplo, de 0,845 en DECaLS grz a 0,725 en PS1 grz para detección de barras).
- Operación con cobertura incompleta de filtros: en observaciones donde solo está disponible la banda r o un subconjunto gr, el modelo mantiene un rendimiento alto si la cabeza downstream se entrena con esas combinaciones (74,6 % de precisión en Galaxy10 con solo r frente a 46,0 % si la sonda se entrenó solo con griz).
- Filtrado y priorización en pipelines de imagen del telescopio Roman: extracción de características a escala de millones de recortes para seleccionar candidatos a inspección humana o alimentar modelos secundarios.

## Benchmarks y rendimiento

Evaluación con encoder congelado y cabezas específicas entrenadas sobre imágenes griz de 96 x 96 píxeles de DESI Legacy Imaging Surveys, excluyendo objetos a menos de 40 arcsegundos de fuentes de los datasets de preentrenamiento.

| Tarea | Readout | Resultado en test |
|---|---|---|
| Morfología Galaxy10 | Regresión logística | 76,0 % accuracy, 72,9 % macro-F1 |
| Morfología Galaxy10 | MLP de una capa oculta | 69,8 % accuracy |
| Propiedades galácticas PROVABGS | MLP | 0,513 R² medio |
| Galaxy Zoo 3D, brazos espirales | Decodificador convolucional | 0,694 IoU medio |
| Galaxy Zoo 3D, barras | Decodificador convolucional | 0,509 IoU medio |

Tamaños de test: 796 galaxias en Galaxy10, 10.903 galaxias y cinco objetivos de regresión en PROVABGS, 473 galaxias con brazos espirales y 349 con barras en Galaxy Zoo 3D. Los resultados de MLP y decodificador son medias de tres semillas.

Efecto de filtros ausentes en Galaxy10:

| Configuración en test | Sonda lineal entrenada con griz | Sonda única entrenada con griz, grz, gr y r |
|---|---:|---:|
| Solo banda r | 46,0 % | 74,6 % |

Transferencia a Pan-STARRS1 (AUROC medio en cinco pliegues de cielo, estandarizador y regresión logística ajustados en DECaLS grz y mantenidos fijos):

| Tarea | Galaxias | DECaLS grz | PS1 grz | PS1 grizy |
|---|---:|---:|---:|---:|
| Suave o con estructura | 607 | 0,989 | 0,875 | 0,879 |
| Detección de barras | 949 | 0,845 | 0,725 | 0,672 |

No se han publicado en la información disponible resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder tiene 15,8 M de parámetros (unos 63 MB en fp32 y unos 32 MB en fp16 o bf16). Un lote de 1 con entrada (1, 8, 128, 128) en float32 ocupa aproximadamente 0,5 MB; el consumo total es de unos pocos cientos de MB incluyendo activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para procesar catálogos completos, una GPU de datacenter acelera el throughput de extracción a gran escala.
- Cabida en GPU consumer: sí, en todas las GPU consumer recientes (GTX 1660 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el modelo se distribuye como módulo PyTorch (`pretrain_astrofm.py`) con pesos safetensors y se carga con `safetensors.torch.load_file`; no hay soporte documentado para vLLM, TGI, llama.cpp u Ollama, que no son aplicables a un encoder de visión.
- Dependencias y flujo de uso: Python 3.12, `huggingface_hub` para descarga y `requirements.txt` del repositorio; requiere reiniciar Python si se alterna entre modelos Rubin y Roman para cargar el módulo `pretrain_astrofm` correcto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en los datos proporcionados; no obstante, el propio modelo se enmarca en la familia JEPA/LeJEPA y se menciona la existencia de un modelo hermano de Rubin con el que comparte el módulo `pretrain_astrofm`.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Astreon-Roman-22M | 22,6 M totales (15,8 M encoder) | Entrada fija 8 x 128 x 128 | MIT | Hugging Face |
| Astreon-Rubin (mismo modulo `pretrain_astrofm`) | No disponible | No disponible | No disponible | Mencionado en la model card |
| Otras alternativas de la categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un encoder de características, no un modelo generativo ni multimodal: no responde a texto ni ejecuta razonamiento, tool calling o agentes.
- El dominio es exclusivamente astronómico; el rendimiento fuera de imágenes astronómicas o de otros surveys no está caracterizado.
- El encuadre asume el objeto aproximadamente en el centro (ejemplo con (64,5, 64,5) en coordenadas de píxel); objetos descentrados pueden degradar la calidad del pooling.
- El preprocesamiento es estricto: recorte central de 160 x 160 a 128 x 128, normalización asinh con estimación de cielo y ruido, y exclusión de filtros con menos de 500 píxeles libres de fuentes. Omitir estos pasos cambia la distribución de entrada respecto al entrenamiento.
- Filtros ausentes: si la cabeza downstream se entrena solo con el conjunto completo de filtros (griz) el rendimiento con una sola banda cae drásticamente (46,0 % frente a 74,6 % en Galaxy10). La sonda debe entrenarse con las combinaciones de filtros esperadas en inferencia.
- Transferencia entre surveys: el registro entre survey y objetivo favorece galaxias bien resueltas y de alto contraste; la AUROC baja de 0,989 a 0,879 en clasificación suave/estructurada al pasar de DECaLS a PS1, y de 0,845 a 0,672 en detección de barras con grizy.
- La banda g de Legacy Surveys cae por debajo del rango de longitud de onda de Roman; en la evaluación se aproximó con el embedding de F062, lo que introduce una inexactitud conocida.
- Sesgos conocidos: no se documentan sesgos específicos, pero el dataset de preentrenamiento procede de simulaciones/instrumentación del WFI de Roman, con sesgo de selección respecto a galaxias reales de otros surveys.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero los decodificadores de segmentación pueden producir máscaras de baja confianza en objetos con baja relación señal-ruido o filtros ausentes.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; el código y los pesos se distribuyen tal cual.
- En producción, vigilancia del orden de filtros (F062 a F213) y de las ranuras a cero: cualquier permutación silenciosa de bandas invalida las características.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLense/Astreon-Roman-22M
- Paper Astreon: https://arxiv.org/abs/2612.45362
- Paper LeJEPA: https://arxiv.org/abs/2412.02527
- Dataset de preentrenamiento: https://huggingface.co/datasets/MaxRonce/MMU_Roman_WFI
- Repositorio de código y pesos: el repositorio Hugging Face incluye `config.json`, `model.safetensors`, `pretrain_astrofm.py` y `requirements.txt`.
