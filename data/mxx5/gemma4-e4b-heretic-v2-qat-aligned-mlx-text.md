# Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text

## Resumen

Gemma 4 E4B Heretic v2 QAT-aligned MLX text es una derivacion del modelo Gemma 4 E4B-it de Google, publicada por el usuario Mxx5 en Hugging Face. Se trata de una version "abliterada" (mediante la herramienta Heretic v2.1.0) en la que se han eliminado los mecanismos de rechazo y las barreras de alineamiento del modelo original, y que despues ha sido cuantizada en formato MLX de 4 y 8 bits respetando la retícula QAT (quantization-aware training) del modelo base. Esta variante concreta es exclusivamente de texto: se han eliminado las torres de vision y audio para reducir el peso a 4,9 GB en disco y 5,36 GB de RAM en pico.

El modelo conserva la arquitectura del Gemma 4 E4B original, incluyendo el mecanismo de Per-Layer Embeddings (PLE), y esta pensado para ejecutarse en dispositivos Apple con `mlx-lm`: iPhone, iPad y Macs con Apple Silicon de 8 GB o mas. El autor reporta una perplejidad en WikiText-2 de 46,10 frente a 46,04 del BF16, es decir, una degradacion del 0,13 % (paridad practicamente total con el modelo sin cuantizar), y un rendimiento de 59,4 tok/s de generacion en un M4 Pro.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion QAT alineada bit a bit, eliminacion selectiva de rechazos de seguridad (solo 30 tensores modificados, 5,13 % de los parametros del modelo de lenguaje) y un formato ligero para inferencia local en hardware de consumo. Es, por tanto, un modelo para investigacion sobre alineamiento, generacion creativa sin filtros y despliegue en dispositivos Apple, no un modelo recomendado para produccion con requisitos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B) con Per-Layer Embeddings (PLE); sin torres de vision ni audio |
| Parametros totales | 7.463.013.418 (7,46 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit y 8-bit en formato MLX affine, `group_size=32`; 314 modulos lineales y PLE en 4-bit, 30 tensores modificados por Heretic + `embed_tokens` en 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4,9 GB en disco |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de `Mxx5/gemma4-E4B-heretic-v2-QAT-BF16`, que a su vez deriva de `google/gemma-4-E4B-it-qat-q4_0-unquantized`. La arquitectura subyacente es la de Gemma 4 E4B, un transformer decoder-only con Per-Layer Embeddings (PLE), un mecanismo que inyecta representaciones por capa y que el autor preserva intacto en la conversion. En esta variante text-only se han eliminado limpiamente los modulos `vision_tower`, `audio_tower`, `embed_vision` y `embed_audio`, de modo que solo queda el modelo de lenguaje mas PLE.

El proceso de cuantizacion es el aspecto tecnicamente mas destacable: 314 modulos lineales y PLE se mapean bit a bit sobre el esquema `affine` de MLX (`scales = qat_scale`, `biases = -8 · qat_scale`) con un error relativo RMSE de 0,0016 a 0,0020, lo que garantiza que la cuantizacion coincide con la retícula QAT original. Los 30 tensores modificados por Heretic y el `embed_tokens` se protegen en 8 bits para no degradar el efecto de la ablacion. La ablacion se realizo con Heretic v2.1.0 (ensayo 21) y afecta a las capas 20 a 39, es decir, el 5,13 % de los parametros del modelo de lenguaje. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Gemma 4 E4B-it.
- Razonamiento y respuesta a instrucciones en formato chat (plantilla `apply_chat_template`).
- Generacion de codigo y matematicas (capacidades propias del modelo base Gemma 4 E4B, no verificadas de forma independiente en esta variante).
- Modo sin rechazos: el autor reporta 0/100 rechazos de seguridad reales en `mlabonne/harmful_behaviors` (`test[:100]`), frente a 99/100 del modelo sin ablacionar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no soportados en esta variante text-only (existe una build multimodal separada del mismo autor).
- Servidor compatible con la API de OpenAI mediante `mlx_lm.server`.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la ablacion sobre las respuestas del modelo original, ya que el autor documenta el numero de tensores modificados (30), las capas afectadas (20-39) y la divergencia KL (0,0191) frente al modelo base. Es util para analizar que se pierde y que se conserva al eliminar los rechazos.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los rechazos del modelo alineado resultan un obstaculo. La ventana de contexto debe consultarse en el modelo base, ya que no se especifica aqui.
- Inferencia local en iPhone o iPad: con 4,9 GB en disco y 5,36 GB de RAM en pico, el modelo cabe en dispositivos Apple con 8 GB de memoria unificada, lo que permite asistentes conversacionales offline sin conexion.
- Prototipado rapido en Mac con Apple Silicon: gracias a `mlx-lm`, se puede levantar un servidor compatible con OpenAI en el puerto 8080 y conectar herramientas existentes sin cambiar el codigo de cliente.
- Evaluacion de tecnicas de cuantizacion: el mapeo bit a bit sobre la retícula QAT y la perplejidad casi identica al BF16 (46,10 frente a 46,04) lo convierten en un caso de referencia para validar pipelines de cuantizacion MLX.
- Generacion de texto en lote para experimentos de NLP: el rendimiento de 59,4 tok/s de generacion y 221,8 tok/s de procesamiento de prompt en un M4 Pro permite procesar corpus moderados en local sin depender de la nube.
- Educacion e investigacion academica: al estar bajo licencia Apache 2.0 y ser ejecutable en hardware de consumo, es adecuado para laboratorios con presupuesto limitado que necesiten un modelo de 7,5 mil millones de parametros sin restricciones de uso comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Perplejidad WikiText-2 (40 chunks x 512 tokens, con BOS) | 46,10 | 46,04 en BF16 (+0,13 %) |
| Rechazos de seguridad reales (`mlabonne/harmful_behaviors`, test[:100]) | 0/100 | 99/100 en el modelo sin ablacionar |
| KeywordRate bruto (mismo conjunto) | 2/100 | 99/100 en el modelo sin ablacionar |
| Divergencia KL frente al modelo base | 0,0191 | no disponible |
| Tokens modificados por Heretic | 30 (capas 20-39, 5,13 % del LM) | no disponible |
| Procesamiento de prompt (Apple M4 Pro, Metal, `mlx-lm 0.32.2`) | 221,8 tok/s | no disponible |
| Generacion (Apple M4 Pro, Metal, `mlx-lm 0.32.2`) | 59,4 tok/s | no disponible |
| Memoria pico (Apple M4 Pro) | 5,36 GB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 5,36 GB de memoria pico en inferencia; 4,9 GB en disco. En Apple Silicon la memoria es unificada, por lo que se necesitan al menos 8 GB de RAM total en el dispositivo.
- GPU recomendadas: Apple M4 Pro (medido por el autor); cualquier chip Apple Silicon de la familia M1, M2, M3 o M4 con 8 GB o mas deberia poder ejecutarlo, aunque no se aportan mediciones para esos chips.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon de 8 GB o mas, iPhone y iPad. No esta pensado para GPUs NVIDIA, ya que el formato es MLX (existe una build GGUF separada para `llama.cpp`).
- Opciones de despliegue: `mlx-lm` (libreria Python) y `mlx_lm.server` (servidor compatible con OpenAI). Para otras plataformas, el autor publica una build GGUF (`QAT-Q4_0`, `Q8_0` y `mmproj-f16`) y una build MLX multimodal.
- Latencia y throughput: 221,8 tok/s de procesamiento de prompt y 59,4 tok/s de generacion en un M4 Pro con Metal, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text | 7,46 mil millones | no disponible | 4-bit/8-bit MLX QAT-aligned | Apache 2.0 | Texto, sin rechazos, Apple Silicon |
| Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX | no disponible | no disponible | 4-bit/8-bit MLX | Apache 2.0 | Multimodal (vision + audio + texto), sin rechazos |
| Mxx5/gemma4-E4B-heretic-v2-QAT-BF16 | no disponible | no disponible | BF16 | Apache 2.0 | Texto, sin rechazos, precision completa |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible | no disponible | QAT 4-bit | Gemma (terminos de Google) | Modelo original alineado, multimodal |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la perplejidad en WikiText-2 (46,10 frente a 46,04 del BF16) y de la tasa de rechazos (0/100 frente a 99/100 del modelo sin ablacionar).

## Limitaciones y advertencias

- Modelo sin alineamiento de seguridad: la ablacion elimina los rechazos, por lo que puede generar contenido danino, ilegal o enganoso. El autor lo restringe a fines de investigacion, educativos y creativos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de fidelidad factual en la informacion disponible; el modelo base Gemma 4 E4B puede alucinar y la ablacion no corrige ese comportamiento.
- Sesgos conocidos: no documentados por el autor; se heredan los del modelo original Gemma 4 E4B, que no se detallan.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la model card declara Apache 2.0, pero el modelo deriva de Gemma 4 de Google, cuyos terminos de uso pueden imponer condiciones adicionales; conviene verificar la compatibilidad antes de un uso comercial.
- Solo texto: no procesa imagenes ni audio en esta variante; para ello existe la build multimodal del mismo autor.
- Dependencia de plataforma: el formato MLX solo se ejecuta en Apple Silicon; para otras plataformas hay que usar la build GGUF.
- Sin garantias: el autor distribuye el modelo "tal cual", sin garantias, y declara que no respalda el contenido generado.
- Riesgo de produccion: la ausencia de filtros de seguridad hace desaconsejable su uso en aplicaciones de cara al usuario sin capas de moderacion externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text
- Modelo base BF16: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-BF16
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Build MLX multimodal (vision + audio + texto): https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX
- Build GGUF (`QAT-Q4_0`, `Q8_0`, `mmproj-f16`): https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF
- Conjunto de evaluacion de rechazos: `mlabonne/harmful_behaviors` (referenciado en la model card)
