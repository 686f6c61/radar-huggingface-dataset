# mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp es un checkpoint cuantizado en formato MLX del modelo multimodal DeepSeek-V4.1-Flash-1214, desarrollado originalmente por DeepSeek y adaptado para Apple Silicon por el equipo de mlx-community. Se trata de un modelo de mezcla de expertos (MoE) multimodal con un backbone de 552B parametros, disenado para procesar entradas de imagen y texto y generar respuestas de texto. La relevancia de esta version concreta radica en que empaqueta el modelo completo —backbone, tablas Engram, codificador de vision, alineador multimodal y cabezas DSpark MTP— en un unico checkpoint MLX de precision mixta que cabe en un Mac Studio de 512 GB.

El checkpoint no recuantiza los tensores originales: mantiene la precision FP4 y FP8 de las proyecciones originales y conserva las tablas Engram en FP8 (E4M3 con una escala E8M0 por cada 32 canales). El resultado es un peso efectivo medio de 4,365 bits por peso excluyendo las tablas Engram, o 5,366 bits por peso para el checkpoint completo. El repositorio ocupa 511,9 GB y contiene 763.205B pesos logicos distribuidos entre el backbone de lenguaje, las tablas Engram, el codificador de vision y la cabeza MTP.

La arquitectura incorpora innovaciones tecnicas destacables: Compressed Sparse Attention 2 (CSA2), memoria condicional Engram, decodificacion especulativa DSpark y un diseno de encoder-decoder causal. Con licencia MIT, es una opcion atractiva para investigacion y despliegue en hardware Apple de gama alta, aunque su tamano lo aleja del consumo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con encoder-decoder causal, Compressed Sparse Attention 2 (CSA2), memoria condicional Engram y decodificacion especulativa DSpark |
| Parametros totales | 763.205B pesos logicos (backbone de 551.881B, tablas Engram de 196.614B, codificador de vision de 0.485B, cabeza MTP de 14.225B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado con exito con un prompt de 183.589 tokens) |
| Tipos de cuantizacion | MXFP4 grupo 32, MXFP8 grupo 32, BF16, FP32; peso efectivo medio de 5,366 bits/peso (4,365 excluyendo Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con un backbone de 552B parametros y un diseno de encoder-decoder causal. Incorpora Compressed Sparse Attention 2 (CSA2), una variante de atencion dispersa comprimida, y memoria condicional Engram, un mecanismo de tablas n-gram que actua como memoria condicional externa. Las tablas Engram se almacenan en FP8 (E4M3 con una escala E8M0 por cada 32 canales) y suman 196.614B pesos logicos. El modelo incluye ademas un codificador de vision de 0.485B parametros, un alineador multimodal y cabezas DSpark MTP (multi-token prediction) de 14.225B parametros para decodificacion especulativa.

Esta version concreta es un repack de precision mixta realizado con oQ (oMLX v0.8.5) sobre el commit fuente `8108c1f477ea07125394e8be834696f6f9b13cfe`. No se recuantiza ningun tensor: se mantiene la precision original FP4/FP8 de las proyecciones y el almacenamiento FP8 de las tablas Engram. La distribucion de almacenamiento es: 73,004% en MXFP4 (275,669 GiB), 25,762% en Engram MXFP8 (188,833 GiB), 0,781% en MXFP8 (5,723 GiB), 0,448% en BF16 (6,369 GiB) y 0,006% en FP32 (0,158 GiB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modos de esfuerzo de razonamiento configurables (low y max probados).
- Generacion de codigo: probado a 79 tokens/s con MTP en el hardware de referencia.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada de imagenes verificada.
- Soporte de tool calling / function calling: se probaron cuatro llamadas paralelas a herramientas en una sola respuesta con lectura correcta de resultados.
- Salida en formato JSON verificada.
- Razonamiento multi-paso y uso como agente, apoyado por la cabeza MTP y el modo de razonamiento.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa DSpark MTP integrada para acelerar la generacion.
- Manejo de contextos muy largos: se proceso un prompt de 183.589 tokens a unos 3.950 tokens/s.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el checkpoint esta disenado para ejecutarse en MLX sobre Mac Studio con 512 GB, permitiendo procesar imagenes y texto sin depender de la nube, con las tablas Engram descargadas a SSD para reducir la memoria residente.
- Generacion de codigo en pipelines de desarrollo: con 79 tokens/s en codigo y soporte de tool calling, puede integrarse en flujos de autocompletado, revision o generacion de parches dentro de entornos locales de desarrollo.
- Automatizacion de agentes con multiples herramientas: la capacidad verificada de emitir cuatro llamadas paralelas a funciones en una sola respuesta y leer los resultados lo hace adecuado para orquestacion de tareas multi-paso.
- Analisis de documentos extensos: con un prompt de 183.589 tokens procesado correctamente, sirve para resumir, extraer o razonar sobre contratos, informes o bases de codigo largas.
- Extraccion estructurada de datos: la salida JSON verificada permite usarlo en tareas de parsing, clasificacion y generacion de registros estructurados a partir de texto o imagenes.
- Investigacion en tecnicas de cuantizacion y arquitecturas MoE: al mantener precision FP4/FP8 original y tablas Engram en FP8, es un banco de pruebas para estudiar el impacto de la precision mixta y del offload de memoria condicional.
- Evaluacion de decodificacion especulativa: la inclusion de cabezas DSpark MTP permite medir el rendimiento de multi-token prediction en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye pruebas funcionales realizadas con oMLX v0.8.5 en un Mac Studio (M5 Ultra, 512 GB) con las tablas Engram en SSD:

| Prueba | Resultado |
|---|---|
| Tiempo de carga | 36 s, aproximadamente 316 GB de memoria wired |
| Throughput en texto | 57 tokens/s |
| Throughput en codigo (con MTP) | 79 tokens/s |
| Preguntas de respuesta exacta | 16 de 16 correctas |
| Salida JSON | verificada |
| Llamadas a herramientas | 4 en paralelo en una respuesta, resultados leidos correctamente |
| Esfuerzo de razonamiento | low y max probados |
| Entrada de imagen | verificada |
| Prompt de 183.589 tokens | leido a unos 3.950 tokens/s con respuesta correcta |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 316 GB de memoria wired en el hardware de referencia, con las tablas Engram (188,833 GiB de almacenamiento) descargadas a SSD.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia; el unico hardware documentado es un Mac Studio con M5 Ultra y 512 GB.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) ni en configuraciones Apple de menos de 512 GB si se mantiene el checkpoint completo en memoria residente.
- Opciones de despliegue: MLX con oMLX (v0.8.5 es la version probada); no se documentan otros motores como vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: 36 s de carga, 57 tokens/s en texto, 79 tokens/s en codigo con MTP y unos 3.950 tokens/s de prefill en un prompt de 183.589 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp (este) | 763.205B logicos (552B backbone) | no disponible | MIT | MLX safetensors | Cuantizacion mixta FP4/FP8 para Apple Silicon, multimodal, MTP |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | no disponible | Modelo base sin cuantizar del que deriva este checkpoint |
| DeepSeek-V4.1-Flash-1017-oQ4e-ngram-mtp | no disponible | no disponible | MIT | MLX safetensors | Version anterior con el mismo layout de memoria residente |
| DeepSeek-V4.1-Flash | no disponible | no disponible | MIT | no disponible | Release original de la familia V4.1-Flash |

No se dispone de datos de benchmarks ni de parametros detallados de los modelos comparables para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo esta pensado para MLX y Apple Silicon; no es directamente portable a CUDA sin conversion adicional.
- El checkpoint completo requiere aproximadamente 316 GB de memoria wired y 512 GB de almacenamiento, lo que limita su uso a hardware de gama muy alta.
- Las tablas Engram se mantienen en FP8 y, en la configuracion probada, se descargan a SSD; el rendimiento puede degradarse si el almacenamiento es mas lento.
- No se dispone de informacion sobre sesgos conocidos, tasa de alucinacion ni cobertura idiomatica.
- La licencia MIT permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y la licencia del modelo base.
- No se han publicado resultados de benchmarks estandar, por lo que la evaluacion de calidad en tareas concretas queda pendiente de validacion propia.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La fecha de creacion (2026-12-14) y el hardware M5 Ultra sugieren un ecosistema muy reciente; la compatibilidad con versiones de oMLX distintas de la 0.8.5 no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release anterior de la familia: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Version 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint MLX equivalente de la version 1017: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ4e-ngram-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
