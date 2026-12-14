# Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t1

## Resumen

longcot-qwen2.5-0.5b-lora-d1-t1 es un adaptador LoRA de investigación construido sobre Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder. El modelo explora el efecto del ajuste fino con trazas de razonamiento largas (long chain-of-thought) sobre un modelo base muy pequeño, utilizando 8.000 trazas del dataset open-r1/OpenR1-Math-220k. No es un modelo destinado a producción: el propio autor lo describe como "research output, not intended for use beyond studying it".

El resultado principal del experimento es negativo: el ajuste fino con cadenas de razonamiento largas degradó la precisión en matemáticas respecto al modelo base. En MATH-500, el adaptador obtiene un 13,9% frente al rendimiento superior del base, una caída de 17,0 puntos porcentuales. Además, el 39,3% de las respuestas de MATH-500 no terminaron dentro del límite de 16.384 tokens generados, lo que evidencia que el modelo produce trazas excesivamente largas sin mejorar la exactitud.

La relevancia de esta ficha es documental y metodológica: sirve como evidencia de que inyectar cadenas de razonamiento largas en modelos de 0,5B parámetros no garantiza mejoras y puede producir un "suelo de ruido" (noise floor) en el rendimiento. El adaptador tiene rango 64, alpha 128 y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; el adaptador LoRA añade parámetros no especificados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens usados en entrenamiento y evaluación; la ventana nativa del base Qwen2.5-0.5B-Instruct es 32.768 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se usa en bfloat16 sobre el base) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar. El ajuste se realizó mediante LoRA con rango 64, alpha 128 y learning rate 2e-4 durante 4 épocas, con batch global de 8 y longitud máxima de 16.384 tokens. El entrenamiento se ejecutó en una GPU NVIDIA A40 con semilla 1 y el subconjunto de datos 1. El código corresponde al commit 0b52f1cc620cb3f04460de255bddee0827364be6.

Los datos de entrenamiento son 8.000 trazas de open-r1/OpenR1-Math-220k (revisión e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores están en training_ids.csv con sha256 ea0e4391a4ca7324065635fccf1f7223f741bb8c710894120c66b8703aba8446. Las trazas provienen originalmente de DeepSeek-R1 y los problemas de NuminaMath 1.5. No se menciona RLHF ni DPO; el método es supervisión directa sobre cadenas de razonamiento largas. La innovación metodológica es precisamente el estudio del efecto de estas trazas largas sobre un modelo de 0,5B, con pre-registro y código públicos.

## Capacidades

- Generación de texto y razonamiento matemático (entrenado específicamente en trazas de matemáticas).
- Producción de cadenas de razonamiento largas (long chain-of-thought), con tendencia a generar respuestas muy extensas.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la cadena de pensamiento.
- No se documenta visión, audio ni modo thinking explícito más allá de las trazas de razonamiento.
- Hereda las capacidades del base Qwen2.5-0.5B-Instruct, pero el ajuste está orientado exclusivamente a matemáticas.

## Casos de uso

- Estudio académico del efecto de cadenas de razonamiento largas en modelos pequeños: el adaptador permite reproducir el experimento de "noise floor" y analizar por qué las trazas largas degradan la precisión en MATH-500.
- Investigación sobre eficiencia de tokens: sirve para medir cuántas respuestas agotan el límite de 16.384 tokens (39,3% en MATH-500) y estudiar estrategias de parada temprana.
- Reproducibilidad de resultados: con el dataset de generaciones publicado (longcot-noise-floor-generations) se pueden auditar las salidas y comparar con el base.
- Docencia sobre fine-tuning con PEFT: ejemplo práctico de configuración LoRA (rango 64, alpha 128) y de evaluación con temperatura 0,6 y top-p 0,95.
- Análisis de alucinación en matemáticas: las trazas largas permiten estudiar dónde falla el razonamiento en modelos de 0,5B.
- Baseline negativo en comparativas: útil como referencia de lo que no funciona al inyectar long-CoT en modelos pequeños.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,4% | -0,8 [-2,9, +0,8] puntos |
| amc23 | 8 | 2,2% | -7,2 [-11,6, -3,4] puntos |
| math500 | 4 | 13,9% | -17,0 [-19,7, -14,2] puntos |

Evaluación con temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, y hasta 16.384 tokens nuevos. El 39,3% de las respuestas de MATH-500 no finalizaron dentro de ese límite.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 0,5B en bfloat16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA añade una fracción pequeña. En la práctica cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: NVIDIA A40 (usada en entrenamiento), RTX 3060/4060 o superiores para inferencia; H100/A100 no son necesarios.
- Cabe en GPU consumer: sí, en tarjetas con 4-8 GB de VRAM.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para el adaptador.
- Latencia y throughput: no disponibles. La generación de hasta 16.384 tokens puede ser lenta en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d1-t1 | 0,5B + LoRA | 16.384 (uso) | 13,9% | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | superior al adaptador (caída de 17,0 puntos) | Apache-2.0 | Hugging Face |
| Modelos long-CoT de mayor tamaño (p. ej. destilados de DeepSeek-R1) | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparación directa disponible es con el modelo base, que supera al adaptador en todos los benchmarks reportados.

## Limitaciones y advertencias

- El propio autor indica que es un resultado de investigación y no debe usarse más allá de su estudio.
- Degrada la precisión matemática respecto al base: -17,0 puntos en MATH-500, -7,2 en amc23 y -0,8 en aime24.
- El 39,3% de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que indica un problema de longitud y eficiencia.
- Solo soporta inglés según la model card.
- No se documenta soporte de tool calling, agentes ni otras capacidades.
- Riesgo de alucinación en matemáticas: las trazas largas no garantizan corrección.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no es apto para producción por su rendimiento degradado.
- El adaptador requiere cargar el modelo base en la revisión exacta 7ae557604adf67be50417f59c2c2f167def9a775.

## Enlaces

- Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Repositorio de código y pre-registro: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Qwen2.5 Technical Report: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
