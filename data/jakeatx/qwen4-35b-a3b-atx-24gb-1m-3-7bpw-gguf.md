# jakeatx/Qwen4-35B-A3B-ATX-24GB-1M-3.7bpw-GGUF

## Resumen

Qwen4-35B-A3B-ATX-24GB-1M-3.7bpw-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por el usuario jakeatx y publicada en Hugging Face. Se trata de una version optimizada especificamente para ejecutar los 35.896 millones de parametros del modelo (arquitectura MoE con aproximadamente 3.000 millones de parametros activos por token) junto con su ventana de contexto completa de 1.048.576 tokens en una unica GPU consumer de 24 GB, en concreto las RTX 3090 y 3090 Ti basadas en Ampere.

La relevancia de esta ficha reside en que resuelve un problema practico de despliegue: ejecutar un modelo de 35B con contexto de un millon de tokens en hardware de gama alta pero no profesional. El autor emplea formatos de cuantizacion propietarios (AI6.5NL, AmpInt+, SJ-KVaRN) que requieren su propio fork de llama.cpp denominado llamAmpere, por lo que no es compatible con llama.cpp estandar. Incluye ademas una cabeza MTP (multi-token prediction) integrada para decodificacion especulativa y soporte multimodal opcional mediante un proyector mmproj.

El modelo base Qwen4-35B-A3B es un transformer MoE con capacidades de razonamiento, codigo y vision (pipeline image-text-to-text), distribuido bajo licencia Apache 2.0. Esta cuantizacion concreta acumula 1.362 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP integrada y soporte multimodal opcional |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 3,7 bits por peso (mezcla: AI6.5NL, AmpInt+ 3/4/5-bit, Q8_0, BF16); KV cache SJ-KVaRN 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, requiere llamAmpere) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 42 capas, de las cuales 40 corresponden al tronco principal y las dos restantes a la cabeza MTP y estructuras auxiliares. La cuantizacion distribuye los tensores de forma selectiva: atencion sensible, expertos compartidos y cabeza de salida en 6,5-bit AI6.5NL y 4/5-bit AmpInt+; 84 tensores de expertos enrutados en 3-bit y 36 en 4-bit con ponderacion hessiana; embeddings de tokens e hiperconexiones en Q8_0; normas y puertas en BF16. La cabeza MTP del 7 de diciembre se preserva in-place sin coste adicional de VRAM.

Una innovacion destacable es la separacion de la tabla de embeddings N-gram por capa (20B en total), que se descarga una sola vez desde el repositorio de companions y se comparte entre tiers. llamAmpere la transmite bajo demanda desde SSD NVMe sin ocupar VRAM. La cuantizacion incluye decodificacion especulativa mediante la cabeza MTP integrada y, opcionalmente, un drafter DFlash 2 de 5 capas en Q5_K_M (0,35 GB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento en modo thinking (sampling recomendado: temperature=1.0, top_p=0.95, top_k=20).
- Procesamiento de imagenes y video mediante el proyector mmproj opcional (pipeline image-text-to-text).
- Decodificacion especulativa integrada mediante cabeza MTP para acelerar la generacion.
- Soporte de API compatible con OpenAI a traves de llama-server.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o bases de codigo de hasta un millon de tokens en una sola pasada, sin necesidad de fragmentacion ni recuperacion externa, gracias a su ventana de contexto completa residente en 24 GB de VRAM.
- Asistente de codigo en local: con 3B de parametros activos y decodificacion especulativa MTP, es adecuado para autocompletado y explicacion de codigo en un equipo de desarrollo con una RTX 3090, sin depender de APIs externas.
- Procesamiento de imagenes y video: activando el proyector mmproj, puede describir contenido visual, extraer texto de imagenes o resumir secuencias de video en flujos de documentacion automatica.
- Investigacion sobre modelos MoE: su naturaleza abierta (Apache 2.0) y su formato GGUF permiten estudiar el comportamiento de cuantizaciones agresivas (3,7 bpw) frente a la referencia BF16 mediante divergencia KL.
- Servicio de chat self-hosted: llama-server expone una API compatible con OpenAI, lo que permite integrarlo en aplicaciones existentes sin cambios de codigo, con un unico usuario concurrente (-np 1) por defecto.
- Razonamiento de largo alcance: tareas de analisis que requieren mantener coherencia sobre decenas de miles de tokens (auditoria de logs, revision de historiales) se benefician del contexto de 1M y del modo thinking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas de divergencia KL frente a la referencia BF16 (por ejemplo, la tabla N-gram de 8 bits coincide con BF16 dentro de 0,0003 KLD), pero no se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparativas numericas de rendimiento.

## Requisitos de hardware

- VRAM estimada: 19.531 MiB para las 42 capas residentes, dejando 4.021 MiB bajo un techo de 23.552 MiB para la KV cache SJ-KVaRN 4/4 de 1M tokens y buffers de computo.
- GPU recomendadas: RTX 3090 o RTX 3090 Ti (24 GB, Ampere). El formato AI6.5NL/AmpInt+ esta disenado para arquitectura Ampere.
- GPU consumer: si, cabe en RTX 3090/3090 Ti de 24 GB. No se confirma compatibilidad con otras familias (Ada, Blackwell) por el uso de formatos propietarios.
- Almacenamiento: el modelo principal ocupa 16,63 GB; la tabla N-gram 8-bit ocupa 21,76 GB (o 15,36 GB en 5-bit, 11,52 GB en 4-bit); el drafter DFlash 2 opcional ocupa 0,35 GB. Se recomienda SSD NVMe para el streaming de la tabla N-gram.
- Opciones de despliegue: exclusivamente llamAmpere v0.8.1 o superior (v0.8.2.2+ recomendada) en Linux y Windows. No es compatible con llama.cpp estandar, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-24GB-1M-3.7bpw-GGUF | 35,9B (3B activos) | 1.048.576 | Apache 2.0 | Hugging Face, requiere llamAmpere |
| Qwen4-35B-A3B (base BF16) | 35,9B (3B activos) | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 35,9B (3B activos) | segun cuantizacion | Apache 2.0 | Hugging Face, llama.cpp estandar |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- Requiere llamAmpere, un fork no estandar de llama.cpp; los ficheros no cargan en llama.cpp oficial ni en la mayoria de runtimes de inferencia habituales.
- La cuantizacion a 3,7 bpw introduce perdida de calidad respecto a BF16; la model card reporta divergencia KL, pero no cuantifica el impacto en tareas concretas.
- La tabla de embeddings N-gram es obligatoria y debe descargarse por separado; su ausencia impide el funcionamiento correcto.
- El contexto completo de 1M solo es viable con una unica peticion concurrente (-np 1) y con la KV cache SJ-KVaRN 4-bit; configuraciones distintas pueden exceder la VRAM.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones especificas.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Aunque la licencia es Apache 2.0, el uso comercial esta condicionado por la dependencia de un runtime de terceros (llamAmpere) cuyo mantenimiento y soporte no estan garantizados.
- El modelo fue creado en diciembre de 2026 y cuenta con muy poca traccion (1 like), lo que reduce la validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-1M-3.7bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de companions (tabla N-gram y mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere (releases): https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
