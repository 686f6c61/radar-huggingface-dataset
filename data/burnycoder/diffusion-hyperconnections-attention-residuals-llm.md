# BurnyCoder/diffusion-hyperconnections-attention-residuals-llm

## Resumen

`BurnyCoder/diffusion-hyperconnections-attention-residuals-llm` es un repositorio de investigación publicado por Libor "Burny" Burian (Hypercurious Lab) que agrupa una familia de modelos de lenguaje de escala diminuta (6,10–6,55 M de parámetros) destinados a estudiar el efecto de distintas arquitecturas residuales en tres objetivos de entrenamiento: difusión enmascarada completa, difusión por bloques y predicción causal del siguiente token. No es un modelo listo para producción, sino un banco de experimentos reproducible con pesos en formato safetensors y seguimiento público del progreso de entrenamiento.

El interés técnico reside en la comparación controlada de cinco diseños residuales: residual estándar, hyper-connections con restricción de variedad (mHC), Block Attention Residuals (AttnRes), su suma directa (híbrido directo) y Multi-Stream Attention Residuals (MSAR). Todos los ejemplos de entrenamiento provienen de TinyStories (`karpathy/tinystories-gpt4-clean`) y FineWeb-Edu se reserva únicamente para evaluación.

En el momento de la última actualización (20 de diciembre de 2026) el estudio está incompleto: 21 de 45 ejecuciones entrenadas, 344.064 de 737.280 actualizaciones guardadas (46,67%) y 0 de 45 evaluaciones held-out finalizadas. Los resultados disponibles son preliminares y se refieren solo a pérdida de validación en un subconjunto de semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con variantes de conexiones residuales (estándar, AttnRes, MSAR, mHC, híbrido directo); objetivos de difusión enmascarada, difusión por bloques y autorregresión |
| Parametros totales | 6.099.648 (estándar) a 6.547.464 (híbrido directo) según diseño residual |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,7 GB |
| Datasets de entrenamiento | `karpathy/tinystories-gpt4-clean` (entrenamiento); `HuggingFaceFW/fineweb-edu` (solo evaluación) |
| Estado del estudio | 21/45 ejecuciones entrenadas, 46,67% de actualizaciones guardadas, 0/45 evaluaciones held-out completadas |

## Arquitectura y entrenamiento

La familia compara cinco variantes de camino residual sobre el mismo esqueleto transformer: residual estándar (6.099.648 parámetros, línea base), AttnRes (+4.800 parámetros, +0,08%), MSAR (+199.027, +3,26%), mHC (+443.016, +7,26%) y el híbrido directo (+447.816, +7,34%). El autor advierte explícitamente de que el híbrido tiene más parámetros que la línea base, por lo que una mejora podría reflejar capacidad adicional y no solo un mejor uso de la misma. Cada diseño se entrena con los tres objetivos (difusión enmascarada, difusión por bloques y autorregresión) y con tres semillas independientes, generando pesos propios en cada ejecución.

El entrenamiento se realiza en GPU local con un coste declarado de 14,47 horas activas en las ejecuciones completadas, 0,767 kWh de consumo energético y sin alquiler de nube. La última ejecución completada (T21, difusión por bloques, híbrido directo, semilla 29) alcanzó una pérdida de validación de 1,81678 y una precisión de token del 55,66% en 94,1 minutos activos, con un pico de asignación de tensores de 2,16 GiB y 2,53 GiB de RAM de proceso. Quedan aproximadamente 16,4 horas activas de entrenamiento y una asignación separada de 45,0 horas para la evaluación held-out.

## Capacidades

- Generación de texto a escala de juguete (modelos de ~6 M de parámetros entrenados sobre TinyStories, que contiene cuentos infantiles sintéticos de vocabulario y estructura simples).
- Tres modos de generación distintos según el checkpoint: difusión enmascarada completa, difusión por bloques y predicción causal autorregresiva.
- Evaluación comparativa de arquitecturas residuales sobre pérdida de validación en nats por token.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan modos de razonamiento extendido, visión, audio ni otras modalidades.

## Casos de uso

- Investigación académica sobre arquitecturas residuales: el repositorio permite reproducir comparaciones controladas entre hyper-connections, attention residuals y residuales estándar con presupuesto de cómputo mínimo (menos de 20 horas de GPU local), lo que lo hace adecuado para laboratorios con recursos limitados que quieran validar hipótesis antes de escalar.
- Estudio de objetivos de difusión frente a autorregresión: los checkpoints permiten medir la diferencia de pérdida entre difusión enmascarada, difusión por bloques y predicción causal bajo las mismas condiciones de datos y semillas, un experimento útil para quienes diseñan modelos de lenguaje no autorregresivos.
- Docencia y formación en entrenamiento de modelos de lenguaje: con 6 M de parámetros y datasets públicos de pequeño tamaño, el proyecto sirve como ejemplo completo de pipeline (entrenamiento, validación, seguimiento de progreso, evaluación held-out) para cursos de aprendizaje profundo.
- Análisis de coste energético y eficiencia: el autor publica consumo en kWh y uso medio de GPU (97,0%) y CPU (0,77 núcleos), datos aprovechables para estudios de eficiencia de entrenamiento a pequeña escala.
- Evaluación de estabilidad entre semillas: al ejecutar tres semillas por configuración y publicar intervalos de confianza pareados, el repositorio permite estudiar la variabilidad de los resultados en modelos pequeños, un aspecto poco documentado en la literatura.
- Reproducción de experimentos en hardware de consumo: con picos de 2,16 GiB de memoria de tensor, los experimentos son reproducibles en cualquier GPU de consumo moderna, lo que facilita la verificación independiente de los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son pérdidas de validación en nats por token sobre TinyStories, con intervalos de confianza pareados del 95%:

| Comparación (objetivo, semillas) | Diferencia de pérdida (híbrido − referencia) | Intervalo 95% |
|---|---|---|
| Difusión enmascarada, semillas 17 y 29, híbrido vs. estándar | −0,04156 | +0,02850 a +0,05457 |
| Difusión enmascarada, semillas 17 y 29, híbrido vs. mHC | −0,00163 | −0,00926 a +0,01292 |
| Difusión enmascarada, semillas 17 y 29, híbrido vs. AttnRes | −0,01547 | +0,00417 a +0,02700 |
| Difusión enmascarada, semillas 17 y 29, híbrido vs. MSAR | −0,01183 | −0,00020 a +0,02403 |
| Difusión por bloques, semilla 17, híbrido vs. estándar | −0,04417 | +0,03026 a +0,05842 |
| Difusión por bloques, semilla 17, híbrido vs. mHC | −0,00315 | −0,00938 a +0,01551 |
| Difusión por bloques, semilla 17, híbrido vs. AttnRes | −0,01487 | +0,00063 a +0,02888 |
| Difusión por bloques, semilla 17, híbrido vs. MSAR | −0,01940 | +0,00486 a +0,03402 |
| Autorregresión, semilla 17, híbrido vs. estándar | −0,01749 | +0,00555 a +0,02953 |
| Autorregresión, semilla 17, híbrido vs. mHC | −0,00370 | −0,00973 a +0,01711 |
| Autorregresión, semilla 17, híbrido vs. AttnRes | −0,01930 | +0,00565 a +0,03318 |
| Autorregresión, semilla 17, híbrido vs. MSAR | +0,00603 | −0,00847 a +0,02056 |

El autor señala que la ganancia conjunta del híbrido quedó por debajo de la suma de las ganancias individuales en difusión enmascarada (−0,02446, IC +0,00938 a +0,03923) y en difusión por bloques (−0,02615, IC +0,00663 a +0,04580), mientras que en autorregresión la superó (+0,00551, IC −0,01355 a +0,02445). La comparación principal del estudio (difusión enmascarada frente a autorregresión con checkpoints estándar e híbrido en las tres semillas) sigue sin resolverse.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GiB en precisión completa para un modelo de ~6,5 M de parámetros; el pico de asignación de tensores durante el entrenamiento fue de 2,16 GiB.
- GPU recomendadas: cualquier GPU con al menos 4 GiB de VRAM es suficiente; el autor entrenó en GPU local sin especificar el modelo exacto.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en Apple Silicon.
- Opciones de despliegue: los pesos están en safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al no haber variantes GGUF publicadas, el despliegue requeriría cargar los pesos con la librería de PyTorch/Hugging Face Transformers o el código del repositorio.
- Latencia y throughput estimados: no disponibles para inferencia. Durante el entrenamiento, el híbrido enmascarado procesó el 27% de los tokens de origen por segundo respecto a la línea base estándar.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos en la información proporcionada. Como referencia de categoría, los modelos de ~6 M de parámetros entrenados sobre TinyStories son habituales en estudios de juguete similares, pero no se han encontrado datos de rendimiento comparables en el material disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (híbrido directo) | 6.547.464 | No disponible | No disponible | Hugging Face (safetensors) |
| Alternativas de ~6 M en TinyStories | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigación en estado inacabado: 24 de 45 ejecuciones de entrenamiento pendientes y 0 de 45 evaluaciones held-out completadas. Los resultados publicados son preliminares y no deben citarse como conclusiones finales.
- Escala mínima: con ~6 M de parámetros y entrenamiento sobre TinyStories, la calidad del texto generado está limitada a cuentos infantiles simples; no es apto para tareas generales de lenguaje.
- Confusión de capacidad en la comparación principal: el híbrido directo tiene un 7,34% más de parámetros que la línea base, por lo que las mejoras observadas pueden deberse al mayor tamaño y no al diseño residual.
- Intervalos de confianza que cruzan cero en varias comparaciones (por ejemplo, híbrido frente a mHC en los tres objetivos), lo que deja la dirección del efecto sin determinar.
- Sesgos conocidos: no documentados explícitamente, pero el entrenamiento exclusivo con TinyStories (cuentos infantiles generados por GPT-4) introduce un sesgo temático y de estilo muy marcado.
- Riesgo de alucinación: alto en cualquier uso fuera del dominio de entrenamiento; no se documentan mecanismos de mitigación.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Formato: solo safetensors; sin cuantizaciones ni integraciones de servidores de inferencia documentadas, lo que complica el despliegue en producción.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm
- Repositorio GitHub: https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm
- Informe de parámetros: https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/052a2c480ee9b250d4a139a848dd28fdfd4abc72/reports/parameters.md
- Orden de ejecuciones: https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/052a2c480ee9b250d4a139a848dd28fdfd4abc72/reports/runs.md
- Progreso y hardware: https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/052a2c480ee9b250d4a139a848dd28fdfd4abc72/reports/progress.md
- Dataset TinyStories: https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
