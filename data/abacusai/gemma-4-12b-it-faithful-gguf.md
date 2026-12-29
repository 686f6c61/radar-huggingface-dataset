# abacusai/gemma-4-12B-it-faithful-GGUF

## Resumen

gemma-4-12B-it-faithful-GGUF es la version cuantizada en formato GGUF de gemma-4-12B-it-faithful, un modelo derivado de `google/gemma-4-12B-it` al que el equipo de Abacus.AI ha fusionado en los pesos una DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion que modifica el comportamiento del modelo sin reentrenamiento, sin adaptadores y sin system prompt. El repositorio publica builds listos para llama.cpp, Ollama y LM Studio en cinco niveles de cuantizacion, junto con la matriz de importancia (imatrix) empleada y un proyector multimodal en F32.

El modelo resuelve un problema concreto y medible: la tasa de alucinacion. Segun la model card, la integracion de la DIAL reduce la tasa de alucinacion HHEM medida sobre el conjunto publico de Vectara del 3,68 % al 0,50 % manteniendo un tamano de 12B parametros. Con 11.907.350.576 parametros de pesos completos, licencia Apache 2.0 y soporte de imagen mediante proyector, se posiciona como una opcion realista para despliegues de generacion aumentada por recuperacion (RAG) y agentes con herramientas sobre hardware de consumo.

El repositorio tiene un tamano total de 45,2 GB y contiene todos los niveles de cuantizacion, la imatrix y el proyector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo derivado de google/gemma-4-12B-it) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (referencia usada en las cifras de memoria de la model card) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; incluye imatrix propia; proyector multimodal en F32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); proyector mmproj en GGUF F32 |

Ficheros publicados:

| Fichero | Cuantizacion | Tamano | Memoria GPU a 32K de contexto |
|---|---|---:|---:|
| `gemma-4-12B-it-faithful-IQ4_XS.gguf` | IQ4_XS | 6,64 GB | 7,8 GiB |
| `gemma-4-12B-it-faithful-Q4_K_M.gguf` | Q4_K_M | 7,38 GB | 8,5 GiB |
| `gemma-4-12B-it-faithful-Q5_K_M.gguf` | Q5_K_M | 8,55 GB | 9,6 GiB |
| `gemma-4-12B-it-faithful-Q6_K.gguf` | Q6_K | 9,79 GB | 10,7 GiB |
| `gemma-4-12B-it-faithful-Q8_0.gguf` | Q8_0 | 12,67 GB | 13,4 GiB |
| `imatrix.gguf` | Matriz de importancia | 0,01 GB | - |
| `mmproj-gemma-4-12B-it-faithful-F32.gguf` | Proyector | 0,21 GB | - |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: parte de `google/gemma-4-12B-it` y aplica una DIAL (Dynamic Inference-Time Activation Levels) desarrollada por Abacus.AI. Una DIAL es un pequeno fichero de niveles de activacion que cambia el comportamiento del modelo en tiempo de inferencia sin necesidad de fine-tuning, adapter ni system prompt; en este caso la DIAL se ha fusionado directamente en los pesos del modelo base, produciendo `abacusai/gemma-4-12B-it-faithful`. La model card no detalla la arquitectura interna de gemma-4-12B-it (tipo de atencion, numero de capas, dimension del modelo) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La cuantizacion se ha realizado con llama.cpp build b12969 a partir de los pesos en bf16 del repositorio principal, empleando una matriz de importancia (`imatrix.gguf`) generada para el modelo y publicada en el mismo repositorio. Cada fichero GGUF se ha validado cargandolo en llama-server y respondiendo a peticiones de prueba con thinking activado, thinking desactivado, una llamada a herramienta y una imagen. La model card indica que las cifras de la cabecera (tasa HHEM) se midieron sobre los pesos bf16 del repositorio principal, no sobre estos GGUF, y que las versiones cuantizadas pueden comportarse ligeramente distinto.

## Capacidades

- Generacion de texto conversacional en modo instruct, con la configuracion "thinking off" como la que respalda las cifras principales de alucinacion.
- Modo de razonamiento (thinking) activable o desactivable segun necesidad.
- Entrada de imagenes mediante el proyector multimodal (`mmproj-gemma-4-12B-it-faithful-F32.gguf`), que se carga con la opcion `--mmproj`.
- Llamada a herramientas / function calling, verificado en las pruebas de carga de los ficheros GGUF.
- Reduccion de alucinacion orientada a tareas de grounding: tasa HHEM del 3,68 % al 0,50 % sobre el conjunto publico de Vectara.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).

## Casos de uso

- Generacion aumentada por recuperacion (RAG) con control de alucinacion: el objetivo declarado del modelo es reducir las afirmaciones no respaldadas por el contexto recuperado (0,50 % de tasa HHEM frente al 3,68 % del base). Es adecuado para asistentes documentales, soporte tecnico y consultas sobre bases de conocimiento donde una cita erronea tiene coste real.
- Atencion al cliente automatizada: la ventana de 32.768 tokens permite mantener conversaciones multi-turno con historial de tickets y politicas extensas; la cuantizacion Q4_K_M cabe en 8,5 GiB de VRAM, lo que permite servir el modelo en una sola GPU de gama de consumo o media.
- Agentes con function calling: la model card confirma respuestas correctas a llamadas de herramienta en todos los ficheros GGUF; se puede integrar en pipelines de automatizacion (consulta de APIs, registro de incidencias, envio de correos) mediante llama-server con el flag `--jinja`.
- Extraccion y verificacion de datos de documentos con imagen: cargando el proyector F32 se pueden procesar capturas, formularios o paginas escaneadas, utiles en procesos de back office como validacion de facturas o clasificacion documental.
- Resumen fiel de informes largos: el perfil "faithful" esta pensado para escenarios donde el resumen no debe anadir contenido inventado, por ejemplo informes legales, actas o fichas clinicas.
- Despliegue local en portatil o estacion de trabajo: con IQ4_XS (7,8 GiB a 32K) o Q4_K_M (8,5 GiB) el modelo se ejecuta en Ollama o LM Studio en equipos con 12 GB o mas de VRAM, sin enviar datos a la nube.
- Evaluacion de cuantizaciones para investigacion: la publicacion simultanea de la imatrix y del repositorio homonimo sin DIAL (`abacusai/gemma-4-12B-it-GGUF`) permite comparar en condiciones controladas el efecto de la DIAL y el de cada nivel de cuantizacion sobre la tasa de alucinacion.

## Benchmarks y rendimiento

| Metrica | resultado |
|---|---:|
| Tasa de alucinacion HHEM (conjunto publico de Vectara), modelo sin DIAL | 3,68 % |
| Tasa de alucinacion HHEM (conjunto publico de Vectara), gemma-4-12B-it-faithful | 0,50 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores corresponden a los pesos bf16 del repositorio principal; la model card advierte que las cuantizaciones GGUF pueden diferir ligeramente.

## Requisitos de hardware

- VRAM estimada a contexto de 32.768 tokens, con todas las capas en GPU y sin proyector: 7,8 GiB (IQ4_XS), 8,5 GiB (Q4_K_M), 9,6 GiB (Q5_K_M), 10,7 GiB (Q6_K), 13,4 GiB (Q8_0).
- Cabe en GPUs de consumo: una RTX 4080/4090 (16 GB o 24 GB) ejecuta Q4_K_M, Q5_K_M, Q6_K e incluso Q8_0 a 32K con holgura; una tarjeta de 12 GB ejecuta IQ4_XS y Q4_K_M a 32K, o cuantizaciones mayores a contextos mas cortos.
- GPUs de centro de datos (A100, H100, L40S) pueden ejecutar Q8_0 o el modelo bf16 original con contextos amplios y varios slots simultaneos.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y LM Studio, segun la model card. Ejemplo de llama-server: `llama-server -hf abacusai/gemma-4-12B-it-faithful-GGUF:Q4_K_M --jinja -c 32768 --temp 0`; para imagen, anadir `--mmproj mmproj-gemma-4-12B-it-faithful-F32.gguf`. Ejemplo en Ollama: `ollama run hf.co/abacusai/gemma-4-12B-it-faithful-GGUF:Q4_K_M`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El proyector multimodal F32 ocupa 0,21 GB adicionales si se usa entrada de imagen; la matriz de importancia (0,01 GB) solo se necesita para recuantizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HHEM (Vectara) | Licencia | Formatos |
|---|---|---|---|---|---|
| gemma-4-12B-it-faithful-GGUF (este) | 11,9 B | 32K (referencia de memoria; maximo no publicado) | 0,50 % | Apache 2.0 | GGUF (IQ4_XS a Q8_0) |
| abacusai/gemma-4-12B-it-GGUF (base sin DIAL) | 11,9 B | No disponible | 3,68 % | Apache 2.0 | GGUF |
| abacusai/gemma-4-12B-it-faithful (bf16) | 11,9 B | No disponible | 0,50 % | Apache 2.0 | Safetensors (presumible segun el repositorio principal) |

No se dispone en la informacion proporcionada de datos comparables de otros modelos de ~12B (por ejemplo, la familia Llama, Qwen o Mistral) sobre la metrica HHEM ni sobre su contexto o licencia en este mismo conjunto de benchmarks, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Las cifras de alucinacion (0,50 % de tasa HHEM) se han medido sobre los pesos bf16 del repositorio principal en ejecuciones propias del autor, no sobre los ficheros GGUF; la cuantizacion puede alterar ligeramente el comportamiento.
- La metrica HHEM mide grounding frente a una fuente en el conjunto publico de Vectara; no garantiza la ausencia de alucinaciones en dominios, idiomas o formatos distintos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de google/gemma-4-12B-it, hereda los del modelo base, pero la model card no los documenta.
- Idiomas soportados: no disponibles. Conviene validar el comportamiento en castellano antes de usarlo en produccion.
- La arquitectura, los datos de entrenamiento y los detalles de la DIAL no se documentan en esta ficha; las decisiones de evaluacion deben consultarse en la model card principal.
- Requiere flags especificos en llama.cpp (`--jinja`, `--mmproj` para imagen) y una version reciente del runtime (builds probados en llama.cpp b12969).
- Licencia Apache 2.0 en el repositorio; la model card remite a `LICENSE` y `NOTICE` del repositorio principal para el aviso completo, que no se reproduce aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 2026-12-29, por lo que no existe todavia evidencia externa de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/gemma-4-12B-it-faithful-GGUF
- Modelo base con DIAL fusionada: https://huggingface.co/abacusai/gemma-4-12B-it-faithful
- Repositorio GGUF sin DIAL (comparativa): https://huggingface.co/abacusai/gemma-4-12B-it-GGUF
- Abacus.AI: https://abacus.ai
- Modelo original de Google: `google/gemma-4-12B-it` (referenciado en la model card; no se proporciona URL directa)
