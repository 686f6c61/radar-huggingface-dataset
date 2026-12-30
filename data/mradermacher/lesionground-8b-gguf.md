# mradermacher/LesionGround-8B-GGUF

## Resumen

LesionGround-8B-GGUF es la version cuantizada en formato GGUF de LesionGround-8B, un modelo multimodal de vision y lenguaje desarrollado por Alibaba DAMO Academy, orientado a imagen medica, grounding 3D y localizacion de lesiones. La cuantizacion la ha realizado mradermacher, un autor conocido por publicar conversiones GGUF de modelos open source para su uso en llama.cpp y entornos de inferencia local.

El modelo base pertenece a la familia Qwen3-VL, segun las etiquetas de la model card, y cuenta con 8.190.735.360 parametros. Resuelve tareas de localizacion de lesiones y grounding tridimensional sobre imagenes medicas, un nicho donde la mayoria de modelos generalistas carecen de capacidades especificas. Su relevancia actual radica en que permite desplegar un modelo medico multimodal de 8B en hardware de consumo mediante cuantizacion GGUF, sin depender de infraestructura en la nube.

Esta ficha describe la version cuantizada; los datos de arquitectura, entrenamiento y licencia del modelo original no estan detallados en la informacion disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como Qwen3-VL, multimodal vision-lenguaje) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, ademas de mmproj Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (con ficheros mmproj para el componente multimodal) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas del repositorio lo identifican como un modelo de la familia Qwen3-VL, es decir, un transformer multimodal de vision y lenguaje, con 8.190.735.360 parametros totales. No se especifica si emplea mezcla de expertos, atencion lineal u otras innovaciones.

Tampoco se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni el proceso de ajuste para tareas de grounding 3D y localizacion de lesiones. La model card de esta version se limita a documentar el proceso de cuantizacion estatica: los ficheros se generaron con quantize_version 2 y conversion de tipo hf, sin cuantizaciones ponderadas ni imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto multimodal a partir de imagenes, con etiquetas especificas de medical-imaging.
- Grounding 3D y localizacion de lesiones sobre imagenes medicas (3d-grounding, lesion-localization).
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidades de Qwen3-VL heredadas del modelo base, aunque no detalladas en la informacion disponible.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Localizacion de lesiones en imagenes medicas: el modelo puede recibir una imagen y devolver coordenadas o regiones de interes para lesiones, aprovechando su entrenamiento especifico en lesion-localization.
- Grounding 3D en volumenes medicos: aplicable a tareas de identificacion de estructuras o anomalias en reconstrucciones tridimensionales, segun la etiqueta 3d-grounding.
- Asistencia a radiologos en triaje: uso como segunda opinion automatizada para priorizar estudios con hallazgos, desplegado en local con GGUF para cumplir requisitos de privacidad de datos medicos.
- Investigacion en imagen medica: evaluacion de modelos multimodales de 8B en tareas de grounding sin necesidad de GPU de datacenter, gracias a las cuantizaciones Q4_K_S y Q4_K_M de 4,9 y 5,1 GB.
- Docencia y prototipado clinico: despliegue en equipos con GPU de consumo para demostraciones de localizacion de lesiones en entornos controlados.
- Pipelines de analisis por lotes: integracion en llama.cpp o servidores compatibles con GGUF para procesar conjuntos de imagenes medicas en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,4 GB; Q3_K_S ~3,9 GB; Q4_K_S ~4,9 GB; Q4_K_M ~5,1 GB; Q5_K_M ~6,0 GB; Q6_K ~6,8 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB. Hay que sumar el fichero mmproj (0,9 GB en Q8_0 o 1,3 GB en f16) para el componente multimodal.
- Cabe en GPU de consumo: si, con cuantizaciones Q4 y superiores en tarjetas de 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090). Las versiones Q2 y Q3 pueden caber en 6 GB.
- GPU recomendadas: RTX 4090 o A100/H100 para f16 o Q8_0 con margen; RTX 3060/4070 para Q4_K_M.
- Opciones de despliegue: llama.cpp y servidores basados en GGUF; Ollama si se importa el GGUF; vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (vision-lenguaje medico con grounding 3D) ni datos de rendimiento para establecer comparaciones.

## Limitaciones y advertencias

- Solo ingles declarado; el rendimiento en otros idiomas, incluido el castellano, no esta garantizado.
- Licencia no disponible en la informacion: no se puede confirmar si permite uso comercial o si impone restricciones adicionales. Verificar la licencia del modelo base antes de usarlo en produccion.
- Uso en ambito medico: se trata de un modelo de investigacion; no debe emplearse como diagnostico autonomo sin validacion clinica y supervision profesional.
- Riesgo de alucinacion: como modelo generativo, puede producir localizaciones o descripciones erroneas, especialmente con imagenes fuera de distribucion.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card; para tareas medicas se recomienda Q5_K_M o superior.
- Las cuantizaciones ponderadas e imatrix no estaban disponibles en el momento de la publicacion.
- No se han publicado resultados de benchmarks que respalden el rendimiento clinico del modelo.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/mradermacher/LesionGround-8B-GGUF
- Modelo base: https://huggingface.co/Alibaba-DAMO-Academy/LesionGround-8B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#LesionGround-8B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
