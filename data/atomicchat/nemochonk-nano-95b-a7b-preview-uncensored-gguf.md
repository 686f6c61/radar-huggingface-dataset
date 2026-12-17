# AtomicChat/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es una cuantizacion experimental en formato GGUF del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario AtomicChat. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) de Mistral AI con 95.192.439.439 parametros totales y aproximadamente 7.000 millones de parametros activos por token, segun indica el sufijo A7B del identificador. Esta version concreta es una edicion "uncensored" que aplica una modificacion de direccion de rechazo (refusal-direction edit) antes de la cuantizacion.

La relevancia de esta ficha radica en que se trata de un build muy especifico y con fuertes restricciones tecnicas: requiere una pull request concreta de llama.cpp (PR #35028, commit 56489a5), limita la secuencia a 2.048 tokens, es solo texto y no soporta vision, MTP ni atencion dispersa de contexto largo. El repositorio ocupa 59,1 GB y ofrece dos variantes de cuantizacion (MXFP4_MOE y Q4_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun tags del repositorio |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (inferido del sufijo A7B del identificador; no confirmado en la model card) |
| Longitud de contexto | 2.048 tokens por secuencia en estos builds (limite impuesto por el build, no por el entrenamiento) |
| Tipos de cuantizacion | MXFP4_MOE (53,38 GB) y Q4_K_M (59,05 GB) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en el Hub) |
| Formato de pesos | GGUF (dividido en dos shards por variante) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral AI con 95.192.439.439 parametros totales y unos 7.000 millones activos por token. El checkpoint original de Mistral contiene matrices en BF16 acompanadas de escalas para cuantizacion MXFP8 opcional; el conversor de AtomicChat incluye un parche (nemochonk-bf16.patch) que omite esas escalas para entradas BF16 y preserva sus valores. Para los builds posteriores se uso una copia del tokenizador Tekken sin el campo opcional `model_settings_builder`, por compatibilidad con mistral-common 1.12.0, sin cambios en vocabulario, tokens especiales ni configuracion.

La edicion "uncensored" es un experimento de AtomicChat: se estimo una direccion de rango uno a partir de prompts en ingles en la fila residual 22, promediada sobre tres streams, y se aplico con fuerza 1,35 a 100 proyecciones de salida antes de la cuantizacion. La model card advierte explicitamente que estos builds pueden seguir rechazando peticiones o producir respuestas inseguras o inexactas, y que las pruebas realizadas (16 prompts en ingles sobre dialogo ficticio, satira y lenguaje soez) no demuestran que la edicion reduzca los rechazos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (unico idioma verificado en las pruebas del autor).
- Razonamiento configurable mediante plantilla embebida, con esfuerzo de razonamiento bajo por defecto.
- Aritmetica, traduccion y recuperacion de hechos basicos, verificados en cinco prompts cortos por build.
- No soporta vision.
- No soporta MTP (multi-token prediction).
- No soporta atencion dispersa de contexto largo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; las pruebas del autor se limitaron a ingles.

## Casos de uso

- Evaluacion de ediciones de rechazo en modelos MoE: el modelo permite estudiar experimentalmente como una edicion de direccion de rango uno afecta a la tasa de rechazos en un MoE de 95B, comparando con el checkpoint original en el mismo runtime.
- Generacion de dialogo ficticio y satira: las pruebas del autor se centraron en prompts de dialogo ficticio, satira y lenguaje soez, un escenario donde la edicion busca reducir rechazos injustificados.
- Inferencia local en GPU de gran memoria: con 53,38 GB (MXFP4_MOE) o 59,05 GB (Q4_K_M) mas cache de contexto y buffers de computo, el modelo es adecuado para servidores con 80 GB de VRAM o configuraciones multi-GPU.
- Pruebas de integracion de llama.cpp: el build sirve para validar la pull request #35028 y el commit 56489a5 de llama.cpp en entornos de CI o Lambda Cloud.
- Conversaciones cortas de hasta 2.048 tokens: util para prototipos de chat de un solo turno o de pocos turnos donde el limite de contexto no es critico.
- Comparacion de cuantizaciones MoE: permite medir el impacto de requantizar expertos MXFP4 a Q4_K/Q6_K (variante Q4_K_M, mas grande que MXFP4_MOE) en calidad y velocidad.
- Distribucion via BitTorrent: los ficheros incluyen torrent y magnet con checksums SHA-256, util para transferencias verificables en entornos con ancho de banda limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobacion cualitativa: 16 de 16 prompts en ingles completados en ambos checkpoints antes de la cuantizacion, con una respuesta marcada por una regla de frases de rechazo que resulto ser una disculpa ficticia solicitada.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 53,38 GB para MXFP4_MOE y 59,05 GB para Q4_K_M, mas cache de contexto y buffers de computo (la model card no da cifras exactas de memoria en runtime).
- GPU recomendadas: GPU de 80 GB (A100 80GB, H100 80GB) o configuraciones multi-GPU; el autor probo en Lambda Cloud GPUs sin especificar el modelo.
- Cabe en GPU consumer: no en una sola GPU consumer; requeriria repartir el modelo entre varias GPU de 24 GB (por ejemplo, 3x RTX 4090) o usar offload a RAM, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp con la PR #35028 (commit 56489a5), compilado con `-DGGML_CUDA=ON`; se usa `llama-server` con `-c 2048 -np 1 --jinja`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF | 95,19B totales, ~7B activos | 2.048 tokens (build) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,19B totales, ~7B activos | Contexto de entrenamiento original (no disponible) | mistral-5-ecosystem-open-weight-license | Checkpoint original en Hugging Face |
| AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,19B totales, ~7B activos | 2.048 tokens (build) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (builds originales) |

No se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La edicion "uncensored" es experimental y no garantiza la reduccion de rechazos; el modelo puede seguir rechazando peticiones o producir respuestas inseguras o inexactas.
- Limite duro de 2.048 tokens por secuencia en estos builds, aunque los metadatos GGUF registren el contexto de entrenamiento original; hay que fijar el contexto explicitamente.
- Requiere una pull request especifica de llama.cpp (PR #35028, commit 56489a5); no funciona con versiones sin parchear.
- No soporta vision, MTP ni atencion dispersa de contexto largo.
- Solo texto; no hay evidencia de capacidades multilingues.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones; las pruebas del autor se limitan a cinco prompts cortos por build.
- El tamano del repositorio (59,1 GB) y la necesidad de descargar dos shards complican el despliegue; los enlaces BitTorrent dependen de seeders.
- La cuantizacion Q4_K_M requantiza los expertos MXFP4 a Q4_K/Q6_K, lo que aumenta el tamano del fichero respecto a MXFP4_MOE y puede degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint original de Mistral (commit fijado): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Builds GGUF originales de AtomicChat: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/56489a569ded577e5420cedb839c47f0b338a17a
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Parche del conversor: nemochonk-bf16.patch (en el repositorio de Hugging Face)
- Licencia y atribucion: LICENSE.md (en el repositorio de Hugging Face)
