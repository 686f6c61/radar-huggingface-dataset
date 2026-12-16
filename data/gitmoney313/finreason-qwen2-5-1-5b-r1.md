# gitmoney313/FinReason-Qwen2.5-1.5B-R1

## Resumen

FinReason-Qwen2.5-1.5B-R1 es un ajuste fino (fine-tuning) de Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario gitmoney313, orientado a razonamiento cuantitativo en finanzas. El modelo emplea un esquema de razonamiento en cadena (chain-of-thought) inspirado en DeepSeek-R1, donde el modelo genera su razonamiento dentro de etiquetas think antes de emitir una respuesta final concisa con cifras exactas. Se entrenó mediante LoRA sobre un dataset propio de 900 problemas verificados con Python, repartidos en 9 dominios de finanzas institucionales.

El modelo tiene 1.5B de parámetros, licencia Apache-2.0 y está orientado a ejecución local en hardware de consumo: el autor lo entrenó en una única GPU NVIDIA RTX 5060 Ti de 16 GB en bfloat16. Su relevancia radica en ofrecer un modelo pequeño y desplegable en local para tareas de cálculo financiero estructurado (tax-loss harvesting, Black-Scholes, impermanent loss, Kelly, DCF), con una mejora sustancial frente al modelo base en el benchmark held-out del autor.

Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y con un benchmark muy reducido (N=18), por lo que debe tratarse como un experimento reproducible más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning LoRA fusionado |
| Parámetros totales | 1.5B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 1.5B de parámetros. Sobre él se aplicó un ajuste fino con LoRA de rango r=16 y alpha=32 sobre todas las proyecciones de atención y MLP, y los adaptadores se fusionaron posteriormente en pesos completos en bfloat16 dentro de safetensors.

El entrenamiento se realizó sobre el dataset gitmoney313/financial-reasoning-cot-r1 (split train, 900 problemas verificados con Python, v2, 9 dominios de finanzas institucionales). Se ejecutaron 2 épocas, 114 pasos de optimizador, con pérdida final de 0.0148 y un tiempo total de 654.2 segundos en una única NVIDIA GeForce RTX 5060 Ti de 16 GB en bfloat16. El modelo aprende a estructurar el razonamiento dentro de etiquetas think antes de dar la respuesta final, siguiendo el patrón de DeepSeek-R1. No se indica en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento adicionales.

## Capacidades

- Generación de texto con razonamiento en cadena (chain-of-thought) dentro de etiquetas think antes de la respuesta final.
- Resolución de problemas cuantitativos de finanzas: cálculo de impermanent loss en pools AMM, valoración con Black-Scholes, criterio de Kelly, DCF, tax-loss harvesting y wash-sale rules.
- Cumplimiento de formato de razonamiento estructurado (el autor reporta 88.9% de cumplimiento del formato think en su benchmark held-out, frente a 27.8% del modelo base).
- Generación de respuestas conversacionales en formato chat (pipeline text-generation, conversational).
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Cálculo de impermanent loss en pools AMM: el modelo puede recibir parámetros de un pool (depósito, precio inicial y final) y devolver el porcentaje y el importe en dólares de IL frente a HODL, con fórmulas y pasos intermedios dentro de las etiquetas think. Es adecuado por su entrenamiento específico en este tipo de problemas verificados con Python.
- Valoración de opciones con Black-Scholes: puede usarse como asistente de cálculo para obtener precio teórico, griegas o comparativas de escenarios, dado que el autor publica un espacio Quant Workbench con un sandbox de Black-Scholes asociado.
- Simulación de DCF y criterio de Kelly: útil para generar borradores de valoración descontada de flujos o tamaños de apuesta óptimos en contextos educativos y de investigación.
- Workbench de tax-loss harvesting y wash-sale: el autor mantiene Harvest Desk, una aplicación local en el navegador para planificación fiscal 2026; el modelo puede servir de motor de razonamiento para explicar reglas y calcular escenarios.
- Investigación y benchmarking de razonamiento financiero: al ser un modelo pequeño y reproducible (entrenado en una sola GPU de consumo en 654 segundos), es útil como línea base para experimentos de fine-tuning con LoRA en dominios cuantitativos.
- Educación y formación en finanzas cuantitativas: puede generar explicaciones paso a paso de conceptos como IL, Kelly o DCF con cálculos intermedios visibles, aprovechando el formato think para mostrar el razonamiento.
- Prototipado local en entornos sin conexión: al ser un modelo de 1.5B en bfloat16 y licencia Apache-2.0, puede desplegarse en estaciones de trabajo locales para pruebas de concepto sin depender de APIs externas.

## Benchmarks y rendimiento

El autor publica un benchmark held-out (test.parquet, N=18, estratificado en los 9 dominios), evaluado programáticamente contra respuestas exactas de Python con tolerancia numérica de ±2.5% y decodificación greedy (do_sample=False):

| Modelo | Cumplimiento de formato think | Precisión numérica held-out |
|---|---:|---:|
| Qwen/Qwen2.5-1.5B-Instruct (base) | 27.8% (5/18) | 5.6% (1/18) |
| FinReason-Qwen2.5-1.5B-R1 | 88.9% (16/18) | 44.4% (8/18) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que el entrenamiento se realizó en una RTX 5060 Ti de 16 GB en bfloat16, lo que da una referencia del orden de magnitud para inferencia con el modelo completo.
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo menciona la RTX 5060 Ti (16 GB) para entrenamiento.
- Cabe en GPU de consumo: sí, según el autor el entrenamiento cupo en una GPU de consumo de 16 GB; no se detallan configuraciones para GPUs de menor VRAM.
- Opciones de despliegue: el ejemplo de la model card usa transformers (AutoModelForCausalLM, AutoTokenizer) con torch_dtype=bfloat16 y device_map="auto". No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinReason-Qwen2.5-1.5B-R1 | 1.5B | No disponible | 44.4% precisión numérica en benchmark propio (N=18); 88.9% formato think | Apache-2.0 | Hugging Face (gitmoney313) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible en esta ficha | 5.6% precisión numérica en el mismo benchmark; 27.8% formato think | Apache-2.0 | Hugging Face (Qwen) |
| Alternativas de razonamiento financiero de ~1.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de razonamiento financiero del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Benchmark muy reducido: el held-out tiene solo N=18 problemas, por lo que las cifras de precisión (44.4%) tienen alta varianza y no son extrapolables a un uso general.
- Precisión numérica moderada: incluso en el benchmark propio, el modelo solo acierta el 44.4% de los problemas, lo que implica que más de la mitad de las respuestas numéricas fallan en el conjunto de prueba.
- Idioma: solo inglés; no hay soporte documentado para castellano ni otros idiomas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinación: presente, como en cualquier modelo de 1.5B; el formato think no garantiza que los cálculos intermedios sean correctos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara que el modelo es solo para investigación, benchmarking y modelado educativo en finanzas cuantitativas, y que las salidas no constituyen asesoramiento financiero, legal ni fiscal.
- Caveat de producción: modelo de nicho con 0 descargas y 0 likes, entrenado en una sola GPU de consumo durante 654 segundos y 114 pasos; no hay evidencia de validación externa ni de robustez en dominios fuera de los 9 entrenados.
- Longitud de contexto no documentada: no se especifica la ventana de contexto efectiva del modelo tras el ajuste.
- Formato de razonamiento: el modelo espera etiquetas think en el prompt de sistema para funcionar según lo entrenado; fuera de ese formato el rendimiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitmoney313/FinReason-Qwen2.5-1.5B-R1
- Dataset de entrenamiento: https://huggingface.co/datasets/gitmoney313/financial-reasoning-cot-r1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Aplicación Harvest Desk: https://huggingface.co/spaces/gitmoney313/harvest-desk
- Aplicación Quant Workbench: https://huggingface.co/spaces/gitmoney313/quant-workbench
