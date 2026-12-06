# lumierenoir/DuplexCascade-PT-BR-V0

## Resumen

DuplexCascade-PT-BR-V0 es un ajuste fino por QLoRA del modelo denso Qwen3-4B-Instruct-2507, desarrollado por el usuario lumierenoir, orientado a diálogo hablado en portugués de Brasil (pt-BR) dentro de una arquitectura de cascada ASR-LLM-TTS sin detección de actividad de voz (VAD). El modelo no procesa audio directamente: actúa como el componente lingüístico que decide cuándo hablar, cuándo callar, cuándo interrumpir y cuándo emitir retroalimentación conversacional, mediante tokens especiales que codifican el estado del turno de palabra. Resuelve el problema de la gestión de turnos en diálogo full-duplex, donde los sistemas clásicos dependen de VAD y de reglas rígidas de alternancia.

El modelo tiene 4.410.093.056 parámetros (aproximadamente 4,4 mil millones), arquitectura transformer densa heredada de Qwen3, contexto de entrenamiento de 2048 tokens y licencia MIT. Se distribuye como adaptador PEFT (LoRA) y como cuantización GGUF q4_k_m para llama.cpp. El repositorio incluye además un segundo modelo, DuplexCascade-Distill, que aplica un objetivo de autodestilización para mitigar el olvido catastrófico observado en el ajuste supervisado directo.

Su relevancia actual radica en que documenta de forma explícita el compromiso entre aprender un protocolo conversacional nuevo y conservar las capacidades generales del modelo base: el baseline V0 alcanza un 98,0 % de precisión en etiquetas de turno pero cae al 55,6 % en function calling y al 41,7 % en seguimiento de instrucciones generales en pt-BR. Es, por tanto, un caso de estudio reproducible sobre olvido catastrófico en SFT fuera de política aplicado a voz conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste QLoRA sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.410.093.056 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (contexto de entrenamiento, formato ChatML) |
| Tipos de cuantizacion | GGUF q4_k_m publicado; adaptador LoRA en precision original; cuantizacion 4-bit NF4 usada durante el entrenamiento |
| Idiomas soportados | Portugues de Brasil (pt-BR); el modelo base soporta multilingue, pero el ajuste esta especializado en pt |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (q4_k_m), training_args.bin |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Metodo de ajuste | QLoRA 4-bit NF4, r=16, alpha=16, dropout 0, modulos lineales q/k/v/o/gate/up/down, modules_to_save embed_tokens y lm_head |
| Tamano del repositorio | 34,3 GB |
| Descargas | 62 |
| Fecha de creacion | 2026-08-18 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4,4 mil millones de parámetros. Sobre él se aplica un adaptador QLoRA de rango 16 y alpha 16 con dropout 0, cuantizando la base a 4 bits NF4 y entrenando todos los módulos lineales de atención y MLP. Se incluyen embed_tokens y lm_head en modules_to_save para que los embeddings de los nuevos tokens especiales se entrenen de verdad en lugar de quedar congelados. El entrenamiento se ejecutó con Unsloth, PEFT y TRL sobre una GPU de 16 GB, en dos etapas: un ajuste inicial de unas 2000 iteraciones y una continuación de unas 1000 iteraciones partiendo del modelo ya fusionado, con una mezcla de respuestas cortas y largas.

La innovación central es el protocolo de micro-turnos supervisados con tokens especiales: user is speaking, user finish speaking, no voice, user is thinking, user interruption, user backchannel y system backchannel. La pérdida se calcula únicamente sobre los micro-turnos del sistema y cada token especial lleva un peso específico de tarea (fin de habla del usuario x10, interrupción x5, backchannel del sistema x3, backchannel del usuario x2, habla y pensamiento del usuario x1), según la sección 4.1 del paper de DuplexCascade. Los datos son diálogos sintéticos en pt-BR generados con Gemma 4 E4B mediante llama.cpp, convertidos a micro-turnos con interrupciones, backchannels y pausas de pensamiento probabilísticas, y longitudes de fragmento del sistema variables entre 10 y 48 tokens. El repositorio incluye además DuplexCascade-Distill, entrenado con un objetivo de autodestilización (SDFT, arXiv:2601.19897) en el que el contenido del asistente lo genera el modelo base congelado bajo un disparador de duplex, con un término KL sobre prompts de anclaje de capacidades (function calling, QA general, razonamiento) para evitar la regresión.

## Capacidades

- Gestión de turnos de palabra en tiempo real sin VAD: emite tokens que indican que el usuario habla, ha terminado, piensa o interrumpe.
- Emisión de backchannels del sistema ("uhum", "tá", "entendi") durante turnos del usuario, y reconocimiento de los del usuario.
- Manejo de interrupciones del usuario con peso de pérdida específico, lo que permite solapamiento controlado en la conversación.
- Pausas de pensamiento explícitas antes de responder, útiles para respuestas que requieren planificación.
- Generación de texto conversacional en portugués de Brasil, con respuestas cortas y largas según la mezcla de entrenamiento.
- Conservación parcial de function calling y QA general en el modelo Distill; en el baseline V0 estas capacidades están degradadas.
- Integración en cascada ASR-LLM-TTS: el modelo consume transcripciones de faster-whisper y produce texto para pocket-tts.
- Soporte de plantilla de chat ChatML y de plantilla Jinja para llama.cpp.
- No dispone de visión ni audio nativo: es exclusivamente un componente de texto dentro de la cascada.

## Casos de uso

- Atención al cliente telefónica en pt-BR: el modelo gestiona diálogos multi-turno con interrupciones y backchannels, de modo que el cliente puede cortar al agente sin que el sistema pierda el hilo, algo que un pipeline con VAD y turnos fijos no resuelve bien.
- Asistentes de voz para reservas y trámites: con contexto de 2048 tokens puede mantener el estado de una reserva (fecha, hora, número de personas) a lo largo de varios micro-turnos y emitir pausas de pensamiento mientras consulta un backend.
- Pruebas de regresión de sistemas conversacionales: el par V0/Distill permite medir cuánto se degrada el function calling al aprender un protocolo nuevo, útil como banco de pruebas para técnicas de mitigación del olvido catastrófico.
- Investigación en diálogo full-duplex: reproducible con una GPU de 16 GB y llama.cpp, sirve para experimentar con pesos de pérdida por token y con esquemas de interrupción probabilística.
- Integración en centralitas y IVR con latencia baja: la cuantización q4_k_m y llama-server permiten desplegar el modelo en hardware modesto, con la cascada completa orquestada por run_services.sh.
- Evaluación de autodestilización sin RL: el modelo Distill ejemplifica un objetivo SDFT adaptado sin rollouts on-policy, aplicable a otros dominios donde el SFT directo degrada capacidades.
- Demostraciones web de voz a voz: la pila llama.cpp + faster-whisper + pocket-tts + interfaz web sirve para prototipos de asistentes hablados en portugués brasileño.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del baseline V0 y la comparación cualitativa con el modelo Distill:

| Metrica | DuplexCascade-PT-BR-V0 (SFT) | Observacion |
|---|---|---|
| Precision de etiquetas de turno (tag accuracy) | 98,0 % | Protocolo duplex aprendido correctamente |
| Function calling | 55,6 % | Colapso por olvido catastrofico |
| Seguimiento de instrucciones generales en pt-BR | 41,7 % | Regresion severa frente al modelo base |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco se proporcionan cifras concretas del modelo DuplexCascade-Distill, solo la indicacion de que evita la regresion de capacidades del SFT directo.

## Requisitos de hardware

- Inferencia en q4_k_m: aproximadamente 2,5-3 GB de VRAM o memoria unificada para los pesos cuantizados, más overhead de contexto de 2048 tokens; cabe holgadamente en GPUs de consumo de 8 GB.
- Inferencia en bf16 con el adaptador fusionado: en torno a 9 GB de VRAM para pesos, más KV cache; requiere GPU de 12-16 GB.
- Entrenamiento documentado: GPU de 16 GB con QLoRA 4-bit NF4, r=16, sobre todos los módulos lineales.
- GPUs recomendadas: RTX 4090, RTX 4080, A100 o H100 para entrenamiento y despliegue a mayor throughput; RTX 3060 12 GB o RTX 4060 Ti 16 GB suficientes para inferencia cuantizada.
- Despliegue: llama.cpp con llama-server es la vía recomendada, obligatoriamente con el flag -sp para no descartar los tokens especiales; también Transformers + PEFT para el adaptador. Existe un Modelfile de Ollama para el modelo Distill.
- Latencia y throughput: no disponibles en la información proporcionada. La latencia de la cascada completa dependerá además de faster-whisper y pocket-tts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuplexCascade-PT-BR-V0 | 4,41 B (denso) | 2048 | Dialogo full-duplex pt-BR con tokens de turno | MIT | Hugging Face, GGUF y LoRA |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B (denso) | no disponible en la informacion | Instrucciones generales multilingue | no disponible en la informacion | Hugging Face |
| DuplexCascade-Distill | 4,41 B (denso) | 2048 | Mismo protocolo duplex con autodestilizacion | MIT | Mismo repositorio, GGUF y LoRA |

La comparación relevante es interna: el baseline V0 aprende el protocolo de turnos pero pierde function calling e instrucciones generales, mientras que Distill persigue el mismo protocolo conservando capacidades mediante el término KL sobre prompts de anclaje. No se dispone de datos de benchmarks frente a otros modelos de diálogo full-duplex en la información proporcionada.

## Limitaciones y advertencias

- Olvido catastrófico documentado en el baseline V0: function calling al 55,6 % y seguimiento de instrucciones en pt-BR al 41,7 %, lo que lo hace inadecuado para producción generalista sin usar la variante Distill o sin ajuste adicional.
- Contexto limitado a 2048 tokens, insuficiente para conversaciones muy largas o documentos extensos.
- Especialización casi exclusiva en portugués de Brasil; el rendimiento en otras variantes del portugués o en otros idiomas no está evaluado.
- Dependencia crítica del flag -sp en llama.cpp: sin él los tokens especiales se descartan silenciosamente y el protocolo duplex deja de funcionar.
- Datos de entrenamiento sintéticos generados con Gemma 4 E4B, lo que puede introducir sesgos y artefactos del generador en el estilo y el contenido de las respuestas.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente en este ajuste.
- No procesa audio: requiere una cascada ASR y TTS externa, con la latencia acumulada que ello implica.
- Licencia MIT permite uso comercial, pero el modelo base Qwen3 debe verificarse por separado; la información disponible no detalla sus términos.
- El repositorio ocupa 34,3 GB e incluye datos de entrenamiento y estados reanudables, lo que complica su distribución en entornos con ancho de banda limitado.
- Modelo con 62 descargas y 0 likes: ecosistema mínimo, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lumierenoir/DuplexCascade-PT-BR-V0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de autodestilización SDFT: https://arxiv.org/abs/2601.19897
- Repositorio fuente del proyecto: https://github.com/felipepenhorate/custom-duplex-cascade-pt-br
- Codigo de entrenamiento SFT: https://github.com/felipepenhorate/custom-duplex-cascade-pt-br/tree/main/sft
- Codigo de entrenamiento Distill: https://github.com/felipepenhorate/custom-duplex-cascade-pt-br/tree/main/distill
- Fork de DuplexCascade: https://github.com/sbintuitions/DuplexCascade
