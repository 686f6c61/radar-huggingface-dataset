# inferencerlabs/Qwen4-35B-A3B-MLX-Q9s

## Resumen

Qwen4-35B-A3B-MLX-Q9s es una cuantización de 9 bits del modelo Qwen/Qwen4-35B-A3B, publicada por inferencerlabs para su uso con la librería MLX de Apple. Se trata de un artefacto derivado, no de un modelo original: el autor no es el creador del modelo base, sino que aplica una compresión de pesos orientada a la inferencia en hardware Apple Silicon (chips de la serie M). El modelo base emplea una arquitectura MoE (mezcla de expertos) con 35.000 millones de parámetros totales y 3.000 millones activos por token, y admite entradas de imagen y texto (pipeline image-text-to-text).

La relevancia de esta publicación es práctica: permite ejecutar un modelo multimodal de gran tamaño en equipos Mac de gama alta con un consumo de memoria en torno a 40 GiB, según las mediciones del autor. La cuantización Q9 mantiene una perplejidad de 1,20312 y una precisión de token del 97,80 % respecto al modelo base, lo que la sitúa como la opción de mayor fidelidad de la tabla publicada. El repositorio ocupa 3,9 GB, un tamaño reducido que sugiere que parte de los pesos se transmiten por streaming desde el almacenamiento en lugar de residir íntegramente en memoria.

El modelo está etiquetado únicamente para inglés y no se especifica licencia en la información disponible, lo que constituye una limitación importante para cualquier uso en producción. La fecha de creación del repositorio es el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Qwen4; etiqueta `qwen4_moe` |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 9 bits (Q9, ~9 bpw); el autor publica tambien referencias a Q3, Q4, Q5, Q6 y Q8 |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors, libreria MLX |
| Modalidad | imagen-texto-a-texto (image-text-to-text) |
| Tamano del repositorio | 3,9 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35.000 millones de parámetros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste computacional de la inferencia manteniendo la capacidad del modelo completo. La modalidad declarada es image-text-to-text, por lo que incorpora codificación visual además del procesamiento de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La aportación concreta de esta publicación es la cuantización. El autor indica que empleó una versión modificada de MLX y que los n-gramas se transmiten por streaming desde el almacenamiento para reducir la huella de memoria; esto explica que el repositorio ocupe solo 3,9 GB pese a representar un modelo de 35B en 9 bits. La tabla de calidad publicada muestra una progresión clara: Q3 es inutilizable (perplejidad 168,0, precisión de token 43,45 %), Q4 ya alcanza 1,33593 de perplejidad y 91,65 % de precisión, y a partir de Q6 las diferencias se estrechan hasta que Q9 iguala la perplejidad del modelo base (1,20312) con un 97,80 % de precisión de token y un 9,60 % de divergencia perdida.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entradas multimodales imagen-texto (pipeline image-text-to-text).
- Razonamiento y generación de código: el autor mide un modo de decodificación con MTP (multi-token prediction) específicamente sobre tareas de programación.
- Decodificación especulativa mediante MTP, activable en los controles del motor de inferencia, que eleva el throughput de forma notable.
- Capacidades multilingües: limitadas al inglés según las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local sobre Mac: el modelo puede generar y completar código en inglés con un throughput de hasta ~90 tokens/s en un M3 Ultra con MTP activado, lo que lo hace viable para autocompletado interactivo y revisión de fragmentos sin depender de la nube.
- Análisis de documentos con imágenes en equipos Apple: al ser image-text-to-text, permite procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales, todo dentro del equipo del usuario.
- Prototipado de aplicaciones multimodales: desarrolladores que trabajan con MLX pueden validar flujos de imagen y texto con un modelo de 35B sin necesidad de GPU dedicada, usando un Mac de gama alta como estación de desarrollo.
- Investigación sobre cuantización: la tabla de perplejidad y precisión de token por nivel de bits sirve como referencia para estudiar el impacto de la compresión en modelos MoE multimodales.
- Inferencia privada y sin conexión: al ejecutarse íntegramente en local, es adecuado para entornos donde los datos no pueden salir del dispositivo, como borradores de documentación técnica o análisis de material sensible.
- Evaluación comparativa de decodificación especulativa: el modo MTP documentado permite medir en condiciones reales la ganancia de throughput frente a la decodificación estándar en hardware Apple Silicon.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). La única tabla disponible mide la fidelidad de la cuantización respecto al modelo base:

| Cuantizacion (bpw) | Perplejidad | Precision de token | Divergencia perdida |
|---|---|---|---|
| Q3 | 168,0 | 43,45 % | 72,57 % |
| Q4 | 1,33593 | 91,65 % | 17,28 % |
| Q5 | 1,23437 | 95,05 % | 17,28 % |
| Q6 | 1,21875 | 96,65 % | 12,03 % |
| Q8 | 1,21875 | 97,65 % | 9,92 % |
| Q9 | 1,20312 | 97,80 % | 9,60 % |
| Base | 1,20312 | 100 % | 0,000 % |

Rendimiento de inferencia medido por el autor en un M3 Ultra:

| Configuracion | Throughput | Memoria |
|---|---|---|
| 500 tokens, sin MTP | ~59 tokens/s | ~40,4 GiB |
| 500 tokens (codigo), con MTP | ~90 tokens/s | ~40,9 GiB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: en torno a 40,4 GiB sin MTP y 40,9 GiB con MTP, según las mediciones del autor en un M3 Ultra.
- Hardware recomendado: Apple Silicon de gama alta con al menos 48 GB de memoria unificada; el M3 Ultra es la referencia medida. Un Mac con 64 GB o más ofrece margen para el sistema y el contexto.
- GPU consumer: no aplica en el sentido habitual, ya que el formato MLX está pensado para Apple Silicon. No cabe en GPUs consumer de NVIDIA por formato, no por tamaño.
- Opciones de despliegue: librería MLX y la aplicación Inferencer v2.5.7 (versión probada por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~59 tokens/s en modo estándar y ~90 tokens/s con MTP en tareas de código, sobre M3 Ultra.
- El streaming de n-gramas desde almacenamiento reduce la huella de memoria, pero exige almacenamiento rápido para no degradar la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Q9s (esta ficha) | 35B | 3B | no disponible | no disponible | MLX safetensors, 9 bits |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | safetensors |
| Otras cuantizaciones del mismo autor (Q4, Q5, Q6, Q8) | 35B | 3B | no disponible | no disponible | MLX safetensors |

No se dispone de información sobre modelos alternativos comparables en la documentación proporcionada, por lo que la comparativa se limita a las variantes del propio modelo base y sus cuantizaciones.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en producción.
- Idioma: el repositorio declara únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: inherente a los modelos generativos; el autor incluye un descargo explícito y recomienda verificar la información antes de tomar decisiones importantes.
- Artefacto derivado: el autor no es el creador del modelo base y no se responsabiliza de daños, pérdidas o inexactitudes derivadas de su uso.
- Dependencia de hardware: el formato MLX limita su uso a Apple Silicon; no es portable a ecosistemas CUDA sin conversión.
- Streaming desde almacenamiento: el rendimiento depende de la velocidad del disco; un almacenamiento lento puede degradar la latencia de forma significativa.
- Sin datos de benchmarks estándar: no hay evidencia publicada sobre MMLU, HumanEval o GSM8K, lo que dificulta comparar su calidad con alternativas.
- Contexto no documentado: se desconoce la ventana de contexto máxima, un dato crítico para aplicaciones de conversación larga o análisis de documentos extensos.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inferencerlabs/Qwen4-35B-A3B-MLX-Q9s
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Vídeos de demostración: https://youtube.com/xcreate
- Aplicación Inferencer: https://inferencer.com
- Repositorio MLX: https://github.com/ml-explore/mlx
