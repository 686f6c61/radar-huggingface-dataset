# mryouegor/RuLogic-1.4

## Resumen
RuLogic 1.4 LoopQwen es un modelo de lenguaje de 29,94 millones de parámetros entrenado desde cero por el desarrollador independiente mryouegor, orientado al razonamiento matemático y lógico en ruso. Se trata de un modelo de tipo "small language model" que emplea una arquitectura de transformer con bucles (looped transformer), inspirada en las propuestas de Ouro/LoopLM y en las innovaciones de la familia Qwen 3.5/3.8/4, lo que le permite alcanzar 20 capas efectivas con solo 8 capas físicas mediante la repetición del bloque central.

El modelo se presenta como una evolución de las versiones anteriores RuLogic 1.2 y 1.3, con mejoras notables en tareas de razonamiento aritmético en ruso (GSM8K-RU pasa del 2,5 % al 11,2 %). Su entrenamiento se realizó íntegramente en una única GPU doméstica RTX 5070 de 12 GB, lo que lo convierte en un caso de estudio de entrenamiento de bajo presupuesto y reproducible.

Su relevancia radica en que demuestra que un modelo de menos de 30 millones de parámetros, entrenado con un pipeline cuidadoso (pretraining, SFT, destilación on-policy, DPO y GSPO) y una arquitectura eficiente en parámetros, puede superar a modelos más grandes como ruGPT2-125M en la media de benchmarks rusos. La licencia MIT facilita su uso comercial y su integración en experimentos académicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (Looped Prelude-Core-Coda), GQA 8Q/2KV, Qwen Gated Attention, Zero-Centered RMSNorm, Canon Layers, Value Residual, RoPE/NoPE 3:1 |
| Parametros totales | 29.937.697 (29,94 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (~59,9 MB), INT8 Q8 (~29,9 MB); otras no disponibles |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es un transformer con bucles denominado LoopQwen, que combina un preludio, un núcleo repetido seis veces (cada repetición con tres subcapas) y una coda, dando lugar a 20 capas efectivas con una anchura de d_model=512, d_ff=1152 y atención GQA con 8 cabezas de consulta y 2 de clave/valor (head_dim=64). Incorpora innovaciones como Qwen Gated Attention (premio al mejor paper en NeurIPS 2025), Zero-Centered RMSNorm, Canon Layers con convolución 1D de kernel 4, Value Residual (ResFormer) y una proporción 3:1 de RoPE frente a NoPE en las capas.

El entrenamiento se realizó desde cero con un pipeline de cinco etapas: pretraining sobre 900 millones de tokens con optimizadores Muon y AdamW y multi-token prediction (MTP t+2), alcanzando una perplejidad de validación de 6,15; SFT de doble modo; destilación on-policy (RFT); DPO con un 100 % de precisión en preferencias; y finalmente GSPO de Qwen con Clip-Higher y Dr. GRPO. Todo el proceso se llevó a cabo en una RTX 5070 de 12 GB sin escribir código de entrenamiento propio (0 % code), según la model card.

## Capacidades
- Generación de texto y razonamiento en ruso, con especial énfasis en matemáticas y lógica.
- Resolución de problemas aritméticos de varios pasos (GSM8K-RU).
- Razonamiento lógico y responder preguntas de sentido común en ruso (MERA, HellaSwag-RU, BoolQ-RU).
- Comprensión lectora y tareas de inferencia textual en ruso (PARus, RuWorldTree, RWSD).
- Capacidades multilingües limitadas al ruso; no se declara soporte para otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking explícito.
- No se documenta soporte de visión, audio ni otras modalidades.

## Casos de uso
- Tutor de matemáticas en ruso: el modelo puede resolver problemas aritméticos de varios pasos y explicar el razonamiento, adecuado para entornos educativos con recursos limitados gracias a su tamaño de 30 M de parámetros.
- Clasificación y respuesta de preguntas lógicas: útil para construir sistemas de evaluación automática de lógica y sentido común en ruso, integrándolo en pipelines de generación de exámenes.
- Investigación en arquitecturas eficientes: sirve como banco de pruebas para estudiar transformers con bucles y técnicas como GQA, Canon Layers o Value Residual en un modelo pequeño y reproducible.
- Prototipado rápido en GPU de consumo: su tamaño permite desplegarlo en una RTX 4090 o incluso en una RTX 5070 de 12 GB, facilitando iteraciones de investigación sin infraestructura de datacenter.
- Generación de texto en ruso para tareas de aumento de datos: puede producir variaciones de enunciados matemáticos o lógicos para ampliar datasets de entrenamiento.
- Educación y divulgación: al ser un modelo de código abierto con licencia MIT, puede integrarse en demos web (como la demo oficial) para mostrar el funcionamiento de un modelo de razonamiento pequeño entrenado desde cero.

## Benchmarks y rendimiento

| Benchmark | ruGPT2-125M (125,2 M) | RuLogic 1.2 (30,3 M) | RuLogic 1.3 (30,3 M) | RuLogic 1.4 LoopQwen (29,94 M) |
|---|---:|---:|---:|---:|
| GSM8K-RU (test) | 3,8 % | 3,8 % | 2,5 % | 11,2 % |
| MERA SimpleAr | 0,0 % | 1,7 % | 40,8 % | 30,0 % |
| MERA MathLogicQA | 24,0 % | 29,0 % | 27,0 % | 28,0 % |
| MERA RuWorldTree | 27,8 % | 26,1 % | 26,1 % | 27,8 % |
| MERA PARus | 57,0 % | 52,0 % | 51,0 % | 53,0 % |
| HellaSwag-RU | 39,0 % | 33,5 % | 29,5 % | 31,0 % |
| BoolQ-RU | 63,5 % | 63,5 % | 63,5 % | 63,5 % |
| MERA RWSD | 44,6 % | 44,6 % | 44,6 % | 44,6 % |
| Media (8 tests) | 32,5 % | 31,8 % | 35,6 % | 36,1 % |

Los datos proceden de mediciones locales del autor según la model card. No se han publicado resultados en benchmarks estándar internacionales como MMLU o HumanEval en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en BF16 (~60 MB de pesos) y alrededor de 30 MB en INT8, más el espacio para el contexto y el runtime.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; una RTX 4090, A100 o H100 están sobradamente capacitadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más, incluidas GTX 1650, RTX 3060, RTX 4060, RTX 5070, etc.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (si se convierte a GGUF o se adapta el formato), Transformers con safetensors; no se documentan integraciones oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media benchmarks rusos (8 tests) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| RuLogic 1.4 LoopQwen | 29,94 M | No disponible | 36,1 % | MIT | Hugging Face |
| RuLogic 1.3 | 30,3 M | No disponible | 35,6 % | MIT (según repo) | Hugging Face |
| ruGPT2-125M | 125,2 M | No disponible | 32,5 % | No disponible | Hugging Face |
| RuLogic 1.2 | 30,3 M | No disponible | 31,8 % | MIT (según repo) | Hugging Face |

La comparativa se limita a los modelos incluidos en la model card; no se dispone de datos de otros modelos rusos pequeños en la información proporcionada.

## Limitaciones y advertencias
- El modelo solo soporta ruso; no se ha evaluado su rendimiento en otros idiomas.
- El contexto máximo no está documentado, lo que limita su uso en tareas que requieran ventanas largas.
- Riesgo de alucinación y errores en razonamientos complejos, especialmente fuera del dominio matemático y lógico.
- Los benchmarks son mediciones locales del autor y no han sido verificados de forma independiente.
- Aunque la licencia es MIT, conviene revisar las condiciones de los datos de entrenamiento (no documentadas) para uso comercial.
- No se documentan sesgos específicos, pero al entrenarse en ruso puede reflejar sesgos culturales y lingüísticos de ese idioma.
- Su tamaño reducido implica una capacidad limitada para tareas generativas abiertas y conversaciones multi-turno complejas.

## Enlaces
- Hugging Face: https://huggingface.co/mryouegor/RuLogic-1.4
- GitHub: https://github.com/JaverHEyGG/RuLogic-30M
- Demo web: https://92-5-76-71.sslip.io
