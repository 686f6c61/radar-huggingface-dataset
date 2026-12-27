# HarfStudio/Unlimited-OCR-2-GGUF

## Resumen

Unlimited-OCR-2-GGUF es la distribucion en formato GGUF del modelo de OCR y parseo de documentos Unlimited-OCR-2, desarrollado originalmente por Baidu y convertido a GGUF por HarfStudio, empresa responsable de la aplicacion de escritorio HarfStudio (OCR y edicion de PDF sin conexion para macOS y Windows). El repositorio publica los tres ficheros que consume la aplicacion: el modelo de lenguaje cuantizado en Q8_0 y Q6_K y el proyector de vision en F16, todos con sus hashes SHA-256 verificables.

El modelo base es un modelo multimodal de 2.934.734.080 parametros (aproximadamente 2,93 mil millones) orientado a lectura de paginas y parseo de documentos. Su rasgo tecnico diferencial es la rotacion de atencion con posiciones 2D conscientes de la pagina ("page2d"), una innovacion que exige una version parcheada de llama.cpp para funcionar.

La relevancia de esta ficha es doble: permite ejecutar un OCR de calidad en local sin enviar documentos a la nube y documenta un caso poco habitual en el ecosistema GGUF, el de un modelo que no se puede ejecutar con llama.cpp estandar porque la conversion omite el indice de atencion dispersa y el router y el runtime necesita un parche explicito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer con atencion densa en la conversion GGUF; atencion dispersa con indexer y router en el modelo original |
| Parametros totales | 2.934.734.080 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), Q6_K (6 bits); proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (licencia de Baidu, sin modificar) |
| Formato de pesos | GGUF (llama.cpp); los pesos originales del modelo base estan en safetensors en dos shards |

Ficheros publicados en el repositorio:

| Fichero | Contenido | Tamano (bytes) |
|---|---|---|
| `harf-ocr2-q8.gguf` | Modelo de lenguaje, Q8_0, para equipos con 16 GB de memoria o mas | 3.126.140.160 |
| `harf-ocr2-q6.gguf` | Modelo de lenguaje, Q6_K, para equipos con menos memoria y GPU de 8 GB | 2.613.276.160 |
| `harf-ocr2-vision.gguf` | Proyector de vision en F16, necesario junto a cualquiera de los dos anteriores | 825.245.888 |

## Arquitectura y entrenamiento

El modelo base `baidu/Unlimited-OCR-2` se estructura en dos componentes: un modelo de lenguaje y un proyector de vision que adapta las imagenes a la entrada del primero. El modelo incorpora atencion dispersa con un indexer y un router, y rota la atencion mediante posiciones 2D dependientes de la pagina ("page2d"). La conversion a GGUF se realizo desde los pesos oficiales de Baidu en la revision `cb16b920ec2249c4b280f3aa67942e00b5099122`, con `convert_hf_to_gguf.py` (modelo de lenguaje a bf16, proyector a F16) y `llama-quantize` para Q8_0 y Q6_K, mediante el script `scripts/convert_model_v2.sh` de HarfStudio.

El convertidor descarta 109 tensores correspondientes al indexer y al router de atencion dispersa, por lo que los ficheros GGUF ejecutan atencion densa en su lugar; segun la model card, no se modifico nada mas. La conversion es determinista en Apple Silicon (repetirla en un Mac reproduce los mismos bytes), mientras que en otras plataformas el fichero Q6_K puede variar; por eso los ficheros se generaron en Mac. No aparece en la informacion disponible ningun dato sobre volumen de tokens, composicion del dataset de entrenamiento ni uso de RLHF o DPO.

La ejecucion requiere llama.cpp en el commit `5f490d7bfe78844e6390c869454c149fd7e003a8` con el parche `patches/llama.cpp/0001-unlimited-ocr2-page2d.patch` del repositorio de HarfStudio. Un llama.cpp sin parche carga los ficheros pero no produce resultados utiles.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre paginas e imagenes de documentos.
- Parseo de documentos: lectura de la estructura de la pagina aprovechando las posiciones 2D page-aware.
- Procesamiento multimodal: el proyector de vision convierte la imagen en representaciones para el modelo de lenguaje.
- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Ejecucion completamente local y sin conexion a traves de llama.cpp (filosofia de la aplicacion HarfStudio).
- Verificacion de integridad de los pesos mediante tamanos y SHA-256 declarados, con fichero `SHA256SUMS` compatible con `shasum -a 256 -c`.
- No consta soporte de tool calling, agentes, modo pensamiento ni otros idiomas distintos de los que cubra el modelo base; no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivo administrativo: procesar lotes de PDF escaneados en local, convirtiendo cada pagina en texto estructurado sin enviar documentos fuera del equipo, apostando por un modelo de 2,93 mil millones de parametros que cabe en equipos de escritorio.
- Editor de PDF con OCR integrado: es el escenario para el que se publican estos ficheros, ya que HarfStudio los descarga, comprueba su tamano y SHA-256 y los ejecuta con el llama.cpp parcheado.
- Extraccion de datos de facturas y formularios: la combinacion de proyector de vision y modelo de lenguaje permite leer campos sobre paginas con maquetacion variable aprovechando las posiciones 2D.
- Verificacion de integridad en cadena de suministro de modelos: el repositorio expone los hashes de los pesos originales de Baidu y de las cuantizaciones, lo que permite auditar que HarfStudio ejecuta exactamente lo que publica.
- Procesamiento en equipos con 8 GB de GPU: la variante Q6_K (2,61 GB) esta pensada expresamente para equipos con menos memoria, lo que habilita OCR local en estaciones de trabajo modestas.
- Reproducibilidad de conversiones GGUF: el script de conversion y la nota de determinismo en Apple Silicon sirven como referencia para quien necesite regenerar y comparar los propios ficheros.
- Auditoria de energia y privacidad en entornos regulados: al no requerir llamadas a servicios externos, encaja en entornos donde los documentos no pueden salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para Q8_0: modelo de lenguaje de 3,13 GB mas proyector de 0,83 GB; la model card lo recomienda para equipos con 16 GB de memoria o mas.
- VRAM/memoria para Q6_K: modelo de lenguaje de 2,61 GB mas proyector de 0,83 GB; recomendado para equipos con menos memoria y GPU de 8 GB.
- Cabe en GPU de consumo de 8 GB con la cuantizacion Q6_K (suma de ambos ficheros inferior a 3,5 GB).
- Opciones de despliegue: llama.cpp en el commit `5f490d7bfe78844e6390c869454c149fd7e003a8` con el parche `0001-unlimited-ocr2-page2d.patch`; no se menciona soporte en vLLM, Ollama ni TGI.
- Render del proyector: los ficheros se generaron en Apple Silicon, por lo que se espera funcionamiento en macOS; no se aportan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-OCR-2-GGUF (HarfStudio) | 2.934.734.080 | no disponible | GGUF (Q8_0, Q6_K) | MIT | Hugging Face, 836 descargas |
| Unlimited-OCR-2 (base, Baidu) | no disponible | no disponible | safetensors (2 shards) | MIT | Hugging Face, repositorio oficial |
| Unlimited-OCR (version previa, Baidu) | no disponible | no disponible | no disponible | MIT | GitHub `baidu/Unlimited-OCR` |

Los datos comparativos de rendimiento no estan disponibles; la diferencia conocida entre las dos primeras filas es el formato y la necesidad de llama.cpp parcheado en la version GGUF.

## Limitaciones y advertencias

- Requiere llama.cpp parcheado (commit `5f490d7bfe78844e6390c869454c149fd7e003a8` mas `0001-unlimited-ocr2-page2d.patch`); con llama.cpp sin parche carga pero no produce resultados utiles.
- La conversion elimina 109 tensores del indexer y del router de atencion dispersa: el modelo ejecutado en GGUF usa atencion densa, por lo que el comportamiento puede diferir del modelo original de Baidu.
- La cuantizacion Q6_K puede no ser reproducible fuera de macOS; solo el Q8_0 y el proyector salen identicos en otras plataformas.
- Idiomas soportados no disponibles: no puede confirmarse cobertura multilingue.
- Longitud de contexto no disponible, lo que impide planificar paginas largas o documentos de muchas hojas sin pruebas previas.
- Riesgo de alucinacion en la transcripcion de texto impreso: no hay datos publicados de exactitud que permitan acotarlo.
- HarfStudio no esta afiliado ni respaldado por Baidu; la licencia MIT es la de Baidu, sin cambios, por lo que el uso comercial esta permitido con atribucion.
- No hay informacion sobre sesgos, requisitos de latencia ni calidad con imagenes de baja resolucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HarfStudio/Unlimited-OCR-2-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Repositorio GitHub de Baidu: https://github.com/baidu/Unlimited-OCR (commit `95bfcd7107af0bfa9352885fa02b5405e29d98cf`)
- Sitio de HarfStudio: https://harf.one
- Fichero de hashes: `SHA256SUMS` en el repositorio
- Parche de llama.cpp: `patches/llama.cpp/0001-unlimited-ocr2-page2d.patch` (SHA-256 `a9ebcbc55a4431414ad6a528d1bf632df5f3d7d413c833d095ae5e97a05a7078`)
- Licencia: `LICENSE` en el repositorio (MIT, texto de Baidu)
