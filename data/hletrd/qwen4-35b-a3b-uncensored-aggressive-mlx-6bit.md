# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario hletrd en Hugging Face. El modelo base es un transformer de mezcla de expertos (qwen4_moe) con 35 mil millones de parametros totales y 3B activos por token, disenado para generacion de texto conversacional. Esta variante ha sido modificada (etiquetada como "uncensored" y "abliterated", con un ajuste adicional "Aggressive") para reducir los rechazos de contenido, lo que la hace relevante para usuarios que necesitan modelos sin filtros de alineacion estrictos en entornos controlados.

La cuantizacion a 6 bits con MLX la orienta al ecosistema de Apple Silicon, donde permite ejecutar el modelo en Macs con memoria unificada elevada mediante la libreria MLX de Apple. El repositorio, de 47.1 GB, ha acumulado 1.095 descargas desde su creacion el 8 de diciembre de 2026. El acceso esta restringido (gated): es necesario aceptar las condiciones del autor en Hugging Face para descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35B (segun denominacion del modelo; no verificado) |
| Parametros activos | 3B (segun denominacion del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) dentro de un transformer, con 35B parametros totales de los que aproximadamente 3B se activan por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. Esta variante mantiene esa arquitectura y aplica una cuantizacion de 6 bits mediante la libreria MLX de Apple, disenada especificamente para ejecucion en Apple Silicon.

El repositorio incorpora modificaciones de tipo "abliterated" y un ajuste etiquetado como "Aggressive" orientadas a eliminar o reducir el comportamiento de rechazo del modelo base. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el metodo exacto de abliteracion aplicado en esta variante. Tampoco se detalla si la cuantizacion se realizo tras las modificaciones o antes.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Respuesta a instrucciones con alineacion relajada (sin rechazos por contenido).
- Razonamiento y resolucion de problemas (heredado del modelo base Qwen4).
- Generacion de codigo y soporte de matematicas (capacidades esperadas del modelo base; no verificadas en esta variante).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- **Generacion creativa sin filtros**: escritura de ficcion, guiones o contenido narrativo donde el modelo base rechazaria material sensible; la variante abliterada permite explorar estos dominios en entornos controlados de investigacion.
- **Investigacion sobre alineacion y seguridad**: analisis de como varian las respuestas al eliminar las capas de rechazo, comparando el modelo original con esta variante para estudiar sesgos y comportamientos emergentes.
- **Desarrollo local en Apple Silicon**: ejecucion mediante MLX en Macs con 64 GB o mas de memoria unificada, aprovechando la cuantizacion de 6 bits para reducir el footprint en un 25% aproximado respecto a FP16.
- **Prototipado de chatbots internos**: despliegue en entornos empresariales cerrados donde se necesita un asistente conversacional sin restricciones tematicas para pruebas de concepto.
- **Generacion de codigo en local**: si el modelo base conserva la capacidad de codigo de Qwen, la variante puede usarse en pipelines de desarrollo local sin conexion a la nube.
- **Red teaming y pruebas de robustez**: evaluacion de la resistencia de sistemas de moderacion frente a un modelo que no rechaza prompts adversarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: 47.1 GB de archivo de pesos; en Apple Silicon se requiere aproximadamente 50-55 GB de memoria unificada para carga completa y margen para contexto.
- **GPU recomendadas**: Apple Silicon (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas); no orientado a GPU NVIDIA (formato MLX).
- **Consumer GPU**: no es viable en GPUs de consumo con 24 GB (RTX 4090) por el tamano del modelo y el formato MLX.
- **Opciones de despliegue**: libreria MLX (mlx-lm) en macOS; no compatible con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit | 35B (3B activos) | no disponible | Apache 2.0 | MLX safetensors | Gated, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache 2.0 | safetensors | Abierto en Hugging Face |
| Otras variantes MLX 6bit de Qwen MoE | no disponible | no disponible | no disponible | MLX | no disponible |

El modelo base Qwen4-35B-A3B es la alternativa directa: misma arquitectura, con alineacion estandar y multiplataforma. Esta variante sacrifica portabilidad (solo MLX) y filtros de seguridad a cambio de un comportamiento sin rechazos.

## Limitaciones y advertencias

- **Sesgos y contenido**: el ajuste "Aggressive" y la abliteracion reducen los filtros de seguridad, con riesgo elevado de generar contenido ofensivo, sesgado o inapropiado; no recomendada para aplicaciones de cara al publico.
- **Alucinacion**: como cualquier modelo de 35B, presenta riesgo de fabricar informacion; el ajuste agresivo puede incrementarlo al reducir la autocorreccion.
- **Contexto e idiomas**: no se especifica longitud de contexto ni idiomas soportados en la informacion disponible.
- **Licencia**: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar las condiciones del autor en Hugging Face.
- **Plataforma**: requiere exclusivamente Apple Silicon con MLX; no ejecutable en sistemas Linux/NVIDIA sin conversion previa, lo que limita su uso en produccion estandar.
- **Verificacion**: no se han publicado benchmarks ni evaluaciones de calidad; los parametros (35B/3B) no estan verificados segun la propia ficha del repositorio.

## Enlaces

- [Hugging Face: hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- Repositorio de MLX: no disponible en la informacion proporcionada.
