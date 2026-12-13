# Hamburger007/adaption_indian_scam_detection_sample

## Resumen

`adaption_indian_scam_detection_sample` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario Hamburger007 y se ha generado con AutoScientist, la herramienta de ajuste supervisado (SFT) de Adaption Labs. No es un modelo completo, sino un conjunto de pesos delta que deben cargarse junto al modelo base para funcionar; el repositorio ocupa unos 0,1 GB, coherente con un adaptador y no con un modelo de 2B parámetros.

El adaptador está orientado a la detección de estafas en el contexto indio (fraudes telefónicos, financieros y de gobernanza), a partir de un dataset de muestras de ese dominio. El entrenamiento emplea formato de chat, con 2.592 filas y una distribución muy concentrada en el dominio de gobernanza (78%), seguido de tecnología (17%), finanzas personales (3%) y legal (2%). Se trata de un experimento de ajuste de dominio muy específico, no de un modelo de propósito general.

Su relevancia es acotada: sirve como ejemplo de cómo adaptar un modelo pequeño (2B) con LoRA de rango 32 para una tarea de clasificación/clasificación conversacional concreta, y como caso de estudio del pipeline AutoScientist. No hay información pública sobre benchmarks generales ni sobre el pipeline de inferencia declarado, y el repositorio no registra descargas ni valoraciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.5-2B |
| Parametros totales | No disponible (adaptador sobre base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B, sin especificar) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` (sin detallar términos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parámetros. El ajuste es LoRA con rango 32, alpha 64 y dropout 0,05, aplicado a los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. Se entrena con SFT en formato de chat (`train_on_inputs: false`), 8 épocas, batch de 8, learning rate 3e-4, scheduler coseno con 0,5 ciclos, warmup del 5%, weight decay 0,01 y max_grad_norm 1. El pipeline lo gestiona AutoScientist de Adaption Labs, con 5 evaluaciones intermedias.

Los datos de entrenamiento son 2.592 filas adaptadas, con distribución por dominio: gobernanza 78%, tecnología 17%, finanzas personales 3%, legal 2%, y el resto (hr, arquitectura-diseño, otros) en 0%. No se especifica el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; el autor solo declara SFT. La model card incluye una imagen de métricas de entrenamiento y otra de win rates, pero no se aportan cifras detalladas más allá de la tabla de evaluación.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-2B.
- Detección y clasificación de mensajes relacionados con estafas en el contexto indio, especialmente en el dominio de gobernanza.
- Respuesta en formato de chat multi-turno (el adaptador se entrenó con `data_format: chat`).
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño del modelo base (2B).
- Capacidades multilingües: no disponibles; el adaptador declara únicamente inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Filtrado de mensajes sospechosos en plataformas de mensajería: el adaptador puede clasificar conversaciones entrantes como potencial estafa india y derivarlas a revisión humana, aprovechando el ajuste específico sobre el dominio de gobernanza.
- Moderación de contenidos en foros y redes: se puede integrar en un pipeline que puntúe mensajes de usuarios y marque patrones de fraude financiero o suplantación.
- Asistencia a equipos de atención al cliente: el modelo puede generar respuestas de advertencia o guiones ante interacciones identificadas como fraudulentas, en inglés.
- Prototipado de clasificadores de fraude en investigación: sirve como base para experimentos de adaptación de dominio con LoRA sobre modelos pequeños, replicando la configuración de AutoScientist.
- Generación de datos sintéticos de entrenamiento: el adaptador puede producir ejemplos etiquetados de conversaciones de estafa para ampliar datasets de detección.
- Evaluación comparativa de adaptadores: útil como referencia en estudios sobre SFT de bajo rango y su efecto en tareas de clasificación conversacional.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 2B, puede ejecutarse en GPUs de consumo tras fusionar los pesos, aunque la calidad en tareas generales será limitada.

## Benchmarks y rendimiento

La model card solo reporta una métrica de win rate frente al modelo base en el conjunto de test de dominio:

| Dominio | Win rate vs. modelo base |
|---|---|
| governance | 50% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El win rate del 50% en gobernanza indica que el adaptador no supera de forma clara al modelo base en ese dominio según la evaluación del autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 2B, la inferencia en FP16 requiere aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits podría caber en GPUs de 4-6 GB, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible. Por tamaño del modelo base, una RTX 3060/4060 o superior sería suficiente en teoría, pero no hay validación publicada.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del modelo base (2B), pero no se aporta confirmación.
- Opciones de despliegue: el código de ejemplo usa `transformers`, `peft` y `accelerate`, con fusión de pesos mediante `merge_and_unload()`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables en el mismo dominio (detección de estafas indias) ni de métricas que permitan una comparación rigurosa. Como referencia estructural, se puede comparar con el modelo base y con adaptadores LoRA genéricos:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_indian_scam_detection_sample | Adaptador sobre 2B | No disponible | other | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen | Variable | Heredado | Variable | Hugging Face |

No hay datos de rendimiento comparables publicados para estos modelos en la información disponible.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés; no se garantiza su funcionamiento en otros idiomas, incluido el hindi o el castellano.
- El dataset está muy desbalanceado (78% gobernanza), lo que puede provocar un sesgo hacia ese dominio y un rendimiento pobre en el resto.
- El win rate del 50% frente al modelo base en gobernanza sugiere que la mejora es marginal o nula; no debe asumirse una ganancia de calidad.
- Riesgo de alucinación inherente al modelo base de 2B, especialmente en tareas de razonamiento complejo.
- Licencia `other` sin términos detallados: es imprescindible revisar las condiciones antes de un uso comercial.
- No hay información sobre sesgos específicos, toxicidad o robustez frente a ataques adversariales.
- El repositorio no registra descargas ni validación de la comunidad; es un experimento reciente (creado en diciembre de 2026) sin señales de uso en producción.
- No se documenta el pipeline de inferencia (`pipeline: no disponible`), lo que complica su integración directa en frameworks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Hamburger007/adaption_indian_scam_detection_sample
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
