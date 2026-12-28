# junaidalam1177/qwen2.5-0.5b-urdu-chat-125

## Resumen

Se trata de un ajuste fino bilingüe urdu-inglés de Qwen2.5-0.5B, un transformer decoder-only de arquitectura Qwen2 con 494 millones de parámetros totales. Ha sido desarrollado por Hamza bin Abdul Hannan y Junaid Alam como proyecto de la asignatura CS 417, y se publica bajo el identificador junaidalam1177/qwen2.5-0.5b-urdu-chat-125 como checkpoint de investigación del paso 125 de un plan de 165 actualizaciones.

El modelo amplía el preentrenamiento de Qwen2.5-0.5B con 14.999.552 tokens (75 % urdu de un corpus de la asignatura y 25 % inglés de FineWeb-Edu) y después aplica un ajuste fino supervisado sobre tokens de asistente con ChatML. Resuelve el problema de la escasa cobertura del urdu en modelos pequeños: permite generar respuestas conversacionales y tareas básicas de QA, resumen y traducción en urdu e inglés con un modelo de menos de 500 millones de parámetros ejecutable en hardware muy modesto.

Su relevancia es sobre todo metodológica y académica: documenta de forma explícita un entrenamiento controlado con tokenizador, datos, hiperparámetros y evaluaciones reproducibles. No obstante, los propios autores advierten de que el modelo repite prompts, pierde el hilo de las correcciones, traduce incorrectamente e inventa hechos con seguridad, por lo que sólo es apto para uso exploratorio. No hay información pública sobre cuantizaciones o formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (dense) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (límite de longitud de entrenamiento de 1.536 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; exportación BF16 y original FP32) |
| Idiomas soportados | Urdu (ur) e inglés (en) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-0.5B); los datos de entrenamiento no se distribuyen |
| Formato de pesos | safetensors (BF16 y FP32) |
| Modelo base | Qwen/Qwen2.5-0.5B (revisión 060db649) |
| Librería | transformers (recomendado Transformers 5.27.1 y PyTorch) |
| Tamaño del repositorio | 1.0 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La base es un transformer denso Qwen2 de 0,5B, sin mezcla de expertos ni componentes SSM o híbridos. El entrenamiento en dos fases parte del checkpoint oficial Qwen2.5-0.5B en la revisión 060db649:

1. **Preentrenamiento continuado (CPT)** sobre 14.999.552 tokens, con una mezcla del 75 % de urdu (material de la asignatura 1) y un 25 % de inglés extraído de FineWeb-Edu.
2. **Ajuste fino supervisado** sobre tokens de asistente con formato ChatML, optimizador AdamW, decaimiento coseno, semilla 42, batch efectivo de 64, tasa de aprendizaje máxima de 2e-5 y límite de longitud de 1.536 tokens. El checkpoint publicado corresponde al paso 125 de un plan de 165 actualizaciones y ha consumido 8.000 conversaciones de un conjunto de 10.517 ejemplos.

Las fuentes de conversaciones incluyen Aya, Bactrian-X, XL-Sum, Alpaca-cleaned, Dolly y No Robots. En la comparación controlada del proyecto se detuvieron ambos brazos en el paso 100, y sólo la variante con CPT continuó hasta el paso 125 que aquí se publica. No se emplea RLHF ni DPO en la información disponible. La exportación a BF16 mantiene el tokenizador y la plantilla de chat originales, detiene la generación al final de turno o de secuencia y usa por defecto decodificación greedy, penalización de repetición 1.1 y límite de respuesta de 384 tokens.

## Capacidades

- Generación de texto conversacional en urdu e inglés, siguiendo formato ChatML con rol de sistema, usuario y asistente.
- Tareas básicas de pregunta-respuesta, resumen y traducción entre urdu e inglés, según el conjunto de evaluación del proyecto.
- Mezcla de idiomas en contexto multilingüe limitada a los dos idiomas entrenados (ur y en).
- Plantilla de chat integrada en el tokenizador que permite usar `apply_chat_template`.
- No se documenta soporte de tool calling, function calling, razonamiento agéntico ni modos de pensamiento (no se mencionan etiquetas think).
- No se documentan capacidades de visión, audio o multimodalidad.
- Capacidad de instrucción general heredada parcialmente de las fuentes en inglés (Alpaca, Dolly, No Robots), pero muy restringida.

## Casos de uso

- Investigación docente y experimentación de ajuste fino en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible (con hashes de los pesos y descripción del pipeline) para reproducir el entrenamiento de CPT más SFT sobre Qwen2.5-0.5B con un corpus urdu-inglés.
- Prototipos de asistente bilingüe en entornos de laboratorio: gracias a la plantilla ChatML y al bajo número de parámetros, se puede cargar en una CPU o GPU entry-level y generar respuestas conversacionales en urdu para demostraciones y pruebas unitarias de código.
- Evaluación de pipelines de traducción urdu-inglés en fase de prototipo: el modelo soporta dinámicamente peticiones de traducción simples gracias al entrenamiento mixto, siempre que se valide manualmente la calidad.
- Experimentos de destilación o comparación en benchmarks de lenguas de bajos recursos: con 494 millones de parámetros es lo bastante pequeño como para ser el brazo base de estudios de scaling frente a modelos de 1B-7B entrenados en urdu.
- Generación asistida de datos sintéticos para ampliar corpus urdu: el modelo puede proponer borradores de respuestas breves (hasta 384 tokens) en urdu que después se filtran y corrige un anotador humano.
- Prototipos de chatbots académicos o de bajo coste en dispositivos sin GPU: con decodificación greedy y un tokenizador que incluye urdu, se puede desplegar localmente para pruebas de formatos de respuesta y validaciones de ChatML antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, referidos al checkpoint anterior a la exportación BF16 (el redondeo puede alterar las salidas):

| Evaluación | Urdu | Inglés | Global |
|---|---|---|---|
| Benchmark Stage 4 (60 prompts, juez GPT-6.2 Sol), media | 4,78/10 | 6,84/10 | 5,81/10 |
| Corrección media en Stage 4 (escala del juez) | 1,93 | no disponible | 2,57 |
| Conjunto exploratorio de confirmación, QA (binario) | 2/32 (6,25 %) | 12/32 (37,5 %) | no disponible |
| Conjunto exploratorio de confirmación, diálogos (binario) | 3/24 (12,5 %) | 7/24 (29,2 %) | no disponible |

El juez de Stage 4 ponderaba por igual corrección, fluidez, seguimiento de instrucciones y consistencia de idioma. No hay datos comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en FP16/BF16 para los pesos, más el espacio de la caché KV; con 1.536 tokens de entrenamiento como referencia práctica, es holgado incluso con 2 GB de VRAM en cuantizaciones de 8 o 4 bits, aunque no se publican archivos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100) sin requisitos especiales; también funciona en CPU mediante transformers con `dtype="float32"`, como muestra el ejemplo de la model card.
- Portabilidad a GPU consumer: sí, cabe con holgura en cualquier GPU consumer moderna; los pesos BF16 ocupan en torno a 1 GB.
- Opciones de despliegue: transformers con PyTorch (Transformers 5.27.1 recomendado), text-generation-inference (etiqueta `text-generation-inference` en el repo y `endpoints_compatible`). No se ofrecen archivos GGUF ni integración con vLLM o llama.cpp documentada.
- Latencia y throughput: no disponible (no se han publicado métricas de velocidad ni de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Evaluación |
|---|---|---|---|---|---|
| junaidalam1177/qwen2.5-0.5b-urdu-chat-125 | 494 M | no disponible (entrenado con límite 1.536) | ur, en | Apache 2.0 | Stage 4 media 5,81/10; QA confirmation 2/32 ur, 12/32 en |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 tokens | 29+ idiomas (incluye urdu, cobertura limitada) | Apache 2.0 | No disponible en la información de esta ficha |
| Otros modelos pequeños ajustados a urdu (0,5B-1,3B) | no disponible | no disponible | ur, en | no disponible | no disponible |

Comparativa cualitativa: frente al Qwen2.5-0.5B base, este checkpoint añade continuidad bilingüe urdu-inglés y formato conversacional ChatML a cambio de una ventana de contexto mucho menor y un rendimiento en razonamiento/instrucciones sustancialmente inferior, según las métricas binarias del propio autor. No se dispone de comparaciones cuantitativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede repetir prompts, perder el hilo de correcciones, traducir mal e inventar hechos con seguridad; requiere verificación humana sistemática.
- Rendimiento muy bajo en urdu: 2/32 en QA y 3/24 en diálogos en el conjunto exploratorio, y corrección media de 1,93 (sobre la escala del juez) frente a 2,57 global. El inglés supera al urdu en todas las métricas.
- El tamaño de los conjuntos de evaluación es muy reducido (60 prompts, 32 preguntas y 24 diálogos), y el juez principal es un modelo; los grados no son directamente comparables entre sí.
- El límite de longitud de entrenamiento de 1.536 tokens y un límite por defecto de 384 tokens de respuesta restringen drásticamente la ventana útil frente al contexto de 32.768 tokens del Qwen2.5-0.5B original.
- Es un checkpoint del paso 125 de un plan interrumpido de 165 pasos; no es un modelo final convergido.
- Licencia: los pesos heredan Apache 2.0 del modelo base (Copyright 2024 Alibaba Cloud); los datos de entrenamiento (Aya, Bactrian-X, XL-Sum, Alpaca-cleaned, Dolly, No Robots, FineWeb-Edu y corpus de la asignatura) no se redistribuyen y hay que revisar sus términos antes de redistribuir o usar comercialmente.
- El repositorio tiene 0 descargas y 0 likes en la ficha consultada y proviene de un proyecto académico sin proceso de revisión por pares, lo que aumenta el riesgo de uso en producción.
- Sesgos concretos del urdu-inglés o de los corpus de origen no documentados; no se han realizado auditorías de sesgo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/junaidalam1177/qwen2.5-0.5b-urdu-chat-125
- Repositorio del proyecto y informe técnico: https://github.com/HamzaHannan001/urdu-qwen-bilingual
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
