# beileng/jev-novel-4-bf16

## Resumen

JEVnovel 4 es un modelo de clasificación de texto de 156,9 millones de parámetros desarrollado por beileng, publicado el 23 de diciembre de 2026. Su función es puntuar la calidad de cada frase de texto narrativo en chino: se coloca delante de un modelo de reescritura para indicar qué frases conviene reescribir y cuáles deben conservarse intactas, evitando que episodios de reescritura completos degraden frases que ya estaban bien escritas.

Técnicamente es un fine-tuning sobre el codificador bidireccional `jhu-clsp/mmBERT-base` (arquitectura ModernBERT), no un modelo generativo. Recibe un capítulo ya segmentado en frases y, en una sola pasada hacia adelante, devuelve para cada frase un score `p_bad` entre 0 y 1 y una distribución de probabilidad sobre cinco niveles de calidad (de "excelente" a "inservible"). Mantiene el contexto nativo de 8.192 tokens del modelo base.

Su relevancia práctica está en el modelo de despliegue: frente a la generación anterior, que partía de un modelo generativo de 0,8B y requería GPU con operadores FP8 ejecutando decenas de pasadas en serie por documento, esta versión funciona íntegramente en CPU con BF16, sin VRAM, con 304 MB de pesos, y mejora la precisión en la evaluación a ciegas (F1 macro 0,7900 frente a 0,7800; falsos positivos en frases correctas del 10,10 % al 6,74 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bidireccional (`ModernBertModel`), hidden 768, 22 capas: 7 de atención global y 15 de atención deslizante local con ventana de 128 |
| Parametros totales | 156.972.678 (aprox. 156,9 M: embeddings de vocabulario recortado 57.458 con 44,1 M; 22 capas del codificador 110,3 M; cabecera de pooling y clasificación 2,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; para capítulos más largos, `infer.py` aplica ventana deslizante por frases con solapamiento de 6 frases de contexto |
| Tipos de cuantizacion | BF16 (pesos del codificador) y FP32 (capa de pooling de frases y cabecera de clasificación de cinco niveles); no se publican variantes INT8/INT4 |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 (el modelo base `jhu-clsp/mmBERT-base` es MIT) |
| Formato de pesos | safetensors (`model.safetensors`, 304,2 MB) con PyTorch; tokenizer `tokenizer.json` de 2,6 MB |

## Arquitectura y entrenamiento

El modelo es un codificador bidireccional ModernBERT de 22 capas (7 con atención global y 15 con atención deslizante local de ventana 128) y dimensión oculta 768, afinado desde `jhu-clsp/mmBERT-base`. No genera texto: hace una única pasada hacia adelante sobre el capítulo completo y produce puntuaciones por frase. La cabeza de clasificación no es la habitual: para cada frase se concatenan cuatro señales extraídas de su intervalo de tokens (token de inicio, token de fin, media dentro de la frase y suma ponderada por atención), se proyecta de 3072 a 768 y se pasa por una capa `Linear(768 -> 5)` que devuelve la distribución de probabilidad en cinco niveles de calidad ("excelente", "aceptable", "mediocre", "retocar", "inservible").

El vocabulario multilingüe original se recortó sin pérdida hasta el tamaño necesario para escritura en chino (57.458 entradas), lo que reduce el peso total de ~1 GB a 304 MB. La puntuación `p_bad` se calcula a partir de la probabilidad del nivel más bajo, con una compensación exponencial suavizada a partir de 0,075 para alinear su comportamiento en la zona alta con la generación anterior; el umbral recomendado de "sugerir reescritura" es 0,073, fijado en un conjunto de validación independiente. Los detalles de construcción del dataset, limpieza y análisis de evaluación se recogen en el `TECHNICAL_REPORT.md` del repositorio.

## Capacidades

- Clasificación por frase de calidad de texto narrativo en chino con un score continuo `p_bad` (0-1) y distribución de probabilidad en cinco tramos.
- Salida booleana `bad` según umbral configurable (por defecto 0,073; compatible hacia atrás con 0,080).
- Puntuación de capítulos completos en una única pasada, hasta 8.192 tokens; ventana deslizante automática con solapamiento de 6 frases para capítulos más largos.
- Segmentación automática de texto no troceado según puntuación china y reglas de emparejamiento de comillas (componente `sentences.py`).
- Detección específica de fórmulas "AI-esque" en narrativa: metáforas recargadas, descomposición forzada de microexpresiones y despliegue emocional vacío.
- Ejecución en CPU sin VRAM (BF16), además de aceleración por lotes en CUDA.
- No es un modelo generativo: no produce texto, solo puntuaciones.

## Casos de uso

- Control de calidad previo a reescritura: el modelo puntúa cada frase de un capítulo y marca en rojo las que superan el umbral, de modo que el modelo de reescritura solo recibe instrucciones sobre los tramos problemáticos y no reescribe frases correctas. Encaja porque su F1 macro de 0,7900 y su tasa de falsos positivos del 6,74 % reducen el riesgo de degradar texto válido.
- Integración en plugins de SillyTavern: el modelo se engancha al flujo de respuesta para auditar las salidas del modelo generativo antes de mostrarlas o antes de pasarlas a un reescritor, filtrando tics de estilo "IA" en tiempo real.
- Orquestación de un pipeline de dos etapas: la puntuación se adjunta al prompt del reescritor como indicación explícita de "reescribir" o "conservar", aprovechando que la distribución de puntuaciones es compatible con la generación anterior (Pearson r = 0,8821, MAE = 0,0478 sobre 7.925 frases).
- Servicio en servidor sin GPU: al ejecutarse en CPU con 467 MB de RAM y unos 97 ms por capítulo de mil caracteres (6 hilos, Ryzen 7 9800X3D), se puede desplegar junto a un generador alojado en otro host o en la nube sin consumir memoria de GPU.
- Limpieza y curaduría de corpus narrativos: aplicar el modelo a datasets de novelas o a rollouts de roleplay para etiquetar automáticamente frases de baja calidad y filtrar datos antes de un entrenamiento.
- Evaluación comparativa de modelos de escritura en chino: usar el score como métrica objetiva de calidad estilística para comparar dos generadores sobre los mismos capítulos.
- Investigación sobre estilometría y detección de "tono IA": analizar qué estructuras sintácticas y marcadores lexicales disparan `p_bad`, con datos exportables por frase (`p_bad_raw`, `tiers`).

## Benchmarks y rendimiento

Evaluación a ciegas sobre el corpus común de la serie (4.254 frases anotadas, 538 en el conjunto principal de alto consenso; obras del test estrictamente separadas del entrenamiento; umbral fijado en validación independiente):

| Modelo | Estructura y salida | Despliegue | F1 macro (principal) | Precision bad | Recall bad | Falsos positivos en frases correctas |
|---|---|---|---|---|---|---|
| `jev-novel-2-0.8b-bf16` | Qwen3.5-0.8B, puntuación frase a frase | GPU | 0,7426 | 78,30 % | 67,90 % | 19,10 % |
| `jev-novel-3-4b-fp8` | Qwen3.5-4B, doble cabeza por frase | GPU NVIDIA | 0,7490 | 73,90 % | 77,50 % | 27,70 % |
| `jev-novel-3-0.8b-fp8` | Qwen3.5-0.8B, doble cabeza por frase | GPU NVIDIA | 0,7760 | 86,50 % | 66,40 % | 10,50 % |
| `jev-novel-3-0.8b-bf16` | Qwen3.5-0.8B, doble cabeza por frase | GPU | 0,7800 | 87,00 % | 66,80 % | 10,10 % |
| **`jev-novel-4-bf16`** (umbral 0,073) | mmBERT, una pasada para todo el texto | CPU / GPU | **0,7900** | **90,82 %** | 65,68 % | **6,74 %** |
| `jev-novel-4-bf16` (umbral compatible 0,080) | mmBERT, una pasada para todo el texto | CPU / GPU | 0,7798 | 91,01 % | 63,47 % | 6,37 % |
| `jev-novel-3-27b-fp8` (profesor de destilación) | Qwen3.8-27B, profesor frase a frase (~29 GB) | GPU de gran memoria | 0,8151 | no disponible | no disponible | no disponible |

Consistencia con la generación anterior publicada: sobre 300 novelas reales sin usar en entrenamiento (7.925 frases), correlación por frase Pearson r = 0,8821, MAE = 0,0478, media global 0,1167 frente a 0,1169, mediana 0,037 frente a 0,036, P75 0,115 frente a 0,112, P90 0,389 frente a 0,421, P95 0,567 frente a 0,551.

## Requisitos de hardware

- VRAM: 0 MB en modo CPU; en GPU con BF16 aproximadamente 304 MB de pesos más activaciones según el tamaño del lote y la longitud del capítulo (no se detalla una cifra cerrada).
- Memoria de sistema (CPU): unos 467 MB.
- GPU: no se publican recomendaciones específicas de tarjeta; el soporte es CUDA genérico y funciona sin GPU por diseño.
- CPU: probado en Ryzen 7 9800X3D con 6 hilos, 97,2 ms de mediana por capítulo de mil caracteres (media 134,0 ms, unos 3,5 ms por frase).
- Rendimiento en GPU: 300 capítulos largos (7.925 frases) en 11-32 segundos en BF16.
- Despliegue: script `infer.py` del repositorio con `--device cpu` (activa los kernels de atención local por bloque) o GPU; no se indica soporte para vLLM, TGI, Tanaka ni Ollama. Requiere Python 3.10 o superior.
- No se puede cargar con `AutoModelForSequenceClassification` por la cabeza de pooling personalizada de cuatro vías.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | F1 macro | Despliegue | Licencia |
|---|---|---|---|---|---|---|
| `jev-novel-4-bf16` (este) | mmBERT-base | 156,9 M | 8.192 tokens | 0,7900 | CPU (0 VRAM) o GPU | Apache-2.0 |
| `jev-novel-3-0.8b-bf16` | Qwen3.5-0.8B | aprox. 0,8 B | no disponible | 0,7800 | GPU | no disponible en la información |
| `jev-novel-3-4b-fp8` | Qwen3.5-4B | aprox. 4 B | no disponible | 0,7490 | GPU NVIDIA (FP8) | no disponible en la información |
| `jev-novel-3-27b-fp8` | Qwen3.8-27B | aprox. 27 B | no disponible | 0,8151 | GPU de gran memoria (~29 GB) | no disponible en la información |

Frente a los modelos de la generación 3, que puntúan frase a frase con base generativa, este modelo iguala o supera la precisión con dos órdenes de magnitud menos de parámetros y sin GPU, a cambio de una menor tasa de recuperación de frases malas (recall 65,68 % frente al 77,50 % del 4B FP8). El profesor de destilación de 27B mantiene la mejor F1 macro (0,8151) pero no es viable en CPU. No se dispone en la información proporcionada de otros modelos comparables fuera de esta serie.

## Limitaciones y advertencias

- Vocabulario recortado a chino: no hay evidencia de rendimiento en otros idiomas; su uso fuera del chino no está evaluado.
- Sesgo hacia la clase "frase mala" controlado por umbral: el recall de frases problemáticas (65,68 %) es sensiblemente inferior a la precisión (90,82 %), por lo que dejará pasar algunas frases "AI-esque" sin marcar.
- Riesgo de alucinación no aplicable como tal al no ser generativo, pero sí de falsos positivos y de calibración; los umbrales están ajustados sobre un conjunto de validación concreto y conviene revalidarlos sobre el dominio propio.
- Dependencia de una cabecera personalizada: no se puede usar la API estándar `AutoModelForSequenceClassification` ni los pipelines genéricos sin portar el código de `infer.py`, lo que complica integrarlo en infraestructuras que solo admiten configuraciones estándar.
- Longitud de contexto: los capítulos que superan los 8.192 tokens dependen de la ventana deslizante con solapamiento de 6 frases implementada en `infer.py`; una integración propia debe replicar esa lógica para no perder contexto entre frases límite.
- El repositorio declara que se usa solo con fines de investigación; conviene revisar esa frase en la model card antes de un uso comercial, aunque la licencia de los pesos sea Apache-2.0 y la del base MIT.
- Único idioma y evaluación limitada a chino narrativo/roleplay; extrapolar a otros géneros (técnico, periodístico) no está documentado.
- Distribución de puntuaciones calibrada para imitar a la generación 3: si se cambia de umbral, hay que revisar el comportamiento de la etapa posterior de reescritura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/jev-novel-4-bf16
- Informe técnico: https://huggingface.co/beileng/jev-novel-4-bf16/blob/main/TECHNICAL_REPORT.md
- Modelo base `jhu-clsp/mmBERT-base`: https://huggingface.co/jhu-clsp/mmBERT-base
