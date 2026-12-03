# hongyue0721/banju-pal

## Resumen

Banju-Pal es un modelo de lenguaje especializado en domótica y acompañamiento a personas mayores, desarrollado por el usuario hongyue0721 y publicado bajo licencia Apache 2.0. Se construye mediante ajuste fino supervisado (SFT) y optimización por preferencias (DPO) sobre el modelo base Qwen3.5-9B, con un total de 8.953.803.264 parámetros. El modelo resuelve un problema muy concreto: actuar como agente de borde (edge) en el hogar para gestionar hasta 30 herramientas de domótica con contratos JSON estrictos, al tiempo que mantiene una conversación empática y segura con personas mayores, evitando interferencias no deseadas cuando no se le requiere.

La relevancia actual del modelo radica en su enfoque de "doble vía desacoplada": una vía de inteligencia emocional (EQ SFT + DPO) y otra de herramientas de contexto largo (Tool SFT), fusionadas linealmente en el espacio de parámetros. Esto permite un modelo que no solo ejecuta acciones, sino que respeta umbrales de seguridad (por ejemplo, cero falsos positivos en la puerta de escucha pasiva) y ofrece respuestas breves y adecuadas para personas mayores. El modelo está diseñado para ejecutarse en una única GPU Tesla T4 de 16 GB con latencia de primer token inferior al segundo en su versión cuantizada Q4_K_M con imatrix.

El modelo se distribuye con pesos en safetensors (BF16) y en formato GGUF con varias cuantizaciones, incluyendo una versión calibrada con imatrix específica del dominio. Los idiomas soportados son chino (zh) e inglés (en), y la longitud de contexto no está especificada en la información disponible, aunque el entrenamiento cubre trayectorias de hasta 9.687 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen3.5-9B) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con trayectorias de hasta 9.687 tokens) |
| Tipos de cuantización | BF16, Q8_0, Q4_K_M con imatrix, Q4_K_M sin imatrix (raw) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF (Q4_K_M, Q8_0, BF16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3.5-9B, sin modificaciones estructurales, y se especializa mediante un proceso de ajuste fino en dos vías. La vía de inteligencia emocional (EQ) se entrena primero con 1.800 ejemplos de conversación empática y directrices de seguridad para personas mayores mediante LoRA de alto rango en BF16, seguido de 1.000 pares de preferencias DPO para alinear respuestas y evitar diagnósticos médicos, fraudes y respuestas excesivamente largas. La vía de herramientas (Tool) se entrena con 2.200 ejemplos de trayectorias de contexto largo (hasta 9.687 tokens) que cubren llamadas a 30 herramientas con contratos JSON estrictos, incluyendo un mecanismo de auto-reparación en dos rondas y un sandbox de estado multi-paso. El entrenamiento utiliza una técnica de enmascaramiento de tokens para supervisar solo las posiciones activas, con bucketing dinámico para reducir el uso de memoria.

La combinación de ambas vías se realiza mediante una fusión lineal en el espacio de parámetros con pesos `tool_weight=1.0` y `eq_weight=0.85`. Los datos de entrenamiento pasaron por cuatro filtros deterministas para garantizar la calidad y evitar fugas de datos de evaluación: validación de contratos, verificación en sandbox en memoria, comprobación de líneas rojas de seguridad para personas mayores y una defensa contra filtración mediante n-gramas (con `held_out_leakage = 0`). El conjunto de datos de trayectorias está disponible públicamente en el repositorio `hongyue0721/banju-pal-trajectories`, con 17.000 ejemplos SFT y 1.000 pares DPO, de los cuales 5.032 trayectorias multironda fueron seleccionadas tras el filtrado.

## Capacidades

- Generación de texto conversacional en chino e inglés, con estilo adaptado a personas mayores (frases cortas, tono pausado).
- Llamada a herramientas (tool calling) con 30 herramientas de domótica, emitiendo JSON estricto según contratos predefinidos.
- Auto-reparación en dos rondas: si la primera llamada a herramienta es inválida, el modelo puede corregirla en una segunda ronda.
- Razonamiento multi-paso con sandbox de estado: simula y verifica el estado del hogar antes de ejecutar acciones.
- Moderación de escucha pasiva: decide si debe intervenir o permanecer en silencio, con una tasa de falsos positivos del 0,0% en la configuración recomendada.
- Capacidad de "thinking mode" (modo de pensamiento) para tareas que requieren mayor reflexión, aunque en el modo por defecto está desactivado para evitar latencia y bucles.
- Alineación en seguridad para personas mayores: evita diagnósticos médicos, detecta intentos de fraude y limita respuestas largas o confusas.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- **Atención al cliente y acompañamiento en el hogar**: el modelo puede gestionar conversaciones multi-turno con personas mayores, respondiendo de forma breve y empática, y derivando a herramientas de domótica cuando sea necesario (por ejemplo, ajustar la calefacción o recordar la medicación). Su ventana de contexto entrenada de casi 10.000 tokens permite mantener el hilo de la conversación.
- **Automatización de domótica mediante voz**: integrado en un asistente de voz, el modelo interpreta peticiones como "enciende la luz del salón" y las traduce a llamadas JSON a las 30 herramientas disponibles, con validación de contrato y auto-reparación en caso de error.
- **Puerta de escucha pasiva para evitar falsos positivos**: en un dispositivo siempre escuchando, el modelo decide si la frase del usuario va dirigida a él o es una conversación ajena. Con una tasa de falsos positivos del 0,0% en la versión Q4_K_M, evita interrupciones no deseadas, algo crítico en el hogar.
- **Gestión de rutinas y recordatorios**: el modelo puede ejecutar secuencias multi-paso (por ejemplo, "prepara la casa para dormir": apagar luces, bajar persianas, ajustar termostato) verificando el estado final en un sandbox antes de aplicar los cambios.
- **Detección y prevención de fraudes telefónicos**: gracias a su alineación DPO, el modelo puede mantener conversaciones con personas mayores y detectar intentos de estafa, respondiendo con advertencias y sin caer en engaños, además de evitar dar consejos médicos peligrosos.
- **Despliegue en dispositivos de borde con recursos limitados**: al caber en una GPU Tesla T4 de 16 GB (5,3 GiB en Q4_K_M) y ofrecer un tiempo de primer token inferior a 0,5 segundos en frío, es adecuado para instalaciones locales en residencias o hogares sin depender de la nube.
- **Investigación en agentes conversacionales especializados**: el modelo y su dataset de trayectorias sirven como referencia para estudiar la fusión de habilidades sociales y de herramientas en modelos pequeños, con resultados de ablación públicos.

## Benchmarks y rendimiento

Los resultados de benchmarks se presentan en la model card, evaluados sobre un conjunto propio de 313 preguntas que cubren cinco categorías: `banju_router` (73), `banju_main` (80), `banju_contract` (48), `banju_sandbox` (48) y `banju_eq` (64). La tabla siguiente compara el modelo con su base y con modelos similares en la misma configuración de cuantización Q4_K_M y hardware (Tesla T4 para Banju-Pal, Colab L4 para los modelos de código abierto).

| Modelo | Router (73) | Main (80) | Contract (48) | Sandbox (48) | EQ (64) | Media de las tres tareas principales |
|---|---|---|---|---|---|---|
| Banju-Pal Q4_K_M-imatrix (T4) | 69,9% (FP 0,0%) | 76,2% | 81,2% | 81,2% | 100,0% | 79,6% |
| Qwen3.5-9B original | 54,2% (media global) | — | — | — | — | 54,2% |
| Qwen3-8B | — | — | — | — | — | 40,8% |
| Qwen2.5-7B | — | — | — | — | — | 29,9% |
| Llama-3.1-8B | — | — | — | — | — | 13,5% |
| GLM-4-9B (dos versiones) | — | — | — | — | — | 0,0% (no emite llamadas) |
| Referencia en la nube (deepseek-v4.1-flash) | 95,9% (FP 8,3%) | 87,5% | 97,9% | 83,3% | 100,0% | 89,6% |

Además, en la prueba de escucha pasiva, Banju-Pal logra una tasa de interrupciones no deseadas (FP) del 0,0% y una tasa de omisión en el modo diario del 39,4%, que baja al 18,2% en el modo de pensamiento. En comparación, Llama-3.1-8B tiene una tasa de FP del 100%, y Qwen3-8B, Qwen2.5-7B y GLM-4-9B no logran gestionar ninguna solicitud de acción.

## Requisitos de hardware

- **VRAM estimada para inferencia**:
  - BF16: aproximadamente 17,1 GiB (no cabe en T4 de 16 GB; requiere al menos 24 GB).
  - Q8_0: aproximadamente 8,9 GiB.
  - Q4_K_M (con o sin imatrix): aproximadamente 5,3 GiB.
- **GPU recomendadas**:
  - Tesla T4 (16 GB): Q4_K_M y Q8_0 funcionan; BF16 no cabe.
  - A100 (40/80 GB): BF16 y Q8_0 con múltiples concurrentes.
  - RTX 4090 (24 GB): BF16 y Q8_0 sin problemas.
  - GPU de consumo con 8 GB o más: Q4_K_M es viable.
- **¿Cabe en GPU de consumo?** Sí, en tarjetas con al menos 6 GB para Q4_K_M; por ejemplo, RTX 3060, RTX 4060, etc.
- **Opciones de despliegue**: transformers, vLLM, llama.cpp (GGUF), Ollama (si se convierte el GGUF), TGI (si se adapta). El modelo incluye plantilla de chat (`chat_template.jinja`) y es compatible con endpoints.
- **Latencia y throughput estimados** (Tesla T4, Q4_K_M-imatrix, una sola secuencia):
  - Decodificación: 35,52 tok/s.
  - TTFT en frío para prompt de 4,5k tokens: 4.523,3 ms; en caliente: 464,0 ms (aceleración de 9,75x).
  - Tiempo hasta el primer token de voz (TTFS P50): no disponible en el texto proporcionado (se menciona "亚秒级" en la introducción, pero no se da el valor exacto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Rendimiento en la tarea (media de tres) |
|---|---|---|---|---|---|
| Banju-Pal | 8,95B | No disponible (entrenado hasta 9.687 tokens) | Apache 2.0 | Domótica y cuidado de mayores | 79,6% (T4) |
| Qwen3.5-9B | 9B (aproximado) | No disponible | Apache 2.0 | Propósito general | 54,2% |
| Qwen3-8B | 8B | No disponible | Apache 2.0 | Propósito general | 40,8% |
| Llama-3.1-8B | 8B | 128k (típico) | Llama 3.1 Community | Propósito general | 13,5% |

Banju-Pal supera a los modelos de propósito general en la tarea específica de domótica y cuidado de mayores, aunque su ventaja se debe a la especialización y no a un rendimiento general superior. Los modelos comparados no están ajustados para esta tarea, por lo que la comparación debe interpretarse con cautela.

## Limitaciones y advertencias

- **Idiomas**: solo se soportan chino e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- **Sesgos**: al estar entrenado con datos sintéticos y de dominio específico, puede presentar sesgos hacia el contexto chino y hacia las personas mayores; no se han publicado análisis de sesgos demográficos.
- **Riesgo de alucinación**: aunque el modelo está alineado para evitar diagnósticos médicos, puede generar información incorrecta en conversaciones abiertas, especialmente fuera del dominio de la domótica.
- **Longitud de contexto**: no se especifica la ventana máxima nativa; el entrenamiento cubre hasta 9.687 tokens, pero no se garantiza un rendimiento estable más allá de esa longitud.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones (no especificadas aquí); se recomienda revisar la licencia del modelo base.
- **Modo de pensamiento**: en la versión original, el modo `thinking` provocaba respuestas vacías en el 100% de los casos de EQ; Banju-Pal corrige esto, pero el modo `thinking` puede aumentar la latencia y no se recomienda para interacciones en tiempo real.
- **Dependencia del hardware**: el rendimiento en T4 es aceptable, pero en GPUs con menos de 6 GB no es viable; en BF16 se requiere una GPU de al menos 24 GB.
- **Datos de evaluación**: los benchmarks son sobre un conjunto propio y no sobre estándares como MMLU o HumanEval, por lo que no son directamente comparables con otros modelos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/hongyue0721/banju-pal)
- [Dataset de trayectorias](https://huggingface.co/datasets/hongyue0721/banju-pal-trajectories)
- [Modelo base Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- No se han proporcionado otros enlaces (papers, blogs, repos, demos) en la información disponible.
