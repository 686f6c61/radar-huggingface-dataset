# lemoncmd/duo-scaling-medium

## Resumen

Duo scaling medium es una familia de diez modelos de difusión discreta de estado uniforme (uniform-state discrete diffusion), denominados Duo con configuración `duo_base`, desarrollados por el usuario lemoncmd. No se trata de un modelo de lenguaje autorregresivo al uso, sino de un conjunto de checkpoints experimentales pensados para estudiar leyes de escalado en función de la fracción de datos de entrenamiento. Los diez modelos son idénticos en arquitectura y hiperparámetros, y solo difieren en el tamaño del subconjunto de OpenWebText empleado, que va del 10 % al 100 % de los bloques de entrenamiento en incrementos del 10 %, con subconjuntos anidados.

El backbone es un DiT (Diffusion Transformer) de configuración `medium` con 424.477.010 parámetros, longitud de contexto de 1.024 tokens, tokenizador GPT-2 con vocabulario de 50.258 entradas y embeddings no ligados. El entrenamiento se ha pausado antes de alcanzar el objetivo de 1.000.000 de pasos para ahorrar cómputo, y el repositorio conserva la trayectoria completa de checkpoints (35 por ejecución) junto con métricas, normas de pesos y evaluaciones post hoc.

La relevancia de este repositorio es fundamentalmente científica: permite analizar la relación entre pérdida de test y norma de pesos a lo largo del entrenamiento, así como estudiar la recuperación de tokens corruptos mediante el muestreador ancestral. No es un modelo destinado a despliegue en producción, sino un material de investigación sobre dinámica de entrenamiento y leyes de escalado en difusión discreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con difusión discreta de estado uniforme |
| Parametros totales | 424.477.010 (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre OpenWebText, mayoritariamente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints de PyTorch Lightning (`.ckpt`), no safetensors ni GGUF |
| Tokenizador | GPT-2, vocabulario 50.258 |
| Embeddings | no ligados (untied) |
| Dataset | Skylion007/openwebtext (revision 79d93d7) |
| Tamano del repositorio | 1.584,4 GB |

## Arquitectura y entrenamiento

El modelo emplea un backbone DiT con 424.477.010 parámetros y contexto de 1.024 tokens. El algoritmo es `duo_base`: difusión discreta de estado uniforme entrenada sobre el NELBO exacto, con un schedule de ruido log-lineal y sin curriculum ni destilación. Los embeddings de entrada y salida no están ligados, y el tokenizador es el de GPT-2 con 50.258 entradas de vocabulario.

El entrenamiento es idéntico en las diez ejecuciones: AdamW con learning rate 3e-4 constante tras 2.500 pasos de warm-up, weight decay 0, gradient clipping de 1.0, EMA con decay 0.9999, precisión mixta bf16, batch global de 512 secuencias de 1.024 tokens y semilla 1. El objetivo eran 1.000.000 de pasos, pero se detuvo antes en cada fracción (entre 275.000 y 725.000 pasos según la ejecución). Los datos son bloques de 1.024 tokens de OpenWebText, con 8.730.942 bloques de entrenamiento en total y una permutación fija (semilla 20250927) que define subconjuntos anidados: la fracción 0.1 está contenida en la 0.2, y así sucesivamente. El código es una versión modificada de s-sahoo/duo (rama scaling-study, commit 7c9e7d04d4a4).

## Capacidades

- Generación de texto mediante muestreo iterativo (sampler ancestral) propio de modelos de difusión, no generación autorregresiva token a token.
- Relleno y recuperación de tokens corruptos: el repositorio incluye evaluaciones `eval_recovery` con bloques corrompidos en distintos tiempos t y restaurados por el muestreador ancestral.
- Modelado de densidad: cálculo del NELBO (negative evidence lower bound) sobre el conjunto de validación de OpenWebText.
- Análisis de trayectorias de entrenamiento: checkpoints densos en las primeras fases y cada 50k pasos en las últimas, con pesos raw y EMA.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe específica; el corpus es OpenWebText, predominantemente en inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Estudio de leyes de escalado en difusión discreta: comparar la pérdida de validación (NELBO) entre las diez fracciones de datos para ajustar curvas de escalado y analizar cómo varía con el tamaño del conjunto de entrenamiento.
- Análisis de sesgo implícito en curvas de aprendizaje: el repositorio incluye normas de pesos cada 500 pasos (raw y EMA) y estadísticas por matriz (norma espectral, Frobenius, L1, normas (2,1) por fila y columna), lo que permite reproducir análisis del estilo de D'Amico, Bocchi y Negri sobre sesgo implícito y leyes de escalado.
- Investigación sobre recuperación de tokens corruptos: usar `eval/recovery_t<t>` para medir la entropía por token y la capacidad del muestreador ancestral de restaurar bloques corruptos en distintos niveles de ruido.
- Reproducción de experimentos de entrenamiento: cada checkpoint incluye pesos raw, EMA, estado del optimizador y estado del bucle y del muestreador, de modo que se puede reanudar el entrenamiento exactamente desde `last.ckpt`.
- Docencia e investigación sobre difusión discreta: el código modificado de s-sahoo/duo y los checkpoints permiten estudiar el comportamiento de modelos de difusión de estado uniforme con NELBO exacto en un entorno controlado.
- Análisis de eficiencia computacional: las métricas incluyen horas de reloj por checkpoint (`index.csv`) y horas totales por ejecución (entre 133 y 361 horas), útiles para estudiar el coste del entrenamiento en función de la fracción de datos.
- Comparación de pesos raw frente a EMA: el repositorio publica ambos conjuntos y evaluaciones post hoc de los dos, lo que permite analizar el efecto del promediado exponencial en la calidad del modelo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son los NELBO de validación (nats/token) con pesos EMA, calculados cada 5.000 pasos sobre el split de validación completo de OpenWebText (110.464 bloques) con ruido fijo:

| Fraccion | Bloques de entrenamiento | Paso | Epocas | Val NELBO (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0.1 | 873.094 | 450.000 | 264 | 3,0110 | 216 |
| 0.2 | 1.746.188 | 450.000 | 132 | 2,9923 | 223 |
| 0.3 | 2.619.283 | 375.000 | 73 | 3,0131 | 187 |
| 0.4 | 3.492.377 | 425.000 | 62 | 2,9944 | 210 |
| 0.5 | 4.365.471 | 725.000 | 85 | 2,9544 | 361 |
| 0.6 | 5.238.565 | 375.000 | 37 | 3,0024 | 182 |
| 0.7 | 6.111.659 | 400.000 | 34 | 2,9933 | 188 |
| 0.8 | 6.984.754 | 325.000 | 24 | 3,0122 | 164 |
| 0.9 | 7.857.848 | 275.000 | 18 | 3,0334 | 135 |
| 1.0 | 8.730.942 | 275.000 | 16 | 3,0420 | 133 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 424,5 millones de parámetros en el backbone y pesos en bf16, el modelo ocuparía aproximadamente 0,85 GB solo en pesos; a ello hay que sumar el estado del muestreador y las activaciones.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizó con precisión mixta bf16, lo que sugiere GPUs con soporte bf16 (A100, H100 o RTX 30/40 series).
- Cabe en GPU de consumo: probablemente sí en cuanto a pesos, pero el repositorio no ofrece scripts de inferencia optimizados ni cuantizaciones, por lo que no se puede confirmar.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El formato es checkpoint de PyTorch Lightning, cargable con `torch.load` y el código de s-sahoo/duo.
- Latencia y throughput: no disponibles. El repositorio está orientado a análisis de entrenamiento, no a serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duo scaling medium (este) | 424,5 M | 1.024 | Difusión discreta (DiT) | Apache 2.0 | Hugging Face, checkpoints de investigación |
| Modelos autorregresivos tipo GPT-2 medium | ~355 M | 1.024 | Transformer autorregresivo | MIT / variable | Amplia, con cuantizaciones y serving |
| Modelos de difusión de texto tipo Diffusion-LM | variable | variable | Difusión continua/discreta | variable | Repositorios de investigación |

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparación cualitativa se limita al paradigma: Duo es un modelo de difusión discreta orientado a investigación, no un modelo de lenguaje autorregresivo listo para producción.

## Limitaciones y advertencias

- Entrenamiento incompleto: cada ejecución se detuvo antes del objetivo de 1.000.000 de pasos, por lo que los modelos no están completamente entrenados y su calidad es inferior a la de un modelo convergido.
- Orientado a investigación: el repositorio contiene checkpoints de PyTorch Lightning con estado del optimizador y del muestreador, no pesos en safetensors ni GGUF, lo que dificulta su uso en pipelines de inferencia estándar.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede evaluar su calidad como modelo de lenguaje.
- Idiomas: entrenado sobre OpenWebText, predominantemente en inglés; no se documenta soporte multilingüe.
- Contexto limitado: 1.024 tokens, insuficiente para tareas de contexto largo.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de difusión de texto, la generación puede producir contenido incoherente o inventado.
- Sesgos: no documentados por el autor; OpenWebText puede contener sesgos de la web abierta.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- Tamaño del repositorio: 1.584,4 GB, lo que requiere almacenamiento considerable para descargar todos los checkpoints.
- Sin pipeline declarado en Hugging Face: no hay `pipeline_tag`, lo que indica que la plataforma no lo reconoce como modelo listo para inferencia directa.

## Enlaces

- Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-medium
- Repositorio de código base: https://github.com/s-sahoo/duo
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
- Paper de referencia citado en la model card: D'Amico, Bocchi y Negri, *Implicit bias produces neural scaling laws in learning curves* (no se proporciona URL en la información disponible).
