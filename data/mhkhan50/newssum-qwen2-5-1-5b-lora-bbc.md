# MHkhan50/newssum-qwen2.5-1.5b-lora-bbc

## Resumen

NewsSum V2 es un adaptador LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Muzammal Hussain (MHkhan50) para la summarización de noticias en inglés. Forma parte del estudio NewsSum-Bench, una comparación sin fuga de datos entre líneas base extractivas, transformers ajustados y un modelo de lenguaje pequeño. El checkpoint publicado corresponde a la semilla 0 del estudio y está entrenado sobre el conjunto BBC News Summary.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1.500 millones de parámetros con una ventana de contexto de 32.768 tokens. El adaptador LoRA (rango 16, alpha 32) se aplica sobre todas las capas lineales y añade un coste mínimo de almacenamiento: el repositorio completo ocupa 0,1 GB. La relevancia de esta ficha es doble: por un lado, documenta un caso de ajuste fino eficiente sobre hardware consumer (una T4); por otro, el paper asociado cuestiona la utilidad del ajuste fino cuando la referencia es extractiva, ya que un TextRank sin entrenamiento supera al modelo ajustado en ROUGE-Lsum.

El modelo aprende a seleccionar y copiar frases en el estilo de la BBC, no a generar resúmenes abstractivos cortos, porque el 94,8 % de las referencias del dataset son oraciones literales del artículo. Es adecuado para investigación sobre summarización extractiva y para reproducir el estudio, no como summarizador genérico de noticias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parámetros totales | 1.500 millones (modelo base) + adaptador LoRA de rango 16 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones estándar de Qwen2.5: GGUF, AWQ, GPTQ) |
| Idiomas soportados | Inglés (etiqueta `en`; el base Qwen2.5 es multilingüe, pero el ajuste es solo en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador LoRA se monta sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, RoPE y normalización RMSNorm. El adaptador tiene rango 16, alpha 32, dropout 0,05 y se aplica a todas las capas lineales. Se entrenó durante 3 épocas con AdamW (learning rate 2e-4, batch efectivo 16) en fp16 sobre una NVIDIA T4, con un tiempo aproximado de 70 minutos. La pérdida se calcula únicamente sobre los tokens del resumen.

Los datos proceden del dataset BBC News Summary (artículos de 2004 y 2005, cinco temáticas, un resumen por artículo). Se eliminaron 154 artículos casi duplicados de los 2.225 originales y se fijó un split 70/15/15 estratificado por temática: 1.449 de entrenamiento, 311 de validación y 311 de test. Los titulares se eliminaron de la entrada. El prompt de entrenamiento pide un resumen de aproximadamente 0,455 × la longitud del artículo en palabras, con instrucción de escribir frases completas y conservar hechos, nombres y cifras. No se aplicó RLHF ni DPO; el ajuste es supervisado sobre el formato conversacional del modelo base.

## Capacidades

- Generación de resúmenes extractivos de noticias en inglés, con selección y copia de frases en estilo BBC.
- Control de longitud mediante el presupuesto de palabras indicado en el prompt (≈0,455 × longitud del artículo).
- Formato conversacional: usa la plantilla de chat de Qwen2.5 con rol `user`.
- Generación determinista recomendada (`do_sample=False`) para summarización reproducible.
- Herencia de las capacidades del base Qwen2.5-1.5B-Instruct: generación de texto, razonamiento básico, matemáticas elementales y código, aunque el ajuste no las refuerza.
- Soporte de tool calling y function calling heredado del base, no evaluado tras el ajuste.
- Capacidades multilingües del base teóricamente presentes, pero el adaptador está especializado en inglés.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre summarización extractiva: reproducir el estudio NewsSum-Bench y comparar el modelo ajustado con líneas base como TextRank y transformers fine-tuned sobre el mismo split publicado.
- Generación de resúmenes de noticias al estilo BBC: para artículos de temática y registro similares a los de 2004-2005, el modelo produce resúmenes con la longitud y el estilo esperados.
- Evaluación de métricas de summarización: sirve como punto de referencia para medir ROUGE y BERTScore y para estudiar la correlación entre métricas automáticas y calidad real.
- Estudio de fidelidad factual: el paper documenta que la tasa de cifras inventadas baja del 7,8 % en zero-shot al 0,8 % tras el ajuste, lo que permite analizar el efecto del fine-tuning en la alucinación numérica.
- Docencia y formación: ejemplo compacto y reproducible de ajuste LoRA sobre una GPU consumer (T4) con un dataset público y código disponible.
- Prototipado de pipelines de resumen por selección de frases: útil cuando se quiere imitar un estilo editorial extractivo concreto antes de invertir en un modelo mayor.
- Baseline en comparaciones de modelos pequeños: punto de partida para evaluar si un LLM de 1,5B ajustado supera a métodos clásicos en un dominio concreto.

## Benchmarks y rendimiento

Resultados sobre los 311 artículos de test del split del estudio (checkpoint de la semilla 0):

| Métrica | Valor |
|---|---|
| ROUGE-1 | 66,7 |
| ROUGE-2 | 54,6 |
| ROUGE-L | 41,8 |
| ROUGE-Lsum | 65,5 |
| BERTScore | 48,6 |
| Palabras por resumen | 161 |

Comparación documentada en la model card:

| Configuración | ROUGE-Lsum | Tasa de cifras inventadas |
|---|---|---|
| Este modelo (fine-tuned, semilla 0) | 65,5 | 0,8 % |
| Mismo modelo en zero-shot | 38,3 | 7,8 % |
| TextRank con longitud ajustada (sin entrenamiento) | 82,9 | No disponible |

La media de ROUGE-Lsum en tres semillas es 64,9 ± 0,5. No se realizó evaluación humana.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3-4 GB en fp16 para el modelo base de 1,5B; unos 1-2 GB en cuantización de 4 bits (GGUF Q4). El adaptador LoRA añade un coste despreciable.
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), RTX 3060/4060 o superiores para inferencia; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, en cualquier GPU con 6 GB o más de VRAM en fp16, y en 4 GB o menos con cuantización.
- Opciones de despliegue: transformers + peft (flujo oficial de la model card), llama.cpp u Ollama tras fusionar el adaptador y convertir a GGUF, vLLM y TGI tras fusionar los pesos.
- Latencia y throughput: no disponibles de forma publicada; el entrenamiento completo de 3 épocas tardó unos 70 minutos en una T4.
- Almacenamiento: 0,1 GB para el adaptador; el modelo base requiere aparte su propio espacio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NewsSum V2 (este) | 1,5B + LoRA | 32.768 | Summarización extractiva BBC | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | Instrucción general | Apache 2.0 | Hugging Face |
| TextRank (línea base del paper) | No aplica | No aplica | Summarización extractiva sin entrenamiento | No aplica | Código en el repositorio |
| Transformers fine-tuned del estudio | No disponible | No disponible | Summarización extractiva | No disponible | Resultados en el paper |

El dato clave de la comparativa es que el TextRank con longitud ajustada alcanza 82,9 ROUGE-Lsum frente a los 65,5 de este modelo, lo que sugiere que en referencias extractivas los métodos clásicos siguen siendo competitivos.

## Limitaciones y advertencias

- Entrenado sobre unos 1.450 artículos de la BBC de 2004 y 2005: el estilo y las temáticas son estrechos y puede degradarse fuera de ese registro.
- Las métricas son ROUGE y BERTScore contra una única referencia extractiva por artículo; no miden precisión factual y no hubo evaluación humana.
- El modelo aprende a copiar frases, no a resumir de forma abstractiva; puede producir resúmenes largos y redundantes si se le pide síntesis.
- Riesgo de alucinación numérica reducido pero no eliminado (0,8 % de cifras inventadas en test).
- Los artículos de la BBC están protegidos por copyright; el modelo se declara para investigación y educación, lo que limita el uso comercial aunque la licencia del adaptador sea Apache 2.0.
- El adaptador solo funciona junto con el modelo base Qwen2.5-1.5B-Instruct; no es un modelo autónomo.
- El soporte multilingüe del base no se ha validado tras el ajuste; el uso previsto es en inglés.
- Sin datos publicados de latencia, throughput ni comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/newssum-qwen2.5-1.5b-lora-bbc
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del estudio: https://github.com/MHKhan50/NewsSum-Bench
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24136873
- Software y notebooks (Zenodo): https://doi.org/10.5281/zenodo.24046039
- Dataset BBC News Summary: https://www.kaggle.com/datasets/pariza/bbc-news-summary
- Split del estudio: https://github.com/MHKhan50/NewsSum-Bench/blob/main/results/splits.csv
