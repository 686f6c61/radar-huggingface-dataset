# mradermacher/nerbot-sentinel-nano-GGUF

## Resumen

Nerbot Sentinel Nano es un modelo multimodal de 3.400 millones de parámetros (3,4 B), orientado a ciberseguridad y a despliegue en el borde (edge y movil), cuyo autor original es nerdados. La versión aquí descrita es una cuantización estática en GGUF realizada por mradermacher a partir del modelo base `nerdados/nerbot-sentinel-nano`. El repositorio incluye tanto los pesos cuantizados en formato GGUF como los suplementos multimodales `mmproj` necesarios para procesar imágenes, lo que permite ejecutar el modelo en entornos con recursos limitados mediante llama.cpp u otros motores compatibles con GGUF.

El modelo se apoya en la familia Granite Vision (según las etiquetas de la model card) y está etiquetado como conversacional, multimodal y compatible con vLLM y con endpoints. Su relevancia actual radica en que ofrece capacidades multimodales y de análisis de seguridad en un tamaño que cabe en GPUs de consumo e incluso en dispositivos móviles, con cuantizaciones que van desde 1,5 GB (Q2_K) hasta 6,9 GB (f16). Soporta inglés, portugués, español y francés.

La licencia es la nerdados-community-license, una licencia propia del autor que conviene revisar antes de cualquier uso comercial. No se han publicado resultados de benchmarks en la información disponible, ni detalles sobre el número de tokens de entrenamiento o la composición del dataset.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetada como granite-vision en la model card; multimodal) |
| Parámetros totales | 3.402.836.480 (3,4 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, más mmproj en Q8_0 y f16 |
| Idiomas soportados | Inglés (en), portugués (pt), español (es), francés (fr) |
| Licencia | nerdados-community-license (licencia propia, marcada como "other") |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors en el modelo base |
| Tamaño del repositorio | 32,5 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas de la model card, que la asocian a la familia Granite Vision y la describen como multimodal. Se trata, por tanto, de un modelo capaz de procesar entradas de texto e imagen, con un componente de proyección multimodal (`mmproj`) que en las cuantizaciones de mradermacher se distribuye por separado (versiones Q8_0 de 0,8 GB y f16 de 1,3 GB).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. Las cuantizaciones son estáticas (convert_type: hf, quantize_version: 2); el autor de las cuantizaciones indica que no hay disponibles cuantizaciones ponderadas con imatrix en el momento de la publicación.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, portugués, español y francés.
- Procesamiento multimodal de imágenes mediante los suplementos `mmproj`, orientado a tareas de análisis visual.
- Enfoque específico en ciberseguridad y análisis tipo "sentinel" (detección y monitorización), según las etiquetas del modelo.
- Compatibilidad declarada con vLLM y con endpoints compatibles, lo que facilita su integración en servicios de inferencia.
- Orientación a despliegue en el borde y en dispositivos móviles por su tamaño reducido (3,4 B de parámetros).
- Soporte de conversación (tag "conversational").
- No se documenta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Monitorización de seguridad en el borde: el modelo puede ejecutarse en dispositivos con poca memoria (desde 1,5 GB en Q2_K) para analizar texto o capturas de pantalla y generar alertas en entornos con conectividad limitada.
- Análisis de imágenes en movilidad: gracias a los suplementos `mmproj`, puede procesar imágenes capturadas por un dispositivo móvil y devolver descripciones o clasificaciones, útil en aplicaciones de inspección o verificación.
- Asistente conversacional multilingüe: con soporte para en, pt, es y fr, puede atender conversaciones multi-turno en atención al cliente o soporte técnico en cualquiera de esos idiomas.
- Triaje de incidentes de ciberseguridad: puede resumir y clasificar texto de logs o informes de incidentes en un pipeline de seguridad, actuando como primer filtro antes de la revisión humana.
- Despliegue en entornos con GPU de consumo: las cuantizaciones Q4_K_M (2,2 GB) permiten servir el modelo en GPUs de gama media o en CPU con llama.cpp, reduciendo costes de infraestructura.
- Prototipado rápido con vLLM: al ser compatible con vLLM, puede integrarse en servicios de inferencia existentes para validar casos de uso multimodales antes de escalar a modelos mayores.
- Aplicaciones offline en dispositivos: su tamaño compacto permite empaquetar el modelo en aplicaciones de escritorio o móviles que necesiten funcionar sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB (Q2_K), 2,2 GB (Q4_K_M), 2,9 GB (Q6_K) y 3,7 GB (Q8_0) para los pesos; hay que sumar entre 0,8 y 1,3 GB si se usa el componente multimodal `mmproj`.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para las cuantizaciones intermedias; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores pueden ejecutar las cuantizaciones de mayor calidad con holgura. Para f16 (6,9 GB) se recomienda al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs de consumo actuales con 4 GB o más de VRAM, usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama (a través de GGUF), vLLM (compatibilidad declarada) y otros motores compatibles con GGUF. Los ficheros `mmproj` deben cargarse junto con el modelo para las funciones multimodales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia de categoría, se trata de un modelo multimodal de ~3,4 B de parámetros, un segmento en el que compiten modelos pequeños de visión-lenguaje, pero no se dispone de datos verificados de esos modelos en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nerbot Sentinel Nano (este) | 3,4 B | No disponible | nerdados-community-license | GGUF, safetensors |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia nerdados-community-license es una licencia propia del autor; es imprescindible revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento en tareas de ciberseguridad, razonamiento o multimodalidad.
- El modelo es de tamaño reducido (3,4 B), lo que limita su capacidad de razonamiento complejo y aumenta el riesgo de alucinación en comparación con modelos mayores.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar casos de uso con entradas largas.
- El soporte multilingüe se limita a en, pt, es y fr; no se garantiza un rendimiento uniforme en los cuatro idiomas.
- No se documentan mecanismos de tool calling ni de razonamiento multi-paso, por lo que no debe asumirse su disponibilidad en producción.
- Las cuantizaciones de menor tamaño (Q2_K, Q3_K_S) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/nerbot-sentinel-nano-GGUF
- Modelo base: https://huggingface.co/nerdados/nerbot-sentinel-nano
- Página de descargas del cuantizador: https://hf.tst.eu/model#nerbot-sentinel-nano-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub del cuantizador: https://github.com/mradermacher
