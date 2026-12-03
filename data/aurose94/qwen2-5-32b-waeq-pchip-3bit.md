# auRose94/Qwen2.5-32B-waeq-pchip-3bit

## Resumen

Qwen2.5-32B-waeq-pchip-3bit es una codificación del modelo Qwen2.5-32B de Alibaba Qwen en la que las matrices de pesos se almacenan como ecuaciones en lugar de como números. Cada página de 512 pesos se representa mediante una curva cuantílica monótona PCHIP de ocho nudos más coordenadas empaquetadas a 3 bits, y cada grupo de capas incluye además una trayectoria continua en profundidad. El resultado es un archivo de 12,41 GiB que ocupa 4,92 veces menos que el checkpoint BF16 original de 32,76 mil millones de parámetros.

El modelo lo publica auRose94 dentro del proyecto waeq (weights-as-equations), una herramienta de cuantización extrema orientada a reducir el almacenamiento y el footprint de carga. No se trata de un modelo nuevo ni de un fine-tune: es un derivado del Qwen2.5-32B original bajo licencia Apache 2.0, y al cargarse se materializa como un LM causal de estilo HuggingFace que genera tokens.

Su relevancia es experimental y metodológica: demuestra que es posible almacenar un modelo de 32B en unos 12 GiB con 3,25 bits por parámetro y mantener una salida codiciosa coherente, a costa de un aumento de perplejidad del 21 % (de 2,9854 a 3,6249) frente a la fuente BF16. Es, por tanto, un artefacto para investigar compresión de pesos, no una opción recomendada para producción de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-32B); codificación waeq con códec `spline_quantile` (curva PCHIP monótona de 8 nudos por página de 512 pesos) |
| Parametros totales | 32,76 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del Qwen2.5-32B base) |
| Tipos de cuantizacion | 3 bits (3,25 bits por parámetro); el mismo codificador ofrece variantes de 4,25 y 6,25 bits en otros archivos |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 (el código waeq es MIT) |
| Formato de pesos | `.waeq` (archivo `v2_hybrid_pchip_3b.waeq`, 12,41 GiB); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es el transformer decoder-only de Qwen2.5-32B, sin cambios en su topología. Lo diferencial es la capa de codificación: el archivo contiene 7 grupos de trayectoria y 323 tensores independientes. Cada página de 512 pesos se sustituye por una curva cuantílica monótona PCHIP de ocho nudos con coordenadas de 3 bits, y cada grupo de capas conserva una trayectoria continua en profundidad (spline de identidad, es decir, se mantiene cada página real). No hubo reentrenamiento, RLHF ni DPO: es una transformación puramente de compresión sobre los pesos del checkpoint original.

La cuantización es round-to-nearest, sin compensación de error estilo GPTQ/AWQ y sin datos de calibración. El formato es la versión 0.2.0 de waeq y requiere waeq v0.5.0 o posterior para cargarse. El archivo incluye un manifiesto con SHA-256 del payload (`9b5268c9...394210`) y del propio archivo (`13bd9bd2...683faf`), verificables con `waeq inspect --verify`. La decodificación materializa los pesos completos por capa en tiempo de ejecución, de modo que el ahorro es de almacenamiento y de footprint de carga, no de ancho de banda de memoria por token.

## Capacidades

- Generación de texto autoregresiva: el archivo se carga como un LM causal de estilo HuggingFace y produce tokens coherentes en decodificación codiciosa.
- Razonamiento y explicación técnica: la continuación de ejemplo sobre splines cúbicas y oscilaciones de Runge es gramatical y conceptualmente correcta.
- Herencia de las capacidades del Qwen2.5-32B base (código, matemáticas, multilingüismo, tool calling), si bien la información disponible no las detalla ni las valida para esta codificación.
- Verificación de integridad: comparación página a página contra el checkpoint fuente mediante coseno con `waeq verify`.
- No se documentan en la información disponible modos de thinking, visión, audio ni soporte explícito de agentes para este artefacto.

## Casos de uso

- Investigación en compresión de pesos: servir como punto de la curva calidad/tamaño (3,25 bits) para comparar con las variantes de 4,25 y 6,25 bits del mismo modelo y con otros esquemas de cuantización.
- Almacenamiento de largo plazo en repositorios: mantener una copia de 12,41 GiB de un modelo de 32B en lugar del checkpoint BF16, reduciendo el coste de almacenamiento y de transferencia.
- Despliegue en entornos con RAM limitada pero sin requisitos de latencia: cargando en bf16 con `residency="disk_stream"` necesita unos 70 GB de RAM libre, muy por debajo de lo que exigiría materializar el modelo completo en memoria.
- Validación de pipelines de cuantización: usar `waeq verify` para comprobar que el archivo sigue correspondiendo al checkpoint fuente tras moverlo o copiarlo.
- Pruebas de robustez frente a degradación: evaluar cómo afecta un aumento de perplejidad del 21 % a tareas concretas (generación codiciosa, clasificación, extracción) antes de decidir el nivel de bits adecuado.
- Docencia y demostraciones: ilustrar el concepto de pesos como ecuaciones y curvas PCHIP con un modelo de escala real, sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

Evaluación teacher-forced sobre 8 pasajes fijos (1.006 tokens), emparejada contra la fuente bf16, en CPU y en bf16:

| Metrica | Fuente (bf16) | Archivo 3 bits | Diferencia |
|---|---:|---:|---:|
| Perplejidad | 2,9854 | 3,6249 | ratio 1,214x |
| dNLL vs fuente | — | — | +0,194 +/- 0,027 |
| Coseno de logits | — | 0,9044 | — |
| Acuerdo top-1 | — | 72,5 % | — |

Para contextualizar, el mismo codificador a 3 bits cuesta un factor de 2,02 en Qwen2.5-1.5B-Instruct y 1,91 en el híbrido Qwen3.5-9B; en este modelo, 4,25 bits cuesta 1,07x y 6,25 bits resulta indistinguible de la fuente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: la CLI genera en float32 sobre CPU y necesitaría unos 130 GB de RAM con caché de pesos; la API de Python en bf16 con `disk_stream` requiere unos 70 GB de RAM libre.
- GPU recomendadas: no disponible; la validación es solo en CPU porque el stack ROCm de la máquina de desarrollo es inestable. La ruta de síntesis en GPU tiene test unitario pero sin cifras de rendimiento.
- Cabe en GPU de consumo: no en su forma actual; el ahorro es de almacenamiento, no de memoria en ejecución, ya que los pesos se materializan por capa.
- Opciones de despliegue: exclusivamente la librería waeq (v0.5.0 o posterior) mediante `EquationCausalLM`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / bits | Perplejidad (misma eval) | Licencia |
|---|---|---:|---:|---|
| Qwen2.5-32B (fuente) | 32,76B | BF16 | 2,9854 | Apache 2.0 |
| Qwen2.5-32B-waeq-pchip-3bit | 32,76B | waeq, 3,25 bits | 3,6249 | Apache 2.0 |
| Qwen2.5-32B-waeq-pchip-6bit | 32,76B | waeq, 6,25 bits | indistinguible de la fuente | Apache 2.0 |
| Qwen2.5-1.5B-Instruct (mismo codificador, 3 bits) | 1,5B | waeq, 3 bits | factor 2,02 vs su fuente | Apache 2.0 |
| Qwen3.5-9B híbrido (mismo codificador, 3 bits) | 9B | waeq, 3 bits | factor 1,91 vs su fuente | no disponible |

La comparación con esquemas como GPTQ o AWQ no está disponible en la información proporcionada, más allá de la nota de que este archivo no emplea compensación de error ni calibración.

## Limitaciones y advertencias

- Pérdida de calidad real: +0,194 nats de NLL y perplejidad un 21 % superior; el propio autor lo sitúa en el extremo bajo de la curva medida.
- Cuantización round-to-nearest sin compensación de error (GPTQ/AWQ) ni datos de calibración, lo que limita la fidelidad frente a otros métodos.
- La evaluación se apoya en solo 8 pasajes fijos (1.006 tokens); diferencias inferiores a dos errores estándar deben leerse como "sin diferencia medida".
- Validación únicamente en CPU; la ruta de GPU carece de benchmarks.
- No reduce el ancho de banda de memoria por token: los pesos se materializan por capa en ejecución, por lo que no acelera la inferencia ni permite desplegarlo en GPUs de consumo.
- Dependencia de una librería específica (waeq) y de una versión mínima (v0.5.0); no es compatible con el ecosistema estándar de safetensors, GGUF o vLLM.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; se heredan los del Qwen2.5-32B base.
- Idiomas soportados y longitud de contexto no documentados para este artefacto.
- Licencia Apache 2.0 permite uso comercial, pero la calidad degradada hace desaconsejable su uso en producción sensible sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/Qwen2.5-32B-waeq-pchip-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Variante de 6 bits: https://huggingface.co/auRose94/Qwen2.5-32B-waeq-pchip-6bit
- Repositorio waeq: https://github.com/auRose94/waeq
- Release waeq v0.5.0: https://github.com/auRose94/waeq/releases/tag/v0.5.0
