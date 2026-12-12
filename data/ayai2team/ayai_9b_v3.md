# AyAI2Team/AyAI_9B_v3

## Resumen

AyAI 9B v3 es un modelo de lenguaje de 9.197 millones de parámetros derivado de Qwen/Qwen3.5-9B mediante ajuste fino supervisado (SFT) orientado a razonamiento matemático y deliberación estructurada. Lo desarrolla el equipo AyAI2Team y se distribuye principalmente como cuantización GGUF Q4_K_M de aproximadamente 5,83 GB, lo que permite ejecutarlo en GPU de consumo con 6-8 GB de VRAM. Su propuesta central es un "modo pensamiento" visible mediante etiquetas think, con soporte declarado de más de 43 idiomas y un enfoque explícito en precisión aritmética y matemática.

El modelo se presenta como una alternativa de razonamiento "local-first": según su model card, obtiene un 94,95% en GSM8K (flexible-extract) y un 87,21% (strict-match) bajo lm-evaluation-harness con configuración de 5 disparos y longitud máxima de 8192, además de un 85,68% en MATH en su versión Q4. Estas cifras, si se confirman de forma independiente, situarían a un modelo de 9B por encima de alternativas mucho mayores en tareas matemáticas bajo cuantización de 4 bits.

La relevancia actual del modelo reside en la combinación de tres factores: licencia MIT (uso comercial sin restricciones relevantes), un tamaño que cabe en una sola GPU de consumo y una cobertura lingüística amplia que incluye castellano, catalán, euskera y gallego. No obstante, la ficha debe leerse con cautela: los benchmarks proceden del propio autor y no se han verificado de forma independiente en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-9B), ajuste fino SFT orientado a razonamiento |
| Parámetros totales | 9.197.093.888 (9,2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluación usa max_length=8192, pero no se especifica la ventana nativa) |
| Tipos de cuantización | GGUF Q4_K_M (principal distribuida, ~5,83 GB); otras cuantizaciones no confirmadas |
| Idiomas soportados | 43+ idiomas: en, tr, de, fr, es, it, pt, ru, ar, zh, ja, ko, hi, nl, pl, sv, da, no, fi, cs, el, he, id, ms, th, vi, uk, ro, hu, bg, hr, sr, sk, sl, lt, lv, et, ca, eu, gl, fa, ur, bn |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de 5,8 GB); pesos safetensors del modelo base no incluidos en este repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de 9,2B parámetros, y se somete a un proceso de ajuste fino supervisado (SFT) que el autor denomina "expansión SFT + dominio de precisión". No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla si se modificó la arquitectura base (atención, positional encoding, etc.) o si el ajuste se limitó a los pesos.

La innovación técnica declarada es el énfasis en deliberación estructurada mediante etiquetas think, con autoverificación antes de la respuesta final, y una preservación del razonamiento paso a paso en el idioma del usuario. El autor afirma que el entrenamiento se realizó en una única NVIDIA T4 (16 GB) durante 3 días, lo que sugiere un ajuste fino de bajo coste sobre el modelo base más que un preentrenamiento desde cero. No se especifican técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas SSM.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de plantilla de chat.
- Razonamiento matemático de varios pasos: aritmética, problemas verbales (GSM8K) y matemáticas de competición (MATH).
- Modo de pensamiento visible mediante etiquetas think, con deliberación interna antes de la respuesta.
- Razonamiento multilingüe en más de 43 idiomas, incluyendo castellano, catalán, euskera y gallego.
- Capacidad declarada de mantener la cadena de razonamiento en el idioma nativo del usuario.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no confirmado explícitamente; el modo pensamiento es compatible con flujos multi-paso.
- Capacidades de visión, audio o multimodalidad: no disponibles (modelo de texto).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como API.

## Casos de uso

- Tutoría matemática automatizada: el modelo puede resolver problemas verbales paso a paso mostrando el razonamiento intermedio, lo que lo hace adecuado para plataformas educativas que necesitan explicar el procedimiento y no solo la respuesta.
- Asistencia en investigación y análisis cuantitativo: para comprobaciones aritméticas, conversión de unidades, cálculo de porcentajes y validación de fórmulas en hojas de cálculo o notebooks, con la ventaja de ejecutarse localmente sin enviar datos sensibles a la nube.
- Atención al cliente multilingüe: con soporte de 43 idiomas y licencia MIT, puede desplegarse en centros de soporte que atienden usuarios en castellano, catalán, euskera, gallego y otras lenguas europeas sin coste por token.
- Procesamiento de documentos técnicos en local: resumen y extracción de conclusiones de informes con cálculos numéricos, ejecutándose en una estación de trabajo con GPU de 8 GB.
- Generación de código con verificación matemática: para tareas de scripting que requieren validar índices, rangos y operaciones aritméticas, aprovechando el modo de autoverificación; el soporte de tool calling no está confirmado, por lo que la integración con ejecutores externos requeriría validación previa.
- Despliegue en entornos con requisitos de soberanía de datos: administraciones públicas o empresas que no pueden enviar información a APIs externas pueden ejecutar el modelo en hardware propio gracias a su tamaño reducido y licencia permisiva.
- Prototipado rápido de asistentes de razonamiento: investigadores que necesitan un modelo pequeño con modo pensamiento para experimentar con cadenas de razonamiento sin disponer de clústeres de GPU.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor, evaluados con lm-evaluation-harness (local-chat-completions, 5-shot, max_length=8192). No se han verificado de forma independiente.

| Modelo | Parámetros | Formato | GSM8K (Q4) | MATH (Q4) | VRAM requerida |
|---|---|---|---|---|---|
| AyAI 9B v3 | 9B | GGUF Q4_K_M | 94,95% (87,21% strict-match) | 85,68% | ~5,8 GB |
| Llama 3.3 70B Instruct | 70B | GGUF Q4 | 93,00% | ~74,50% | ~40,0 GB |
| Qwen 2.5 14B Instruct | 14B | GGUF Q4 | 92,80% | ~77,50% | ~9,5 GB |
| Qwen 3.8 27B | 27B | GGUF Q4 | 91,00% | ~81,00% | ~16,5 GB |
| Llama 3.1 8B Instruct | 8B | GGUF Q4 | 82,50% | ~49,00% | ~5,5 GB |
| DeepSeek-R1-Distill-Qwen-7B | 7B | GGUF Q4 | 77,50% | ~82,50% | ~4,8 GB |
| Gemma 2 9B Instruct | 9B | GGUF Q4 | 72,50% | ~34,50% | ~6,2 GB |
| GPT-OSS-120B | 120B (MoE) | MXFP4 | ~83,00% | ~76,50% | ~65,0 GB |
| Llama 3.1 405B Instruct | 405B | GGUF Q4_K_M | ~95,20% | ~71,50% | ~250 GB |
| Kimi-K2-Instruct | 1T (32B activos, MoE) | INT4 | 94,84% | No disponible | ~628,7 GB |

Advertencia: las comparaciones de la model card mezclan configuraciones de evaluación no homogéneas y algunos valores de modelos de referencia aparecen como aproximaciones ("~"). Los resultados de AyAI 9B v3 deben tratarse como cifras declaradas por el autor pendientes de replicación.

## Requisitos de hardware

- VRAM estimada: ~5,8 GB para la cuantización Q4_K_M; ~6 GB según el autor, suficiente para una GTX 1060 de 6 GB o una RTX 5060 de 8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput; el modelo cabe holgadamente en cualquier GPU consumer con 8 GB o más.
- Cabe en GPU de consumo: sí, en GTX 1060 6 GB, RTX 3060, RTX 4060, RTX 5060 y superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs tipo OpenAI. vLLM y TGI no están confirmados para este formato GGUF.
- Latencia y throughput: no disponibles. El autor menciona "velocidad local en tiempo real" sin cifras de tokens por segundo.
- Entrenamiento declarado: una NVIDIA T4 (16 GB) durante 3 días.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (Q4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyAI 9B v3 | 9,2B | No disponible | 94,95% (declarado) | MIT | GGUF en Hugging Face |
| Qwen 2.5 14B Instruct | 14B | 32K (modelo base) | 92,80% | Apache 2.0 (Qwen 2.5) | Amplia, múltiples formatos |
| Llama 3.1 8B Instruct | 8B | 128K | 82,50% | Llama 3.1 Community License | Amplia, múltiples formatos |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 32K (base Qwen 2.5) | 77,50% | MIT | Amplia, múltiples formatos |
| Gemma 2 9B Instruct | 9B | 8K | 72,50% | Gemma Terms of Use | Amplia, múltiples formatos |

La ventaja declarada de AyAI 9B v3 frente a sus competidores directos de tamaño similar es la precisión matemática; su desventaja es la menor madurez del ecosistema (solo 1144 descargas y 2 likes en el momento de la consulta) y la ausencia de verificación independiente. La licencia MIT es más permisiva que la de Llama 3.1 o Gemma 2.

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor y no se han replicado de forma independiente; deben tomarse con cautela en decisiones de producción.
- No se documenta la longitud de contexto nativa, lo que impide planificar cargas con documentos largos sin pruebas previas.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas fuera del dominio matemático; el modo pensamiento no elimina este riesgo.
- El ajuste fino sobre un modelo base puede haber degradado capacidades generales (conocimiento factual, código, instrucciones complejas) en favor del razonamiento matemático; no hay datos que lo confirmen o descarten.
- El soporte de tool calling y de flujos de agentes no está confirmado en la información disponible.
- La cobertura de 43 idiomas está declarada pero no se aportan métricas por idioma; el rendimiento en lenguas minoritarias como euskera o gallego no está cuantificado.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las obligaciones de la licencia del modelo base Qwen/Qwen3.5-9B, que no se detallan en la información disponible.
- El repositorio solo distribuye GGUF; quien necesite pesos en safetensors para fine-tuning adicional deberá partir del modelo base.
- Ecosistema pequeño (1144 descargas, 2 likes): menor comunidad, menos reportes de errores y menor soporte que modelos equivalentes de grandes laboratorios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AyAI2Team/AyAI_9B_v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- lm-evaluation-harness (herramienta de evaluación citada): https://github.com/EleutherAI/lm-evaluation-harness
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (runtime GGUF): https://ollama.com
