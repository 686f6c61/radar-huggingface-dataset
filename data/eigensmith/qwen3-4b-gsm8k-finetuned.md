# eigensmith/Qwen3-4B-GSM8K-finetuned

## Resumen

`eigensmith/Qwen3-4B-GSM8K-finetuned` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3-4B-Base`, publicado por el usuario eigensmith el 30 de diciembre de 2026. El modelo se ha entrenado específicamente sobre el conjunto de datos `openai/gsm8k` para mejorar el razonamiento aritmético de problemas planteados en lenguaje natural. Es un experimento acotado: LoRA de rango 16 fusionado en los pesos, 2 épocas, tasa de aprendizaje 1e-4, longitud máxima de 512 tokens y semilla 0, sin cuantización posterior.

El interés práctico del modelo reside en que sirve como referencia reproducible para medir cuánto puede ganar un modelo de 4.000 millones de parámetros en razonamiento matemático con un ajuste fino mínimo, y qué coste paga en capacidades generales (ARC, PIQA, perplejidad en WikiText-2). Los resultados publicados por el autor muestran un 82,5 % en GSM8K estricto y un 83,2 % en flexible evaluados con `lm_eval` 0.4.13.

Su relevancia es limitada como modelo de producción: el repositorio tiene 0 descargas, 1 like y fue actualizado en la misma sesión de creación. Se trata, por tanto, de un artefacto de investigación reproducible más que de un modelo desplegable en producto. La arquitectura subyacente es la de Qwen3-4B-Base (transformer denso de 4.022.468.096 parámetros), con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B-Base; sin detalle adicional en la model card) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max length 512 |
| Tipos de cuantizacion | No disponible (el autor indica "Not quantized"; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,1 GB; 8,04 GB calculado por el autor a partir de los bits) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Base`, un transformer denso de 4.022.468.096 parámetros. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 16, posteriormente fusionado en los pesos (merged), durante 2 épocas, con tasa de aprendizaje 1e-4, longitud máxima de 512 tokens y semilla 0. El conjunto de entrenamiento es `openai/gsm8k`. No se menciona en la model card el uso de RLHF, DPO ni ninguna innovación arquitectónica propia; el modelo no introduce cambios estructurales respecto al base.

La model card documenta que la calibración de GSM8K (y el entrenamiento de NanoQuant sobre ese conjunto) utiliza la partición de entrenamiento de GSM8K con el formato de las preguntas de test. El autor advierte además que la mayoría de configuraciones se ejecutaron con una sola semilla y que repetir una configuración con otra semilla movió GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos. Los logs del experimento están en la carpeta `logs/` del repositorio, y el código en el repositorio `eigensmith/bits-vs-brains` (el autor indica que puede no estar publicado todavía).

## Capacidades

- Generación de texto autoregresiva en inglés a partir de un modelo base de 4.000 millones de parámetros.
- Razonamiento matemático de problemas planteados en lenguaje natural, reforzado mediante ajuste fino sobre GSM8K.
- Resolución de preguntas de opción múltiple de conocimiento general y sentido común, evaluadas en ARC-easy, ARC-challenge y PIQA.
- Capacidad multilingüe: no disponible; el tag de idioma del repositorio es únicamente `en`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think) o visión/audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de referencia de ajuste fino: el modelo sirve como punto de comparación reproducible para medir cuánto mejora GSM8K un ajuste LoRA de rango 16 sobre Qwen3-4B-Base con 2 épocas y semilla 0, útil en experimentos de destilación o de cuantización.
- Resolución de problemas aritméticos de nivel escolar en inglés: con un 82,5 % estricto en GSM8K, puede emplearse en entornos de evaluación educativa o en la generación de explicaciones paso a paso para problemas de primaria.
- Generación de conjuntos de datos sintéticos matemáticos: un modelo ajustado en GSM8K puede producir soluciones candidatas para filtrar y ampliar corpus de entrenamiento de modelos mayores.
- Estudio del coste del ajuste especializado: comparando sus resultados en ARC-easy (78,2 %), ARC-challenge (54,8 %) y PIQA (78,3 %) frente al base, permite analizar cuánto olvido catastrófico introduce un ajuste específico en razonamiento matemático.
- Prototipos de asistentes de cálculo en inglés: integrable mediante `transformers` con `torch_dtype="bfloat16"` y `device_map="auto"` para pruebas de concepto en portátiles o estaciones con GPU consumer.
- Verificación de pipelines de evaluación: el modelo y los logs permiten reproducir una evaluación con `lm_eval` 0.4.13 (GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos; precisión normalizada sobre opciones) y validar la propia infraestructura de evaluación.

## Benchmarks y rendimiento

Los resultados publicados en la model card, evaluados con `lm_eval` 0.4.13, son los siguientes:

| Medida | Valor |
|---|---|
| GSM8K, estricto | 82,5 % |
| GSM8K, flexible | 83,2 % |
| ARC-easy | 78,2 % |
| ARC-challenge | 54,8 % |
| PIQA | 78,3 % |
| Perplejidad en WikiText-2 (menor es mejor) | 7,95 |
| Tamano en GB (calculado a partir de los bits) | 8,04 |

Condiciones de evaluación declaradas por el autor: GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos; precisión normalizada sobre las opciones. La perplejidad se calcula sobre la partición de test de WikiText-2 en ventanas de 2048 tokens. No se publican resultados comparativos frente a otros modelos en la información disponible. El autor advierte de que la mayoría de configuraciones se ejecutaron con una única semilla y que el cambio de semilla movió GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos, por lo que las cifras deben interpretarse con ese margen de variabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: el repositorio ocupa 8,1 GB en safetensors (8,04 GB según el recuento de bits del autor), por lo que se necesita aproximadamente esa cifra más la memoria de activaciones y de la caché KV; con 16 GB de VRAM hay margen razonable para contextos moderados.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX A6000 para servicio en producción; RTX 4090 (24 GB) para inferencia en bfloat16 con cierta holgura.
- GPU consumer: cabe en RTX 4090 (24 GB) y en GPUs de 16 GB en bfloat16 para contextos pequeños; en GPUs de 12 GB o menos sería necesario cuantizar, y no hay versiones cuantizadas publicadas.
- Opciones de despliegue: `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer`), previsiblemente vLLM y TGI por compatibilidad con safetensors de Qwen3, y llama.cpp/Ollama solo si se convierte a GGUF, conversión que no está publicada.
- Latencia y throughput estimados: no disponible en la información proporcionada; no se publican mediciones de velocidad.

## Comparativa con modelos similares

No hay datos comparativos publicados en la información disponible. La comparación más directa cualitativa es con su modelo base y con otras variantes de 4.000 millones de parámetros:

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigensmith/Qwen3-4B-GSM8K-finetuned | 4.022.468.096 | No disponible (entrenamiento con 512 tokens) | 82,5 % (estricto) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base (modelo base) | No disponible en la informacion proporcionada | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face |
| Otras variantes de Qwen3-4B | No disponible en la informacion proporcionada | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Variabilidad estadística: la mayoría de configuraciones se ejecutaron con una sola semilla; cambiar de semilla movió GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos. Las cifras publicadas no deben tratarse como estables en el tercer decimal.
- Trazabilidad de la evaluación: el autor indica que no se guardaron las respuestas por pregunta, por lo que comprobar una puntuación exige volver a ejecutar la evaluación.
- Posible contaminación: la calibración de GSM8K (y el entrenamiento de NanoQuant sobre ese conjunto) emplea la partición de entrenamiento de GSM8K con el formato de las preguntas de test; conviene tenerlo en cuenta al interpretar comparaciones con otros modelos.
- Idioma: solo inglés; no hay evidencia de capacidades multilingües.
- Especialización estrecha: es un ajuste sobre GSM8K sin datos de instrucciones generales; no se documentan capacidades de tool calling, agentes ni diálogo multi-turno.
- Contexto: no se documenta la longitud de contexto del modelo base en el repositorio, y el entrenamiento usó 512 tokens; no asumir ventanas largas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, pero no hay garantías de calidad ni soporte del modelo.
- Madurez: 0 descargas, 1 like, actualizado en la misma sesión de creación; el código del experimento puede no estar publicado todavía. No es un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/eigensmith/Qwen3-4B-GSM8K-finetuned
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Repositorio de código del experimento: https://github.com/eigensmith/bits-vs-brains (el autor advierte de que puede no estar publicado todavía)
- Logs: carpeta `logs/` del repositorio anterior
