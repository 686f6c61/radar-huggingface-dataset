# mradermacher/SpatialLadder-3B-GGUF

## Resumen

SpatialLadder-3B-GGUF es la version cuantizada en formato GGUF del modelo SpatialLadder-3B, desarrollado originalmente por hongxingli y distribuida por el usuario mradermacher. Se trata de un modelo multimodal con 3.085.938.688 parametros (aproximadamente 3,1 mil millones) orientado a tareas que combinan comprension espacial y vision, como indica el sufijo "Spatial" y la presencia de ficheros mmproj para el componente visual.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de vision-lenguaje de 3B de parametros en hardware de consumo gracias a las cuantizaciones GGUF, que reducen el peso desde los 6,3 GB de la version f16 hasta 1,4 GB en Q2_K. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta etiquetado para ingles y para uso conversacional.

Al ser una ficha de una version cuantizada, gran parte de los detalles de arquitectura y entrenamiento del modelo original no aparecen en la model card; se indica explicitamente como "no disponible" cuando es el caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal con componente visual; tipo transformer no confirmado en la informacion) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,1B) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ficheros mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para el componente multimodal) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original SpatialLadder-3B. Los metadatos y la model card indican que es un modelo multimodal (los ficheros mmproj son el proyector multimodal empleado por llama.cpp para modelos de vision) y que la libreria asociada es transformers. El numero de parametros totales (3.085.938.688) corresponde al modelo base antes de la cuantizacion.

No se proporcionan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otros metodos de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational".
- Procesamiento de imagenes y entrada multimodal, gracias a los ficheros mmproj-Q8_0 y mmproj-f16 incluidos en el repositorio.
- Razonamiento espacial, deducido de la denominacion "SpatialLadder" del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Idiomas: ingles.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Analisis de imagenes en local: el modelo puede recibir imagenes junto a prompts de texto usando los ficheros mmproj y ejecutarse con llama.cpp en una GPU de consumo gracias a las cuantizaciones Q4_K_M (2,0 GB), lo que lo hace adecuado para prototipos de vision por computador sin servicios en la nube.
- Asistentes conversacionales sobre contenido visual: al ser un modelo de 3B con soporte conversacional, puede gestionar dialogos multi-turno con imagenes adjuntas para tareas de descripcion o preguntas sobre escenas, siempre en ingles.
- Clasificacion y etiquetado de imagenes en pipelines internos: su tamano reducido permite procesar lotes de imagenes en servidores sin GPU de gama alta, usando la version Q8_0 (3,4 GB) para mayor calidad.
- Prototipado rapido de aplicaciones de razonamiento espacial: la naturaleza "Spatial" del modelo original sugiere utilidad en tareas de comprension de relaciones espaciales entre objetos, aunque no se documentan benchmarks que lo confirmen.
- Despliegue en entornos con recursos limitados: la version Q2_K (1,4 GB) permite ejecutar el modelo en CPUs o GPUs con 4 GB de VRAM, adecuado para demos educativas o entornos de desarrollo.
- Fine-tuning o evaluacion comparativa base: al estar bajo Apache 2.0 y en formato GGUF, puede servir como base para pruebas de cuantizacion y comparativas de calidad-perdida en pipelines de investigacion sobre modelos multimodales pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye metricas de MMLU, HumanEval, GSM8K ni de tareas multimodales, y tampoco se facilita informacion sobre latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB para Q2_K, 2,0 GB para Q4_K_M, 3,4 GB para Q8_0 y 6,3 GB para f16, ademas de 0,9 a 1,4 GB adicionales para el fichero mmproj si se usa la parte multimodal.
- GPUs recomendadas: cualquiera con 4-8 GB de VRAM es suficiente para las cuantizaciones bajas y medias; una RTX 3060, RTX 4060 o superior permite Q4_K_M o Q5_K_M con margen. No es necesario A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; incluso puede ejecutarse en CPU con llama.cpp para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (compatible con GGUF), LM Studio; vLLM y TGI no estan indicados de forma directa en la informacion, aunque pueden requerir conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| SpatialLadder-3B-GGUF (este) | ~3,1B | no disponible | Si (mmproj) | Apache 2.0 | GGUF |
| hongxingli/SpatialLadder-3B | ~3,1B | no disponible | Si | Apache 2.0 | safetensors (pesos originales) |
| mradermacher/SpatialLadder-3B-i1-GGUF | ~3,1B | no disponible | Si | Apache 2.0 | GGUF con quants weighted/imatrix |

La comparativa con otros modelos multimodales de ~3B (como LLaVA o Qwen2-VL de menor escala) no se puede realizar con datos verificables en la informacion suministrada; se indica como no disponible.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente en ingles; no hay evidencia de soporte para castellano u otros idiomas.
- Alucinacion: al ser un modelo de ~3B, es esperable una mayor tendencia a alucinar que modelos de 70B o superiores, aunque no se documentan tasas concretas.
- Sesgos: no se proporciona informacion sobre sesgos conocidos.
- Contexto: no se especifica longitud de contexto, lo que impide garantizar ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y las atribuciones requeridas.
- Cuantizacion: las versiones Q2_K y Q3_K pueden degradar la calidad; la model card recomienda Q4_K_S o Q4_K_M como compromiso rapido, y Q8_0 o Q6_K para mejor calidad.
- Componente multimodal: es necesario descargar el fichero mmproj correspondiente y usar herramientas compatibles con modelos multimodales en GGUF (llama.cpp reciente); si se omite, se pierde la entrada visual.
- No hay datos de benchmarks ni de rendimiento en produccion, por lo que cualquier evaluacion debe realizarse de forma empirica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SpatialLadder-3B-GGUF
- Modelo original: https://huggingface.co/hongxingli/SpatialLadder-3B
- Quants weighted/imatrix: https://huggingface.co/mradermacher/SpatialLadder-3B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ de mradermacher sobre peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
