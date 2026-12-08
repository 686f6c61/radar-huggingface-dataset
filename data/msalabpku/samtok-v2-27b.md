# MSALabPKU/SAMTok-v2-27B

## Resumen

SAMTok-v2-27B es un modelo multimodal de lenguaje y vision (image-text-to-text) desarrollado por MSALabPKU, el laboratorio de analitica semantica multimedia de la Universidad de Pekin. Se trata de un ajuste fino (finetune) sobre Qwen/Qwen3.5-27B que forma parte de la familia SAMTok-v2, una coleccion de modelos que va desde 0,8B hasta 27B parametros. Su propuesta central es representar cualquier objeto de una imagen mediante dos tokens discretos del vocabulario, de modo que el backbone Qwen, sin cabezas de segmentacion externas, pueda unificar la segmentacion a nivel de pixel y las tareas generales de vision-lenguaje mediante prediccion estandar del siguiente token.

El modelo resuelve el problema de integrar segmentacion densa y comprension visual en una sola interfaz autorregresiva. Para ello emplea un tokenizador de prompts flexible (SAMTok-v2-Tokenizer, basado en SAM 2.1 Hiera-Large) que codifica indicaciones de punto, caja o mascara en un codigo fijo de dos tokens (RVQ de 2 x 2.048) y decodifica esos tokens de vuelta a mascaras de pixeles. El entrenamiento incluye una fase de mid-training llamada DenseWorld-v2, que escala la alineacion visual-lenguaje fundamentada a 11,2 millones de imagenes SA-1B con 1.010 millones de mascaras y leyendas densas frase-a-mascara.

Es relevante ahora porque cubre en un unico checkpoint tareas que habitualmente requieren modelos separados: segmentacion referida y multironda, captioning denso fundamentado, comprension de regiones con prompts flexibles y VQA general. La version de 27B es la mayor de la familia y se publica bajo licencia Apache 2.0, lo que facilita su adopcion comercial. El modelo esta etiquetado para ingles, chino y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) sobre Qwen3.5, con tokenizador de objetos SAMTok-v2 (SAM 2.1 Hiera-Large) y representacion de objetos en 2 tokens discretos (RVQ 2 x 2.048) |
| Parametros totales | 27B (modelo base Qwen/Qwen3.5-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria transformers; safetensors presumible pero no confirmado en la informacion) |

## Arquitectura y entrenamiento

SAMTok-v2-27B se construye sobre el backbone Qwen3.5-27B y anade un tokenizador de objetos denominado SAMTok-v2-Tokenizer, derivado de SAM 2.1 Hiera-Large. Este tokenizador acepta prompts de punto, caja, mascara o combinaciones de ellos y los comprime en un codigo fijo de dos tokens discretos mediante cuantizacion residual vectorial (RVQ) de 2 x 2.048 entradas; a la inversa, decodifica esos tokens en mascaras de pixeles. La innovacion clave es que el backbone Qwen permanece inalterado en su interfaz de prediccion del siguiente token: la segmentacion se expresa como generacion de tokens del vocabulario, sin cabezas de segmentacion acopladas.

El entrenamiento combina tres piezas. Primero, un mid-training llamado DenseWorld-v2 que escala la alineacion fundamentada a 11,2 millones de imagenes SA-1B con 1.010 millones de mascaras y leyendas densas frase-a-mascara. Segundo, un esquema de RL multi-experto con destilacion (MOPD) que consolida varios expertos especializados por tarea en un unico checkpoint preservando el rendimiento general de VQA. Tercero, el uso de conjuntos de evaluacion propios como Re-RES (21.702 expresiones de validacion de RefCOCO/+/g limpiadas con mascaras COCONut) y DGC-Bench (300 imagenes SA-1B mas 300 COCO densamente anotadas). No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de DenseWorld-v2.

## Capacidades

- Segmentacion referida y multironda (RES / GRES / MRRS): segmenta objetivos unicos, multiples o ausentes a partir de expresiones en lenguaje natural, tanto en un turno como en conversaciones multiturno.
- Captioning denso fundamentado (DGC): genera descripciones detalladas de escenas con mascaras de objeto en linea emparejadas a cada frase mencionada, incluyendo relaciones uno-a-muchos.
- Comprension de regiones con prompt flexible (REGC): describe regiones indicadas por puntos, cajas, mascaras o combinaciones de ellos.
- VQA general de vision-lenguaje: mantiene razonamiento multimodal y respuesta a preguntas visuales en el mismo checkpoint.
- Representacion de objetos en dos tokens discretos: permite tratar la segmentacion como generacion de tokens dentro del vocabulario estandar.
- Soporte multilingue limitado a ingles, chino y etiqueta generica multilingue.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion (el modelo base Qwen3.5 podria aportarlo, pero no se confirma para este finetune).

## Casos de uso

- Segmentacion interactiva en herramientas de edicion de imagen: el usuario indica un objeto con un clic (punto) o una caja y el modelo devuelve la mascara en pixeles mediante sus dos tokens de objeto, lo que permite integrar seleccion inteligente en editores sin un modulo de segmentacion separado.
- Anotacion automatica de datasets de vision: el modelo puede generar mascaras y leyendas densas frase-a-mascara sobre imagenes nuevas, acelerando la creacion de corpus de entrenamiento para deteccion y segmentacion.
- Descripcion densa de escenas para accesibilidad: genera captioning fundamentado con mascaras enlazadas a cada frase, util para describir imagenes complejas a usuarios con discapacidad visual indicando que objeto corresponde a cada mencion.
- Analisis de imagenes medicas o de satelite con regiones de interes: el prompt flexible por caja o mascara permite pedir al modelo que describa una region concreta (por ejemplo, un tejido o una parcela) y devolver su contorno, apoyando flujos de revision asistida.
- Asistentes conversacionales con memoria visual multiturno: la capacidad MRRS permite mantener un dialogo en el que el usuario refina la seleccion de objetos a lo largo de varios turnos, adecuado para chatbots que manipulan imagenes.
- Control de calidad en pipelines de vision industrial: el modelo puede verificar si una region indicada por caja contiene el objeto esperado y devolver su mascara, integrandose en inspeccion automatizada.
- Investigacion en interfaces unificadas vision-lenguaje: sirve como referencia para estudiar la representacion de objetos como tokens discretos y comparar con enfoques de cabezas de segmentacion acopladas.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento con las metricas RES, Re-RES, GRES, MRRS, DGC, REGC y VQA. La fila correspondiente a SAMTok-v2-27B aparece truncada en la informacion proporcionada (solo se muestran los valores de las variantes 0,8B, 2B y 4B, y la de 27B queda incompleta). Por tanto, no se dispone de los resultados completos del modelo de 27B.

| Metodo | Escala | RES | Re-RES | GRES | MRRS | DGC | REGC | VQA |
|---|---|---|---|---|---|---|---|---|
| SAMTok-v2 | 0,8B | 75,2 | 82,2 | 74,4 | 78,2 | 59,7 | 59,2 | 63,9 |
| SAMTok-v2 | 2B | 77,1 | 83,9 | 79,3 | 80,4 | 62,2 | 60,8 | 73,0 |
| SAMTok-v2 | 4B | 78,4 | 85,0 | 79,5 | 81,7 | 65,5 | 68,6 | no disponible (truncado) |
| SAMTok-v2 | 27B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| SAMTok (Qwen3-VL) | 4B | 78,7 | 85,4 | 71,3 | 80,6 | 28,4 | 62,3 | 76,6 |
| SAMTok (Qwen3-VL) | 8B | 79,5 | 86,1 | 72,0 | 81,3 | 31,7 | 63,2 | 76,6 |
| Sa2VA | 4B | 80,2 | 85,8 | 39,4 | 75,5 | 28,8 | 46,7 | 63,6 |
| Sa2VA | 8B | 80,9 | 86,6 | 39,0 | 76,5 | 26,5 | 42,6 | 71,9 |
| HiMTok | 8B | 76,5 | 80,2 | 58,9 | 11,7 | — | 35,3 | 36,4 |
| STAMP | 2B | 80,3 | 87,5 | 36,3 | 11,8 | — | 38,9 | 64,5 |
| Qwen3.5 | 4B | — | — | — | — | — | 53,4 | 79,6 |
| Qwen3.5 | 9B | — | — | — | — | — | 52,5 | 80,8 |

Los resultados de las variantes menores muestran que SAMTok-v2 destaca especialmente en DGC y GRES frente a Sa2VA, HiMTok y STAMP, aunque cede en VQA frente a Qwen3.5 puro. No se han publicado resultados de benchmarks completos para el modelo de 27B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (27B), en precision FP16 requeriria aproximadamente 54 GB de pesos mas overhead de activaciones y del tokenizador visual; en cuantizacion de 8 bits rondaria 27-30 GB y en 4 bits unos 14-16 GB, aunque estos valores no estan confirmados en la informacion.
- GPU recomendadas: no disponibles en la informacion. Por tamano, un modelo de 27B en FP16 encaja en A100 80 GB, H100 80 GB o varias GPU de 24-48 GB con paralelismo.
- Cabe en consumer GPU: no confirmado. En cuantizacion agresiva (4 bits) podria caber en RTX 4090 (24 GB) o RTX 3090, pero no hay datos oficiales.
- Opciones de despliegue: la model card indica la libreria transformers y la etiqueta endpoints_compatible. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RES | GRES | DGC | VQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| SAMTok-v2-27B | 27B | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| SAMTok-v2-4B | 4B | no disponible | 78,4 | 79,5 | 65,5 | no disponible | Apache 2.0 | Hugging Face |
| Sa2VA-8B | 8B | no disponible | 80,9 | 39,0 | 26,5 | 71,9 | no disponible en la informacion | Hugging Face |
| SAMTok (Qwen3-VL)-8B | 8B | no disponible | 79,5 | 72,0 | 31,7 | 76,6 | no disponible en la informacion | Hugging Face |
| HiMTok-8B | 8B | no disponible | 76,5 | 58,9 | — | 36,4 | no disponible en la informacion | Hugging Face |

La comparativa directa con modelos de 27B no esta disponible en la informacion. Frente a alternativas de 8B, SAMTok-v2 muestra ventaja clara en GRES y DGC, mientras que Sa2VA mantiene mayor RES y SAMTok (Qwen3-VL) mayor VQA.

## Limitaciones y advertencias

- No se han publicado en la informacion los resultados de benchmarks del modelo de 27B; la tabla de rendimiento aparece truncada para esta variante.
- No se detallan sesgos conocidos ni evaluaciones de robustez; al derivar de Qwen3.5, puede heredar sesgos del modelo base, pero no se documenta.
- Riesgo de alucinacion: no cuantificado en la informacion; como modelo generativo de lenguaje y vision, es plausible, especialmente en descripciones densas y VQA.
- Cobertura idiomatica limitada a ingles, chino y una etiqueta multilingue generica; el rendimiento en otras lenguas no esta documentado.
- Longitud de contexto no especificada, lo que impide planificar cargas de trabajo con entradas largas.
- Requisitos de hardware y opciones de cuantizacion no documentados; el despliegue en produccion requiere validacion propia.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias del modelo base Qwen3.5 y del tokenizador SAM 2.1 Hiera-Large, que no se detallan en la informacion.
- La model card indica que las plantillas de prompt y ejemplos de inferencia estan "coming soon"; la integracion practica depende del repositorio de GitHub.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MSALabPKU/SAMTok-v2-27B
- Pagina del proyecto: https://samtok-v2.harboryuan.workers.dev/
- Repositorio GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper (enlace placeholder en la model card): https://arxiv.org/abs/XXXX.XXXXX
- Coleccion Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Tokenizador: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Re-RES: https://huggingface.co/datasets/MSALabPKU/Re-RES
- Dataset DGC-Bench: https://huggingface.co/datasets/MSALabPKU/DGC-Bench
- Variantes: https://huggingface.co/MSALabPKU/SAMTok-v2-0.8B, https://huggingface.co/MSALabPKU/SAMTok-v2-2B, https://huggingface.co/MSALabPKU/SAMTok-v2-4B, https://huggingface.co/MSALabPKU/SAMTok-v2-9B
