# Mixpeek/omnishotcut-v1-5-safetensors

## Resumen

OmniShotCut v1.5 es un modelo de deteccion de cortes de plano (shot boundary detection) en video desarrollado por el UVA Computer Vision Lab. Este repositorio, publicado por Mixpeek, no introduce cambios en el modelo: redistribuye los pesos originales en formato safetensors para permitir su carga sin ejecutar pickle, una practica recomendada por seguridad en pipelines de produccion.

El checkpoint contiene 255 tensores con nombres, formas y valores identicos a los del fichero original `OmniShotCut_ckpt.pth`, con un peso de aproximadamente 211 MB (0,2 GB en el repositorio). La tarea que aborda es la segmentacion temporal de video en planos, un paso previo habitual en indexacion, busqueda y analisis de contenido audiovisual.

Su relevancia es practica: facilita la integracion segura del modelo en entornos donde no se desea deserializar ficheros pickle, manteniendo la licencia MIT del modelo fuente y sin alterar el comportamiento del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (checkpoint de 211.193.836 bytes en safetensors; 211.261.519 bytes en el .pth original) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (255 tensores); el original esta en .pth |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas de atencion, cabecera de deteccion) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). Se sabe que el modelo procede de `uva-cv-lab/OmniShotCut_v1.5`, revision `1bc678977ad48c65d57d600296d95f97c1be293f`, y que el articulo asociado es OmniShotCut, arXiv 2604.24762.

La unica innovacion tecnica documentada en este repositorio es el propio formato de empaquetado: los 255 tensores se conservan con los mismos nombres, formas y valores que en el checkpoint original, omitiendo los argumentos de entrenamiento. Un fichero safetensors contiene solo tensores y no codigo, por lo que puede cargarse sin ejecutar pickle.

## Capacidades

- Deteccion de cortes de plano (shot boundary detection) en video.
- Segmentacion temporal de contenido audiovisual en planos.
- Carga segura de pesos sin deserializacion de pickle.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues.
- No se documenta ningun modo especial (thinking, audio, vision adicional) en la informacion disponible.

## Casos de uso

- Segmentacion previa a indexacion de video: el modelo identifica cortes de plano para dividir un archivo en unidades temporales antes de extraer metadatos y embeddings en un buscador de video.
- Creacion de capitulos y marcadores automaticos: se aplica sobre materiales largos para generar marcas de corte que alimentan interfaces de navegacion por planos.
- Deteccion de anuncios o inserts: la localizacion de cortes permite aislar transiciones abruptas y revisar tramos sospechosos en flujos de video.
- Pipeline de edicion asistida: un editor automatico usa los cortes detectados para proponer puntos de montaje o resumenes sin requerir revision manual.
- Auditoria de contenido en produccion: al cargarse en safetensors, el modelo se integra en entornos con politicas que prohiben pickle, reduciendo el riesgo de ejecucion de codigo durante la inferencia.
- Investigacion en analisis de video: sirve como componente base para estudios que requieren segmentacion temporal reproducible y con pesos verificables por sha256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint ocupa unos 211 MB en precisiones de almacenamiento, pero no se indica el pico de memoria durante la ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni similares).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mixpeek/omnishotcut-v1-5-safetensors | no disponible | no disponible | no disponible | MIT | Hugging Face |
| uva-cv-lab/OmniShotCut_v1.5 | no disponible | no disponible | no disponible | MIT | Hugging Face (checkpoint .pth) |
| Otras alternativas de shot boundary detection | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo de deteccion de cortes, su comportamiento depende del dominio de entrenamiento, que no se detalla.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero no se informa de la precision (F1, recall) de la deteccion.
- El repositorio no especifica idiomas ni limitaciones de contexto; el modelo es de video, no de texto.
- Licencia MIT con copyright (c) 2026 UVA Computer Vision Lab; MIT permite uso comercial, pero conviene conservar el aviso de licencia al redistribuir.
- El fichero safetensors omite los argumentos de entrenamiento del checkpoint original, por lo que no sirve para reanudar entrenamiento tal cual.
- Se trata de una redistribucion de terceros (Mixpeek), no del repositorio oficial del autor; para trazabilidad debe verificarse el sha256 del fichero original.
- No hay informacion sobre procesamiento de audio, subtitulos ni deteccion de escenas semanticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mixpeek/omnishotcut-v1-5-safetensors
- Modelo base: uva-cv-lab/OmniShotCut_v1.5 (revision 1bc678977ad48c65d57d600296d95f97c1be293f)
- Articulo: OmniShotCut, arXiv 2604.24762
- Repositorio de codigo de los autores: commit `7d5c774b977cf65cc64d0a4186c044b93c1b3753` (con licencia MIT en `LICENSE`)
