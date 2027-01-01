# ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF

## Resumen
AmphionLive-VoiceControl-9B-i1-GGUF es una cuantización en formato GGUF del modelo AmphionLive-VoiceControl-9B, un modelo de lenguaje de 8,95 mil millones de parámetros especializado en control por voz y tool calling, derivado a su vez del linaje Qwen3.5 y afinado desde XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. El paquete de cuantización lo publica ggufvault dentro de su edición i1-GGUF con cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp e imatrix.

El modelo base declara una arquitectura Qwen3_5ForCausalLM (etiquetada como qwen3_5_text) y una ventana de contexto máxima de 262.144 tokens, lo que lo sitúa en el rango alto de contexto para modelos de ~9B. La cuantización va dirigida a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, y mantiene la plantilla de chat ChatML (Qwen, preparada para etiquetas think) además del formato de tool calling de Qwen con bloques `<tool_call>`.

Su relevancia actual reside en combinar una ventana de 256K tokens con soporte explícito de function calling en un tamaño manejable para hardware de usuario (el repositorio completo ocupa 12,8 GB), lo que permite integrar agentes conversacionales con herramientas en máquinas de consumo o servidores modestos sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix); K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3_5ForCausalLM, un transformer causal denso de aproximadamente 8,95B de parámetros sin mezcla de expertos. El linaje declarado es XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, sobre el que AmphionLive aplica su ajuste específico de voice control; el modelo base original se distribuye en safetensors y la versión i1-GGUF solo añade la conversión y cuantización con llama.cpp.

Para la cuantización se emplea un perfil protegido (`sota_protect`) que mantiene los tensores de salida y de embeddings en Q8_0, y un corpus de calibración híbrido GGUFVault v6 con mezcla de chat multi-turno, tool calling, razonamiento de tipo chain-of-thought y código. La composición del dataset de calibración incluye `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset de preentrenamiento ni uso de RLHF o DPO en la información proporcionada.

## Capacidades
- Generación de texto conversacional con plantilla ChatML (Qwen) y compatibilidad con modo de razonamiento mediante etiquetas think.
- Tool calling y function calling con bloques `<tool_call>` en formato JSON, documentado en la plantilla de prompt.
- Control por voz en el modelo base (denominación VoiceControl) y soporte en la plantilla de chat para contenidos multimodales de audio, imagen y vídeo mediante tokens especiales (`<|mimo_audio_start|>`, `<|vision_start|>`), aunque la cuantización está etiquetada como text-generation.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades de código y resolución de problemas de ingeniería reflejadas en los benchmarks heredados (SWE Verified, SWE Pro, Terminal Bench).
- Capacidades de agentes y automatización de tareas reflejadas en AutomationBench, Toolathlon-Verified y JobBench del modelo base.
- Capacidades multilingües no documentadas en la información disponible.

## Casos de uso
- Asistente por voz con herramientas: el modelo puede orquestar llamadas a funciones (calendario, correo, domótica) a partir de transcripciones, usando tool calling con bloques `<tool_call>` y un contexto de 256K tokens para mantener el historial de sesión.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 262.144 tokens, ejecutables en local con Ollama o llama.cpp para reducir costes de API.
- Agente de escritorio con control de aplicaciones: los resultados de AutomationBench (30,3 frente a 5,0 del Qwen3.5-9B de referencia) sugieren idoneidad para automatización de tareas en escritorio y pipelines de agentes.
- Automatización de terminal y operaciones: las puntuaciones en Terminal Bench 2.1 (37,1) y Toolathlon-Verified (35,2) permiten usarlo como agente de línea de comandos en entornos de desarrollo.
- Generación y mantenimiento de código en entornos locales: el contexto de 256K permite analizar repositorios completos o archivos extensos; los benchmarks SWE Verified y SWE Pro heredados indican buen comportamiento en tareas de ingeniería de software.
- Razonamiento matemático y análisis de documentos: el ajuste de cuantización con corpus que incluye GSM8K y un chat template preparado para etiquetas think lo hace utilizable en problemas de matemáticas paso a paso y análisis documental largo.
- Despliegue de asistentes con privacidad de datos: la cuantización GGUF IQ4 permite ejecutar el modelo en hardware local, manteniendo los datos del usuario sin salida a servicios externos.

## Benchmarks y rendimiento

Las cifras proceden de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (modelo del linaje) y son referencias previas a la cuantización.

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---:|---:|---:|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

No se han publicado resultados de benchmarks específicos de la cuantización i1-GGUF ni de AmphionLive-VoiceControl-9B en la información disponible.

## Requisitos de hardware
- VRAM estimada: en torno a 5-6 GB para IQ4_XS/IQ4_NL con alguna reserva para KV cache en contextos moderados; el repositorio completo pesa 12,8 GB (incluye todos los ficheros publicados, no una sola variante).
- Con contexto de 262.144 tokens, el KV cache crece de forma significativa y puede superar la VRAM disponible en tarjetas de consumo; en la práctica convendría limitar el contexto o usar cuantización de KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs profesionales A100 o H100 para los contextos completos. En 8 GB de VRAM cabe con cuantizaciones IQ4 y contexto reducido.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM usando IQ4_NL/IQ4_XS con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, además de la librería transformers para el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-VoiceControl-9B-i1-GGUF (este) | 8,95B | 262.144 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Hugging Face, 3.629 descargas |
| AmphionLive/AmphionLive-VoiceControl-9B (base) | 8,95B | no disponible (heredada del linaje) | Apache 2.0 | safetensors | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| ggufvault/AmphionLive-VoiceControl-9B-GGUF (K-quants) | 8,95B | 262.144 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |

Los benchmarks comparados en la tabla del apartado anterior muestran que el linaje MiMo-V2.6 supera al Qwen3.5-9B de referencia en todos los dominios evaluados, con diferencias especialmente amplias en MiMo General (62,2 frente a 28,5), MiMo Code (51,6 frente a 19,5) y AutomationBench (30,3 frente a 5,0).

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; se recomienda evaluar antes de producción en dominios sensibles.
- Riesgo de alucinación: inherente a modelos de 9B, especialmente en contextos largos y tareas con poca evidencia; no se han publicado evaluaciones de fidelidad o hallucination en la información disponible.
- Idiomas soportados: no documentados en la información disponible; la plantilla de chat ChatML (Qwen) sugiere cobertura multilingüe, pero sin confirmación oficial.
- Restricciones de licencia: la cuantización se publica bajo Apache 2.0; no se indica en la información disponible que el modelo base XiaomiMiMo o Qwen3.5 impongan restricciones adicionales, pero conviene verificarlas antes de uso comercial.
- Los benchmarks mostrados corresponden al linaje MiMo-V2.6-Distill-Qwen-9B y a Qwen3.5-9B, no a AmphionLive-VoiceControl-9B ni a esta cuantización; la conversión a GGUF y la cuantización IQ4 pueden degradar ligeramente el rendimiento.
- La cuantización IQ4_NL/IQ4_XS reduce precisión frente a los K-quants estándar; el perfil protege tensores de salida y embeddings en Q8_0, pero el impacto real en tareas de código y agentes no está medido.
- El modelo está etiquetado como text-generation, aunque la plantilla admite tokens multimodales de audio e imagen; el soporte real de voz en la cuantización no está documentado en la información disponible.
- No hay resultados de benchmarks ni datos de latencia/throughput publicados específicamente para esta cuantización.

## Enlaces
- Modelo GGUF: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Cuantizaciones K-quants en GGUF: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-GGUF
- Linaje upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Autor de la cuantización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
