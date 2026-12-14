# Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t1

## Resumen

longcot-qwen2.5-0.5b-full-d1-t1 es un ajuste fino completo (full fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como artefacto de investigación. El experimento entrena el modelo sobre 8.000 trazas de razonamiento largo extraídas de OpenR1-Math-220k, con el objetivo declarado de estudiar el efecto del entrenamiento en cadenas de pensamiento extensas sobre un modelo pequeño. La model card es explícita: se trata de una salida de investigación y no está pensada para uso más allá de su estudio.

El resultado principal del experimento es negativo. Lejos de mejorar, el ajuste con trazas largas degrada de forma severa la precisión en matemáticas respecto al modelo base: 14,8 % en MATH-500 (16,1 puntos por debajo del base), 4,7 % en AMC23 y 0,0 % en AIME24. Además, el 28,2 % de las respuestas de MATH-500 no terminan dentro del límite de 16.384 tokens generados, lo que indica que el modelo aprende a producir razonamientos muy largos sin converger a una respuesta correcta.

Por su tamaño (494 millones de parámetros) y su naturaleza experimental, el interés del modelo es fundamentalmente metodológico: sirve como evidencia de que el entrenamiento en trazas de razonamiento largas no transfiere capacidad automáticamente a modelos pequeños y puede incluso degradar el rendimiento. No es un modelo recomendable para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el entrenamiento usó longitud máxima de 16.384 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantización estándar vía herramientas externas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494 millones de parámetros con atención causal estándar y mecanismos propios de la familia Qwen2 (RoPE, normalización RMSNorm, activación SwiGLU). No incorpora mezcla de expertos ni arquitecturas híbridas. El ajuste se realizó mediante full fine-tuning sobre la revisión `7ae557604adf67be50417f59c2c2f167def9a775` del modelo base.

El entrenamiento usó 8.000 trazas de `open-r1/OpenR1-Math-220k` (revisión `e4e141ec9dea9f8326f4d347be56105859b2bd68`), con learning rate 5e-5, 4 épocas, batch global de 8, longitud máxima de 16.384 tokens, semilla 1 y subconjunto de datos 1. Se ejecutó en una GPU NVIDIA A40 y el commit de código es `5a3df351c9352944885e87fe9130034b7c482b61`. No se menciona RLHF ni DPO; el procedimiento es supervisión directa sobre trazas generadas por DeepSeek-R1. La evaluación se realizó con temperatura 0,6, top-p 0,95, sin top-k ni penalización por repetición (a diferencia de la configuración por defecto del modelo base), permitiendo hasta 16.384 tokens nuevos.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con cadenas de pensamiento largas: el modelo produce trazas extensas, aunque según la evaluación del autor la precisión final es inferior a la del base.
- Generación de código y matemáticas básicas a nivel de modelo pequeño (capacidad limitada por los 494 millones de parámetros).
- Soporte de plantilla de chat de Qwen2.5 (roles system/user/assistant).
- Capacidades multilingües: la model card solo declara inglés; no se garantiza rendimiento en otros idiomas.
- No se documenta soporte específico de tool calling, function calling ni comportamiento agéntico multi-paso.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Estudio académico del efecto del entrenamiento en cadenas de pensamiento largas: el modelo sirve como punto de comparación controlado frente a su base para medir cómo cambia la distribución de longitudes de respuesta y la tasa de terminación.
- Reproducción de experimentos de ajuste fino: el repositorio incluye identificadores de entrenamiento (`training_ids.csv`), semilla, hiperparámetros y commit, lo que permite replicar el pipeline en una A40 o GPU equivalente.
- Análisis de fallos en razonamiento matemático: las generaciones publicadas en `Bartu0nder/longcot-noise-floor-generations` permiten estudiar por qué el modelo no converge (28,2 % de respuestas sin terminar en MATH-500).
- Docencia sobre ajuste fino de LLM: ejemplo práctico de full fine-tuning sobre un modelo de 0,5B con presupuesto de hardware modesto.
- Investigación sobre "noise floor" en entrenamiento: el paper asociado (DOI 10.5281/zenodo.25069535) analiza el fenómeno de que el entrenamiento con trazas largas puede actuar como ruido para modelos pequeños.
- Pruebas de infraestructura de inferencia: modelo ligero para validar pipelines de transformers, TGI o endpoints compatibles antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95 %] |
|---|---|---|---|
| AIME24 | 8 | 0,0 % | -1,2 [-3,3, +0,0] puntos |
| AMC23 | 8 | 4,7 % | -4,7 [-8,4, -1,2] puntos |
| MATH-500 | 4 | 14,8 % | -16,1 [-18,7, -13,4] puntos |

Muestreo con temperatura 0,6 y top-p 0,95, hasta 16.384 tokens nuevos. El 28,2 % de las respuestas de MATH-500 no finalizaron dentro de ese límite. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (494 M de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica cabe en GPUs con 4-8 GB.
- En cuantización de 8 bits: entorno a 0,5 GB de pesos; en 4 bits, alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para pruebas puntuales. El entrenamiento se realizó en una NVIDIA A40.
- Cabe holgadamente en GPU consumer; incluso en iGPU o CPU con llama.cpp es viable para inferencia no interactiva.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; al ser safetensors, requiere conversión para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El límite de 16.384 tokens nuevos implica generaciones potencialmente muy lentas en modelos pequeños, especialmente si no terminan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d1-t1 | 494 M | no disponible | 14,8 % | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 tokens (según ficha de Qwen) | ~30,9 % (implícito: 14,8 % + 16,1 puntos) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 tokens | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | 32.768 tokens (aprox.) | no disponible en esta ficha | MIT | Hugging Face |

La comparación más relevante es contra el propio modelo base: el ajuste con trazas largas reduce la precisión en MATH-500 en 16,1 puntos y en AMC23 en 4,7 puntos, sin ganancias documentadas en otras métricas. Frente a destilados de razonamiento de tamaño similar (DeepSeek-R1-Distill), el modelo no aporta ventajas y sí una degradación medible.

## Limitaciones y advertencias

- El propio autor declara que es una salida de investigación no destinada a uso más allá de su estudio; no debe desplegarse en producción.
- Degradación severa del rendimiento matemático frente al modelo base: -16,1 puntos en MATH-500, -4,7 en AMC23 y -1,2 en AIME24.
- Alta tasa de respuestas truncadas: 28,2 % de las generaciones de MATH-500 no terminan en 16.384 tokens, lo que provoca latencia elevada y respuestas incompletas.
- Riesgo de alucinación y de cadenas de razonamiento plausibles pero incorrectas, agravado por el entrenamiento sobre trazas largas sin verificación de corrección final.
- Solo se declara inglés; no hay garantía de comportamiento en castellano u otros idiomas.
- Contexto efectivo no documentado; aunque el entrenamiento usó longitudes de hasta 16.384 tokens, no se especifica la ventana nativa del modelo resultante.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero los datos de entrenamiento provienen de OpenR1-Math-220k (NuminaMath 1.5 y trazas de DeepSeek-R1, MIT); conviene revisar las condiciones de las fuentes antes de cualquier uso derivado.
- Sin datos publicados de sesgos, toxicidad o evaluaciones de seguridad.
- Descargas muy bajas (110) y sin likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d1-t1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Repositorio de código y paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Qwen2.5 Technical Report: https://arxiv.org/abs/2412.15115
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
