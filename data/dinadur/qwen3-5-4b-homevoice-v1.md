# dinadur/Qwen3.5-4B-HomeVoice-v1

## Resumen

Qwen3.5-4B-HomeVoice-v1 es un fine-tune de Qwen/Qwen3.5-4B desarrollado por el usuario dinadur, disenado especificamente como asistente de voz local para domotica (Home Assistant, gateways de voz agenticos y altavoces de escritorio). El modelo parte de la arquitectura hibrida Gated DeltaNet + atencion del Qwen3.5-4B base y se ajusta mediante LoRA nativo en BF16 para producir respuestas habladas de una o dos frases, sin markdown, listas, emojis ni trazas de razonamiento, listas para encadenarse directamente a un TTS local de baja latencia como Kokoro 82M.

Su relevancia radica en dos aspectos: por un lado, resuelve el problema del "ruido de formato" en asistentes de voz, donde un LLM generalista genera markdown o etiquetas think que rompen el pipeline TTS; por otro, domina dos esquemas de tool calling (esquemas directos estilo Home Assistant/OpenAI y esquemas diferidos con meta-herramientas como tool_search, tool_describe y skill_view), incluyendo la recuperacion limpia de errores cuando una herramienta no existe. Con un peso de 2,28 GiB en cuantizacion 4-bit MLX y una latencia mediana de 0,20 a 0,35 segundos en Apple Silicon, esta pensado para ejecutarse en hardware de consumo junto al resto del stack de domotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet + atencion (heredada de Qwen3.5-4B) |
| Parametros totales | 4B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los benchmarks con `--ctx-size 32768`) |
| Tipos de cuantizacion | MLX 4-bit y 8-bit (affine, `group_size=64`); safetensors en 16-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16-bit fusionado); builds MLX 4-bit y 8-bit pre-cuantizados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida de Qwen3.5-4B, que combina capas Gated DeltaNet con capas de atencion clasica, lo que permite mantener latencias bajas incluso con prompts de 12.000 a 15.000 tokens. El fine-tune se realizo con LoRA nativo en BF16 (`r=16`, `lora_alpha=16`, `dropout=0`) sobre 10 proyecciones hibridas: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`, manteniendo congelado el encoder de vision. Los adaptadores se fusionaron en safetensors de 16 bits y se preservo la plantilla de chat oficial (`chat_template.jinja`).

El dataset de entrenamiento consta de 522 dialogos sinteticos de entrenamiento y 58 de validacion, sin PII, con multiples personas y cobertura de ambos esquemas de herramientas (directo y diferido/meta-tool), verificado sin solapamiento con los conjuntos de evaluacion. La funcion de perdida se aplica solo sobre las respuestas del asistente (`train_on_responses_only`) con el modo de razonamiento desactivado (`enable_thinking=False`). Hiperparametros: 2 epocas, `lr=7e-5` con schedule coseno, warmup de 10 pasos, batch efectivo de 8, `max_seq_len=8192` y `adamw_torch_fused`. El entrenamiento se ejecuto en una NVIDIA RTX PRO 6000 Blackwell (95 GB) durante 473,6 segundos (~7,9 minutos), con `train_loss` final de 0,0972 y `eval_loss` de 0,1630.

## Capacidades

- Generacion de texto conversacional orientada a voz: respuestas de 1 a 2 frases en lenguaje natural, sin markdown, listas, emojis, URLs ni etiquetas think.
- Tool calling directo con esquemas estilo Home Assistant / OpenAI: luces, clima, persianas, cerraduras, alarmas, temporizadores, recordatorios y consultas de memoria.
- Tool calling diferido con meta-herramientas: `tool_search`, `tool_describe`, `tool_call`, `skills_list` y `skill_view`, evitando invocar herramientas no cargadas y recuperandose de errores del tipo "Tool 'X' does not exist" sin bucles de reintento.
- Cadenas de multiples herramientas en un mismo turno y cadenas condicionales (TRUE/FALSE).
- Guardrails de seguridad: pide confirmacion verbal antes de desbloquear puertas, abrir portones o garajes exteriores, o desarmar alarmas, y ejecuta de inmediato tras la confirmacion.
- Tolerancia a homofonos de STT (Whisper), frases cortadas y ruido de fondo de television.
- Desambiguacion de entidades: no inventa IDs de entidad y pregunta cuando hay varios dispositivos coincidentes.
- Capacidad de vision heredada del modelo base (encoder congelado), aunque el fine-tune se centra en texto y voz.
- Multilingue: solo ingles.

## Casos de uso

- Asistente de voz para Home Assistant: el modelo recibe la transcripcion del STT y emite una frase corta sin formato que se envia directamente a Kokoro 82M u otro TTS local. Su ventana de 32K tokens permite incluir el estado completo de la casa y el historial de la conversacion sin truncar.
- Control domotico por voz con confirmacion de seguridad: para acciones sensibles como abrir el garaje o desarmar la alarma, el modelo pide confirmacion verbal y solo ejecuta tras la respuesta afirmativa, lo que reduce el riesgo de activaciones accidentales por ruido de fondo.
- Gateway agentico con catalogo grande de herramientas: cuando el sistema expone decenas de herramientas mediante meta-herramientas (`tool_search`, `tool_describe`, `tool_call`), el modelo descubre la herramienta adecuada antes de invocarla y se recupera de errores de herramienta inexistente sin entrar en bucles.
- Altavoz de escritorio o wearable con recursos limitados: con 2,28 GiB en disco y 1,05 GiB de RSS en MLX 4-bit, cabe en un Mac mini o portatil Apple Silicon junto al resto del stack, con latencias de 0,20 a 0,35 segundos por turno.
- Automatizaciones multi-paso con memoria: el modelo encadena consultas de memoria con acciones (por ejemplo, recuperar una preferencia del usuario y ajustar la iluminacion en consecuencia) en un unico turno.
- Gestion de temporizadores y recordatorios por voz: crea, consulta y cancela temporizadores y recordatorios con respuestas habladas concisas, adecuadas para interaccion manos libres en cocina o salon.
- Evaluacion y desarrollo de pipelines de voz: sirve como modelo de referencia para comparar esquemas de tool calling directo frente a diferido en entornos de investigacion sobre agentes de voz.

## Benchmarks y rendimiento

Los benchmarks se ejecutaron en un Mac Studio (M5 Ultra) con `mlx-serve 26.12.4` (`--ctx-size 32768 --prefix-cache-mem 4GB`, `reasoning_effort="none"`, `temperature=0`, 0 errores en tiempo de ejecucion). Tres conjuntos estrictamente reservados y disjuntos de los datos de entrenamiento: `voice.py` (corto y ~12K tokens), `voice_hard2.py` (corto y ~15K tokens con 90 herramientas) y `voice_meta_eval.py` (herramientas diferidas y descubrimiento de skills).

| Modelo y cuantizacion MLX (`g64` affine) | Disco | RSS | voice short | voice long (~12K) | hard2 short | hard2 xl (~15K / 90 tools) | meta_eval |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B stock (8-bit) | 4,2 GiB | 1,85 GiB | 46/54 (0,253 s) | 50/54 (0,310 s, 121,2 t/s) | 21/26 (0,245 s) | 21/26 (0,315 s, 133,2 t/s) | 9/12 (0,206 s) |
| HomeVoice-v1 (8-bit) | 4,28 GiB | 1,85 GiB | 52/54 (0,321 s) | 54/54 (0,445 s, 88,8 t/s) | 24/26 (0,266 s) | 25/26 (0,329 s, 91,3 t/s) | 11/12 (0,238 s) |
| HomeVoice-v1 (6-bit) | 3,28 GiB | 1,45 GiB | 52/54 (0,263 s) | 54/54 (0,393 s, 105,8 t/s) | 24/26 (0,242 s) | 24/26 (0,322 s, 106,3 t/s) | 10/12 (0,283 s) |
| HomeVoice-v1 (4-bit) | 2,28 GiB | 1,05 GiB | 52/54 (0,215 s) | 54/54 (0,350 s, 124,5 t/s) | 26/26 (0,196 s) | 25/26 (0,268 s, 130,5 t/s) | 12/13 (0,243 s) |

El autor senala que en `hard2 xl` el unico fallo estricto de 8-bit y 4-bit fue `tool_err_write/2`, que respondio "Sorry, the patio string lights aren't responding", un informe de error hablado valido (26/26 funcional). El resumen agregado indica 169/173 (97,7%) de aciertos estrictos combinados para 4-bit frente a 147/172 (85,5%) del stock 8-bit, con latencia mediana de 0,20 a 0,35 segundos, TTFT de 0,044 a 0,105 segundos en el paso 2 y throughput de 124 a 156 tokens por segundo para la version 4-bit.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,05 GiB de RSS en MLX 4-bit, 1,45 GiB en 6-bit, 1,85 GiB en 8-bit. En safetensors 16-bit el repositorio ocupa 9,3 GB, por lo que la inferencia en precision completa requiere aproximadamente 8 a 10 GB de VRAM.
- GPU recomendadas: para el fine-tune se uso una NVIDIA RTX PRO 6000 Blackwell (95 GB); para inferencia en precision completa, cualquier GPU con 16 GB o mas (RTX 4080/4090, A10, L4, A100, H100). En Apple Silicon, cualquier chip M-series con 8 GB unificados o mas puede ejecutar las builds MLX cuantizadas.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con cuantizacion 4-bit o 8-bit; en Apple Silicon, en Mac mini y MacBook con 8 GB o mas.
- Opciones de despliegue: `mlx-serve` y `mlx-lm` (builds MLX pre-cuantizadas en 4-bit y 8-bit), `transformers` con safetensors 16-bit, y servidores compatibles con la API de OpenAI (el repositorio incluye la etiqueta `endpoints_compatible`). No se mencionan builds GGUF ni soporte de llama.cpp, vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: 0,20 a 0,35 segundos de latencia mediana por turno en Mac Studio M5 Ultra con MLX 4-bit, TTFT de 0,044 a 0,105 segundos en el paso 2 y 124 a 156 tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en las suites del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (stock, 8-bit) | 4B | 32K | 147/172 (85,5%) combinado | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-HomeVoice-v1 (4-bit) | 4B | 32K | 169/173 (97,7%) combinado | Apache 2.0 | Hugging Face (MLX 4-bit y 8-bit) |
| Qwen3.5-4B-HomeVoice-v1 (8-bit) | 4B | 32K | 52/54, 54/54, 24/26, 25/26, 11/12 por suite | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a otros fine-tunes de asistente de voz (por ejemplo, variantes de Qwen3 o Llama ajustadas para Home Assistant) en la informacion proporcionada. La comparativa directa disponible es unicamente frente al modelo base Qwen3.5-4B, donde el fine-tune mejora entre 12 y 13 puntos porcentuales en las suites de evaluacion del autor, a costa de una ligera reduccion del throughput (88,8 a 130,5 t/s frente a 121,2 a 133,2 t/s del stock).

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion ni entrenamiento en otros idiomas.
- El dataset de entrenamiento es sintetico y pequeno (522 dialogos de entrenamiento), por lo que la cobertura de dominios fuera de domotica y voz es limitada.
- Riesgo de alucinacion de IDs de entidad reducido por diseno (el modelo pregunta en caso de ambiguedad), pero no eliminado; en produccion conviene validar los IDs contra el catalogo real antes de ejecutar acciones.
- Los benchmarks son autoinformados por el autor y se ejecutan en un unico entorno (Mac Studio M5 Ultra con `mlx-serve`); no hay evaluacion independiente ni resultados en GPU NVIDIA.
- La arquitectura hibrida Gated DeltaNet + atencion puede no estar soportada por todos los motores de inferencia; la informacion disponible solo menciona `transformers` y `mlx-lm`/`mlx-serve`.
- El fine-tune desactiva el modo de razonamiento (`enable_thinking=False`); no es adecuado para tareas que requieran cadenas de pensamiento largas o razonamiento matematico complejo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propios terminos que deben revisarse.
- El encoder de vision esta congelado y el fine-tune se centra en texto y voz; el rendimiento en tareas de imagen no esta evaluado.
- El modelo tiene 37 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado el 21 de diciembre de 2026) sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1
- Build MLX 4-bit: https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/dinadur/Qwen3.5-4B-HomeVoice-v1-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
