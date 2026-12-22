# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia semsimula ("Semantic Simulation"). No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, con inferencia sin atención y con memoria constante. El modelo tiene 76.585.590 parámetros, una dimensión oculta de 384 y dos capas, y se ha entrenado sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens.

Su relevancia radica en que forma parte de un estudio escalonado ("ladder study") pre-registrado y con ablación de mecanismos: compara de forma controlada distintas variantes de una "fuerza de pares" (pair force) entre tokens. Esta variante concreta (SR2-mix, generación 3) sustituye el enrutado top-16 de SR2 por una mezcla de tres términos gaussianos calculada sobre todos los tokens anteriores mediante 256 características aleatorias fijas (random Fourier features), lo que elimina el router y reduce el coste a tiempo lineal.

El resultado declarado por el autor es una perplejidad de validación de 58,08 en OpenWebText (bloque 512), un 0,41% por debajo de SR2 y un 0,73% por debajo de la variante sin fuerza de pares (SR2-NP). Es un modelo de interés para investigadores en arquitecturas alternativas al transformer, modelos basados en energía y dinámica física aplicada al lenguaje, no para despliegue comercial en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo con potencial escalar y mecánica lagrangiana (family semsimula, generación 3) |
| Parámetros totales | 76.585.590 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,6 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula, un enfoque de "simulación semántica" que modela la generación de texto como un sistema físico conservativo: cada token se representa como una partícula con un potencial escalar, y la dinámica se rige por mecánica lagrangiana con integración tipo BAOAB (un integrador de dinámica molecular) y geometría riemanniana con métrica de Jacobi. La inferencia es libre de atención y de memoria constante, lo que en principio evita el crecimiento cuadrático de coste con la longitud de secuencia propio de los transformers.

La innovación concreta de esta variante es la "fuerza de pares sin router" (router-free mixture pair force): en lugar de que una cabeza de puntuación seleccione los 16 tokens anteriores más relevantes (top-k routing, como en SR2), el potencial de pares por cabeza se define como el producto de los códigos de tipo de ambos tokens por una mezcla de tres términos gaussianos en su distancia, evaluada sobre todos los tokens anteriores mediante 256 características aleatorias fijas (random Fourier features) en tiempo lineal. El modelo conserva los parámetros del router y de la red de distancias de las cabezas, pero no los utiliza; la diferencia de parámetros respecto a SR2 es de 13.480 (proyección de distancia 32 × 384, una matriz 17 × 17 por cabeza y 36 anchuras de banda y pesos).

El entrenamiento se realizó sobre OpenWebText con el mismo dataset, calendario (WSD), lotes y semilla que SR2 y SR2-NP, exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), en dos sesiones: la primera terminó en el paso 22.800 por desconexión de la sesión de Colab y la segunda se reanudó desde el checkpoint del paso 22.500 restaurando modelo, optimizador y muestreador de lotes. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Modelado de lenguaje autoregresivo con perplejidad competitiva dentro de su familia de estudio.
- Inferencia sin atención y con memoria constante (constant-memory-inference), característica estructural del diseño.
- Mecanismo de ablación controlado: permite comparar el efecto de la fuerza de pares (mixture frente a routed frente a ninguna) con el mismo presupuesto de tokens.
- No se declaran capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling, function calling, agentes ni modo de pensamiento.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación reproducible (misma semilla, mismo dataset, mismo calendario) para medir el efecto de mecanismos de interacción entre tokens en modelos sin atención.
- Estudios de ablación de mecanismos: al existir variantes hermanas (SR2 con enrutado top-16 y SR2-NP sin fuerza de pares), permite aislar la contribución de la fuerza de pares con presupuesto de tokens idéntico.
- Experimentos de modelos basados en energía y física aplicada al lenguaje: la formulación lagrangiana con potencial escalar y métrica de Jacobi es útil para validar si la dinámica conservativa puede igualar a arquitecturas de atención en modelado de lenguaje.
- Benchmarking de eficiencia de memoria: su inferencia de memoria constante lo hace adecuado para estudiar el escalado en longitud de secuencia frente a transformers, aunque el contexto máximo evaluado es de 512 tokens.
- Reproducción académica de resultados pre-registrados: el modelo incluye predicciones registradas antes de ejecutar los experimentos (por ejemplo, SM1: perplejidad entre 57,93 y 59,10), lo que lo convierte en material para estudios de reproducibilidad.
- Evaluación de perplejidad en OpenWebText: uso directo como modelo de referencia para medir perplejidad de validación en bloques de 512 tokens con el pipeline de text-generation.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Fuerza de pares | Parámetros | Perplejidad (OpenWebText, bloque 512) |
|---|---|---:|---:|
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix (este modelo) | mezcla sobre todos los tokens anteriores | 76.585.590 | 58,08 |
| SR2 | enrutada: 16 tokens anteriores elegidos por una cabeza de puntuación | 76.572.110 | 58,32 |
| SR2-NP | ninguna | 76.434.307 | 58,51 |
| gpt2-matched (transformer, L = 8) | no aplica | no disponible | 49,81 |

Notas del autor: la perplejidad "settled" es la media de las tres últimas evaluaciones (58,08, 58,08 y 58,09 en los pasos 31.500, 32.000 y 32.500); el mejor valor fue 56,23 en el paso 31.000. La mezcla supera a SR2 un 0,41% y a SR2-NP un 0,73%, y queda un 16,60% por encima de la perplejidad del transformer gpt2-matched. El autor advierte que las diferencias finales de 0,4% y 0,7% están por debajo de lo que una sola semilla puede resolver.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo es de 0,6 GB, lo que sugiere que los pesos en precisión completa caben holgadamente en GPU de consumo, aunque el autor no publica cifras de inferencia.
- VRAM de entrenamiento: pico máximo registrado de 18,4 GB en una A100 de 40 GB (segunda sesión) y en una A100 de Colab (primera sesión).
- GPU recomendadas: A100 (40 GB) para entrenamiento; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado por el autor, aunque por tamaño de pesos (76,6 M de parámetros) es plausible en GPUs de consumo; no hay datos de VRAM de inferencia.
- Opciones de despliegue: librería PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer probablemente no sean directamente compatibles.
- Latencia y throughput: entrenamiento con mediana de 0,71 s por paso (410 intervalos de 50 pasos sin evaluación en la primera sesión, A100 de Colab) y 0,77 s por paso (180 intervalos en la segunda, A100 40 GB). No se da throughput ni latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix | conservativa, sin atención, fuerza de pares por mezcla | 76.585.590 | 58,08 | CC-BY-4.0 | Hugging Face |
| SR2 | conservativa, sin atención, fuerza de pares enrutada top-16 | 76.572.110 | 58,32 | no disponible | Hugging Face |
| SR2-NP | conservativa, sin atención, sin fuerza de pares | 76.434.307 | 58,51 | no disponible | Hugging Face |
| gpt2-matched (transformer, L = 8) | transformer | no disponible | 49,81 | no disponible | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría fuera de la familia semsimula; el único transformer de referencia es el brazo gpt2-matched del propio estudio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento usa OpenWebText, con los sesgos habituales de texto web en inglés.
- Riesgo de alucinación: no evaluado; el modelo solo se reporta con perplejidad, sin evaluaciones de veracidad ni de tareas downstream.
- Limitaciones de contexto e idioma: solo inglés; la evaluación se hace con bloques de 512 tokens y no se declara longitud máxima de contexto.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es de investigación y no se ha validado para producción.
- Caveats para producción: una sola semilla por ejecución, de modo que las diferencias de 0,4% y 0,7% frente a las variantes hermanas no son estadísticamente concluyentes según el propio autor; las métricas están declaradas como no verificadas (verified: false); el entrenamiento se interrumpió y reanudó por una desconexión de Colab; el modelo es un transformer-free experimental sin soporte de tool calling, agentes ni cuantización documentada; la perplejidad queda un 16,60% por encima del transformer gpt2-matched del mismo estudio.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- SR2 (variante con fuerza de pares enrutada): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-NP (variante sin fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección "mean-field pair force" (generación 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Notas del experimento (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
