# LJYAI/teacher-alignment

## Resumen

LJYAI/teacher-alignment es un repositorio de investigación publicado por el usuario LJYAI que contiene una serie de checkpoints experimentales de un student model basado en EleutherAI/pythia-160m, entrenado mediante destilación de conocimiento con supervisión de un teacher congelado, EleutherAI/pythia-410m. No es un modelo de producción ni un modelo instructivo: es un piloto académico que estudia si una dirección de alineamiento de características elegida mediante un score de gradiente de un paso mejora el entrenamiento continuado (continued pretraining) a lo largo de 512 pasos de AdamW.

El objetivo del experimento es comparar cinco condiciones de entrenamiento sobre el mismo corpus y la misma inicialización: entrenamiento solo de modelado de lenguaje (LM only), proyección por mínimos cuadrados (OLS projection), selección por característica (Feature pick), selección por gradiente (Gradient pick) y signo invertido (Reverse sign). El resultado principal es que ninguna de las cuatro condiciones con alineamiento de características supera al entrenamiento LM only en entropía cruzada media sobre el conjunto de test: todas empeoran ligeramente el NLL, con diferencias de entre +0,0036 y +0,0047 nats por token.

El repositorio tiene un tamaño de 9,8 GB porque almacena los pesos finales en FP32 de los cinco brazos experimentales en tres órdenes de datos distintos (15 checkpoints). Es relevante ahora como material reproducible para investigadores interesados en destilación de características, feature alignment y en la metodología de selección de direcciones de alineamiento en modelos transformer pequeños. El autor lo presenta explícitamente como checkpoints de investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX, heredada de Pythia) |
| Parametros totales | 160 millones (student); el teacher es Pythia 410M con 410 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (configuración de Pythia 160M; las ventanas de evaluación usan 512 predicciones) |
| Tipos de cuantizacion | No disponible en el repositorio; los checkpoints se publican en FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (FP32, un archivo por condición y orden) |

## Arquitectura y entrenamiento

El student es EleutherAI/pythia-160m, un transformer decoder-only de 160 millones de parámetros con la arquitectura GPT-NeoX que EleutherAI utiliza en la suite Pythia. El teacher es EleutherAI/pythia-410m congelado. Ambos parten del paso 10.000 de sus respectivos entrenamientos originales.

El entrenamiento del student consiste en 512 pasos de AdamW con precisión mixta BF16, betas 0,9 y 0,95, weight decay 0,1, clipping global de gradiente en 1 y un warmup de 32 pasos hasta 3e-5 seguido de decaimiento coseno hasta 3e-6. Cada paso procesa 4096 predicciones. La evaluación se hace en FP32 con TF32 habilitado. El corpus proviene de un shard de FineWeb-Edu, excluyendo 352 ventanas piloto, URLs duplicadas, textos idénticos y ventanas de tokens duplicadas, y mezclando los siguientes 5120 ejemplos elegibles. El conjunto de test contiene 1024 ventanas con 524.288 tokens objetivo.

Las cuatro condiciones con alineamiento añaden a la pérdida de entropía cruzada un término de 0,5 veces el error cuadrático medio entre la salida de RMS-norm del bloque 6 del student y la salida de RMS-norm del bloque 12 del teacher proyectada linealmente. La dirección de alineamiento se elige en la fase 1 de un conjunto de 32 perturbaciones con signo de rango 8 a escala 0,5: la dirección +9 minimiza el error de características en validación, la dirección +7 maximiza el coseno medio con el gradiente de un cuestionario independiente, y la condición "reverse" usa −7. Los factores de bajo rango permanecen congelados durante todo el entrenamiento. La innovación metodológica es el uso de targets de características fijos (frozen) en lugar de targets actualizados dinámicamente.

## Capacidades

- Generación de texto en inglés en dominio open-domain, con calidad de modelo base de 160 millones de parámetros.
- Modelado de lenguaje autoregresivo estándar (next-token prediction).
- Alineamiento de representaciones internas con el teacher: en el bloque 6 del student se aproxima la representación RMS-norm del bloque 12 del teacher proyectada linealmente.
- Sin soporte de tool calling ni function calling: no hubo instruction tuning.
- Sin soporte de agentes ni multi-step reasoning: no hubo instrucción ni RLHF.
- Sin capacidades especiales de visión ni audio: es un modelo de texto puro.
- Capacidad multilingüe limitada al inglés: el tokenizador y el corpus son ingleses.

## Casos de uso

- Investigación en destilación de características: reproducir el experimento para estudiar si la alineación de características en capas intermedias mejora el continued pretraining en modelos de 160M, usando los cinco brazos (`ce`, `base`, `feature`, `gradient`, `reverse`) como punto de partida.
- Validación de metodologías de selección de direcciones: el repositorio permite comparar la selección por error de validación (`+9`) frente a la selección por coseno de gradiente (`+7`) con datos del artefacto `comparison.png` y las matrices de proyección de la fase 1.
- Estudio de estabilidad del entrenamiento a bajo presupuesto: los tres órdenes de datos (`1219`, `1220`, `1221`) permiten analizar la varianza de resultados con el mismo corpus y la misma inicialización, mediante las diferencias pareadas reportadas con intervalos al 95 %.
- Reproducción de experimentos con Pythia como línea base: al ser un finetune controlado sobre Pythia 160M, sirve como referencia para cuantificar cuánto aporta la destilación de características frente al entrenamiento LM only en NLL y perplejidad.
- Docencia y experimentación en destilación: el tamaño manejable (160M) y los scripts de carga con `AutoConfig` + `safetensors` permiten montar prácticas sobre alineamiento de representaciones con recursos modestos.
- Benchmark de técnicas de selección de capas: el par de bloques student 6 / teacher 12 puede compararse con otros pares en futuros experimentos para estudiar el emparejamiento óptimo de capas en destilación.

## Benchmarks y rendimiento

Los resultados del experimento son NLL medio en nats por token (menor es mejor) sobre 1024 ventanas de test con 524.288 tokens objetivo, promediado sobre tres órdenes de datos:

| Condición fija | Media NLL | PPL |
|---|---:|---:|
| LM only | 3,367112 | 28,9947 |
| OLS projection | 3,370745 | 29,1002 |
| Feature pick | 3,371333 | 29,1173 |
| Gradient pick | 3,371557 | 29,1238 |
| Reverse sign | 3,371852 | 29,1324 |
| Student inicial (paso 10.000) | 3,409938 | no disponible |
| Teacher (Pythia 410M) | 3,194513 | no disponible |

Diferencias pareadas (valor negativo favorece la primera condición; intervalos descriptivos al 95 % sobre documentos):

| Comparación | Diferencia NLL | Intervalo 95 % | PPL relativa |
|---|---:|---:|---:|
| OLS projection − LM only | +0,003633 | [+0,003314, +0,003959] | +0,3639 % |
| Gradient pick − Feature pick | +0,000224 | [+0,000051, +0,000398] | +0,0224 % |
| Gradient pick − Reverse sign | −0,000294 | [−0,000556, −0,000033] | −0,0294 % |
| Gradient pick − OLS projection | +0,000812 | [+0,000681, +0,000944] | +0,0813 % |
| Feature pick − OLS projection | +0,000588 | [+0,000482, +0,000694] | +0,0588 % |
| Reverse sign − OLS projection | +0,001107 | [+0,000975, +0,001238] | +0,1107 % |
| Feature pick − LM only | +0,004221 | [+0,003884, +0,004567] | +0,4230 % |
| Gradient pick − LM only | +0,004445 | [+0,004101, +0,004788] | +0,4455 % |
| Reverse sign − LM only | +0,004739 | [+0,004386, +0,005097] | +0,4751 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el autor reporta únicamente NLL y perplejidad.

## Requisitos de hardware

- VRAM estimada para el student Pythia 160M en FP32: aproximadamente 640 MB solo de pesos, más activaciones y estados de optimizador; en BF16 rondaría los 320 MB de pesos.
- Teacher Pythia 410M congelado en FP32: aproximadamente 1,64 GB de pesos durante el entrenamiento (solo se ejecuta forward sin gradientes).
- GPU recomendadas para entrenamiento: una RTX 4090 (24 GB), A100 (40/80 GB) o H100 (80 GB) es sobrada; el tamaño del modelo y del batch (4096 predicciones por paso) permite incluso tarjetas de 8-12 GB con precisión mixta.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para inferencia del student en BF16, y en GPUs de 8 GB o más para entrenamiento del student con teacher congelado.
- Opciones de despliegue: los checkpoints son safetensors FP32 cargables con Transformers 4.53.3 (`AutoModelForCausalLM.from_config` + `load_model` con `strict=True`). No se distribuyen pesos en GGUF ni se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LJYAI/teacher-alignment | 160M | 2048 | Apache 2.0 | Hugging Face | Checkpoints de investigación, sin instruction tuning |
| EleutherAI/pythia-160m | 160M | 2048 | Apache 2.0 | Hugging Face | Modelo base de referencia; el student parte de su paso 10.000 |
| EleutherAI/pythia-410m | 410M | 2048 | Apache 2.0 | Hugging Face | Teacher congelado del experimento |
| Modelo comparable de destilación | no disponible | no disponible | no disponible | no disponible | No se ha identificado un modelo público equivalente con alineación de características congeladas en la información disponible |

## Limitaciones y advertencias

- Los checkpoints son experimentales y no tienen evaluación de seguridad ni instruction tuning; no están pensados para uso en producción.
- Todos los brazos con alineamiento de características empeoran la NLL respecto a LM only, con diferencias estadísticamente apreciables según los intervalos pareados; la condición "Reverse sign" también empeora.
- Los intervalos de confianza son descriptivos y condicionales a tres órdenes de datos; el autor no mide variación sobre distintos corpus de entrenamiento ni distintas inicializaciones.
- Un experimento con una sola dirección no puede establecer el orden general de todas las transformaciones; las comparaciones de signo a una dirección son solo indicativas.
- El modelo solo entiende inglés; el corpus proviene de un único shard de FineWeb-Edu, con posible solapamiento de texto entre páginas distintas.
- Riesgo de alucinación y sesgos de un modelo base de 160M sin filtrado posterior: el autor advierte explícitamente de generación inexacta o sesgada.
- Los archivos se publican en FP32 y sin estado de optimizador; cargarlos requiere la configuración y el revision pin de Pythia 160M indicados por el autor.
- No se proporciona pipeline ni tokenizer propio en el repositorio: hay que usar el tokenizer de EleutherAI/pythia-160m con la revisión fijada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LJYAI/teacher-alignment
- Medidas y matrices de proyección de fase 1: https://huggingface.co/LJYAI/teacher-alignment/tree/78b23181cb6563efd4ce2119e605efd14ccf4c34/runs/vast-teacher-alignment-p1-66601544/20261218-2001_phase1
- Checkpoints y medidas de fase 2: https://huggingface.co/LJYAI/teacher-alignment/tree/main/runs/vast-teacher-alignment-p2-66610810/20261218-2110_phase2
- Imagen comparativa de trayectorias: https://huggingface.co/LJYAI/teacher-alignment/resolve/main/runs/vast-teacher-alignment-p2-66610810/20261218-2110_phase2/comparison.png
- Modelo base student: https://huggingface.co/EleutherAI/pythia-160m
- Teacher: https://huggingface.co/EleutherAI/pythia-410m
- Corpus: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
