# balllvin/flint-heretic-mlx-4bit

## Resumen

`balllvin/flint-heretic-mlx-4bit` es una cuantización en 4 bits para el framework MLX del modelo base `RecursiveSI/flint`, una arquitectura de mezcla de expertos (MoE) orientada a generación de texto conversacional. La ficha corresponde a un derivado comunitario publicado por el usuario `balllvin`, no al modelo original, y su rasgo distintivo es la combinación de dos transformaciones: cuantización a 4 bits para ejecución en Apple Silicon mediante MLX y una variante "abliterated" (etiquetada como "heretic") que elimina o atenúa las capas de rechazo del modelo base.

El modelo se distribuye bajo licencia Apache 2.0 y con acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 22,6 GB, un tamaño coherente con pesos MoE cuantizados a 4 bits más ficheros auxiliares. La información pública disponible es muy limitada: no se detallan parámetros totales, longitud de contexto, composición del dataset ni resultados de benchmarks, por lo que esta ficha marca explícitamente como "no disponible" todos los datos no confirmados.

Su relevancia es acotada pero concreta: cubre el nicho de ejecución local de un MoE abliterado en hardware Apple, un caso de uso que no suele estar cubierto por las cuantizaciones GGUF estándar y que interesa a desarrolladores que quieren probar modelos sin filtros de rechazo en Mac con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según tags del repositorio; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); no se indican otros formatos en el repo |
| Idiomas soportados | inglés (`en` según tags); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (librería `mlx`); no se distribuye GGUF ni safetensors en este repo |

## Arquitectura y entrenamiento

El modelo base `RecursiveSI/flint` emplea una arquitectura de mezcla de expertos, según las etiquetas del repositorio. No se dispone de información pública sobre el número de expertos, la política de enrutamiento, la dimensión de las capas ni la profundidad de la red. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación.

La variante aquí publicada introduce dos modificaciones respecto al base. La primera es la cuantización a 4 bits en formato MLX, que reduce el peso en memoria para permitir inferencia en equipos Apple Silicon con memoria unificada. La segunda es la modificación "abliterated" (marcada como "heretic"), una técnica de edición de pesos que suele consistir en proyectar fuera las direcciones de activación asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder ciertos temas. No se documenta el método exacto de abliteración aplicado, ni el impacto medido sobre capacidades o seguridad.

## Capacidades

- Generación de texto conversacional en inglés, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y respuesta multi-turno: capacidad esperable en un modelo conversacional, aunque no hay evaluación publicada que la cuantifique.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los tags; no se declaran otros idiomas.
- Modo "thinking" o etiquetas de razonamiento: no disponible.
- Visión o audio: no disponible; el pipeline declarado es exclusivamente de texto.
- Comportamiento sin filtros de rechazo: consecuencia directa de la modificación "abliterated", sin métricas publicadas que lo cuantifiquen.

## Casos de uso

- Ejecución local en Mac con Apple Silicon: el formato MLX está optimizado para el framework de Apple, de modo que el modelo puede cargarse en memoria unificada sin depender de CUDA ni de servidores externos. Es el caso de uso principal de esta ficha.
- Investigación sobre abliteración: permite comparar el comportamiento del modelo base `RecursiveSI/flint` frente a la variante "heretic" en tareas de rechazo, utilidad y coherencia, siempre que se disponga de acceso al modelo original.
- Prototipado de asistentes conversacionales en inglés: el pipeline `conversational` y la licencia Apache 2.0 facilitan integrarlo en demos internas o cuadernos de experimentación.
- Evaluación de cuantización 4 bits en MoE: sirve para medir la degradación de calidad al pasar de precisión completa a 4 bits en un modelo de mezcla de expertos, un punto de interés técnico recurrente.
- Generación de texto en entornos con restricciones de red: al ser un modelo descargable y ejecutable localmente, encaja en escenarios sin conexión o con requisitos de privacidad.
- Estudio de sesgos y seguridad: al tratarse de un modelo sin filtros de rechazo, es útil como caso de análisis para equipos de evaluación de riesgos, no como modelo de producción orientado al público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de la variante abliterada frente al modelo base.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 22,6 GB en disco, por lo que se necesita al menos esa cantidad de memoria disponible para cargar los pesos; el consumo real en inferencia depende de la longitud de contexto y del tamaño del KV cache, no disponible.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1, M2, M3 y M4); no se declara soporte para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 32 GB o superior; en 16 GB el margen es muy ajustado dado el tamaño del repo.
- Opciones de despliegue: librería `mlx` de Apple; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos GGUF ni safetensors en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `balllvin/flint-heretic-mlx-4bit` | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | gated en Hugging Face |
| `RecursiveSI/flint` (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras cuantizaciones MLX 4 bits de MoE abliterados | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas. La única comparación directa posible es con el modelo base `RecursiveSI/flint`, del que no se han publicado especificaciones en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Modelo abliterado: la eliminación de capas de rechazo implica que el modelo puede generar contenido que el base rechazaría; no es apto para producción orientada al público sin filtros adicionales.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está verificado.
- Sesgos: no hay evaluación publicada de sesgos; la abliteración puede amplificar respuestas sesgadas o dañinas.
- Alucinación: sin benchmarks ni evaluación de fidelidad, el riesgo de alucinación es desconocido.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar casos de uso con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero la modificación abliterada y el acceso gated deben revisarse con el modelo base antes de desplegar.
- Soporte: se trata de un derivado comunitario con 4 descargas y 2 likes en el momento de la consulta; no hay garantía de mantenimiento ni de actualizaciones.
- Formato: exclusivamente MLX, lo que limita su uso fuera del ecosistema Apple.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/flint-heretic-mlx-4bit
- Modelo base: https://huggingface.co/RecursiveSI/flint (referenciado en los tags; no verificado en la búsqueda)
