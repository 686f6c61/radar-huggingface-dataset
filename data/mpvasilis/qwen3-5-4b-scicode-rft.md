# mpvasilis/qwen3.5-4b-scicode-rft

## Resumen

El modelo `mpvasilis/qwen3.5-4b-scicode-rft` es un adaptador LoRA publicado por el usuario mpvasilis sobre el modelo base Qwen/Qwen3.5-4B de Alibaba. Se trata de un ajuste fino supervisado (SFT) mediante rejection sampling y self-distillation: el modelo base generó 8 respuestas por cada una de las 454 tareas de código científico, estas se evaluaron ejecutando los tests, y el adaptador se entrenó únicamente con el conjunto de respuestas correctas más cortas (580 ejemplos). No es un modelo independiente, sino un adaptador PEFT que debe combinarse con el modelo base para su uso.

El propósito declarado del checkpoint es servir como referencia supervisada dentro de un estudio controlado de recetas de post-entrenamiento sobre un modelo de 4B parámetros. El mismo conjunto de tareas, el mismo evaluador y la misma evaluación se emplearon después en un ajuste con RL on-policy publicado como `mpvasilis/qwen3.5-4b-scicode-grpo`. La comparación entre ambos aísla el efecto de la señal de entrenamiento: el adaptador RFT reduce la longitud de las respuestas en un 36% en SciCode manteniendo la precisión, aumenta la consistencia entre muestras, pero degrada el seguimiento de instrucciones (IFBench cae 4,9 puntos).

El adaptador es relevante para investigadores que necesitan una línea base SFT reproducible al testear métodos que afirman evitar el olvido catastrófico, o para escenarios donde priman respuestas cortas sobre cobertura amplia. Su tamaño es reducido (0,2 GB en el repositorio), lo que facilita su distribución y despliegue junto al modelo base. La información disponible sobre el modelo base Qwen3.5-4B en esta ficha es limitada: solo se conoce lo que el adaptador declara explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; rank 32, alpha 64, dropout 0.05, aplicado a las 200 capas lineales grandes |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (las evaluaciones IFBench se hicieron a 32.768 y 65.536 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de su ecosistema) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros (la model card no detalla la arquitectura interna del base). El ajuste es un LoRA de rango 32 y alpha 64 con dropout 0.05, aplicado a las 200 capas lineales grandes del modelo. El entrenamiento usó un learning rate de 1e-4, 2 épocas, 74 pasos y 15 minutos en una A100 de 80 GB.

El proceso de generación de datos es rejection sampling con self-distillation: para cada una de las 454 tareas de entrenamiento, el modelo base muestreó 8 respuestas. De ellas, 270 tareas se resolvieron algunas veces, 87 siempre y 97 nunca (pass@1 del 49,6%). Para cada tarea resuelta se conservaron las respuestas correctas más cortas, resultando en 580 ejemplos con una media de 1.702 tokens frente a 3.016 tokens de todas las respuestas correctas. No se menciona RLHF ni DPO; es SFT puro sobre datos auto-generados y filtrados por ejecución de tests. La evaluación se realizó sobre el modelo fusionado (merged) servido con vLLM, con temperatura 1.0, top-p 0.95, top-k 20 y presence penalty 1.5.

## Capacidades

- Generación de código para computación científica: el adaptador está especializado en tareas SciCode, con sub-pasos de resolución de problemas científicos.
- Razonamiento de varios pasos: las tareas SciCode requieren descomposición en sub-pasos.
- Respuestas concisas: el entrenamiento con las respuestas correctas más cortas reduce la longitud media de las respuestas en un 36% en SciCode (de 8.982 a 5.716 tokens) y de 2.132 a 1.175 tokens en tareas de desarrollo.
- Mayor consistencia entre muestras: la proporción de tareas de desarrollo resueltas en las 8 muestras sube del 17,0% al 26,4%.
- Generación de texto en inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Línea base SFT en investigación de post-entrenamiento: sirve como referencia supervisada para comparar contra métodos RL (como el adaptador GRPO del mismo autor) y medir el efecto de la señal de entrenamiento sobre longitud, consistencia y olvido.
- Generación de código científico con respuestas compactas: en pipelines donde el coste por token importa, el adaptador produce soluciones un 36% más cortas en SciCode manteniendo precisión comparable.
- Evaluación de olvido catastrófico: al mostrar una caída de 4,9 puntos en IFBench, es útil para estudiar qué se pierde al hacer SFT agresivo sobre datos auto-generados.
- Experimentos de self-distillation: el pipeline de rejection sampling sobre 454 tareas con ejecución de tests es replicable y sirve de plantilla para otros dominios.
- Fine-tuning de subdominios sobre modelos de 4B: el adaptador demuestra que 15 minutos en una A100 bastan para especializar un modelo de 4B en un dominio acotado.
- Despliegue con vLLM en entornos con recursos limitados: al ser un LoRA de 0,2 GB, se puede cargar junto al base y servirse con los ajustes de muestreo recomendados.

## Benchmarks y rendimiento

Resultados en %, media de tres semillas; intervalos del 95% por bootstrap sobre los ítems de test.

| Métrica | Qwen3.5-4B | Este adaptador | Diferencia |
|---|---|---|---|
| SciCode sub-steps | 17,5 | 16,6 | -0,9 (-3,5 a +1,4) |
| SciCode tokens por respuesta | 8.982 | 5.716 | -36% |
| IFBench, 32.768 tokens | 57,7 | 52,8 | -4,9 (-7,8 a -1,9) |
| IFBench, 65.536 tokens | 59,7 | 56,6 | -3,1 (-6,0 a -0,2) |
| Dev tasks, pass@1 (53 tareas) | 53,1 | 51,7 | No disponible |
| Dev tasks, resueltas al menos una vez en 8 | 79,2 | 73,6 | No disponible |
| Dev tasks, resueltas siempre | 17,0 | 26,4 | No disponible |
| Dev tasks, tokens por respuesta | 2.132 | 1.175 | No disponible |

Las tareas de desarrollo son 53 tareas de código reservadas. La model card advierte que el adaptador GRPO reporta puntuaciones de desarrollo sobre 89 tareas (estas 53 más 36 sintéticas nuevas), por lo que sus cifras no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa 0,2 GB y debe sumarse a la del modelo base Qwen3.5-4B (típicamente entre 8 y 10 GB en fp16 para 4B parámetros).
- GPU recomendadas: el entrenamiento se realizó en una A100 de 80 GB; para inferencia basta una GPU con al menos 8-10 GB en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y superiores, aunque la model card no lo confirma.
- Opciones de despliegue: vLLM (usado para las evaluaciones reportadas), transformers con PEFT para cargar el adaptador.
- Latencia y throughput: no disponibles. El entrenamiento del adaptador requirió 15 minutos en una A100 80 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SciCode sub-steps | IFBench 32k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B | No disponible | 17,5 | 57,7 | Apache-2.0 | Hugging Face |
| Este adaptador (RFT) | 4B + LoRA | No disponible | 16,6 | 52,8 | Apache-2.0 | Hugging Face |
| qwen3.5-4b-scicode-grpo | 4B + LoRA | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

El adaptador GRPO del mismo autor se entrena con las mismas tareas y evaluador, pero la model card no reporta SciCode ni IFBench en la información disponible; solo se sabe que no muestra la pérdida de IFBench que sí presenta el RFT. No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Degradación del seguimiento de instrucciones: IFBench cae 4,9 puntos a 32.768 tokens y 3,1 puntos a 65.536 tokens, con intervalos que excluyen el cero.
- Menor cobertura en tareas de desarrollo: pass@1 baja de 53,1 a 51,7 y la proporción de tareas resueltas al menos una vez en 8 cae de 79,2% a 73,6%.
- Solo inglés: el adaptador está entrenado y evaluado únicamente en inglés.
- Dominio estrecho: especializado en SciCode; su comportamiento fuera de tareas de código científico no está documentado.
- Requiere el modelo base: no es un modelo autónomo; debe cargarse con PEFT sobre Qwen/Qwen3.5-4B.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser SFT sobre datos auto-generados, hereda los sesgos y errores del base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Uso comercial: permitido por la licencia Apache-2.0, sujeta a los términos del modelo base.
- Las cifras de desarrollo no son comparables con las del adaptador GRPO por diferencias en el conjunto de tareas (53 frente a 89).

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/mpvasilis/qwen3.5-4b-scicode-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador GRPO del mismo autor: https://huggingface.co/mpvasilis/qwen3.5-4b-scicode-grpo
