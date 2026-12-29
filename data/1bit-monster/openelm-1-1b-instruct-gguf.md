# 1bit-MONSTER/OpenELM-1.1B-Instruct-GGUF

## Resumen
OpenELM-1.1B-Instruct-GGUF es un reempaquetado en formato GGUF (cuantización Q4_K_M) del modelo OpenELM-1_1B-Instruct de Apple, publicado por el usuario 1bit-MONSTER en Hugging Face. El modelo base es un transformer de aproximadamente 1.080 millones de parámetros orientado a instrucciones, pensado para ejecutarse en hardware modesto.

El repositorio concreto no cuantiza ni convierte los pesos: re-aloja sin cambios los bytes generados por RichardErkhov en el repositorio `RichardErkhov/apple_-_OpenELM-1_1B-Instruct-gguf`, y añade mediciones de rendimiento para el motor 1bit en Strix Halo. Su relevancia ahora es que permite ejecutar un modelo de Apple de ~1B parámetros en CPU y GPUs de gama baja mediante llama.cpp o el motor 1bit, aunque el propio autor advierte que esta cuantización Q4_K_M no alcanza su umbral de calidad (91,7 % de coincidencia top-1 frente al BF16).

La licencia del modelo base es la Apple Machine Learning Research License (AMLR), que restringe el uso a investigación científica no comercial y desarrollo académico. Para uso en producción con calidad de referencia se recomienda una cuantización Q8_0 o superior del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OpenELM) |
| Parametros totales | 1.079.891.456 (~1,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo incluido en este repo); el autor recomienda Q8_0 o superior |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr (Apple Machine Learning Research License), solo investigación no comercial |
| Formato de pesos | GGUF (`OpenELM-1_1B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento
OpenELM es una familia de modelos de lenguaje decoder-only desarrollada por Apple, basada en una arquitectura transformer convencional en la que la eficiencia se consigue distribuyendo los parámetros de forma no uniforme entre las capas y usando operaciones de atención y feed-forward optimizadas. El modelo base de esta ficha es la variante Instruct de 1,1B parámetros, afinada para seguir instrucciones.

En cuanto al entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), la información proporcionada no incluye esos detalles. El repositorio de 1bit-MONSTER no aporta datos de entrenamiento propios: se limita a re-alojar la cuantización de RichardErkhov y documentar mediciones de rendimiento del motor 1bit (pp512: 7356 tok/s; tg128: 234 tok/s en Strix Halo con backend Vulkan, mediciones de septiembre de 2026 cuyo backend ha sido eliminado). Según la model card, en la versión del motor 1bit OS v2026.49-rc1 el modelo no se ejecuta en la ruta HRX GPU debido a un nodo RMS_NORM por cabeza no soportado (issue #3554 del repositorio del motor).

## Capacidades
- Generación de texto en modo instruct (modelo afinado para instrucciones).
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño del modelo (~1B parámetros) y por el contexto no especificado.
- Ejecución local en CPU y en GPUs de baja potencia mediante GGUF (llama.cpp, Ollama u otros runners compatibles).
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.

## Casos de uso
- Evaluación de cuantizaciones y motores de inferencia: sirve como banco de pruebas para comparar la pérdida de calidad (KLD 0,0228, 91,7 % top-1) de Q4_K_M frente al BF16 del modelo original antes de adoptar una cuantización en un pipeline.
- Investigación académica sobre modelos compactos: por su licencia AMLR y su tamaño, encaja en estudios sobre eficiencia, destilación o análisis de arquitecturas tipo OpenELM en entornos sin fines comerciales.
- Prototipado de asistentes locales en portátiles: puede ejecutarse en CPU o GPU integrada para generar borradores de texto, resúmenes cortos o clasificación simple sin conexión a la nube.
- Pruebas de integración con el motor 1bit: el repositorio ofrece comandos de ejecución (`1bit serve -m ... --device hrx`) y métricas de rendimiento, útil para validar infraestructura antes de desplegar modelos mayores.
- Generación de código o texto en entornos de desarrollo sin acceso a internet: con un modelo de ~1B y cuantización Q4_K_M cabe en memoria y permite autocompletado o sugerencias básicas, aunque con calidad limitada.
- Experimentación con GPUs AMD Strix Halo: la documentación enlazada guía la ejecución local en Ryzen AI MAX+ 395, útil para probar despliegue en hardware de escritorio con memoria unificada.
- Benchmarking de throughput y latencia: los números pp512 y tg128 permiten comparar el rendimiento de distintas configuraciones de hardware y cuantizaciones en un caso reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad es interno del repositorio: la cuantización Q4_K_M obtiene un 91,7 % de coincidencia top-1 y un KLD medio de 0,0228 frente al BF16 de `apple/OpenELM-1_1B-Instruct` en 16 fragmentos de 512 tokens de wikitext-2 (CPU, 2026-11-29), por debajo del umbral del 95 % fijado por el autor.

## Requisitos de hardware
- VRAM estimada para inferencia en Q4_K_M: el repositorio ocupa 0,7 GB, por lo que la cuantización cabe en menos de 1 GB de memoria; una Q8_0 o mayor requeriría aproximadamente entre 1 y 2,5 GB.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 2 GB de VRAM (por ejemplo, GTX 1050, RTX 3050 o superiores) y también en GPUs integradas con memoria unificada.
- GPU recomendadas: no hay recomendaciones específicas en la información; se menciona AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S) con el motor 1bit.
- Opciones de despliegue: formato GGUF compatible con llama.cpp, Ollama y el motor 1bit (`1bit serve -m OpenELM-1_1B-Instruct.Q4_K_M.gguf --device hrx`). Compatible con endpoints de Hugging Face según los tags.
- Latencia y throughput: en Strix Halo con backend Vulkan (medición de 2026-09, backend ya retirado): pp512 7356 tok/s y tg128 234 tok/s. En la ruta HRX GPU el modelo falla en la versión 1bit OS v2026.49-rc1; se están remidiendo valores.
- Advertencia: en la versión actual del motor 1bit el modelo no se ejecuta en HRX GPU por un nodo RMS_NORM no soportado.

## Comparativa con modelos similares
No se han publicado datos comparativos en la información disponible. Por tamaño (~1,1B parámetros), los modelos de la misma categoría serían otros transformers decoder-only compactos (por ejemplo, OpenELM-450M, OpenELM-3B o modelos de ~1B de otros autores), pero la búsqueda no proporciona parámetros, contexto, rendimiento ni disponibilidad de esos alternativas, por lo que la comparativa no puede elaborarse con datos verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenELM-1.1B-Instruct (GGUF Q4_K_M, 1bit-MONSTER) | 1,08B | no disponible | 91,7 % top-1 vs BF16 (wikitext-2) | AMLR, solo investigación | HF, GGUF |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La cuantización Q4_K_M está por debajo del umbral de calidad fijado por el autor (91,7 % de coincidencia top-1 frente al 95 % exigido); para calidad de referencia se recomienda Q8_0 o superior.
- Licencia AMLR: uso restringido a investigación científica no comercial y desarrollo académico; prohibido el uso comercial, desarrollo de productos o integración en productos o servicios comerciales.
- El modelo base tiene ~1,08B parámetros, por lo que su razonamiento, coherencia en contexto largo y seguimiento de instrucciones complejas son limitados frente a modelos de mayor tamaño.
- No se especifican idiomas soportados ni longitud de contexto; no se puede asumir buen rendimiento en español ni en conversaciones multi-turno extensas.
- Riesgo de alucinación inherente a modelos de este tamaño; conviene validar las salidas en aplicaciones sensibles.
- En la versión 1bit OS v2026.49-rc1 el modelo no se ejecuta en la ruta HRX GPU (issue #3554); las métricas de rendimiento publicadas provienen de un backend Vulkan ya eliminado.
- Este repositorio no cuantiza ni convierte: re-aloja bytes de terceros (RichardErkhov) sin cambios, por lo que la trazabilidad del proceso original depende de dicho repositorio.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces
- Repositorio HF: https://huggingface.co/1bit-MONSTER/OpenELM-1.1B-Instruct-GGUF
- Modelo base: https://huggingface.co/apple/OpenELM-1_1B-Instruct
- Cuantización original: https://huggingface.co/RichardErkhov/apple_-_OpenELM-1_1B-Instruct-gguf
- Motor 1bit (GitHub): https://github.com/1bit-MONSTER/engine
- Issue del motor (HRX GPU / RMS_NORM): https://github.com/1bit-MONSTER/engine/issues/3554
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familia de modelos 1bit: https://huggingface.co/1bit-MONSTER#families
- Punto de partida: https://huggingface.co/1bit-MONSTER#start-here
