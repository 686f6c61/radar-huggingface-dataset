# cyttic/exp45-vit-pinkas-ft-k3p-p2-high

## Resumen

`exp45-vit-pinkas-ft-k3p-p2-high` es un checkpoint de reconocimiento automático de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de un modelo Vision Transformer con cabecera CTC (`vit CTC reader`) afinado sobre líneas reales del corpus Pinkas, un conjunto de registros manuscritos históricos en hebreo documentado en Zenodo (Rabaev, Kurar Barakat y El-Sana, 2019, licencia CC-BY-4.0). El modelo parte de un checkpoint previo del mismo autor (`cyttic/exp45-vit-pinkas-pre-k3p-p2`) y se ha entrenado con la semilla 42 sobre 83 líneas reales repartidas en 3 páginas de adaptación.

Con 88.496.664 parámetros totales y un repositorio de 0,4 GB, es un modelo de tamaño medio orientado a transcripción de líneas manuscritas más que a generación de texto general. Su relevancia radica en que documenta un flujo de trabajo reproducible de *finetuning* de un lector CTC sobre datos históricos escasos, con aumentación activada en entrenamiento (`exp42_pinkas/pinkas_augment.py`) y métricas publicadas sobre un conjunto de desarrollo de 3 páginas (108 líneas, con contraste estirado y decodificación voraz): CER 0,2330 y WER 0,6884.

El modelo se publica bajo licencia MIT, lo que permite uso comercial sin restricciones de atribución más allá de las propias de esa licencia; el corpus de origen, en cambio, está bajo CC-BY-4.0 y requiere atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera de decodificacion CTC para reconocimiento de lineas manuscritas |
| Parametros totales | 88.496.664 (dato de metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision sobre imagen de linea, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas contiene manuscritos historicos en hebreo; el autor no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lectura de lineas: una imagen de linea manuscrita entra en un Vision Transformer que produce una secuencia de representaciones, y una cabecera CTC las decodifica directamente en la secuencia de caracteres sin necesidad de un decoder autorregresivo. Esta arquitectura es habitual en HTR porque reduce el coste de inferencia y evita el sesgo de modelos de lenguaje externos, a cambio de una dependencia fuerte de la calidad del alineamiento y de la segmentacion en lineas.

El entrenamiento parte del checkpoint `cyttic/exp45-vit-pinkas-pre-k3p-p2` (preentrenamiento o fase previa) y aplica un *finetuning* identificado como `ft_k3p_P2_high_s42`, con semilla 42, sobre 83 lineas reales de Pinkas y 3 paginas de adaptacion. Durante el entrenamiento se activo aumentacion de datos mediante el script `exp42_pinkas/pinkas_augment.py` del proyecto exp42. No se detalla en la model card el numero de tokens, la composicion completa del dataset, ni si se empleo RLHF o DPO; en un modelo CTC como este, ademas, RLHF no seria el mecanismo habitual de ajuste. El autor publica ademas el fichero de resultados (`results.json`), las predicciones de dev (`dev_predictions.tsv`) y el log de entrenamiento en el propio repositorio.

## Capacidades

- Transcripcion de lineas manuscritas (HTR) a partir de imagenes, mediante decodificacion CTC.
- Reconocimiento sobre imagenes con contraste estirado: las metricas publicadas se obtuvieron con paginas de desarrollo con contraste estirado.
- Adaptacion especifica al dominio Pinkas (registros manuscritos historicos de la coleccion homonima), con 83 lineas reales de ajuste.
- Aumentacion de datos activa en entrenamiento para robustecer el modelo frente a variabilidad de escritura.
- Salida de predicciones serializadas en TSV (`dev_predictions.tsv`) para comparacion linea a linea.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, agentes, modo de razonamiento ni audio.

## Casos de uso

- Transcripcion de registros historicos: el modelo convierte imagenes de lineas de libros manuscritos (el dominio Pinkas) en transcripciones, lo que permite digitalizar fondos de archivo sin transcripcion manual linea por linea.
- Investigacion en HTR de bajo recurso: con solo 83 lineas de ajuste y 3 paginas de adaptacion, sirve como referencia de partida para experimentos de *finetuning* de lectores ViT-CTC en colecciones historicas pequenas.
- Punto de partida para *finetuning* adicional: el repo incluye log de entrenamiento, `results.json` y predicciones de dev, de modo que un equipo puede reproducir el ajuste y comparar su propia variante contra CER 0,2330 y WER 0,6884.
- Evaluacion comparativa de pipelines de preprocesado: al haberse medido con contraste estirado, permite contrastar el efecto de distintas normalizaciones de imagen sobre la tasa de error de caracteres.
- Indexacion y busqueda sobre corpus manuscritos: las transcripciones generadas pueden alimentar un indice de texto para localizar terminos en documentos historicos.
- Analisis cuantitativo de colecciones documentales: obtener transcripciones permite extraer nombres, fechas y entradas recurrentes de los registros Pinkas para estudios historicos y demograficos.
- Docencia y formacion: el par checkpoint preentrenado (`pre-k3p-p2`) mas este ajuste final, junto a las predicciones de dev, ofrece un caso practico completo de ciclo de ajuste y evaluacion en reconocimiento de escritura.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor | Condiciones |
|---|---|---|---|
| Dev (3 paginas, 108 lineas) | CER | 0,2330 | Contraste estirado, decodificacion voraz (greedy) |
| Dev (3 paginas, 108 lineas) | WER | 0,6884 | Contraste estirado, decodificacion voraz (greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones directas con modelos de la misma categoria dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 88,5 millones de parametros, los pesos en FP32 ocupan aproximadamente 0,35 GB, de modo que la inferencia cabe con holgura en cualquier GPU de consumo; el consumo real dependera del tamano de la imagen de linea de entrada y del *batch*, no disponible en la documentacion.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la practica; modelos como RTX 3060, RTX 4090, A100 o H100 no presentan limitacion por pesos.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer actual, y tambien en CPU para inferencia en lote de lineas individuales.
- Opciones de despliegue: el repositorio solo contiene `model.safetensors`; no se han publicado conversiones a GGUF, ni scripts de vLLM, TGI, Ollama o llama.cpp. El despliegue requeriria cargar los pesos con la arquitectura ViT-CTC original del proyecto exp42 y gestionar el preprocesado de imagen (contraste estirado) de forma explicita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp45-vit-pinkas-ft-k3p-p2-high` | 88,5 M | No disponible (entrada de imagen) | CER 0,2330 / WER 0,6884 en dev (108 lineas) | MIT | Hugging Face (`cyttic`) |
| `cyttic/exp45-vit-pinkas-pre-k3p-p2` | No disponible | No disponible | No disponible | No disponible | Hugging Face (`cyttic`), checkpoint previo citado por el autor |
| Otros modelos HTR de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables en la informacion proporcionada; la unica referencia directa es el checkpoint preentrenado del que deriva este ajuste.

## Limitaciones y advertencias

- Rendimiento modesto: el WER de 0,6884 y el CER de 0,2330 sobre 108 lineas de dev indican que aproximadamente una cuarta parte de los caracteres se reconoce de forma incorrecta; el modelo no es adecuado para transcripcion sin revision humana.
- Datos muy escasos: el ajuste se hizo sobre 83 lineas reales y 3 paginas de adaptacion, por lo que la generalizacion a otras manos, formatos o colecciones esta sin verificar.
- Dependencia del preprocesado: las metricas se obtuvieron con contraste estirado; imagenes sin ese tratamiento pueden degradar notablemente el resultado.
- Decodificacion voraz: las cifras publicadas usan greedy; no se documenta el efecto de busqueda de haz o de modelos de lenguaje de rescoring.
- Idiomas: la model card no declara lista de idiomas; el dominio Pinkas remite a manuscritos historicos en hebreo, pero no hay confirmacion de soporte multilingue.
- Sesgos: no se documentan analisis de sesgo; al entrenarse sobre un corpus historico pequeno, el modelo puede estar sesgado hacia el estilo caligrafico y el vocabulario de esas 3 paginas.
- Riesgo de alucinacion a nivel de secuencia: en decodificacion CTC sobre entradas fuera de dominio, las salidas pueden ser secuencias plausibles pero incorrectas, sin mecanismo de abstenccion.
- Licencia: los pesos son MIT y admiten uso comercial; no obstante, el corpus Pinkas de origen es CC-BY-4.0 y exige atribucion a sus autores.
- Repositorio de tamano reducido (0,4 GB) sin pipeline declarado, sin conversion a formatos de inferencia habituales y sin documentacion sobre cuantizacion; el coste de integracion en produccion recae en el usuario.
- Sin soporte documentado de tool calling, agentes, generacion de texto o multimodalidad general.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-k3p-p2-high
- Checkpoint previo citado por el autor: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p2
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); referencia citada en la model card, sin URL directa en la informacion proporcionada.
- Script de aumentacion: `exp42_pinkas/pinkas_augment.py` (mencionado en la model card, sin URL en la informacion disponible).
- Ficheros incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.
