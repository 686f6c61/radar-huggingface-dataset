# kaopanboonyuen/KaoOCR-Ledger-1.0c

## Resumen

KaoOCR-Ledger-1.0c es un modelo de vision-lenguaje especializado en el reconocimiento optico de caracteres (OCR) y el parseo de documentos tailandeses e ingleses, desarrollado por el GSB AI Lab del Government Savings Bank (banco estatal de ahorros de Tailandia). Recibe como entrada la imagen de una pagina de documento o el recorte de una linea manuscrita y devuelve Markdown estructurado (encabezados, parrafos y tablas) o texto plano, respectivamente. Se presenta como el primer OCR LLM local del banco, pensado para ejecutarse en infraestructura propia sin enviar documentos a servicios externos.

El modelo es un fine-tune de KaoOCR-Ledger-1.0a, que a su vez deriva de NVIDIA Nemotron 3.5 Parse. La familia Ledger esta orientada a GPU y a la salida en Markdown, mientras que la rama General del mismo autor ofrece texto plano para CPU. La version 1.0c es la release actual: mantiene el nivel de OCR de 1.0b (54,0 en NLS sobre ThaiOCRBench) y mejora el parseo en +5,1 puntos respecto a 1.0a, aunque cede 0,9 puntos de parseo frente a 1.0b.

Con 630,8 millones de parametros (encoder visual mas decoder autoregresivo), un repositorio de 2,7 GB y licencia OpenMDW-1.1, el modelo es relevante para equipos que necesitan digitalizar documentacion financiera y administrativa en tailandes con un despliegue controlado, requisito habitual en el sector bancario. Su tamano contenido permite servirlo con vLLM en una unica GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder + decoder autoregresivo (base: NVIDIA Nemotron 3.5 Parse) |
| Parametros totales | 630.800.504 (0,63B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |
| Pipeline | image-text-to-text |
| Entrada | Imagen de pagina de documento o recorte de linea manuscrita |
| Salida | Markdown (modo pagina) o texto plano (modo linea) |
| Modelo base | kaopanboonyuen/KaoOCR-Ledger-1.0a (fine-tune) |
| Tamano del repositorio | 2,7 GB |
| Descargas / likes | 67 / 0 |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de Nemotron 3.5 Parse: un encoder visual procesa la imagen de la pagina y un decoder autoregresivo genera la secuencia de Markdown token a token. El pipeline descrito en la model card es "imagen de pagina → vision encoder → decoder autoregresivo → post-proceso → Markdown". El repositorio incluye un post-procesador propio en el directorio `nemotron_parse/`, junto con codigo de runtime personalizado (`custom_code`) y el tokenizador heredado de la version 1.0a.

El entrenamiento parte de KaoOCR-Ledger-1.0a, un modelo ajustado para escritura manuscrita y construido mediante weight blending con WiSE-FT. La version 1.0c es un fine-tune adicional sobre esos pesos; la model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal. El tokenizador, el codigo de runtime y los ficheros de licencia se mantienen sin cambios respecto a 1.0a.

## Capacidades

- OCR de documentos: convierte imagenes de paginas tailandesas e inglesas en Markdown estructurado con encabezados y parrafos.
- Parseo de tablas: reconstruye tablas en Markdown; la metrica de evaluacion para paginas con tabla es TEDS.
- Reconocimiento de escritura manuscrita: modo linea que acepta un recorte de una sola linea y devuelve texto plano.
- Salida Markdown nativa: el modelo genera directamente la estructura del documento, sin necesidad de un post-proceso externo de layout.
- Bilinguismo th/en: cubre documentos en tailandes con contenido en ingles, habitual en el sector financiero.
- Servicio de inferencia: compatible con vLLM (`vllm serve . --served-model-name nemotron-parse --trust-remote-code`) y con ejecucion en CPU mediante `--device cpu`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles; el modelo esta especializado en transcripcion, no en razonamiento general.
- Vision general, audio o modo thinking: no disponibles; la vision se limita al parseo de documentos.

## Casos de uso

- Digitalizacion de extractos y libros contables: el modelo convierte la imagen de una pagina de ledger bancario en Markdown con tablas, lo que permite indexar movimientos y saldos en sistemas internos sin transcripcion manual.
- Onboarding de clientes en banca: procesamiento de formularios y documentos de identidad escaneados en tailandes para extraer los campos estructurados y volcarlos en el sistema de expediente.
- Archivo historico de correspondencia: el modo linea reconoce escritura manuscrita en cartas y notas, generando texto plano buscable para repositorios documentales.
- Automatizacion de back-office financiero: integracion en pipelines por lotes que reciben PDFs escaneados, renderizan cada pagina a imagen y llaman al modelo via vLLM para obtener Markdown listo para validacion humana.
- Extraccion de tablas de informes regulatorios: la salida Markdown con tablas facilita la conversion posterior a CSV o JSON y la carga en un data warehouse.
- Despliegue on-premise con requisitos de confidencialidad: al ser un modelo de 0,63B ejecutable en una sola GPU y con pesos abiertos, el banco o una entidad regulada puede procesar documentos sensibles sin salida de datos a terceros.
- Asistencia a agentes documentales: el Markdown generado sirve como entrada limpia para un RAG o un agente posterior que responda preguntas sobre el contenido del documento.

## Benchmarks y rendimiento

Resultados sobre ThaiOCRBench, escala 0-100, mayor es mejor. NLS = 1 - distancia de edicion normalizada; TEDS se usa en paginas de parseo cuya referencia contiene tabla. Datos de la propia ejecucion del autor, no de un leaderboard oficial.

| Modelo | OCR (NLS) | Parseo (TEDS/NLS) |
|---|---:|---:|
| KaoOCR-Ledger-1.0a | 45,2 | 61,6 |
| KaoOCR-Ledger-1.0b | 54,0 | 67,6 |
| **KaoOCR-Ledger-1.0c** | **54,0** | **66,7** |
| OpenThai2.1-OCR-Markdown (referencia) | 50,4 | 68,1 |
| typhoon-ocr2-2b (referencia) | 55,8 | 63,6 |

Frente a las referencias, 1.0c supera a typhoon-ocr2-2b en parseo (+3,1) y a OpenThai2.1-OCR-Markdown en OCR (+3,6); queda por detras en OCR frente a typhoon-ocr2-2b (-1,8) y en parseo frente a OpenThai2.1-OCR-Markdown (-1,4). Respecto a 1.0b, el OCR queda igualado (54,0) y el parseo baja 0,9 puntos (66,7 frente a 67,6). La evaluacion excluye tareas de VQA y de informacion clave.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,63B de parametros, los pesos en precision completa ocupan aproximadamente 1,3 GB y en FP16 unos 1,3 GB adicionales de overhead de activaciones y cache; el repositorio completo pesa 2,7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente; el autor recomienda GPU para el modo pagina y advierte de que `--device cpu` funciona pero es lento.
- GPU de consumo: si, cabe en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o equivalentes; no se han publicado mediciones de latencia por modelo.
- Opciones de despliegue: vLLM (soporte oficial via `pip install -e ".[vllm,client]"`), transformers con `trust_remote_code`, y ejecucion en CPU mediante el script `inference.py --device cpu`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OCR (NLS) | Parseo (TEDS/NLS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KaoOCR-Ledger-1.0c | 0,63B | no disponible | 54,0 | 66,7 | OpenMDW-1.1 | Hugging Face |
| KaoOCR-Ledger-1.0b | no disponible | no disponible | 54,0 | 67,6 | no disponible | Hugging Face |
| OpenThai2.1-OCR-Markdown | no disponible | no disponible | 50,4 | 68,1 | no disponible | referenciado como referencia |
| typhoon-ocr2-2b | 2B (segun nombre) | no disponible | 55,8 | 63,6 | no disponible | referenciado como referencia |

## Limitaciones y advertencias

- Version experimental: la propia model card la califica como version de laboratorio de investigacion del banco, no como producto final.
- Ambito linguistico limitado: solo tailandes e ingles; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Cobertura de evaluacion parcial: los benchmarks excluyen tareas de VQA y de extraccion de informacion clave, por lo que el rendimiento real en esos escenarios es desconocido.
- Resultados autoinformados: las cifras proceden de la ejecucion propia del autor sobre ThaiOCRBench, no de un leaderboard independiente; el autor recomienda probar sobre documentos propios.
- Regresion en parseo frente a 1.0b: si el caso de uso principal son tablas y parseo, 1.0b obtiene 0,9 puntos mas.
- Riesgo de alucinacion: no se documenta en la model card; como modelo generativo autoregresivo, puede producir texto o estructura no presente en la imagen, especialmente en documentos degradados.
- Licencia: OpenMDW-1.1, marcada como "other" en Hugging Face; es necesario revisar los terminos del fichero de licencia antes de un uso comercial.
- Requiere `trust_remote_code`: el modelo incluye codigo personalizado y un post-procesador (`nemotron_parse/`) que deben auditarse antes de desplegar en produccion.
- Sin datos de sesgos, contexto maximo ni cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0c
- Modelo base 1.0a: https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0a
- Repositorio del autor en Hugging Face: https://huggingface.co/kaopanboonyuen
- Benchmark del autor (ThaiOCRBench, GSB AI Lab): imagen `img/GSBAIL_Benchmark.png` referenciada en la model card
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
