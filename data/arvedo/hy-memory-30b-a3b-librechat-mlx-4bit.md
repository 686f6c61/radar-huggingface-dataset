# arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit

## Resumen

Hy-Memory-30B-A3B-LibreChat-MLX-4bit es una exportacion cuantizada en formato MLX de 4 bits del modelo Hy-Memory-30B-A3B-LibreChat (version v2-clean-b3), un ajuste fino del modelo base Tencent Hy-Memory-30B-A3B. Lo desarrolla el usuario independiente arvedo como investigacion comunitaria no oficial, sin vinculacion con Tencent, Alibaba ni el equipo Qwen. No es un modelo de chat general: esta entrenado especificamente para realizar operaciones de memoria de LibreChat (set_memory y delete_memory) y para generar titulos de conversacion en 28 idiomas.

El modelo parte de una arquitectura Mixture of Experts (MoE) con 30.064 millones de parametros totales y 3B activos, 48 capas, 128 expertos con top-8 y una ventana de contexto nativa de 262.144 tokens (entrenado con QAT nativo de 32.768 tokens). La exportacion MLX emplea un predicado de precision mixta que resulta en 4,502 bits por peso, routers preservados a 8 bits y expert_bias en FP32, con un tamano de 16,93 GB distribuido en 4 shards.

Su relevancia actual radica en que permite ejecutar localmente en Apple Silicon (M1/M2/M3/M4) un modelo especializado en gestion de memoria conversacional y titulacion multilingue, integrandolo como endpoint compatible con OpenAI en LibreChat. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 48 capas, 128 expertos top-8 |
| Parametros totales | 30.064.719.872 (30B) |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | 262.144 tokens nativos; entrenado con QAT nativo de 32.768 tokens |
| Tipos de cuantizacion | MLX 4-bit con group_size=64 (4,502 bits/peso); routers a 8 bits; expert_bias en FP32; GGUF Q4_K_M disponible segun la model card |
| Idiomas soportados | 28 idiomas (titulacion multilingue); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards; GGUF Q4_K_M mencionado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas, 128 expertos y enrutamiento top-8, lo que da 30B parametros totales con aproximadamente 3B activos por token. La exportacion MLX aplica un predicado de precision mixta propio de hy_v3: cuantizacion de 4 bits con group_size=64 (4,502 bits por peso), routers preservados a 8 bits y expert_bias en FP32, resultando en 16,93 GB en 4 shards. Se incluye el script hy_v3_mlx.py y la plantilla chat_template.jinja.

El ajuste fino v2-clean-b3 se entreno para producir trazas de razonamiento con etiquetas think seguidas de llamadas a herramientas de memoria de LibreChat o de un titulo corto de conversacion. Segun la model card, el entrenamiento incluye QAT (quantization-aware training) con contexto nativo de 32.768 tokens y esta orientado a contribuir datos sinteticos al dataset arvedo/librememo-v2-synth-factory. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La verificacion end-to-end en Metal de esta exportacion concreta no se ha ejecutado segun el autor.

## Capacidades

- Operaciones de memoria de LibreChat: genera llamadas estructuradas set_memory y delete_memory para gestionar claves de memoria (user_preferences, conversation_context, personal_information, learned_facts).
- Titulacion de conversaciones en 28 idiomas (gate 6d reporta 97,96% en el checkpoint padre).
- Razonamiento explicito mediante etiquetas think antes de la accion.
- Control de esfuerzo de razonamiento (reasoning effort), con 99,80% en el gate correspondiente del checkpoint padre.
- Disciplina de operacion cero (zero-op): capacidad de no emitir llamadas cuando no procede (88,89% en el checkpoint padre).
- Manejo de prompts largos (gate 6e long prompt Q4: 73,02%).
- Capacidades multilingues en prompts no ingleses (gate 6f: 85,81%).
- Soporte de tool calling restringido a las herramientas de memoria de LibreChat.
- No soporta generacion de texto general, codigo, matematicas ni simulacion de chat segun advertencia explicita del autor.

## Casos de uso

- Gestion automatica de memoria en LibreChat: el modelo se configura como agente de memoria en librechat.yaml y procesa turnos de revision para emitir set_memory o delete_memory sobre claves validas definidas por el usuario.
- Titulacion automatica de conversaciones: se conecta como titleModel con titleMethod structured o completion para generar titulos cortos en cualquiera de los 28 idiomas soportados, aprovechando el 97,96% del gate 6d.
- Hosting local en Apple Silicon: con mlx_lm.server en un Mac Mini M4 con 64-256 GB de RAM unificada se sirve el modelo como endpoint compatible con OpenAI sin depender de la nube.
- Generacion de datos sinteticos: el modelo actua como teacher para producir ejemplos etiquetados destinados al dataset librememo-v2-synth-factory, alimentando el entrenamiento de modelos de memoria mas pequenos.
- Personalizacion de asistentes con memoria persistente: al configurar personalize true y tokenLimit de 2000, el modelo extrae hechos aprendidos y preferencias del usuario a lo largo de conversaciones multi-turno.
- Investigacion sobre disciplina de herramientas: los gates de zero-op y tool calls permiten estudiar como un modelo MoE decide cuando invocar o no una herramienta, util para disenar agentes mas conservadores.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache-2.0, permite gestionar memoria de conversaciones sensibles sin enviar datos a terceros.

## Benchmarks y rendimiento

Resultados del checkpoint padre v2-clean-b3 (NVFP4) sobre 500 trabajos Gate-6 no vistos, comparados con v2-clean-b2:

| Gate | v2-clean-b2 (NVFP4) | v2-clean-b3 (NVFP4 padre) | Delta |
|---|---|---|---|
| 6a Zero-Op Discipline | 93,06% (134/144) | 88,89% (128/144) | -4,17% |
| 6b Tool Calls | 63,12% (101/160) | 68,12% (109/160) | +5,00% |
| 6c Reasoning Effort | 99,40% (497/500) | 99,80% (499/500) | +0,40% |
| 6d 28-Lang Titles | 93,88% (184/196) | 97,96% (192/196) | +4,08% |
| 6e Long Prompt (Q4) | 69,05% (87/126) | 73,02% (92/126) | +3,97% |
| 6f Multilingual (Non-EN) | 83,66% (389/465) | 85,81% (399/465) | +2,15% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni verificacion end-to-end en Metal de esta exportacion MLX concreta.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 16,93 GB de pesos en 4 bits, mas overhead de contexto; se recomienda al menos 24-32 GB de memoria unificada para contexto moderado.
- GPU Apple Silicon: M1, M2, M3 y M4 con memoria unificada; el autor cita Mac Mini M4 con 64-256 GB para servir el contexto nativo completo.
- GPU NVIDIA: no aplicable directamente a esta exportacion MLX; para CUDA seria necesario el checkpoint padre en NVFP4 u otra cuantizacion.
- Cabe en GPU consumer Apple Silicon; no se indica compatibilidad con GPU consumer NVIDIA para este formato.
- Despliegue: mlx_lm.server con build de mlx-lm que soporte hy_v3 (PR #1211 o posterior); GGUF Q4_K_M via llama-server con --jinja y -fa on.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-MLX-4bit | 30B totales / 3B activos | 262.144 | Memoria LibreChat + titulos 28 idiomas | Apache-2.0 | MLX 4-bit, GGUF Q4_K_M |
| tencent/Hy-Memory-30B-A3B (base) | 30B totales / 3B activos | 262.144 | Modelo base Hunyuan | Apache-2.0 | safetensors |
| Hy-Memory-30B-A3B-LibreChat v2-clean-b3 (NVFP4) | 30B totales / 3B activos | 262.144 | Mismo ajuste en NVFP4 para CUDA | Apache-2.0 | NVFP4 |

No se dispone de datos de benchmarks comparativos con otros modelos de memoria conversacional en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: el autor advierte explicitamente que no debe usarse para conversacion, generacion de texto, codigo ni simulacion de chat.
- Solo emite etiquetas think, llamadas set_memory/delete_memory o titulos cortos; cualquier otro uso produce salidas fuera de distribucion.
- La verificacion end-to-end en Metal de esta exportacion MLX no se ha ejecutado; el rendimiento real en Apple Silicon esta pendiente de validacion comunitaria.
- El gate 6b Tool Calls del checkpoint padre es solo del 68,12%, lo que implica una tasa notable de fallos en la emision correcta de llamadas a herramientas.
- El gate 6a Zero-Op Discipline cayo 4,17 puntos respecto a b2, con mayor riesgo de invocar memoria cuando no procede.
- Riesgo de alucinacion en titulos o claves de memoria no cubiertas por el entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es un ajuste comunitario no oficial sin garantias de Tencent.
- No se deben anadir topes de max_tokens ni maxContextTokens en LibreChat, ya que truncarian las trazas de razonamiento y las llamadas estructuradas.

## Enlaces

- Hugging Face: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-Memory-30B-A3B
- Dataset de datos sinteticos: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- PR de soporte hy_v3 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/1211
