# McG-221/Muse-Glimmer-1.5-30B-Unbound-oQ4e-fp16

## Resumen

Muse-Glimmer-1.5-30B-Unbound-oQ4e-fp16 es una cuantización en formato MLX de 4 bits (variante `oQ4e`) del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound, publicada por el usuario McG-221. Su propósito es permitir la ejecución local del modelo original de 30.000 millones de parámetros en hardware Apple Silicon mediante la librería `mlx` y el runtime `mlx-vlm`, reduciendo el uso de memoria frente a los pesos en precisión completa.

Se trata de una conversión de pesos, no de un modelo entrenado desde cero: no aporta datos nuevos de entrenamiento ni cambios en la arquitectura respecto al modelo base. La model card es mínima y no documenta la arquitectura, el contexto, los idiomas ni la licencia del modelo original.

Su relevancia es acotada: la ficha existe para facilitar la inferencia cuantizada en Macs con chip de la serie M, aunque el repositorio no presenta descargas ni valoraciones en el momento de la consulta y la información técnica publicada es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound) |
| Parametros totales | 30B (según el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, formato `oQ4e` (MLX), con pesos complementarios en fp16 según el nombre del repositorio |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX (compatible con `mlx` y `mlx-vlm`), cuantización oQ4e |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base. El nombre del repositorio indica 30.000 millones de parámetros, pero no se especifica si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) u otra topología, ni el número de capas, dimensiones o mecanismo de atención.

Tampoco hay datos sobre el entrenamiento: no se indica el volumen de tokens, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La única información técnica relevante es el proceso de cuantización: los pesos del modelo base se han convertido a MLX con cuantización de 4 bits en el esquema `oQ4e`, pensado para Apple Silicon y ejecutable con `mlx-vlm`.

## Capacidades

- Inferencia local en Apple Silicon mediante MLX y `mlx-vlm`.
- Generación de texto (capacidad implícita del modelo base, no documentada en el repositorio).
- El sufijo `vlm` del runtime sugiere soporte de visión-lenguaje, aunque no está confirmado en la model card.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Ejecución local en Mac con chip de la serie M: el formato MLX y la cuantización de 4 bits reducen la huella de memoria de un modelo de 30B, permitiendo probarlo en equipos Apple Silicon sin GPU dedicada.
- Prototipado de aplicaciones de visión-lenguaje en local: el uso de `mlx-vlm` apunta a pipelines de imagen y texto ejecutados íntegramente en el dispositivo.
- Evaluación comparativa de cuantizaciones: útil para medir la pérdida de calidad de `oQ4e` frente a los pesos originales del modelo base.
- Desarrollo sin conexión y con privacidad de datos: al ejecutarse localmente, los prompts no salen del equipo.
- Investigación sobre cuantización en MLX: permite reproducir y analizar el impacto del esquema `oQ4e` en un modelo de 30B.
- Integración en scripts de Python con `mlx` para tareas de generación de texto en local, siempre que se valide previamente la calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: con cuantización de 4 bits, el peso de los 30B ocupa aproximadamente 15-18 GB, más el overhead de activaciones y KV cache; se recomienda al menos 24-32 GB de memoria unificada.
- Hardware recomendado: Mac con chip Apple M1/M2/M3/M4 Pro, Max o Ultra; los modelos con 32 GB o más son el mínimo práctico.
- GPU dedicadas (NVIDIA/AMD): no aplicable directamente, ya que el formato es específico de MLX para Apple Silicon.
- Opciones de despliegue: `mlx` y `mlx-vlm` en macOS; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-oQ4e-fp16 | 30B | No disponible | MLX oQ4e | No disponible | Hugging Face (0 descargas) |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 30B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otras cuantizaciones MLX de 30B (p. ej. 4-bit generales) | 30B | Variable | MLX 4-bit | Según modelo base | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos concretos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, idiomas ni licencia; antes de usarlo en producción hay que consultar la ficha del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound.
- La cuantización de 4 bits introduce pérdida de precisión frente a los pesos originales; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado potencialmente por la cuantización.
- El repositorio no registra descargas ni valoraciones, por lo que no hay evidencia comunitaria de calidad o estabilidad.
- Uso comercial: imposible determinarlo sin la licencia del modelo base; debe verificarse antes de cualquier despliegue.
- Compatibilidad restringida a Apple Silicon y al ecosistema MLX; no es portable directamente a entornos CUDA sin reconversión.
- No hay información sobre sesgos conocidos ni sobre limitaciones idiomáticas.

## Enlaces

- Hugging Face: https://huggingface.co/McG-221/Muse-Glimmer-1.5-30B-Unbound-oQ4e-fp16
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
