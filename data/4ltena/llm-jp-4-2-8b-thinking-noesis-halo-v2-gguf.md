# 4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2-GGUF

## Resumen

`llm-jp-4.2-8b-thinking-noesis-halo-v2-GGUF` es la version cuantizada en formato GGUF del modelo `llm-jp-4.2-8b-thinking-noesis-halo-v2`, publicado por el usuario 4ltena (Altena Works). Se trata de una derivacion del modelo japones `llm-jp/llm-jp-4.2-8b-thinking` de LLM-jp, con 8.590.200.832 parametros, orientado a generacion de texto conversacional y razonamiento con modo "thinking" y soporte de contexto largo. El modelo base esta disponible bajo Apache 2.0; las modificaciones de Altena Works y esta conversion GGUF usan la licencia MITNC-1.0.

La aportacion diferencial de esta variante es la capa Noesis-Halo v2: un conjunto de 16 entradas de metadatos KV incrustadas en el GGUF (`noesis_halo.*`) junto con un adaptador auxiliar `noesis_halo.safetensors` (5,33 MB, 1.327.105 parametros) que implementa un codificador de resumen tematico (`NeuralTopicGistEncoder`, de hidden 4096 a `d_gist` 256). Esta capa proporciona un mecanismo de memoria con backend `strict_o1_pyramid_tbcr`, ventana de 1024 tokens, 4 tokens sink y 512 slots de recall, pensado para recuperar informacion desplazada cuando el contexto supera la ventana.

Repositorio de solo 14,4 GB con dos cuantizaciones (Q4_K_M y Q8_0). Es relevante porque combina un modelo japones-ingles con mecanismos de memoria externos verificados en hardware (RTX 5070 Ti) y un runtime propio en C++17/CUDA (`llama.cpp-noesis`), aunque la comunidad que lo respalda es muy pequena (0 descargas, 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de llm-jp-4.2-8b-thinking; detalles de capas no disponibles) con capa Noesis-Halo v2 |
| Parametros totales | 8.590.200.832 (8,59 B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la model card (la ventana Noesis-Halo interna es de 1024 tokens con 512 slots de recall; los ejemplos de despliegue usan `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MITNC-1.0 (modificaciones y bundle); pesos base Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, Q8_0) y safetensors (adaptador `noesis_halo.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de 8,59 B de parametros derivado de `llm-jp/llm-jp-4.2-8b-thinking`, por lo que hereda el entrenamiento original de LLM-jp. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. El tokenizador es Unigram (UGM) con byte-fallback y un vocabulario de 196.608 entradas (`llm-jp-tokenizer v4.0`), acompanado de una plantilla de chat compatible con OpenAI Harmony.

Sobre esa base, Altena Works introduce Noesis-Halo v2: 16 entradas KV incrustadas en el GGUF que desactivan su comportamiento por defecto (`noesis_halo.version = "2.0.0"`, `memory_backend = "strict_o1_pyramid_tbcr"`, `typed_dict_6plus1 = true`, `always_on_abstention = true`, `window_size = 1024`, `sink_size = 4`, `recall_slots = 512`, `gist_dim = 256`). El adaptador `noesis_halo.safetensors` es un `NeuralTopicGistEncoder` que comprime el estado en un resumen tematico de 256 dimensiones y permite recuperar identificadores evictos tras superar la ventana de 1024 tokens. En pruebas E2E sobre RTX 5070 Ti con `-ngl 99` se verifico la recuperacion exacta de identificadores de prefijo evictos, con 1.450,9 tok/s de prompt y 32,8 tok/s de generacion en Q4_K_M.

## Capacidades

- Generacion de texto y conversacion multi-turno en japones e ingles.
- Modo razonamiento con etiquetas think (heredado de `llm-jp-4.2-8b-thinking`).
- Memoria extendida mediante Noesis-Halo v2: recuperacion de informacion desplazada mas alla de la ventana de 1024 tokens usando 512 slots de recall.
- Abstenccion activada por defecto (`always_on_abstention = true`) bajo el esquema `strict_o1_pyramid_tbcr`.
- Compatibilidad con la plantilla de chat OpenAI Harmony, util para integracion con APIs compatibles con OpenAI.
- Ejecucion mediante `llama.cpp-noesis` con soporte de `--jinja` y flash attention.
- Soporte de endpoint compatible con OpenAI en `llama-server` (verificado en la model card).
- No disponible: tool calling, function calling, agentes multi-paso, vision, audio.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno en japones con plantilla Harmony y, gracias al mecanismo Noesis-Halo, recupera datos de turnos anteriores cuando la conversacion supera la ventana de 1024 tokens, algo relevante en soporte prolongado.
- Asistente de documentacion tecnica en japones: puede procesar manuales extensos con `-c 16384` y usar los slots de recall para citar secciones previas sin perder referencias.
- Analisis de conversaciones largas con trazabilidad: la recuperacion exacta de identificadores evictos verificada en pruebas permite auditar que datos cito el modelo y desde que turno.
- Despliegue en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M (4,94 GiB) y Q8_0 (8,51 GiB) caben en GPU de 8-16 GB, lo que permite inferencia local sin servidor dedicado.
- Prototipado de agentes conversacionales con plantilla Harmony: usar `llama-server` como endpoint compatible con OpenAI para integrar el modelo en frameworks existentes sin adaptar el codigo de cliente.
- Investigacion sobre memoria externa en LLM: al exponer 16 KVs `noesis_halo.*` y un adaptador safetensors verificable por SHA-256, es un banco de pruebas reproducible para comparar estrategias de recall frente a ventanas deslizantes clasicas.
- Evaluacion de modelos japoneses-ingleses en entornos con requisitos de licencia permisiva: el bundle MITNC-1.0 y los pesos base Apache 2.0 simplifican la redistribucion frente a licencias mas restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada en la model card es el rendimiento de inferencia en RTX 5070 Ti con Q4_K_M: 1.450,9 tok/s de procesamiento de prompt y 32,8 tok/s de generacion, con `-ngl 99`. No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para Q4_K_M (archivo de 4,94 GiB) y 9-10 GB para Q8_0 (archivo de 8,51 GiB), incluyendo overhead de contexto.
- GPU recomendadas: A100/H100 para produccion si se quiere margen de contexto amplio; RTX 4090 o RTX 5070 Ti para uso local con `-ngl 99` (la model card confirma RTX 5070 Ti). Cualquier GPU con 8 GB o mas puede ejecutar Q4_K_M.
- Cabe en GPU consumer: si, en modelos con 8 GB (Q4_K_M) o 12 GB o mas (Q8_0).
- Opciones de despliegue: `llama-server` y `llama-cli` de `Altena-Works/llama.cpp-noesis` (recomendado, necesario para cargar los metadatos `noesis_halo.*` y el adaptador); `llama.cpp` estandar no cargara dicha capa. vLLM, Ollama y TGI no estan documentados para esta variante.
- Latencia y throughput: 1.450,9 tok/s de prompt y 32,8 tok/s de generacion en RTX 5070 Ti con Q4_K_M segun la model card. No hay cifras para Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2-GGUF` | 8,59 B | No disponible (ventana Halo 1024, ejemplos con 16384) | MITNC-1.0 + Apache 2.0 base | Capa Noesis-Halo v2 con recall |
| `4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2` (safetensors) | 8,59 B | No disponible | MITNC-1.0 + Apache 2.0 base | Mismo modelo en formato safetensors, sin cuantizar |
| `llm-jp/llm-jp-4.2-8b-thinking` | ~8 B | No disponible | Apache 2.0 | Modelo base original, sin Noesis-Halo |

No se dispone de datos de benchmark que permitan comparar rendimiento numerico entre las tres variantes. La comparativa se limitaria a formato, licencia y presencia de la capa de memoria.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; al derivar de un modelo principalemente japones, es previsible un sesgo hacia contenido en japones.
- Riesgo de alucinacion: no cuantificado; el modo "thinking" no elimina la posibilidad de respuestas incorrectas, y la abstenccion activa depende de la implementacion del runtime.
- Contexto e idioma: solo japones e ingles; el contexto maximo del modelo base no se declara, y los ejemplos usan 16384 aunque la ventana Noesis-Halo interna es de 1024 tokens. La recuperacion depende de que el runtime cargue correctamente el adaptador `noesis_halo.safetensors`, que debe estar en el mismo directorio que el GGUF.
- Tokenizador: requiere Unigram con byte-fallback y la plantilla Harmony; usar `--jinja` con `llama.cpp-noesis`. Otros runtimes pueden no interpretar correctamente la plantilla.
- Licencia: MITNC-1.0 incluye la restriccion de nombre "NO CLAUDE" segun la model card; el uso comercial debe revisarse contra el texto completo de la licencia. Los pesos base siguen Apache 2.0.
- Ecosistema muy reducido: 0 descargas y 1 like en el momento de la consulta; la verificacion E2E solo se ha publicado en RTX 5070 Ti con un runtime propio, lo que limita la evidencia de estabilidad en produccion.
- Mantenimiento: el autor publica versiones numeradas (v2) y depende de un fork no estandar de llama.cpp, con riesgo de divergencia frente al proyecto principal.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2-GGUF
- Modelo base en safetensors: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2
- Modelo upstream llm-jp: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Implementacion oficial Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Runtime C++17/CUDA compatible: https://github.com/Altena-Works/llama.cpp-noesis
- Licencia MITNC-1.0: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2-GGUF/blob/main/LICENSE
- Licencia Apache 2.0 de los pesos base: https://huggingface.co/4ltena/llm-jp-4.2-8b-thinking-noesis-halo-v2-GGUF/blob/main/LICENSE-APACHE-2.0
