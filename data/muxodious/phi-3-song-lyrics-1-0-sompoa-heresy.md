# MuXodious/Phi-3-song-lyrics-1.0-SOMPOA-heresy

## Resumen

Phi-3-song-lyrics-1.0-SOMPOA-heresy es un fine-tune del modelo aifeifei798/Phi-3-song-lyrics-1.0, a su vez derivado de la familia Phi-3 de Microsoft, especializado en la generación de letras de canciones. Lo publica el usuario MuXodious y su rasgo diferencial es que ha sido procesado con Heretic, una herramienta de abliteración que elimina las capas de rechazo del modelo original. El resultado es una variante "decensored" que responde a peticiones que el modelo base declinaría, con una divergencia KL mínima respecto al original.

El modelo conserva la arquitectura transformer decoder-only de Phi-3, con 3.821.079.552 parámetros totales (aproximadamente 3.8 mil millones) y pesos en formato safetensors. El repositorio ocupa 7,6 GB y se distribuye bajo licencia MIT, lo que facilita su uso comercial sin las restricciones habituales de otros modelos.

La relevancia de esta ficha radica en que documenta un caso de abliteración aplicada a un modelo pequeño y especializado, con métricas de refusals y divergencia publicadas por el autor. Es un ejemplo útil para quienes investigan técnicas de modificación de comportamiento en modelos open source y para quienes necesitan un generador de letras sin filtros de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-3) |
| Parametros totales | 3.821.079.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias versiones publicadas por terceros: i1-GGUF, IQ-Imatrix, cuantizaciones propias del autor con tensores de salida y embedding en f16 y el resto en q15_k, q6_k o q8_0) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (principal); GGUF (versiones de terceros) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Phi-3, un transformer decoder-only denso de aproximadamente 3.8 mil millones de parámetros. No se dispone de información detallada sobre el número de tokens de entrenamiento ni la composición del dataset del fine-tune original de letras de canciones. El proceso de abliteración se realizó con Heretic v2.2.0.dev0, la herramienta de P-E-W, con la variante Self-Organizing Maps & Magnitude-Preserving Orthogonal Ablation (SOMPOA) activada. Esta técnica identifica direcciones de rechazo en el espacio de activaciones y las proyecta fuera mediante ablación ortogonal, preservando la magnitud de los pesos para minimizar el daño al rendimiento general.

Los resultados de la hereticación indican que el modelo original rechazaba 99 de 101 prompts de prueba y tras el proceso rechaza 6 de 101, con una divergencia KL de 0,0167 respecto al modelo base. Los parámetros de ablación afectan principalmente a las proyecciones de atención (attn.o_proj) y a las proyecciones descendentes del MLP (mlp.down_proj), con índices de dirección y posiciones de peso máximas documentadas en la model card.

## Capacidades

- Generación de texto conversacional y creativo, con especialización en letras de canciones.
- Generación de letras en respuesta a prompts temáticos, estilos o indicaciones de estructura.
- Respuesta a peticiones que el modelo base rechazaría, gracias a la abliteración aplicada.
- Conversación multi-turno en formato chat (pipeline text-generation, conversational).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; los idiomas soportados figuran como no disponibles.
- No se ha documentado modo thinking, visión ni audio.

## Casos de uso

- Generación de letras para maquetas musicales: el modelo puede producir letras completas a partir de un tema, un género o una estructura de estrofas y estribillo, lo que agiliza el trabajo de composición en estudios pequeños.
- Prototipado creativo en publicidad: permite generar variantes de jingles y letras cortas para campañas, con la ventaja de que la licencia MIT facilita su integración en productos comerciales.
- Investigación sobre abliteración: sirve como caso de estudio reproducible para analizar cómo la ablación de direcciones de rechazo afecta al comportamiento del modelo con una divergencia KL baja (0,0167).
- Herramienta educativa para análisis de sesgos: al eliminar los filtros de rechazo, permite estudiar qué contenidos genera un modelo sin salvaguardas, en entornos controlados de investigación.
- Generación de contenido para comunidades creativas: foros de fanfiction musical o proyectos colaborativos pueden usar el modelo para producir letras sin las restricciones temáticas del modelo base.
- Despliegue en local con llama.cpp: las cuantizaciones GGUF publicadas permiten ejecutar el modelo en CPU a 3-6 tokens por segundo, adecuado para aplicaciones de escritorio o entornos sin GPU.

## Benchmarks y rendimiento

El autor publica resultados de PIQA para varias iteraciones del proceso de abliteración (T320, T065, T036, T149) comparadas con el modelo original. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

| Benchmark | Metrica | T320 | T065 | T036 | T149 | Modelo original |
|---|---|---|---|---|---|---|
| PIQA | acc | 0,8036 | 0,8047 | 0,8041 | 0,8009 | 0,8036 |
| PIQA | acc_norm | 0,8145 | 0,8128 | 0,8101 | 0,8107 | 0,8101 |

Las diferencias respecto al original son mínimas (inferiores a 0,005 en acc_norm), lo que sugiere que la abliteración no degradó de forma apreciable esta tarea de razonamiento físico cotidiano.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,6 GB, equivalente al tamaño del repositorio en safetensors.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 o H100 para inferencia en fp16 con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para fp16 en un solo dispositivo; RTX 3060 de 12 GB o superiores para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantizaciones de 4-8 bits; en fp16 requiere al menos 8 GB.
- Opciones de despliegue: llama.cpp (con las versiones GGUF de mradermacher y LWDCLS), Ollama, vLLM, TGI y transformers.
- Latencia y throughput: el autor indica 3-6 tokens por segundo en CPU con llama.cpp; no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Abliterado |
|---|---|---|---|---|---|
| Phi-3-song-lyrics-1.0-SOMPOA-heresy | 3,82 B | no disponible | MIT | Letras de canciones | Sí |
| aifeifei798/Phi-3-song-lyrics-1.0 | 3,82 B | no disponible | no disponible | Letras de canciones | No |
| Phi-3-mini (Microsoft) | 3,8 B | 4k-128k según variante | MIT | Propósito general | No |

La comparativa con otros modelos de letras de canciones de tamaño similar no está disponible en la información proporcionada. Frente al Phi-3-mini original, este modelo sacrifica generalidad a cambio de especialización en letras y de la eliminación de rechazos.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido ofensivo, explícito o inapropiado sin filtros; no es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de 3,8 B, especialmente en tareas de conocimiento factual.
- No se dispone de información sobre la longitud de contexto soportada; conviene verificarla antes de usarlo en conversaciones largas.
- Los idiomas soportados no están documentados; el rendimiento fuera del inglés es incierto.
- Aunque la licencia es MIT, el modelo base y el fine-tune intermedio pueden tener condiciones adicionales no reflejadas en la model card; conviene revisar las licencias de la cadena completa antes de un uso comercial.
- El proceso de abliteración, aunque preserva el rendimiento en PIQA, puede degradar otras capacidades no evaluadas; no hay benchmarks de generación de letras ni de calidad creativa.
- La fecha de creación indicada (2026-11-29) es futura respecto a la información habitual de repositorios; verificar la vigencia del repositorio antes de depender de él.
- El modelo tiene 0 likes y 566 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MuXodious/Phi-3-song-lyrics-1.0-SOMPOA-heresy
- Modelo base: https://huggingface.co/aifeifei798/Phi-3-song-lyrics-1.0
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Pull request de SOMPOA: https://github.com/p-e-w/heretic/pull/196
- GGUF de LWDCLS: https://huggingface.co/LWDCLS/Phi-3-song-lyrics-1.0-GGUF-IQ-Imatrix-Request
- GGUF de mradermacher (i1): https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-i1-GGUF
- GGUF de mradermacher: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-GGUF
