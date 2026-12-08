# jorge123255/Qwen4-35B-A3B-Cyber-Strata

## Resumen

Qwen4-35B-A3B-Cyber-Strata es un repositorio de empaquetado (pack recipe) publicado por el usuario jorge123255 que convierte los pesos GGUF Q8_0 del modelo sergiogmn/Qwen4-35B-A3B-Cyber en un pack nativo q4_lite para el motor Strata. No se trata de un modelo entrenado desde cero, sino de una receta reproducible de conversion, split y empaquetado sobre un fine-tune de seguridad ofensiva derivado de Qwen4-35B-A3B.

El modelo subyacente es un transformer MoE de 35B parametros totales con aproximadamente 3B parametros activos (denominacion A3B), heredado de la familia Qwen4. El fine-tune Cyber aplica un ajuste orientado a dominios de ciberseguridad con reduccion de rechazos en prompts tecnicos de seguridad, y este repositorio anade la capa de compatibilidad con Strata para su despliegue en GPUs de consumo.

La relevancia actual reside en que los GGUF publicados por el autor original no cargan directamente en el motor Strata q4_lite; este repositorio documenta el paso intermedio necesario (split multishard, extraccion de tronco de 40 capas, empaquetado con iq_pack --compat-bf16) y ofrece mediciones reales de rendimiento en dos RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion hibrida (attention + SSM), perfil de expertos 40x256 |
| Parametros totales | 35B (aproximado, segun denominacion del modelo) |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | 262144 tokens en la configuracion de despliegue documentada; contexto nativo de 1048576 segun la model card |
| Tipos de cuantizacion | Q8_0 (GGUF original); pack q4_lite nativo de Strata; dense.bin ~741 MB tras iq_pack --compat-bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp/tintero), pack nativo Strata q4_lite, safetensors para adaptadores (Loop adapter) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos y componentes hibridos de atencion y SSM. El fine-tune Cyber conserva la estructura del modelo original, incluyendo la tabla PLE (per-layer token embedding) y los tensores de atencion, SSM y expertos compartidos en Q8_0 nativo. El repositorio documenta que el split multishard de Cyber es un split tensorial real (capas ~0-24 con PLE en el shard 1, capas ~24-39 en el shard 2), distinto del split de Unsloth UD-Q8 que concentra casi todo el tronco en el shard 1.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el fine-tune Cyber uso RLHF o DPO. La model card del autor original menciona un aviso de investigacion autorizada con reduccion de rechazos en prompts tecnicos de seguridad y sin guardrails anadidos. El proceso de empaquetado descrito incluye la fusion de tensores, la eliminacion de claves split.* y del tensor PLE, y la generacion de un tronco de 40 capas con 1021 tensores sin MTP en fichero. Se reutilizan el perfil de expertos 40x256, el adaptador Loop y el mtp-rt del arbol Qwen4-35B-A3B de Unsloth, ya que Cyber no los modifico.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo (hasta 262144 tokens en la configuracion documentada).
- Capacidades de vision: el pack incluye mmproj-Qwen4-35B-A3B-BF16.gguf y el flag --vision en el serve.
- Modo thinking: la model card menciona respuestas en modo thinking y non-thinking (etiquetas think), con latencias distintas segun el modo.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el endpoint /v1/chat/completions es compatible con la API de OpenAI.
- Razonamiento multi-paso y agentes: el motor Strata soporta Loop passes (Loop 2 en la configuracion documentada) y loop-coda universal.
- Especializacion en ciberseguridad: reduccion de rechazos en prompts tecnicos de seguridad segun el aviso del autor original.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de seguridad ofensiva en laboratorio: el fine-tune Cyber reduce los rechazos en prompts tecnicos de seguridad, lo que lo hace adecuado para pruebas de penetracion autorizadas y formacion en entornos controlados con contexto largo para correlacionar trazas de auditoria.
- Asistente de investigacion en vulnerabilidades: con 262144 tokens de contexto puede procesar informes extensos, CVE, parches y codigo fuente en una sola ventana para identificar patrones de explotacion.
- Despliegue local en estaciones de trabajo con dos RTX 3090: el pack q4_lite permite ejecutar un modelo de 35B MoE en 24 GB de VRAM por GPU con KV int8, util para equipos sin acceso a clusters.
- Generacion de codigo asistida en pipelines de seguridad: integrable via endpoint compatible con OpenAI (/v1/chat/completions) para revision automatizada de parches y deteccion de patrones inseguros.
- Procesamiento de documentacion tecnica extensa: la ventana de 262144 tokens permite resumir y consultar manuales, RFCs y especificaciones sin chunking.
- Analisis de imagenes tecnicas: con el mmproj BF16 y el flag --vision, puede interpretar diagramas de red, capturas de pantalla o esquemas de arquitectura en flujos de auditoria.
- Razonamiento multi-paso con Loop passes: el motor Strata permite dos pasadas de razonamiento (Loop 2) para tareas de analisis complejo que requieren refinamiento iterativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de inferencia en hardware concreto:

| Metrica | Valor medido |
|---|---|
| Hardware | 2x RTX 3090 (24 GB), 61 GB RAM |
| Motor | Strata Control 0.1.76, engine q4_lite 0.1.76, NVIDIA FAST (STRATA_NV_Q4=1) |
| Expertos cargados | 31.88 GiB a 2.81 GiB/s |
| VRAM idle | ~21514 / 22028 MiB de 24576 |
| Decodificacion (non-thinking, respuestas 80-90 tokens) | 22-24 tok/s |
| Prefill (prompt 50 tokens) | ~116 tok/s |
| Primera carga READY | 76 tok/s (150 tok/s en respuestas de 2 tokens) |
| Referencia Unsloth UD-Q8 thinking (misma maquina) | ~99 tok/s en respuesta de 2660 tokens |

## Requisitos de hardware

- VRAM estimada: ~21.5 GB en reposo con el pack q4_lite y KV int8 en la configuracion documentada (2x RTX 3090).
- GPUs recomendadas: 2x RTX 3090 (configuracion validada); se requiere al menos 24 GB por GPU y 61 GB de RAM del sistema.
- No cabe en una unica GPU de consumo de 24 GB con esta configuracion; se necesitan dos o una GPU profesional (A100 40/80 GB, H100) para margen adicional.
- Opciones de despliegue: motor Strata (q4_lite) con Strata Control 0.1.76+; los GGUF originales siguen siendo validos para llama.cpp y tintero.
- No se debe activar el contexto nativo de 1048576 tokens en una maquina de 2x24 GB / 61 GB RAM segun advierte la model card.
- Throughput documentado: 22-24 tok/s de decodificacion, ~116 tok/s de prefill en la configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-Strata | 35B totales / 3B activos | 262144 (desplegado), 1048576 nativo | Apache-2.0 | Hugging Face (pack recipe) | Requiere motor Strata |
| sergiogmn/Qwen4-35B-A3B-Cyber (GGUF) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face | GGUF para llama.cpp; no carga en Strata q4_lite |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face | Modelo base sin fine-tune de seguridad |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tune Cyber reduce deliberadamente los rechazos en prompts tecnicos de seguridad y no reanade guardrails; no es adecuado para despliegues sin supervision en entornos de produccion abiertos.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- El repositorio es una receta de empaquetado, no un modelo autonomo: requiere seguir los pasos de split y iq_pack con Strata Control 0.1.76+ y depende de ficheros externos (perfil de expertos, Loop adapter, mtp-rt) del arbol Unsloth.
- No es un reemplazo del LoRA Cyber publicado (74 MB); el pack contiene los pesos Q8_0 horneados, no el adaptador.
- No es un drop-in para llama.cpp; para ese motor deben usarse los GGUF originales.
- No es un pack Compact/Ultra .strata v1.2; esa ruta es mas lenta en este motor y no existe fichero .strata de Cyber.
- El contexto nativo de 1048576 tokens no es viable en hardware de 2x24 GB / 61 GB RAM; limitar a 262144.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el aviso de investigacion autorizada del autor original debe respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jorge123255/Qwen4-35B-A3B-Cyber-Strata
- Modelo base Cyber (BF16): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF Cyber: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Strata: https://github.com/Niko1221/Strata
