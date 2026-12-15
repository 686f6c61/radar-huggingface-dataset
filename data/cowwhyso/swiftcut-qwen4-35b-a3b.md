# cowWhySo/SwiftCut-Qwen4-35B-A3B

## Resumen

SwiftCut-Qwen4-35B-A3B es un checkpoint experimental derivado de Qwen4-35B-A3B (modelo MoE multimodal de Qwen) publicado por el usuario independiente cowWhySo. No es un modelo entrenado desde cero ni un modelo podado: es una edicion de pesos que aplica una delta de bajo rango extraida de otro derivado, Swift-Qwen4-35B-A3B, sobre 71 matrices de atencion del modelo base. La edicion conserva la arquitectura, el numero de parametros, los tensores de vision y los tensores MTP del Qwen4 original.

El interes tecnico reside en el metodo: SVD aleatorizado para retener como maximo dos direcciones por matriz seleccionada, calculando `base + 1 × (B @ A)` en FP32 y convirtiendo directamente a FP16. Solo esas 71 matrices pasan de BF16 a FP16; el resto del checkpoint permanece intacto. La evidencia publicada se limita a un experimento previo de matematicas (Q3 fijo) donde se midio una reduccion del 18,53 % en tokens generados sin perdida de aciertos (48/48).

Es relevante como pieza de investigacion sobre edicion de pesos y eficiencia de razonamiento en modelos MoE multimodales, no como modelo listo para produccion: el propio autor advierte de que el constructor de la release no ha ejecutado benchmarks sobre estos ficheros y que las salidas deben tratarse como no confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (denominacion del modelo base; no se detalla desglose) |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el checkpoint publicado; el autor indica que la cuantizacion es una exportacion separada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors mixto BF16/FP16 (71 matrices en FP16, resto en BF16); repo de 38,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer de mezcla de expertos con capacidad multimodal (pipeline image-text-to-text) y tensores MTP (multi-token prediction). No se realizo entrenamiento por gradiente para este derivado; la unica transformacion es la edicion de pesos descrita.

El metodo aplica SVD aleatorizado sobre la delta entre Swift-Qwen4 y Qwen4, reteniendo hasta dos direcciones por matriz en 71 matrices de atencion. La reconstruccion se calcula en FP32 como `base + 1 × (B @ A)` y se convierte a FP16. El identificador de investigacion del build es `first_2`. Se incluye una subcarpeta `tokenizer-compat` para su uso con Transformers, y el autor advierte de que un loader puede volver a convertir esas matrices a BF16, por lo que conviene verificar los dtypes en tiempo de ejecucion antes de comparar resultados.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto), heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matematico con modo de pensamiento: la evidencia publicada mide tokens generados y tokens antes del marcador de cierre de pensamiento (etiquetas think).
- Capacidad MoE con activacion dispersa (segun la arquitectura del base).
- Soporte de tool calling, agentes y multi-step reasoning: no confirmado en la informacion disponible para este derivado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, MTP): los tensores de vision y MTP se conservan sin editar, pero no se documenta su comportamiento tras la edicion.

## Casos de uso

- Investigacion en edicion de pesos: reproducir el pipeline de SVD aleatorizado sobre la delta de Swift-Qwen4 y medir el efecto de retener una o dos direcciones por matriz en tareas de razonamiento.
- Estudio de eficiencia de razonamiento en matematicas: comparar el numero de tokens generados por el modelo base y por SwiftCut en conjuntos como GSM8K y MATH-500, replicando el experimento Q3 documentado (48/48 aciertos, 18,53 % menos tokens).
- Analisis de dtypes y carga en Transformers: validar el comportamiento de un checkpoint mixto BF16/FP16 con la subcarpeta `tokenizer-compat` y detectar si el loader reconvierte las 71 matrices a BF16.
- Auditoria de integridad de checkpoints: usar `BUILD.json` y `SHA256SUMS` para verificar hashes de shards, rangos de bytes no editados y checksums de salida en pipelines de validacion de artefactos.
- Base para experimentos de destilacion de delta: extraer los factores FP32 (3,03 MiB) y aplicarlos a otras variantes del modelo base para estudiar transferibilidad de la edicion.
- Evaluacion de riesgos en modelos derivados: servir el checkpoint en un entorno aislado para medir alucinacion y deriva de comportamiento frente al Qwen4 original antes de considerar cualquier uso posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre este paquete exportado. El autor indica explicitamente que el constructor de la release no ha ejecutado benchmarks sobre estos ficheros. La unica evidencia disponible corresponde a un experimento previo con cuantizacion Q3 fija:

| Metrica | Base | SwiftCut | Variacion |
|---|---|---|---|
| Problemas de matematicas resueltos (holdout) | 48/48 | 48/48 | 0 |
| Tokens generados totales | 27.884 | 22.717 | -18,53 % |
| GSM8K (24 preguntas) | no disponible | no disponible | -10,68 % |
| MATH-500 (24 preguntas enteras seleccionadas) | no disponible | no disponible | -20,38 % |
| Tokens antes del marcador de cierre de pensamiento | no disponible | no disponible | -26,07 % |

El autor advierte de que estas mediciones no establecen ahorros en codigo, planificacion, escritura, otros dominios, tiempo de pared ni en este paquete exportado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 35B parametros totales en BF16 el checkpoint completo ocupa aproximadamente 70 GB, por lo que la inferencia en precision nativa requiere al menos 80 GB de VRAM; el repo publicado pesa 38,4 GB, lo que sugiere pesos en menor precision o empaquetado parcial, sin detalle en la ficha.
- GPU recomendadas: A100 80GB o H100 80GB para carga completa en BF16; no se documenta soporte en consumer GPU.
- Cabe en consumer GPU: no disponible; con cuantizacion a 4 bits el modelo rondaria 18-20 GB, lo que podria caber en RTX 4090 (24 GB), pero el autor no publica pesos cuantizados y senala que la cuantizacion es una exportacion separada.
- Opciones de despliegue: Transformers con `AutoModelForMultimodalLM` y `device_map="auto"` (ejemplo oficial de la model card); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B | 35B (MoE, activos no disponibles) | No disponible | 48/48 en holdout de matematicas (experimento Q3 previo); sin benchmarks del paquete | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B (MoE) | No disponible | Referencia del experimento: 48/48, 27.884 tokens | Apache 2.0 (segun derivado) | Hugging Face |
| Swift-Qwen4-35B-A3B | 35B (MoE) | No disponible | Fuente de la delta aplicada; sin datos comparativos en la ficha | No disponible | Hugging Face |

## Limitaciones y advertencias

- El autor declara que las salidas deben tratarse como no confiables: el constructor de la release no ha ejecutado benchmarks sobre estos ficheros.
- La evidencia de ahorro de tokens proviene de un experimento Q3 fijo y solo cubre matematicas; no se extrapola a codigo, planificacion, escritura, tiempo de pared ni a este paquete.
- Checkpoint mixto BF16/FP16: un loader puede reconvertir las 71 matrices editadas a BF16, alterando el comportamiento respecto a lo medido; hay que verificar dtypes en tiempo de ejecucion.
- El repositorio de investigacion en GitHub puede requerir acceso de colaborador, lo que limita la reproducibilidad.
- Pesos privados: la model card indica que se necesita una cuenta autenticada para acceder a los pesos.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero se acompanan los ficheros de licencia y atribucion upstream; las modificaciones del publicador estan en `CHANGES.md` y deben revisarse antes de redistribuir.
- Modelo experimental v0.2 con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Repositorio de investigacion: https://github.com/whit3rabbit/qwen4-weight-lab
- Snapshot de evidencia: https://github.com/whit3rabbit/qwen4-weight-lab/tree/3636cd9e52dad887650e09f54b9e10fe5b2970b2/evidence
- Metodo (holdout): https://github.com/whit3rabbit/qwen4-weight-lab/blob/3636cd9e52dad887650e09f54b9e10fe5b2970b2/docs/04-holdout.md
- Notebook de construccion: https://github.com/whit3rabbit/qwen4-weight-lab/blob/main/notebooks/05_build_adaptive1.ipynb
