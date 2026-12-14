# Matt-94/FS-SSA-LM-100M

## Resumen

FS-SSA-LM-100M (denominado FS²-SSA desde la versión v2.0.0) es un modelo de lenguaje causal autorregresivo de aproximadamente 93,3 millones de parámetros desarrollado por el autor independiente Matt-94. Su particularidad es que sustituye la atención softmax convencional por una normalización de filas con decaimiento y máscara causal, y representa las activaciones mediante "few-spike neurons" que codifican valores como picos discretos con signo. De este modo, las multiplicaciones-acumulaciones (MAC) en coma flotante se transforman en sumas sinápticas dispersas (AC/SOP), un planteamiento orientado a hardware neuromórfico.

El modelo se ha entrenado desde cero sobre aproximadamente 655 millones de tokens del dataset FineWeb-Edu, con 16 capas, dimensión oculta de 576, 9 cabezas de atención y una longitud de contexto de 1024 tokens. El repositorio incluye cinco checkpoints correspondientes a las versiones v2.0.0 a v2.4.0; esta última añade un control denso (softmax + GELU) entrenado con la misma receta, que sirve de referencia para cuantificar el coste de la aproximación con picos.

Su relevancia es fundamentalmente de investigación: cuantifica de forma explícita la brecha de calidad entre un transformer denso y una variante con atención sin softmax y neuronas de picos, situándola en 0,16-0,18 nats de pérdida de validación a igualdad de entrenamiento. No está pensado para producción comercial, sino como banco de pruebas reproducible para estudiar eficiencia neuromórfica en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Softmax-Free Spiking Self-Attention (FS-SSA), 16 capas, 9 cabezas, dimensión oculta 576 |
| Parametros totales | 93.340.800 (~93,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 16 capas con anchura 576 y 9 cabezas de atención. La innovación central es la FS-SSA: se elimina la softmax y se sustituye por una normalización de filas ponderada por decaimiento y enmascarada causalmente. Las entradas a las proyecciones se codifican como picos discretos con signo mediante neuronas "few-spike" (K=3 en las versiones v2.1.0 en adelante), de forma que cada producto matricial tiene al menos un operando en forma de picos. Desde v2.3.0 esto incluye también la cabeza de salida. El vocabulario es de 50.257 tokens (tokenizador BPE de GPT-2).

El entrenamiento parte de cero sobre unos 655 millones de tokens de FineWeb-Edu, con 10.000 pasos de 65.536 tokens por paso (64 secuencias de 1024 tokens), pico de learning rate de 1e-3, 500 pasos de warmup y decaimiento coseno hasta 1e-4. La versión v2.2.0 introduce un gradiente subrogado programado; la v2.1.0 usa decaimiento dependiente de los datos en lugar de una escalera fija por cabeza. El checkpoint publicado corresponde al paso 9.500. La v2.4.0 añade un control denso (softmax + GELU) con idéntica receta para aislar el efecto de los picos.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Modelado de lenguaje y estimación de perplejidad sobre dominio educativo (FineWeb-Edu).
- Razonamiento de corto alcance dentro de una ventana de 1024 tokens.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No incluye modo thinking, visión ni audio.
- Su interés es experimental: sirve para estudiar atención sin softmax y codificación con picos, no como asistente general.

## Casos de uso

- Investigación en hardware neuromórfico: el modelo permite medir el coste real de sustituir MAC por AC/SOP en un transformer completo, incluida la cabeza de salida desde v2.3.0, y comparar contra el control denso con la misma receta.
- Reproducción de experimentos de atención sin softmax: la normalización de filas con decaimiento y máscara causal puede evaluarse de forma aislada frente a softmax usando los checkpoints publicados y el código del repositorio.
- Estudio de cuantización y codificación de picos: las neuronas few-spike con K=3 permiten analizar cómo afecta el número de picos por activación a la perplejidad, con datos de ablación entre v2.0.0 y v2.3.0.
- Docencia y divulgación: un modelo de 93 M de parámetros entrenado desde cero sobre 655 M de tokens es asequible de reproducir y sirve para explicar atención, decaimiento y gradientes subrogados con resultados medibles.
- Benchmark de referencia para futuros modelos FS²-SSA: el control denso de v2.4.0 y las métricas de perplejidad y precisión zero-shot (ARC-Easy, PIQA, HellaSwag) establecen la línea base para la siguiente escala de ~200 M de parámetros.
- Pruebas de despliegue en entornos con restricciones de memoria: al ser un modelo pequeño, puede ejecutarse en GPU de consumo para experimentar con inferencia de modelos con atención no estándar, siempre que se implemente el código de picos del repositorio.

## Benchmarks y rendimiento

Resultados sobre FineWeb-Edu (10.000 pasos, batch efectivo de 64 secuencias, semilla 1; el control denso de v1 usó 7.500 pasos):

| Modelo | Entradas de proyección | Entrada de cabeza | Decaimiento | K | Mejor val loss | Mejor PPL | Δ loss vs denso |
|---|---|---|---|---|---|---|---|
| Control denso v2.4.0 (softmax + GELU) | floats | floats | softmax | n/a | 3,4554 | 31,67 | referencia |
| Control denso v1 (7.500 pasos) | floats | floats | softmax | n/a | 3,5399 | 34,46 | +0,0845 |
| FS-SSA híbrido v2.0.0 | floats | floats | escalera fija | 2 | 3,6228 | 37,44 | +0,1674 |
| v2.1.0 (decaimiento dependiente de datos) | picos | floats | por token | 3 | 3,6573 | 38,75 | +0,2018 |
| v2.2.0 (gradiente subrogado programado) | picos | floats | por token | 3 | 3,6145 | 37,13 | +0,1591 |
| v2.3.0 (cabeza de salida con picos) | picos | picos | por token | 3 | 3,6395 | 38,07 | +0,1841 |

La model card indica que a igualdad de entrenamiento los picos cuestan entre 0,16 y 0,18 nats, y que la brecha de v2.3.0 frente al control denso es de 0,18 nats y aproximadamente un punto de precisión en evaluaciones zero-shot. No se detallan en la información disponible los valores numéricos concretos de ARC-Easy, PIQA y HellaSwag.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,4 GB para los pesos (93,3 M de parámetros); en fp16 aproximadamente 0,2 GB. El tamaño del repositorio (6,6 GB) se debe a los cinco checkpoints, no a un único modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutar el modelo sin problema.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: el modelo requiere el código propio del repositorio de GitHub (definiciones de FS-SSA y neuronas de picos); no se distribuyen pesos en GGUF, por lo que llama.cpp, Ollama o vLLM no son compatibles de forma directa salvo conversión manual.
- Latencia y throughput estimados: no disponibles. La ventaja teórica de los picos (AC frente a MAC) no se traduce en aceleración en GPU convencionales sin soporte neuromórfico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| FS-SSA-LM-100M (v2.3.0) | ~93,3 M | 1024 | Apache 2.0 | Hugging Face + GitHub | Atención sin softmax con neuronas de picos |
| Control denso v2.4.0 (mismo repo) | ~93,3 M | 1024 | Apache 2.0 | Hugging Face + GitHub | Transformer denso softmax + GELU, misma receta |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face | Transformer denso softmax |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Transformer denso, instrucciones |

La comparación más directa es con el control denso del propio repositorio, que aísla el efecto de los picos con idénticos datos y pasos. Frente a GPT-2 small, el modelo de Matt-94 es algo menor en parámetros y su perplejidad no es directamente comparable por diferir el dataset y el número de tokens de entrenamiento.

## Limitaciones y advertencias

- Brecha de calidad medible: entre 0,16 y 0,18 nats de pérdida de validación frente al control denso a igualdad de entrenamiento, y aproximadamente un punto de precisión zero-shot.
- Entrenamiento limitado: solo 655 M de tokens, muy por debajo de los estándares actuales, lo que limita el conocimiento factual y la fluidez.
- Ventana de contexto de 1024 tokens, insuficiente para tareas de contexto largo.
- Solo inglés; no se ha evaluado ni entrenado en castellano.
- Riesgo elevado de alucinación y de generar texto incoherente en dominios fuera de FineWeb-Edu.
- Sin ajuste por instrucciones ni RLHF/DPO: no es un modelo de chat ni sigue instrucciones de forma fiable.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción y carece de soporte de tooling estándar (GGUF, vLLM, TGI).
- La ventaja de eficiencia de los picos no se materializa en GPU convencionales; requiere hardware neuromórfico o kernels específicos.
- Sesgos no documentados: la model card no incluye análisis de sesgos ni evaluaciones de seguridad.
- Los checkpoints se distribuyen en formato PyTorch (`model.pt`), lo que implica riesgos de seguridad habituales al cargar pesos pickle; se recomienda verificar el origen.

## Enlaces

- Hugging Face: https://huggingface.co/Matt-94/FS-SSA-LM-100M
- Repositorio GitHub: https://github.com/LRMTV94/FS-SSA-LM-100M
- DOI permanente: https://doi.org/10.5281/zenodo.22950217
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
