# MK4-Research/GeoSurfLM

## Resumen

GeoSurfLM (Geometric Surface Language Model, GSLM) es una arquitectura de investigación experimental publicada por MK4-Research, orientada al estudio de modelos de lenguaje recurrentes con una capa de salida factorizada por superficies. En lugar de una matriz de proyección densa hacia el vocabulario, cada una de las 2.048 palabras del vocabulario de TinyStories ocupa una celda de una rejilla de 45 × 46, y la puntuación de cada palabra se obtiene del producto de un perfil de fila (U) y un perfil de columna (Z) que evolucionan de forma recurrente mediante matrices específicas por token.

El proyecto es explícitamente un ejercicio de resultados negativos y prototipos a pequeña escala: el propio autor advierte de que los modelos no son competitivos con modelos de lenguaje convencionales en benchmarks generales. Se publican cinco checkpoints entrenados entre el 15 y el 20 de diciembre de 2026 sobre CPUs de dos ordenadores personales, con tres semillas por resultado primario y selección únicamente sobre datos de validación. El checkpoint más grande ronda los 10,1 millones de parámetros (41 MB en SafeTensors).

Su relevancia es metodológica más que práctica: documenta de forma reproducible once experimentos sobre representaciones estructuradas de vocabulario, memoria contextual recurrente y lecturas factorizadas, con verificación de conversión y trazabilidad completa de configuración, semillas y pérdidas de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente con estado CSI (Coordinate-Surface Interaction): estado U (K × 45) y Z (K × 46), actualización por token con matrices A_U[x], A_Z[x] de tamaño K × K y escrituras E_U[x], E_Z[x]; lectura mediante superficie P_t = U_tᵀ Z_t de 45 × 46 |
| Parametros totales | Entre 73 (checkpoint histórico v0.1) y 11.929.600 (csi-lag-k8-h8); checkpoint recurrente principal csi-recurrent-k16: 4.032.512; destilado k32: 10.160.128; híbrido k16-lowrank256: 4.929.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el estado recurrente se inicializa a cero y no se declara ventana máxima; la model card indica que el estado "olvida rápido") |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en SafeTensors en precisión de entrenamiento; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en); vocabulario de 2.048 palabras de TinyStories |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), acompañado de `config.json` y `tokenizer.json`; no es un modelo de Hugging Face Transformers y no requiere `trust_remote_code` |

## Arquitectura y entrenamiento

La arquitectura se describe en la model card con cuatro ecuaciones: `U_t = norm(A_U[x_t] · U_(t−1)) + E_U[x_t]`, `Z_t = norm(A_Z[x_t] · Z_(t−1)) + E_Z[x_t]`, con `norm(M) = M / sqrt(max(1, mean(M²)))`, y la superficie de predicción `P_t = U_tᵀ Z_t` de 45 × 46. La puntuación de cada palabra es `score_t[w] = b[w] + P_t[row(w), column(w)]`, seguida de softmax sobre las 2.048 palabras del vocabulario. Cada palabra del vocabulario dispone de sus propias matrices de transición K × K y de sus propias escrituras hacia las filas y columnas del estado.

La evolución del proyecto se documenta en tres fases: la visión original (v0.1) intentaba computar mediante interacción de valores sobre una superficie bidimensional sin atención ni capas densas, pero no conservaba contexto y predecía caracteres peor que un modelo unigrama; la fase CSI (v0.3 en adelante) introdujo la factorización por filas y columnas, que es una capa de salida factorizada de rango limitado y sí emplea multiplicación de matrices; la fase recurrente (v0.8 en adelante) convirtió U y Z en un estado transformado por cada palabra, eliminando el límite por pares de CSI ordinario. El autor señala que la lectura por superficie resultó ser la parte más débil del modelo y que el estado olvida rápidamente.

El entrenamiento se realizó sobre el dataset `roneneldan/TinyStories` en su versión por palabras (salvo el checkpoint histórico, entrenado sobre Tiny Shakespeare a nivel de carácter). Se ejecutaron once experimentos con tres semillas por resultado primario, plan escrito y hasheado antes de cada ejecución, y selección sobre validación. Los checkpoints publicados corresponden a la semilla 11 de cada experimento. La verificación de conversión reproduce cada pérdida de test registrada con un error máximo de 1,2 × 10⁻⁶ sobre 581.568 tokens de test puntuados, y las diferencias de logits frente al código original son de hasta 1,5 × 10⁻⁵.

## Capacidades

- Generación de texto autoregresiva a nivel de palabra sobre el dominio de TinyStories (inglés, vocabulario de 2.048 palabras).
- Trazabilidad interna de la predicción: la función `trace_text` expone la superficie de predicción (45 × 46), los perfiles de fila y los tokens más probables en cada paso.
- Modelado de lenguaje y evaluación de pérdida en nats por palabra (o por carácter en el checkpoint histórico).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Multilingüismo: únicamente inglés, y con vocabulario restringido a TinyStories.
- No dispone de modo de razonamiento extendido, visión, audio ni otras modalidades.
- No se carga con `transformers`; requiere el paquete propio `src/geosurflm` (solo PyTorch y safetensors).

## Casos de uso

- Estudio académico de capas de salida factorizadas: el modelo permite analizar empíricamente el compromiso entre el rango de la factorización (K) y la pérdida de test, comparando CSI ordinario (lag-table, 3,259 nats/palabra) frente a CSI recurrente (2,848 nats/palabra) en el mismo dataset.
- Investigación sobre memoria recurrente en modelos pequeños: la arquitectura aísla el efecto de un estado recurrente transformado por token sin atención, útil para medir velocidad de olvido y diseñar variantes con mejor retención.
- Reproducción de resultados negativos: el archivo de experimentos 01 a 11, con planes hasheados y tres semillas, sirve como caso de estudio de metodología reproducible en investigación de arquitecturas.
- Docencia y divulgación: la web interactiva con un modelo en el navegador (GeoSurfLM-Lab) permite mostrar cómo evoluciona una superficie de predicción paso a paso en un entorno didáctico.
- Prototipado de lecturas híbridas: el checkpoint híbrido (estado CSI más lectura low-rank convencional de rango 256, 2,307 nats/palabra) sirve de base para experimentar con combinaciones de estado recurrente y cabezas de salida clásicas.
- Validación de infraestructura de conversión: los scripts de conversión a SafeTensors y las comprobaciones de equivalencia de logits son reutilizables para verificar exportaciones de modelos de investigación no estándar.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son pérdidas de test (nats por token) sobre TinyStories, salvo el checkpoint histórico sobre Tiny Shakespeare:

| Checkpoint | Categoría | Datos | Parámetros | Pérdida de test |
|---|---|---|---:|---:|
| `gslm-v0.1-scalar-surface-k4` | histórico (GSLM original) | Tiny Shakespeare, caracteres | 73 | 3,414 nats/carácter |
| `csi-lag-k8-h8` | nativo, CSI con tabla de lag | TinyStories, palabras | 11.929.600 | 3,259 nats/palabra |
| `csi-recurrent-k16` | nativo, CSI recurrente | TinyStories, palabras | 4.032.512 | 2,848 nats/palabra |
| `csi-recurrent-k32-distilled` | destilado, CSI recurrente | TinyStories, palabras | 10.160.128 | 2,580 nats/palabra |
| `csi-recurrent-k16-lowrank256` | híbrido (estado CSI + lectura low-rank) | TinyStories, palabras | 4.929.536 | 2,307 nats/palabra |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La evaluación se realizó sobre 581.568 tokens de test.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los checkpoints; el mayor pesa 48 MB en SafeTensors (csi-lag-k8-h8) y el híbrido 20 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; el entrenamiento y la evaluación se ejecutaron en CPUs de dos ordenadores personales. Cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en equipos sin GPU dedicada.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no sigue la interfaz de `transformers` ni formatos GGUF. El despliegue se realiza con el paquete `src/geosurflm` (PyTorch y safetensors) y existe una demo en navegador en el Space GeoSurfLM-Lab.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos convencionales en la información disponible; el propio autor indica que los prototipos no son competitivos con modelos de lenguaje convencionales en benchmarks generales. La comparación interna entre variantes de la propia arquitectura es la siguiente:

| Modelo | Parámetros | Contexto | Pérdida de test | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| GeoSurfLM `csi-recurrent-k16` | 4.032.512 | No disponible | 2,848 nats/palabra | Apache 2.0 | Hugging Face (repo MK4-Research/GeoSurfLM) |
| GeoSurfLM `csi-recurrent-k32-distilled` | 10.160.128 | No disponible | 2,580 nats/palabra | Apache 2.0 | Hugging Face (mismo repo) |
| GeoSurfLM `csi-recurrent-k16-lowrank256` (híbrido) | 4.929.536 | No disponible | 2,307 nats/palabra | Apache 2.0 | Hugging Face (mismo repo) |
| GeoSurfLM `csi-lag-k8-h8` | 11.929.600 | No disponible | 3,259 nats/palabra | Apache 2.0 | Hugging Face (mismo repo) |

## Limitaciones y advertencias

- Modelo experimental a pequeña escala: el autor advierte explícitamente de que no es competitivo con modelos de lenguaje convencionales en benchmarks generales de lenguaje natural.
- No ha sido revisado por pares ni validado de forma independiente.
- El estado recurrente olvida rápido, lo que limita la coherencia en generaciones largas; no se declara una longitud de contexto máxima.
- La lectura por superficie resultó ser la parte más débil de la arquitectura, según la propia documentación del proyecto.
- Vocabulario restringido a 2.048 palabras de TinyStories y únicamente inglés; no es adecuado para texto general ni para otros idiomas.
- No es compatible con la API de `transformers` ni con los runners habituales (vLLM, llama.cpp, Ollama, TGI), lo que complica su integración en producción.
- Riesgo de alucinación no evaluado en la información disponible; el dominio de entrenamiento (cuentos infantiles sintéticos) hace previsible un comportamiento pobre fuera de ese dominio.
- Licencia Apache 2.0: permite uso comercial, pero el estado de investigación y la ausencia de validación independiente desaconsejan su uso en producción.
- Los checkpoints publicados corresponden a una única semilla (la 11) de cada experimento; la variabilidad entre semillas no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MK4-Research/GeoSurfLM
- Demo interactiva en el navegador (Space): https://huggingface.co/spaces/MK4-Research/GeoSurfLM-Lab
- Documentación de arquitectura: `architecture/timeline.md`, `architecture/overview.md`, `architecture/mathematics.md`, `architecture/implementation.md` (dentro del repositorio)
- Archivo de experimentos: `experiments/` (dentro del repositorio)
- Propuesta original: `proposal/` (dentro del repositorio)
- Verificación de conversión: `verification/conversion.json` (dentro del repositorio)
- Dataset de entrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
