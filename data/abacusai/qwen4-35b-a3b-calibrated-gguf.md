# abacusai/Qwen4-35B-A3B-calibrated-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-calibrated-GGUF es la distribucion en formato GGUF del modelo Smaug-Qwen4-35B-A3B-calibrated, publicado por Abacus.AI el 29 de diciembre de 2026 y actualizado el 1 de enero de 2027. Se trata de `Qwen/Qwen4-35B-A3B` con un DIAL (Dynamic Inference-Time Activation Levels) fusionado en sus pesos, es decir, un fichero de niveles de activacion que modula el comportamiento del modelo en tiempo de inferencia sin necesidad de fine-tuning, adaptador ni prompt de sistema.

La familia Qwen4-35B-A3B es un modelo de arquitectura Mixture-of-Experts de 35B parametros con 3B activos por token, lo que permite ejecutar inferencia con un coste computacional cercano al de un modelo de 3B manteniendo la capacidad de un modelo de 35B. La variante de Abacus.AI anade el DIAL calibrado y publica pesos cuantizados con importance matrix (imatrix) lista para llama.cpp, Ollama y LM Studio, incluyendo proyector multimodal y cabezas MTP (multi-token prediction) para decodificacion especulativa.

Su relevancia actual reside en que ofrece una mejora medible en calibracion factual sin reentrenamiento: segun la model card, el indice AA-Omniscience pasa de 2,2 a 8,0 sobre 300 preguntas publicas y la tasa de alucinacion baja del 20,3% al 15,0%. Ademas, el pipeline es `image-text-to-text`, por lo que el modelo es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer); base Qwen4-35B-A3B con DIAL fusionado en pesos |
| Parametros totales | 55.518.065.792 (metadatos del Hub); 35B nominados en el nombre del modelo |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 32.768 tokens (valor usado en las mediciones de VRAM de la model card) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; imatrix incluida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye proyector mmproj en F16 y cabezas MTP en Q4_K_M y Q8_0 |

Ficheros publicados:

| Fichero | Cuantizacion | Tamano | VRAM a 32K de contexto |
|---|---|---:|---:|
| `Smaug-Qwen4-35B-A3B-calibrated-IQ4_XS.gguf` | IQ4_XS | 31,02 GB | 19,5 GiB |
| `Smaug-Qwen4-35B-A3B-calibrated-Q4_K_M.gguf` | Q4_K_M | 36,01 GB | 21,8 GiB |
| `Smaug-Qwen4-35B-A3B-calibrated-Q5_K_M.gguf` | Q5_K_M | 40,84 GB | 25,0 GiB |
| `Smaug-Qwen4-35B-A3B-calibrated-Q6_K.gguf` | Q6_K | 51,01 GB | 28,5 GiB |
| `Smaug-Qwen4-35B-A3B-calibrated-Q8_0.gguf` | Q8_0 | 59,40 GB | 36,2 GiB |
| `imatrix.gguf` | importance matrix | 0,39 GB | - |
| `mmproj-Smaug-Qwen4-35B-A3B-calibrated-F16.gguf` | proyector multimodal | 0,90 GB | - |
| `mtp-Smaug-Qwen4-35B-A3B-calibrated-Q4_K_M.gguf` | borrador MTP | 1,29 GB | - |
| `mtp-Smaug-Qwen4-35B-A3B-calibrated-Q8_0.gguf` | borrador MTP | 2,02 GB | - |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen4-35B-A3B`, un Mixture-of-Experts con 35B parametros totales y 3B activos por token. Sobre esos pesos, Abacus.AI aplica DIAL (Dynamic Inference-Time Activation Levels), un mecanismo que introduce un fichero de niveles de activacion que altera el comportamiento del modelo durante la inferencia sin un fine-tune, un adaptador o un prompt de sistema. En esta publicacion el DIAL va fusionado directamente en los pesos de `Smaug-Qwen4-35B-A3B-calibrated`, del que estos GGUF son una cuantizacion (`base_model_relation: quantized`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF o DPO en la informacion proporcionada. La model card tampoco detalla innovaciones de atencion mas alla del propio mecanismo DIAL, del proyector multimodal y de las cabezas MTP publicadas como modelos borrador para decodificacion especulativa. Los ficheros GGUF se generaron con llama.cpp b12969 a partir de los pesos bf16 del repositorio principal y con una importance matrix (`imatrix.gguf`) incluida en el repositorio. El ajuste `reasoning_effort: xhigh` es el que respalda las cifras destacadas de la model card.

## Capacidades

- Generacion de texto conversacional en un modelo de arquitectura MoE de 35B parametros.
- Procesamiento de imagen y texto: el pipeline es `image-text-to-text` y se distribuye un proyector `mmproj` en F16 que debe cargarse con `--mmproj`.
- Modo de razonamiento configurable mediante `reasoning_effort` (valores citados: `xhigh` en la recomendacion de uso); la model card indica que el modelo fue probado con thinking activado y desactivado.
- Soporte de tool calling: la model card indica que los ficheros se validaron con peticiones de test que incluyen una llamada a herramienta.
- Decodificacion acelerada mediante cabezas MTP usadas como modelos borrador (`-md`).
- Capacidades mejoradas de calibracion factual gracias al DIAL: mejor indice de conocimiento y menor tasa de alucinacion.
- Compatible con plantilla de chat Jinja (`--jinja`).

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de ventana puede mantener conversaciones multi-turno con historial extenso y documentacion de soporte adjunta, y el soporte de tool calling permite consultar estado de pedidos o tickets en sistemas internos.
- Asistentes sobre imagenes: la carga del `mmproj` en F16 habilita respuestas sobre capturas de pantalla, fotografias o diagramas, util en soporte tecnico o revision de documentacion escaneada.
- Despliegue local en estacion de trabajo: las cuantizaciones IQ4_XS (19,5 GiB de VRAM a 32K) y Q4_K_M (21,8 GiB) permiten ejecutar el modelo con llama.cpp u Ollama en equipos con dos GPUs de consumo o una GPU profesional de gama media.
- Generacion de codigo asistida con verificacion: el ajuste de razonamiento `xhigh` mas tool calling permite integrar el modelo en asistentes de IDE que consulten documentacion o ejecuten comprobaciones.
- Evaluacion de fiabilidad factual: por su menor tasa de alucinacion declarada (15,0% frente a 20,3% de la base), es adecuado para tareas de respuesta a preguntas donde el coste de un error factual es alto.
- Pipeline multimodal en entornos sin nube: al ser GGUF con proyector separado, puede empaquetarse en contenedores con LM Studio o llama-server en entornos con requisitos de soberania de datos.
- Aceleracion de inferencia en produccion: el uso de las cabezas MTP como modelo borrador reduce la latencia de decodificacion en llama.cpp, relevante en servicios con restricciones de p95.

## Benchmarks y rendimiento

| Benchmark | Base | Smaug-Qwen4-35B-A3B-calibrated |
|---|---|---|
| AA-Omniscience Index (300 preguntas publicas) | 2,2 | 8,0 |
| Tasa de alucinacion | 20,3% | 15,0% |

Las cifras anteriores fueron medidas por Abacus.AI sobre los pesos bf16 del repositorio principal, no sobre los ficheros GGUF; la model card advierte de que las versiones cuantizadas pueden comportarse de forma ligeramente distinta. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para un slot a 32.768 tokens, con todas las capas en GPU y sin proyector: 19,5 GiB (IQ4_XS), 21,8 GiB (Q4_K_M), 25,0 GiB (Q5_K_M), 28,5 GiB (Q6_K) y 36,2 GiB (Q8_0).
- Un proyector multimodal F16 adicional de 0,90 GB de pesos si se requiere entrada de imagen.
- Cabezas MTP de 1,29 GB (Q4_K_M) o 2,02 GB (Q8_0) si se activa la decodificacion especulativa.
- No cabe en una GPU de consumo de 24 GB para las cuantizaciones superiores a IQ4_XS a contexto completo; IQ4_XS puede encajar al limite en 24 GB descargando parte de las capas a CPU.
- Opciones de despliegue validadas por el autor: llama.cpp (llama-server, build b12969), Ollama (comando `ollama run hf.co/...`) y LM Studio; el tag `endpoints_compatible` indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abacusai/Qwen4-35B-A3B-calibrated-GGUF | 55.518.065.792 totales (metadatos), 3B activos | 32.768 tokens (configuracion de medicion) | AA-Omniscience 8,0; alucinacion 15,0% | apache-2.0 | GGUF en Hugging Face (2.536 descargas) |
| abacusai/Qwen4-35B-A3B-GGUF | Equivalentes a la base Qwen4-35B-A3B | no disponible | AA-Omniscience 2,2; alucinacion 20,3% | no disponible en la informacion | GGUF en Hugging Face, mismo autor |
| Qwen/Qwen4-35B-A3B | 35B nominados, 3B activos | no disponible | no disponible en la informacion | no disponible en la informacion | modelo base en Hugging Face |

La comparativa se limita a las tres variantes del mismo linaje descritas en la model card; no se dispone de datos de modelos alternativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados destacados se midieron sobre los pesos bf16 del repositorio principal y no sobre los ficheros GGUF; las versiones cuantizadas pueden desviarse.
- La tasa de alucinacion declarada sigue siendo del 15,0%, por lo que el modelo sigue requiriendo mitigaciones en contextos de alta exigencia factual.
- No se especifican los idiomas soportados en los metadatos ni en la model card; el soporte multilingue esta sin confirmar.
- No hay informacion sobre sesgos conocidos ni sobre composicion del dataset de entrenamiento.
- La licencia del repositorio es Apache 2.0, pero la model card remite a los ficheros `LICENSE` y `NOTICE` del repositorio principal para las condiciones y avisos completos.
- El repositorio ocupa 222,9 GB por incluir todos los niveles de cuantizacion; solo es necesario descargar el fichero GGUF correspondiente al nivel deseado.
- Para obtener las cifras de la model card es necesario configurar `reasoning_effort: xhigh`; con otros valores o con thinking desactivado el comportamiento puede variar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/Qwen4-35B-A3B-calibrated-GGUF
- Modelo base cuantizado: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-calibrated
- Base sin DIAL para comparacion: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Entrada de blog de lanzamiento (DIAL): https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion DIAL en Hugging Face: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Sitio de Abacus.AI: https://abacus.ai/
- Sitio web alternativo de Abacus AI: https://abacusai.com/
