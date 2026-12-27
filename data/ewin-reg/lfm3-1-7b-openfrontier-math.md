# ewin-reg/lfm3-1.7b-openfrontier-math

## Resumen

`ewin-reg/lfm3-1.7b-openfrontier-math` es un adaptador LoRA publicado por el usuario ewin-reg sobre el modelo base `LiquidAI/LFM3-1.7B` de Liquid AI. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con 1.568 ejemplos matemáticos del subconjunto `ml_math` del dataset `aimar00/OpenFrontier-10K`, con una variante adicional de ajuste mediante NPO (preferencia, arXiv 2612.41057). El objetivo declarado es especializar el modelo base en respuestas matemáticas más concisas, no mejorar la precisión.

El resultado medido es honesto y limitado: la precisión en MATH-500 y GSM8K es prácticamente idéntica a la del modelo base (diferencias de 1-2 puntos dentro del ruido estadístico, con p = 1.0 en test de signos pareados), pero la longitud mediana de las respuestas en MATH-500 baja de 946 a 743 tokens con el adaptador SFT. Es relevante para quien busque respuestas más cortas en tareas matemáticas con un modelo de 1.7B parámetros, no para quien espere ganancias de rendimiento.

Al tratarse de un adaptador LoRA en formato PEFT (0.1 GB), no es un modelo autónomo: requiere cargar el base `LiquidAI/LFM3-1.7B` y superponer los pesos. La licencia declarada es `lfm1.0` (other), heredada del modelo base, con la advertencia de que los datos de entrenamiento son salidas de otros modelos cuyos términos deben verificarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base LiquidAI/LFM3-1.7B; la arquitectura del base no se detalla en la informacion disponible |
| Parametros totales | No disponible (adaptador LoRA de 0.1 GB; el base tiene 1.7B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (segun el recorte aplicado al dataset de entrenamiento; contexto maximo del base no confirmado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (other), con license_link al LICENSE del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado con PEFT `all-linear` LoRA sobre el modelo base `LiquidAI/LFM3-1.7B`, usando `SFTTrainer` de TRL con configuracion por defecto: batch 1 con 8 pasos de acumulacion, precision fp16 y 3 epocas. Datos: 1.568 ejemplos `ml_math` de OpenFrontier-10K, con secuencias de hasta 4096 tokens, y la funcion de perdida cubre solo la solucion visible, no el bloque de razonamiento (etiquetas think). La mejor perdida de validacion fue 0.709.

Se intento adicionalmente un ajuste NPO (preferencia, arXiv 2612.41057) en modo off-policy partiendo del modelo base porque el gate de SFT no paso el umbral de mejora. El NPO se ejecuto con 8 rollouts por prompt, 2 rondas, 54 actualizaciones y learning rate 1e-5, pero apenas movio el modelo: los 64 prompts eran los mas cortos del dataset y demasiado faciles, de modo que solo 8 y 10 de 32 por ronda tuvieron rollouts validos e invalidos.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos (MATH-500, GSM8K).
- Razonamiento en pasos con bloque de pensamiento (etiquetas think), aunque el adaptador se entrene solo sobre la solucion visible.
- Salidas matematicas mas concisas que el base en MATH-500 (mediana 743 vs 946 tokens).
- Tool calling y function calling: no probado segun la model card.
- Soporte de agentes y razonamiento multi-paso: no probado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Tutor matematico en produccion con respuestas breves: el adaptador reduce la mediana de tokens en MATH-500 de 946 a 743, util para interfaces donde el coste por token y la latencia importan.
- Evaluacion de metodos de alineacion en investigacion: el repo documenta un SFT LoRA y un NPO off-policy fallido, sirve como referencia metodologica sobre cuando el NPO no tiene senal.
- Generacion de soluciones de problemas de instituto y grado medio mediante GSM8K: la precision del adaptador es 95/100 frente a 94/100 del base, practicamente identica, con respuestas mas cortas (377 vs 430 tokens).
- Prototipado de asistentes matematicos en entornos con VRAM limitada: al ser un adaptador de 0.1 GB sobre un base de 1.7B, cabe en GPU de consumo con cuantizacion adecuada.
- Investigacion sobre datasets sinteticos: el caso muestra el efecto de entrenar con 1.568 ejemplos de OpenFrontier-10K sobre un modelo pequeno, replicable para otros subconjuntos.
- Benchmarking de longitud de respuesta: el repo mide de forma sistematica recortes a 4096 tokens (24/240 en base vs 21/240 con SFT), util en pipelines que miden truncamientos.

## Benchmarks y rendimiento

| Metrica | Base | LoRA SFT (root) | NPO desde base (`npo/`) |
|---|---|---|---|
| MATH-500 subset, gating (40) | 33 | 32 | 29 |
| MATH-500 subset, separado (100) | 85 | 84 | 87 |
| GSM8K subset (100) | 94 | 95 | 93 |
| Tokens medianos generados, MATH-500 | 946 | 743 | 916 |
| Tokens medianos generados, GSM8K | 430 | 377 | 431 |
| Respuestas cortadas a 4096 tokens (de 240) | 24 | 21 | 27 |
| Perplejidad, 100 parrafos WikiText-2 | 20.54 | 20.23 | 20.54 |

Muestreo: una muestra por pregunta, temperatura 1.0, top_p 0.95, top_k 20, sin penalizacion de repeticion, semilla 0. Los tests de signos pareados frente al base en MATH-500 mas GSM8K dan p = 1.0 para ambos adaptadores, por lo que no hay diferencia estadisticamente significativa. Tool calling y otras habilidades no se evaluaron.

## Requisitos de hardware

- Adaptador LoRA de 0.1 GB sobre un modelo base de 1.7B parametros: VRAM estimada en torno a 3.5-4 GB en fp16 sin cuantizar, aproximadamente 1-2 GB con cuantizacion de 4 bits (estimacion no confirmada en la informacion disponible).
- GPU recomendadas para el base completo en fp16: RTX 3090, RTX 4090, A10, L4, A100; el adaptador anade carga minima.
- Cabe en GPU de consumo (RTX 3060, RTX 4070) si se cuantiza el base a 4 bits.
- Opciones de despliegue: no disponibles en la model card; el codigo de ejemplo usa `transformers` 5.27.1, `peft` 0.22.0, `dtype="auto"` y `use_kernels=False`. vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ewin-reg/lfm3-1.7b-openfrontier-math | LoRA sobre LFM3-1.7B | 4096 (segun dataset) | MATH-500 84/100, GSM8K 95/100 | lfm1.0 | HF, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | 1.7B | No disponible | MATH-500 85/100, GSM8K 94/100 | lfm1.0 | HF, modelo base |
| Adaptacion NPO (`npo/`) | LoRA sobre LFM3-1.7B | 4096 | MATH-500 87/100, GSM8K 93/100 | lfm1.0 | En el mismo repo |

El adaptador root reduce longitud de respuesta a costa de 1 punto en MATH-500; la variante NPO esta dentro del ruido estadistico. No se han documentado comparativas con otros modelos de 1.7B.

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador no supera al base en precision matematica: solo acorta las respuestas.
- Los datos de entrenamiento son salidas de otros modelos; hay que verificar los terminos de sus proveedores antes de uso comercial.
- Licencia `lfm1.0` (other) heredada del base: revisar el LICENSE de `LiquidAI/LFM3-1.7B` para restricciones de uso comercial.
- Solo se ha evaluado en MATH-500 y GSM8K con una muestra por pregunta; no hay test de tool calling, agentes ni multilingue.
- Riesgo de alucinacion no medido; el modelo sigue siendo un 1.7B con precision moderada en MATH-500 (84-87/100).
- El entrenamiento se realizo con fp16 y secuencias de hasta 4096 tokens; el contexto maximo real del base no se detalla.
- Uso previsto en investigacion o entornos controlados; para produccion conviene evaluar el base y el adaptador con los datos propios.

## Enlaces

- [Hugging Face del adaptador](https://huggingface.co/ewin-reg/lfm3-1.7b-openfrontier-math)
- [Modelo base LiquidAI/LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B)
- [LICENSE del base](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE)
- [Dataset aimar00/OpenFrontier-10K](https://huggingface.co/datasets/aimar00/OpenFrontier-10K)
- [Paper NPO (arXiv 2612.41057)](https://arxiv.org/abs/2612.41057)
