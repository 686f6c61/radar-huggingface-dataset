# ahrazzle/dssc-baremetal-diffusion-poc-mlabs

## Resumen

DSSC bare-metal diffusion es un prototipo de investigación publicado por ahrazzle bajo el sello Moissanite Labs. No es un modelo de lenguaje ni un generador de imágenes: es un banco de pruebas de difusión en CPU que estudia cómo el orden de las operaciones de denoising afecta a la satisfacción de restricciones y a la precisión del transporte. Incluye quince redes entrenadas en FP32 (cinco semillas por variante), un motor de inferencia en C++20 sin dependencias y una implementación de referencia en NumPy.

El experimento se divide en dos tareas. N1 aborda secuencias modulares enmascaradas con restricciones de paridad y anclas inmutables; N2 estudia transporte anular en 16 dimensiones. Ambas redes son deliberadamente diminutas (73.312 y 61.392 parámetros por semilla) para que el conjunto de trabajo de entrenamiento quepa en la caché L2 por núcleo de un Intel Core i9-11900H (1,25 MiB). El objetivo es medir cuánto trabajo puede evitar un denoiser reteniendo predicciones discretas válidas y si el transporte continuo se beneficia de un reloj de entrenamiento distinto y de controles de inferencia adicionales.

Es relevante ahora como ejemplo reproducible de ingeniería bare-metal aplicada a difusión: todo el entrenamiento y la evaluación completos se ejecutan en 12,13 y 13,56 segundos de tiempo de pared en CPU, sin GPU. No obstante, sus propios resultados son mixtos y el autor lo declara explícitamente: el experimento N1 falla su criterio de flips comprometidos (0/2.560 recuperaciones exactas) y N2 supera seis de siete criterios, sin que ello establezca suavidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | N1: tronco compartido 160-a-128 con 12 cabezas independientes 128-32-8; N2: MLP residual 32-224-224-16 |
| Parametros totales | 980.480 en FP32 (15 redes: 5 semillas x 3 variantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia de lenguaje; N1 procesa secuencias de 16 símbolos más 4 bits de paridad) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP32 (3.921.920 bytes de payload por formato) |
| Idiomas soportados | No disponible (tarea sintética, sin datos de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Pesos binarios propios consumidos por el motor C++20 incluido, con verificación mediante SHA256SUMS; no safetensors ni GGUF |

## Arquitectura y entrenamiento

N1 (discreto) lee una secuencia de 16 símbolos, cuatro de ellos anclas inmutables, más cuatro bits de paridad. Cada pasada de scan lee el estado precedente, propone actualizaciones y las confirma de forma conjunta; un latch retiene una predicción mientras sus dependencias sigan siendo válidas. La variante sparse omite la cabeza neuronal correspondiente cuando el latch la hace innecesaria. Cada semilla tiene 73.312 parámetros (293.248 bytes en FP32), un conjunto de trabajo de entrenamiento de 1.190.912 bytes (1,136 MiB), 2.048 casos de entrenamiento y 512 de test, y se entrena durante 40 épocas.

N2 (continuo) predice una velocidad a partir de 16 coordenadas y cuatro características temporales, rellenadas hasta 32 entradas. La variante vanilla entrena con interpolación lineal; la variante laminar emplea un reloj de entrenamiento de mínimo jerk y una penalización sobre la parte antisimétrica del jacobiano de la velocidad. En inferencia añade amortiguamiento transversal, una guarda de crecimiento direccional y proyección hacia el plano del anillo público. Cada semilla tiene 61.392 parámetros (245.568 bytes en FP32), un conjunto de trabajo de 1.213.056 bytes (1.157 MiB), 4.096 casos de entrenamiento y 1.024 de test, y 24 épocas. Los splits de entrenamiento y test se generan de forma independiente y sin solapamiento, incluso entre semillas. La afirmación de ajuste a caché es una estimación de capacidad por red y no una medida de residencia real.

## Capacidades

- Denoising discreto sobre secuencias modulares con restricciones de paridad y anclas inmutables (N1).
- Retención de predicciones válidas mediante latch y omisión de cabezas neuronales en la variante sparse.
- Predicción de velocidad para transporte anular en 16 dimensiones (N2, variantes vanilla y laminar).
- Controles de inferencia específicos: amortiguamiento transversal, guarda de crecimiento direccional y proyección al plano del anillo.
- Diagnósticos de trayectoria: métricas de curl mediante dos pasadas adicionales y productos jacobiano-vector analíticos.
- Inferencia en CPU pura con motor C++20 sin dependencias y referencia en NumPy.
- No dispone de generación de texto, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Estudio de orden de operaciones en decodificación: el banco permite comparar brazos de inferencia (naive, remask sin ranking, verificador de confianza compartido, dense completo, reset aleatorio emparejado, sparse completo) con el mismo presupuesto de 491.520 evaluaciones de cabeza, útil para investigar control de errores en difusión discreta.
- Investigación de relojes de entrenamiento en transporte continuo: comparar interpolación lineal frente a mínimo jerk con penalización de curl a NFE 8 y 16, midiendo MSE de extremo, sliced W2, turn y curl RMS.
- Validación de motores de inferencia bare-metal: el motor C++20 sin dependencias sirve como referencia para verificar que una implementación optimizada reproduce exactamente los estados de scan de la versión dense (el autor reporta coincidencia exacta entre dense y sparse).
- Docencia y reproducción de experimentos: con tiempos de pared de 12,13 y 13,56 segundos para entrenamiento y evaluación completos en un i9-11900H, es viable ejecutar el ciclo completo en aula o en CI sin GPU.
- Pruebas de verificación de integridad de artefactos: el repositorio incluye SHA256SUMS y un flujo de descarga y compilación con `make`, adecuado como plantilla para pipelines de publicación reproducible.
- Evaluación de mecanismos de retención de predicciones: el latch de N1 y la omisión de cabezas sparse (40,94 % menos evaluaciones que dense completo) son un caso concreto para medir el compromiso entre coste computacional y satisfacción de restricciones.
- Línea base para experimentos de amortiguamiento y proyección: las métricas de plane MSE y turn permiten cuantificar el efecto de controles geométricos en la inferencia, con la advertencia de que el propio autor señala que el menor error de extremo no establece suavidad general.

## Benchmarks y rendimiento

N1: restricciones discretas. Los conteos agregan 2.560 secuencias retenidas con ocho restricciones cada una.

| Brazo de inferencia | Filas violadas | Flips comprometidos | Evaluaciones de cabeza | Secuencias válidas | Objetivos exactos |
|---|---:|---:|---:|---:|---:|
| Naive | 9.626 | 0 | 491.520 | 10 | 0 |
| Remask sin ranking | 9.473 | 3.009 | 491.520 | 20 | 0 |
| Verificador de confianza compartido | 9.066 | 7.396 | 491.520 | 15 | 0 |
| Dense completo | 4.640 | 15.775 | 491.520 | 147 | 0 |
| Reset aleatorio emparejado | 12.674 | 36.989 | 491.520 | 8 | 0 |
| Sparse completo | 4.640 | 15.775 | 290.301 | 147 | 0 |

El controlador completo reduce las violaciones un 51,80 % respecto a naive (de 47,00 % a 22,66 %) y omite el 40,94 % de las evaluaciones de cabeza frente a dense completo. Las cinco semillas mejoran en violaciones, con probabilidad de test de signos bilateral de 0,0625. Los flips comprometidos suben de 3.009 a 15.775 frente a remask sin ranking, pero la recuperación exacta es 0/2.560: el experimento falla su criterio de flips comprometidos.

N2: transporte continuo. Valores medios de cinco semillas, cada una con 1.024 pares retenidos.

| NFE | Variante | MSE de extremo | Sliced W2 | Turn | Curl RMS | Plane MSE |
|---:|---|---:|---:|---:|---:|---:|
| 8 | Vanilla | 0,018082 | 0,095695 | 0,004385 | 0,559775 | 0,00050563 |
| 8 | Laminar | 0,012686 | 0,080529 | 0,052864 | 0,879268 | 0,00002691 |
| 8 | Control sobreamortiguado | 0,162715 | 0,469443 | 0,014841 | 0,817617 | 0,00765003 |
| 16 | Vanilla | 0,018399 | 0,093050 | 0,002019 | 0,563685 | 0,00137062 |
| 16 | Laminar | 0,010493 | 0,066460 | 0,010776 | 0,844957 | 0,00004451 |
| 16 | Control sobreamortiguado | 0,147296 | 0,469577 | 0,002266 | 0,755942 | 0,00045729 |

A NFE 8, el MSE de extremo cae un 29,84 % y el sliced W2 baja de 0,0957 a 0,0805. El MSE de extremo mejora en las cinco semillas. El curl bruto sube, y una repetición de trayectoria separada que mide turn a intervalos de arco iguales encuentra un aumento de 0,003124 a 0,012242. El experimento original superó seis de siete criterios.

Telemetría de energía: no hay mediciones controladas. Los tiempos de pared de 12,13 y 13,56 segundos corresponden al experimento completo (entrenamiento y evaluación) en un Intel Core i9-11900H con GCC 16.2.1 y OpenMP, sin GPU. No se registraron potencia, energía, temperatura ni throttling (telemetría NVML ausente), y el autor advierte de que las lecturas de energía no son consistentes por variables no controlables (estado térmico, temperatura ambiente, curva del ventilador y límites dinámicos de potencia).

## Requisitos de hardware

- VRAM: no aplica; el proyecto es CPU-only y no usa GPU en entrenamiento ni en inferencia.
- GPU recomendadas: ninguna; el autor no reporta uso de GPU ni telemetría NVML.
- Cabe en consumer GPU: no aplica. En CPU, el conjunto de trabajo de entrenamiento estimado es de 1,136 MiB por red (N1) y 1,157 MiB por red (N2), dimensionado para la caché L2 por núcleo de 1,25 MiB de un Intel Core i9-11900H.
- Despliegue: motor de inferencia C++20 sin dependencias incluido en el repositorio, compilado con `make` y ejecutado como `./dssc_infer`; implementación de referencia en NumPy. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican latencias por token ni throughput. Como referencia de coste total, el entrenamiento y la evaluación completos de todo el experimento tardaron 12,13 y 13,56 segundos de tiempo de pared en el i9-11900H con OpenMP.
- Almacenamiento: el tamaño del repositorio en Hugging Face es de 0,0 GB; el payload de pesos es de 3.921.920 bytes por formato.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (prototipos de difusión en CPU para restricciones modulares y transporte anular). Los propios datos del repositorio ofrecen comparaciones internas entre variantes (naive, remask sin ranking, verificador de confianza, dense, reset aleatorio, sparse; vanilla, laminar y control sobreamortiguado), que se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- Alcance sintético: los checkpoints abordan restricciones modulares sintéticas y transporte anular; la calidad en difusión de lenguaje natural y en generación fotográfica de imágenes no está probada.
- Criterio fallido en N1: la recuperación exacta es 0/2.560 y el experimento no cumple su criterio de flips comprometidos, aunque mejore la satisfacción de restricciones.
- Suavidad no demostrada en N2: el menor error de extremo no establece suavidad general; el curl bruto y el turn medido a intervalos de arco iguales aumentan con la variante laminar.
- Significación estadística limitada: la mejora en violaciones de N1 tiene probabilidad de test de signos bilateral de 0,0625 con cinco semillas, por encima del umbral convencional de 0,05.
- Afirmación de caché no verificada: el ajuste a caché se refiere a una estimación de capacidad por red y no establece residencia medida en caché.
- Sin mediciones energéticas controladas: no se registraron potencia, energía, temperatura ni throttling, y el autor advierte de inconsistencias por variables no controlables.
- Sin capacidades de lenguaje: no hay idiomas soportados, ni generación de texto, ni tool calling, ni razonamiento multilingüe; no debe evaluarse como modelo de lenguaje.
- Licencia MIT: permisiva para uso comercial, pero el material es un POC de investigación sin garantías de idoneidad para producción.
- Fecha de creación del repositorio: 21 de diciembre de 2026, según los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/dssc-baremetal-diffusion-poc-mlabs
- Colección Diffusion Models: https://huggingface.co/collections/ahrazzle/diffusion-models-6b28ca47b00bd45ef8a7a49f
- Código fuente: https://github.com/Moissanite-Labs/diffusion
- Paper 3 v1 (Every Denoiser Is a Scan Cycle): https://github.com/Moissanite-Labs/diffusion/pull/4
