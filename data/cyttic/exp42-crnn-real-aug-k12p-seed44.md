# cyttic/exp42-crnn-real-aug-k12p-seed44

## Resumen

`exp42-crnn-real-aug-k12p-seed44` es un modelo CRNN (red convolucional recurrente) con cabeza CTC desarrollado por el usuario `cyttic` para el reconocimiento de texto manuscrito en lineas del dataset Pinkas, un corpus de manuscritos historicos hebreos. Forma parte del experimento "exp42" (pilot) y corresponde a una ejecucion concreta de entrenamiento (finetune desde cero, semilla 44) sobre 326 lineas reales de Pinkas y 12 paginas de adaptacion.

El modelo emplea una arquitectura CRNN estandar para lectura de lineas (extraccion de features convolucional seguida de capa recurrente y decodificacion CTC), con aumento de datos activado en tiempo de entrenamiento. Sobre las 3 paginas de desarrollo (108 lineas, con estiramiento de contraste y decodificacion greedy) obtiene un CER de 0,1447 y un WER de 0,4611, cifras que reflejan el estado temprano de un piloto de investigacion.

Es relevante dentro del nicho de transcripcion automatica de manuscritos historicos (HTR) y, en particular, del reconocimiento de documentos Pinkas. No obstante, se trata de un artefacto experimental con cero descargas, sin documentacion de arquitectura detallada y con licencia CC-BY-NC-SA-4.0, que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | no disponibles en metadatos; el corpus Pinkas contiene manuscritos historicos en hebreo |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "crnn CTC reader", es decir, una red convolucional recurrente con decodificacion Connectionist Temporal Classification (CTC) pensada para transcripcion a nivel de linea. No se documentan el numero de capas, el numero de unidades recurrentes ni el esquema exacto de pooling, por lo que esos detalles quedan como no disponibles. El modelo se entrena desde cero dentro del experimento "exp42" (`crnn_real_aug_k12_s44`), con semilla 44 y con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) durante el entrenamiento.

Los datos de entrenamiento citados son 326 lineas reales del corpus Pinkas, complementadas con 12 paginas de adaptacion. La evaluacion se realiza sobre 3 paginas de desarrollo (108 lineas) con preprocesado de estiramiento de contraste y decodificacion greedy. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa; el pipeline es el clasico de HTR con CTC.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (transcripcion de lineas de imagen a texto).
- Transcripcion sobre el dominio especifico del dataset Pinkas (manuscritos historicos hebreos).
- Decodificacion CTC con estrategia greedy en la evaluacion reportada.
- Aumento de datos aplicado en entrenamiento (no es una capacidad de inferencia).
- Multilingue: no documentado.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision generalista: no aplica, es un modelo especifico de HTR.
- Modo de razonamiento extendido: no aplica.

## Casos de uso

- Digitalizacion de registros Pinkas: el modelo puede transcribir lineas manuscritas de libros de registro comunitarios historicos, permitiendo indexar y buscar contenido en archivos que hasta ahora solo existian en papel.
- Proyectos de investigacion genealogica y de historia local: ayuda a convertir manuscritos hebreos en texto buscable para estudios academicos, aunque el CER de 0,1447 exige revision humana posterior.
- Revision asistida de transcripciones existentes: aplicado sobre lineas ya transcritas, puede usarse como detector de discrepancias para senalar lineas donde el modelo propone una lectura distinta.
- Generacion de datos etiquetados para modelos mayores: servir como preetiquetador de bajo coste en nuevas paginas del corpus, que luego se corrigen manualmente.
- Experimentos academicos de HTR: es un punto de partida reproducible (semilla fija, configuracion del experimento) para comparar tecnicas de aumento de datos sobre Pinkas.
- Aprendizaje y ensenanza de pipelines CTC: por su tamano reducido (5,3 M de parametros) y su naturaleza concreta, es util como caso de estudio de CRNN + CTC en cursos de vision por computador.

## Benchmarks y rendimiento

La model card reporta resultados de evaluacion sobre el conjunto de desarrollo (3 paginas, 108 lineas, estiramiento de contraste, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1447 | Dev (3 paginas, 108 lineas) |
| WER | 0,4611 | Dev (3 paginas, 108 lineas) |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,3 M de parametros, la inferencia en float32 ocupa aproximadamente unos 21 MB de pesos, mas memoria de activaciones y del backbone convolucional; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos unos pocos GB de VRAM; el entrenamiento es ligero, aunque no se especifican datos de duracion ni throughput.
- GPU consumer: si, cabe en cualquier tarjeta consumer moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia.
- Opciones de despliegue: los pesos estan en `model.safetensors`; el repo no documenta integracion con vLLM, llama.cpp, Ollama ni TGI. Para su uso real hay que cargar el checkpoint en el codigo de inferencia del propio experimento `exp42`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La informacion disponible no incluye modelos comparables documentados en el repositorio ni se dispone de un benchmark comun para comparar con alternativas de HTR.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-real-aug-k12p-seed44` | 5,3 M | no aplica (imagen->linea) | CER 0,1447 / WER 0,4611 en dev | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes; no hay senales de uso en produccion ni de mantenimiento.
- La model card es minima: no detalla arquitectura interna, numero de capas, esquema de decodificacion ni configuracion de entrenamiento completa.
- Rendimiento moderado: CER 0,1447 implica que aproximadamente 1 de cada 7 caracteres es erroneo, y WER 0,4611 indica que casi la mitad de las palabras contienen al menos un error; requiere revision humana.
- Dominio muy restringido: solo se ha entrenado y evaluado sobre el dataset Pinkas (manuscritos historicos hebreos).
- Sesgos del corpus: los sesgos propios de los datos Pinkas y del conjunto de autores/estilos presentes pueden afectar a manuscritos con grafia distinta.
- Riesgo de alucinacion en HTR: el decodificador CTC puede producir caracteres verosimiles pero incorrectos en zonas degradadas, y no hay salvaguardas documentadas.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y sujeto a compartir igual; ademas exige atribucion.
- Los datos fuente (Pinkas) tienen licencia CC-BY-4.0, por lo que cualquier redistribucion derivada debe respetar ambas licencias.
- No hay parametros de idioma declarados en los metadatos; asumir multilingue seria incorrecto.

## Enlaces

- [Hugging Face: cyttic/exp42-crnn-real-aug-k12p-seed44](https://huggingface.co/cyttic/exp42-crnn-real-aug-k12p-seed44)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) (enlace directo no disponible en la informacion proporcionada)
