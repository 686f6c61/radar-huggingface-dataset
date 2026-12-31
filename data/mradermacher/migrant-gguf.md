# mradermacher/MIGRANT-GGUF

## Resumen

MIGRANT-GGUF es la version cuantizada en formato GGUF del modelo MIGRANT (An-Xiao/MIGRANT), un modelo multimodal especializado en grounding multi-imagen aplicado a teledeteccion (remote sensing). Lo publica mradermacher, autor habitual de cuantizaciones GGUF para llama.cpp, y esta pensado para ejecutar el modelo original en hardware de consumo o en entornos con recursos limitados sin depender de GPUs de datacenter.

El modelo base resuelve un problema concreto: localizar y relacionar objetos o regiones entre varias imagenes de satelite o aerea simultaneamente, una tarea relevante para analisis geoespacial, monitorizacion de cambios y sistemas de informacion geografica. Con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), se situa en la categoria de modelos de 7-8B, lo que permite cuantizaciones de 3 a 8 GB y despliegue en GPU consumer.

La relevancia actual radica en que ofrece una capacidad especializada (grounding multi-imagen en teledeteccion) en un formato portable y con licencia Apache 2.0, lo que facilita su integracion en pipelines de analisis de imagenes satelitales sin necesidad de infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de transformers; arquitectura interna no detallada en la informacion) |
| Parametros totales | 7.615.616.512 (aprox. 7,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones). Se trata de un modelo multimodal de la libreria transformers con un proyector multimodal separado (mmproj) en las cuantizaciones GGUF, lo que confirma que combina un codificador visual con un modelo de lenguaje para procesar multiples imagenes y texto.

El entrenamiento se asocia a dos conjuntos de datos publicados por el autor del modelo base: An-Xiao/MIG-RS-Instruct (datos de instruccion para grounding en teledeteccion) y An-Xiao/MIG-RS-Bench (benchmark de evaluacion). No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion realizada por mradermacher emplea cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1); no habia cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Grounding multi-imagen: localizacion y relacion de objetos o regiones entre varias imagenes, orientado a teledeteccion.
- Procesamiento de imagenes remotas (satelite, aerea) junto con instrucciones en lenguaje natural.
- Generacion de texto conversacional en ingles (tag "conversational").
- Soporte multimodal mediante proyector mmproj en GGUF.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de tool calling, agentes, razonamiento multi-paso, codigo o matematicas: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun los metadatos.

## Casos de uso

- Monitorizacion de cambios geoespaciales: comparar imagenes satelitales de distintas fechas para localizar nuevas construcciones o cambios en el terreno, aprovechando la capacidad de grounding multi-imagen del modelo.
- Analisis de imagenes aereas en agricultura: identificar y localizar parcelas o cultivos entre varias capturas, con despliegue en estaciones locales gracias a las cuantizaciones de 3-8 GB.
- Deteccion de infraestructura en teledeteccion: localizar carreteras, edificios o instalaciones en imagenes de satelite mediante instrucciones en texto, integrable en pipelines de SIG.
- Asistencia en respuesta a desastres: procesar varias imagenes de una zona afectada para localizar areas danadas, ejecutando el modelo en hardware modesto sobre el terreno.
- Evaluacion e investigacion en grounding multimodal: usar el modelo junto con MIG-RS-Bench para reproducir o comparar resultados en tareas de grounding en teledeteccion.
- Prototipado en entornos sin GPU de datacenter: desplegar la version Q4_K_M (4,8 GB) en una GPU consumer para validar flujos de analisis de imagenes antes de escalar a infraestructura mayor.
- Clasificacion y descripcion de escenas remotas: generar descripciones en ingles de imagenes satelitales como paso previo a sistemas de indexacion o busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo base referencia el conjunto An-Xiao/MIG-RS-Bench, pero no se incluyen cifras de evaluacion en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~3,1 GB; Q4_K_S ~4,6 GB; Q4_K_M ~4,8 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB. Anadir ~0,8 GB (mmproj-Q8_0) o ~1,5 GB (mmproj-f16) para el proyector multimodal.
- GPU recomendadas: no disponibles de forma especifica en la informacion; por tamano, las cuantizaciones Q4-Q5 caben en GPUs consumer de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y las versiones f16 requieren GPUs de 16-24 GB o superiores (A100, H100 para mayor throughput).
- Cabe en GPU consumer: si, con cuantizaciones Q2_K a Q8_0; la f16 (15,3 GB) no cabe en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, entre otros); el modelo base usa transformers. No se mencionan vLLM ni TGI en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo base An-Xiao/MIGRANT (7,6B, licencia Apache 2.0, multimodal) es la alternativa directa en safetensors, y esta version GGUF es la opcion portable del mismo modelo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIGRANT-GGUF (mradermacher) | 7,6B | no disponible | no disponible | Apache 2.0 | GGUF, cuantizaciones 3,1-15,3 GB |
| An-Xiao/MIGRANT (base) | 7,6B | no disponible | no disponible | Apache 2.0 | safetensors (transformers) |
| Otros modelos de grounding multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Es una cuantizacion estatica: las versiones de baja precision (Q2_K, Q3_K) degradan la calidad; el propio autor recomienda Q4_K_S/Q4_K_M como equilibrio y advierte que Q3_K_M es de calidad inferior.
- No hay cuantizaciones imatrix/ponderadas publicadas por el autor en el momento de la publicacion, lo que puede limitar la calidad en bits bajos.
- Riesgo de alucinacion en la localizacion de objetos: no se han publicado metricas de evaluacion en la informacion disponible.
- La arquitectura y el contexto maximo no estan documentados, lo que dificulta estimar el comportamiento en imagenes de alta resolucion o conversaciones largas.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base y de los datasets asociados (MIG-RS-Instruct, MIG-RS-Bench).
- El proyector multimodal (mmproj) debe descargarse por separado; sin el, el modelo no procesa imagenes.
- El modelo esta especializado en teledeteccion; su rendimiento fuera de ese dominio no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MIGRANT-GGUF
- Modelo base: https://huggingface.co/An-Xiao/MIGRANT
- Dataset de instruccion: https://huggingface.co/datasets/An-Xiao/MIG-RS-Instruct
- Dataset de benchmark: https://huggingface.co/datasets/An-Xiao/MIG-RS-Bench
- Pagina de descargas del autor: https://hf.tst.eu/model#MIGRANT-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
