# 96kevinli29/Qwen3-8B-Multilingual-Reasoning-SFT

## Resumen

Qwen3-8B-Multilingual-Reasoning-SFT es un ajuste fino supervisado (SFT) de Qwen3-8B, el modelo denso de 8.190 millones de parámetros de la familia Qwen3 de Alibaba. Lo publica el usuario 96kevinli29 y aborda un problema concreto y bien delimitado: hacer que el razonamiento de cadena de pensamiento se produzca en el idioma de la instrucción, algo que el modelo base incumple sistemáticamente fuera del inglés. El modelo se entrena sobre OpenR1-Math-Multilingual-56k, un conjunto de 56.307 soluciones matemáticas de cadena de pensamiento larga en seis idiomas.

El interés de esta ficha es doble. Por un lado, el modelo está pensado para matemáticas competitivas multilingües: el autor mide la métrica "delivered J@1" (respuesta correcta, razonamiento en el idioma pedido y terminación dentro del presupuesto de tokens), que pasa del 19,6% en el modelo base al 65,1% en este ajuste. Por otro, el autor documenta explícitamente el coste del cambio: la precisión de respuesta baja del 78,1% al 66,0% y la tasa de respuestas que no terminan sube del 5,8% al 18,2%.

Es una ficha de interés para quien evalúe modelos pequeños de razonamiento en idiomas distintos del inglés y para quien quiera replicar pipelines de post-entrenamiento sobre Qwen3. No hay etapa de RL en el modelo de 8B según el autor, por lo que persisten bucles de razonamiento en una fracción notable de respuestas no inglesas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), ajuste fino supervisado de Qwen/Qwen3-8B |
| Parámetros totales | 8.190.735.360 (8,19 mil millones) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen3-8B soporta contexto largo; el autor usa un presupuesto de generación de 24.576 tokens) |
| Tipos de cuantización | no disponible en la información proporcionada; pesos publicados en safetensors (los formatos GGUF/AWQ no figuran en el repo) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos (full-parameter) sobre Qwen3-8B, un transformer causal denso de 8,19 mil millones de parámetros. No se modifica la arquitectura del modelo base: se conserva la plantilla de chat de Qwen3 con modo de pensamiento activado, de forma que el razonamiento se emite en el bloque delimitado por las etiquetas think y la respuesta final aparece fuera de él.

El entrenamiento se realiza sobre OpenR1-Math-Multilingual-56k, un dataset de 56.307 soluciones de matemáticas con cadenas de pensamiento largas en seis idiomas, derivado a su vez de open-r1/OpenR1-Math-220k. El checkpoint publicado corresponde a la época 1. El autor indica que no se ejecutó ninguna etapa de RL a 8B, a diferencia de lo que sí ocurre en el resultado de 4B que este modelo replica a otra escala. Esta ausencia de RL es la causa declarada de que un 18,2% de las respuestas no inglesas entren en bucles y no terminen. La innovación técnica no está en la arquitectura, sino en el objetivo de entrenamiento: forzar la coherencia entre el idioma de la instrucción y el idioma del razonamiento visible, manteniendo la precisión matemática lo más alta posible.

## Capacidades

- Generación de texto y razonamiento matemático de competición (AIME, AMC) con cadena de pensamiento larga y visible.
- Razonamiento en el idioma de la instrucción: 99,7% de las respuestas no inglesas razonan en el idioma pedido, frente al 26,9% del modelo base.
- Soporte de seis idiomas: inglés, chino, español, francés, árabe y ruso.
- Modo de pensamiento (thinking) mediante la plantilla de chat de Qwen3, con etiquetas think.
- Conversación multi-turno mediante la plantilla de chat estándar de Qwen3.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repo.
- Tool calling y function calling: no confirmado de forma explícita en la información proporcionada; al heredar el modelo base Qwen3, es esperable, pero no se documenta en esta ficha.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este ajuste.

## Casos de uso

- Evaluación de razonamiento matemático multilingüe: el modelo sirve como referencia para medir si un sistema resuelve problemas de competición en el idioma del usuario y no solo en inglés, usando la métrica J@1/J@16 sobre AIME y AMC.
- Tutoría de matemáticas en español: con la instrucción "Resuelve el siguiente problema matemático paso a paso, razonando enteramente en español", el modelo produce una cadena de pensamiento en castellano, lo que facilita la revisión por parte de un estudiante hispanohablante.
- Generación de soluciones de referencia para bancos de problemas: dado que el razonamiento es visible y termina en la mayoría de los casos (J@1 del 65,1% en no inglés), se puede usar para pregenerar soluciones candidatas y filtrar por corrección con un verificador simbólico.
- Investigación en post-entrenamiento: el checkpoint de época 1 sobre un dataset multilingüe concreto permite estudiar el compromiso entre precisión y coherencia de idioma sin necesidad de reentrenar desde cero.
- Atención educativa en árabe y ruso: son los idiomas con mayor tasa de no terminación (29,3% y 20,4%), por lo que el modelo es útil para estudiar bucles de razonamiento en lenguas de morfología rica y para generar datos de fallo que alimenten etapas posteriores de RL.
- Despliegue de bajo coste en inferencia: con 8,19 mil millones de parámetros y pesos safetensors de 16,4 GB, cabe en una GPU de 24 GB en cuantización de 8 bits o inferior, lo que permite servir un razonador multilingüe en hardware de gama alta de consumo.
- Generación de datos sintéticos multilingües: el modelo puede producir cadenas de pensamiento en seis idiomas para aumentar datasets de entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre AIME-2026 + AMC-2023, 70 problemas por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. Medias sobre chino, español, francés, árabe y ruso:

| Métrica | Qwen3-8B publicado | Qwen3-8B-Multilingual-Reasoning-SFT |
|---|---|---|
| Respuesta correcta | 78,1% | 66,0% |
| Razonamiento en el idioma pedido | 26,9% | 99,7% |
| No termina | 5,8% | 18,2% |
| Delivered J@1 | 19,6% | 65,1% |
| Delivered J@16 (mejor de 16) | 30,6% | 86,3% |
| Tokens medianos por respuesta | 6.829 | 7.172 |

Desglose por idioma del modelo ajustado:

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | Tokens medianos |
|---|---|---|---|---|---|---|
| Inglés | 74,8% | 100,0% | 2,9% | 74,7% | 94,3% | 5.562 |
| Chino | 64,8% | 99,7% | 18,6% | 64,4% | 85,7% | 5.744 |
| Español | 68,5% | 99,8% | 9,2% | 68,4% | 88,6% | 6.548 |
| Francés | 67,3% | 98,9% | 13,5% | 67,1% | 84,3% | 7.090 |
| Árabe | 62,0% | 99,9% | 29,3% | 60,2% | 85,7% | 8.382 |
| Ruso | 67,5% | 100,0% | 20,4% | 65,2% | 87,1% | 8.096 |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 16,4 GB de pesos requieren aproximadamente 17-18 GB de VRAM más caché KV; en FP8 o INT8, alrededor de 9-10 GB; en cuantizaciones de 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB y H100 para servicio concurrente con contexto largo; L40S o RTX 6000 Ada para una sola instancia; RTX 4090 (24 GB) para BF16 en una sola GPU con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con presupuesto de generación contenido, y en RTX 3090/4080 en cuantización de 8 bits.
- Opciones de despliegue: transformers 4.x y 5.x según el autor; text-generation-inference (tag tgi); vLLM y llama.cpp son opciones razonables para Qwen3, aunque no se documentan en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El presupuesto recomendado de 24.576 tokens de generación implica respuestas largas (mediana de 7.172 tokens), lo que condiciona el throughput en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Multilingual-Reasoning-SFT | 8,19 mil millones | no disponible | 6 | Apache 2.0 | J@1 no inglés 65,1%; precisión 66,0% |
| Qwen3-8B (base) | 8,19 mil millones | no disponible | multilingüe amplio | Apache 2.0 | J@1 no inglés 19,6%; precisión 78,1% |
| Variante 4B del mismo autor | no disponible | no disponible | 6 | Apache 2.0 | Replicada a 8B según el autor; incluye etapa de RL |
| Alternativas de razonamiento de ~7-8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Pérdida de precisión: la exactitud de respuesta cae del 78,1% al 66,0% respecto al modelo base; el ajuste prioriza la coherencia de idioma sobre la corrección matemática.
- Bucles de razonamiento: el 18,2% de las respuestas no inglesas no termina, con un pico del 29,3% en árabe y del 20,4% en ruso. El autor atribuye esta tasa a la ausencia de una etapa de RL a 8B.
- Riesgo de alucinación: como todo modelo de razonamiento, puede producir cadenas de pensamiento plausibles con resultados incorrectos; el 34% de las respuestas no inglesas no son correctas.
- Sesgo de idioma: el ajuste se centra en matemáticas; el comportamiento en otras tareas (código, conocimiento general, conversación) no se documenta y puede degradarse respecto al modelo base.
- Cobertura limitada a seis idiomas: no se ha entrenado para otros idiomas; el rendimiento fuera de en, zh, es, fr, ar y ru no está evaluado.
- Contexto: la longitud de contexto del modelo no se especifica en la información proporcionada; el autor solo documenta un presupuesto de generación de 24.576 tokens.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-8B conserva sus propios términos; conviene revisar la licencia del modelo base antes de desplegar.
- Benchmarks no verificados: todas las métricas proceden del model-index del autor y figuran como no verificadas; no hay evaluación independiente.
- Datos de entrenamiento derivados de OpenR1-Math-220k: posibles sesgos y errores del dataset original se propagan al ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-8B-Multilingual-Reasoning-SFT
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-56k
- Dataset original: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código: https://github.com/96kevinli29/multilingual-reasoning-post-training
