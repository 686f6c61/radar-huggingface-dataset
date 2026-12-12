# kelvincht/Qwen4-35B-A3B-Unbound-oQ45-Splash

## Resumen

Qwen4-35B-A3B-Unbound-oQ45-Splash es una cuantizacion MLX-affine de precision mixta del finetune Unbound v1.1 sobre el modelo base Qwen4-35B-A3B, publicada por el usuario kelvincht. El modelo resuelve un problema concreto: las conversiones MLX de 4 bits convencionales de este finetune entraban en bucles de razonamiento en prompts de escala agente, agotando el limite de tokens en lugar de responder. Esta build replica la asignacion de precision del formato GGUF UD-Q4_K_M dentro del formato nativo MLX de Splash, manteniendo tensores de atencion, expertos compartidos y embeddings en 8 bits mientras los expertos enrutados permanecen en 4-5 bits.

El resultado es un checkpoint de aproximadamente 4,5 bits por peso y 37,6 GB que, segun el autor, elimina los bucles de razonamiento (0/3 cap-hits frente a 2/5 de la build anterior) manteniendo el comportamiento del finetune. La arquitectura es un transformer MoE con atencion hibrida (incluye atencion lineal Gated DeltaNet), router en BF16 y 256 expertos enrutados. El modelo esta pensado para servirse con Splash 1.8.0 o superior y decodificacion especulativa mediante un draft DFlash2.

Es relevante para quienes despliegan modelos MoE de gran tamano en hardware Apple con MLX y necesitan preservar la coherencia en tareas de razonamiento largo y agentes multi-paso, donde la cuantizacion agresiva degrada el comportamiento mas que las metricas de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (atencion completa + atencion lineal Gated DeltaNet), hyper-connection mixers, MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (nombre indica 35B-A3B, ~3B activos) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor menciona prompts de ~90K tokens y draft de contexto largo) |
| Tipos de cuantizacion | MLX affine de precision mixta: 8/64, 8/128, 4/64, 5/64, 4/32 y BF16 segun tensor; ~4,5 bpw global |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX affine (safetensors con tripletas weight/scales/biases en uint32/BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados y un experto compartido, router en BF16 y modulos de atencion hibrida que combinan atencion completa con atencion lineal Gated DeltaNet. Incorpora ademas tensores MTP (multi-token prediction) integrados en el mismo checkpoint y un tower de vision en BF16. El finetune Unbound v1.1 se aplico mediante adaptadores LoRA (01-10) reconstruidos exactamente por el autor de la cuantizacion.

La innovacion principal de esta build no esta en el entrenamiento sino en la asignacion de precision por tensor. El autor identifico que el fallo de bucles de razonamiento se debia a la precision de los tensores densos en formato MLX, no al motor ni al finetune. La receta replica la asignacion de GGUF UD-Q4_K_M: atencion, atencion lineal, mixers de hyper-conexion, embeddings, lm_head y expertos MTP en 8 bits; gate/up de expertos compartidos en 8/128; gate/up de expertos enrutados en 4/64 (capas 32-39 en 5/64); down de expertos enrutados en 5/64; shards PLE ngram en 4/32; router, normas y tower de vision en BF16. La auditoria de conversion reporta correlacion de dequantizacion frente a BF16 de al menos 0,9951 en el peor caso.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento controlable mediante el campo `reasoning_effort` (de `none` a `max`).
- Razonamiento matematico y resolucion de problemas (GSM8K reportado en 0,98).
- Generacion de codigo (HumanEval-format reportado en 4/50 tras la correccion, frente a 0/50 de la build anterior).
- Capacidades de vision mediante el tower de vision incluido en BF16.
- Soporte bilingue en ingles y chino, con densidad de chino explicito controlada (12,6 por 1k tokens).
- Escritura creativa y role-play, incluido contenido adulto de ficcion entre adultos (finetune orientado a creative writing).
- Compatibilidad con decodificacion especulativa mediante draft DFlash2 y reutilizacion de prefix-cache en conversaciones multi-turno.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Razonamiento agente de contexto largo: el modelo mantiene coherencia en prompts de ~90K tokens sin caer en bucles de pensamiento, adecuado para pipelines de agentes que encadenan muchos pasos y necesitan terminar de forma natural.
- Generacion de codigo en produccion: con HumanEval-format en 4/50 y soporte de decodificacion especulativa, puede integrarse en asistentes de codigo sobre hardware Apple con MLX.
- Atencion al cliente multi-turno: la reutilizacion verificada de prefix-cache en el segundo turno reduce latencia en conversaciones largas con contexto acumulado.
- Analisis de documentos extensos: la ventana de contexto amplia (prompts de ~90K tokens en las pruebas) permite procesar informes o expedientes completos en una sola pasada.
- Escritura creativa asistida: el finetune Unbound esta orientado a creative writing, con 0 rechazos en la suite de role-play reportada por el autor.
- Razonamiento matematico y cientifico: GPQA-Diamond en 0,92 y GSM8K en 0,98 lo hacen util para tutoria o verificacion de calculos.
- Procesamiento bilingue en/zh: util para equipos que operan en ambos idiomas y necesitan un unico modelo con densidad controlada de cambio de idioma.
- Despliegue local en estaciones de trabajo Apple: al ser un checkpoint MLX de 37,6 GB, cabe en equipos con memoria unificada suficiente y evita depender de GPUs dedicadas.

## Benchmarks y rendimiento

Resultados reportados por el autor (Splash, DFlash2 draft, esfuerzo medio), comparando esta build con la build oQ4e anterior:

| Benchmark | Esta build (oQ45-Splash) | Build anterior (oQ4e) |
|---|---|---|
| GPQA-Diamond | 0,92 | 0,94 |
| GSM8K | 0,98 | 0,98 |
| HumanEval-format (codigo) | 4/50 | 0/50 |
| Bucles de razonamiento (loop battery) | 0/3 cap-hits, 0 flags | 2/5 cap-hits |
| Densidad de chino explicito | 12,6/1k | 20,1/1k |
| Rechazos en suite RP | 0 | no disponible |

Rendimiento de inferencia medido en la maquina del autor: 150 tok/s en un solo stream, 299 tok/s agregados con 3 concurrentes, prefill de aproximadamente 5200 tok/s, y 437 tok/s agregados en rafaga de 8 vias (frente a 462 tok/s de la build oQ4e en la misma carga).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 37,6 GB solo para los pesos; se recomienda al menos 48 GB de memoria unificada para dejar margen a KV-cache y contexto largo.
- Hardware objetivo: Apple Silicon con MLX (el runtime es Splash 1.8.0 o builds parcheadas); no es un checkpoint para CUDA.
- Cabe en GPU consumer: no aplica directamente; en Apple Silicon requiere equipos con memoria unificada alta (Mac Studio o MacBook Pro de gama alta).
- Despliegue: servidor Splash con `splash serve`, formato KV int8, draft DFlash2 separado para decodificacion especulativa.
- Latencia y throughput: 150 tok/s single-stream, 299 tok/s con 3 concurrentes, prefill ~5200 tok/s segun el autor.
- Se recomienda `max_tokens` de 32768 para no truncar el razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ45-Splash | 56,8B totales (~3B activos) | no disponible | MLX affine mixta ~4,5 bpw | Apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-Unbound (GGUF UD-Q4_K_M SC117) | mismo base | no disponible | GGUF 4-bit mixta | Apache-2.0 | Hugging Face |
| Build oQ4e previa (MLX 4-bit) | mismo base | no disponible | MLX 4-bit uniforme | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B base | 56,8B totales | no disponible | BF16 original | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El finetune subyacente es de orientacion adulta y puede generar contenido sexual ficticio explicito entre adultos; no es adecuado para todos los publicos ni para productos sin filtrado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir afirmaciones incorrectas con apariencia de veracidad.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que el usuario es responsable de cumplir las leyes aplicables y los terminos de las licencias upstream.
- El modelo depende del runtime Splash 1.8.0 o builds parcheadas; no es portable a vLLM, llama.cpp u otros motores sin reconversion.
- Requiere hardware Apple Silicon con memoria unificada alta; no esta pensado para GPUs NVIDIA.
- La cuantizacion mixta es una receta artesanal del autor, no una conversion oficial; cambios en el runtime pueden alterar el comportamiento.
- Los benchmarks reportados provienen de una unica maquina y harness, sin validacion independiente.
- El autor declara no estar afiliado ni respaldado por el equipo Qwen ni por los autores del finetune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kelvincht/Qwen4-35B-A3B-Unbound-oQ45-Splash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Finetune Unbound (LoRA): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Receta de conversion y scripts: `CONVERT-RECIPE.md`, `oq45-convert.py`, `oq45-requant.py`, `oq45-stage10.py`, `oq45-validate.py` (incluidos en el repositorio del modelo)
- Runtime Splash: no disponible en la informacion proporcionada
