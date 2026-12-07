# kaopanboonyuen/KaoOCR-Ledger-1.0b

## Resumen

KaoOCR-Ledger-1.0b es un modelo de vision-lenguaje especializado en el parseo de documentos tailandeses e ingleses a Markdown. Lo desarrolla el GSB AI Lab (Government Savings Bank, Tailandia) y se distribuye como un fine-tune de su predecesor KaoOCR-Ledger-1.0a, que a su vez deriva de NVIDIA Nemotron 3.5 Parse. El modelo resuelve un problema concreto: convertir imagenes de paginas de documentos (con encabezados, parrafos y tablas) o recortes de lineas manuscritas en texto estructurado, preservando la estructura logica en lugar de devolver texto plano.

Con 630,8 millones de parametros reales (encoder de vision mas decoder autorregresivo), es un modelo compacto pensado para despliegue local en GPU. La version 1.0b mejora a 1.0a en +8,8 puntos de OCR (NLS) y +6,0 puntos de parseo (TEDS/NLS) sobre el benchmark propio ThaiOCRBench, alcanzando 54,0 en OCR y 67,6 en parseo. Su interes actual radica en que compite directamente con modelos de OCR tailandes mas grandes (typhoon-ocr2-2b, OpenThai2.1-OCR-Markdown) con un tercio de parametros y licencia permisiva OpenMDW-1.1.

El modelo es experimental segun su propia model card y esta orientado a documentos financieros y administrativos tailandeses, un nicho poco cubierto por los modelos OCR genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder + decoder autorregresivo (Transformer, base Nemotron 3.5 Parse) |
| Parametros totales | 630.800.504 (0,63B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | OpenMDW-1.1 (identificador `other`) |
| Formato de pesos | safetensors (repo de 2,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de tres etapas: encoder de vision que procesa la imagen de la pagina, decoder autorregresivo que genera la secuencia de tokens y un post-procesador (`nemotron_parse/`) que refina la salida a Markdown. Hereda la arquitectura de NVIDIA Nemotron 3.5 Parse y el tokenizer y el codigo de runtime de la version 1.0a sin cambios.

El entrenamiento es un fine-tune de KaoOCR-Ledger-1.0a, que a su vez fue un modelo ajustado para escritura manuscrita con mezcla de pesos WiSE-FT (weight-space ensembling). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo opera en dos modos: modo pagina (imagen completa a Markdown con encabezados y tablas) y modo linea (recorte de una linea manuscrita a texto plano).

## Capacidades

- Conversion de imagenes de paginas de documentos a Markdown estructurado, con deteccion de encabezados y parrafos.
- Reconstruccion de tablas en Markdown (evaluado con metrica TEDS).
- Reconocimiento de escritura manuscrita en modo linea (recorte de linea a texto plano).
- Procesamiento bilingue tailandes-ingles en el mismo documento.
- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Compatible con endpoints y con despliegue via vLLM usando `--trust-remote-code`.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de extractos bancarios tailandeses: el modelo convierte la imagen de un estado de cuenta en Markdown con tablas de movimientos, adecuado para el sector financiero por su origen en un banco y su entrenamiento en documentos administrativos.
- Procesamiento de formularios manuscritos: en modo linea, extrae el texto de campos rellenados a mano, util para digitalizar solicitudes y registros en papel.
- Construccion de pipelines RAG sobre archivos escaneados: la salida Markdown preserva la estructura de tablas y secciones, lo que facilita la fragmentacion y la indexacion semantica posterior.
- Extraccion de tablas de informes financieros: la metrica TEDS de 67,6 indica capacidad de reconstruir la estructura tabular, aplicable a balances y estados de resultados.
- Automatizacion de archivo documental en administraciones publicas tailandesas: el modelo cabe en una GPU de consumo y puede ejecutarse en local, lo que reduce la exposicion de datos sensibles a servicios en la nube.
- Preprocesado para OCR de documentos mixtos th/en: empresas con documentacion bilingue pueden usar un unico modelo en lugar de encadenar dos motores OCR separados.
- Servicio de inferencia por lotes con vLLM: el autor documenta el despliegue con `vllm serve`, lo que permite procesar volumenes altos de paginas con un solo endpoint compatible con la API de OpenAI.

## Benchmarks y rendimiento

Resultados sobre ThaiOCRBench (escala 0-100, mayor es mejor; NLS = 1 - distancia de edicion normalizada; TEDS para paginas con tablas). Datos del propio autor, no de un leaderboard oficial.

| Modelo | OCR (NLS) | Parseo (TEDS/NLS) |
|---|---:|---:|
| KaoOCR-Ledger-1.0a | 45,2 | 61,6 |
| **KaoOCR-Ledger-1.0b** | **54,0** | **67,6** |
| KaoOCR-Ledger-1.0c | 54,0 | 66,7 |
| OpenThai2.1-OCR-Markdown (referencia) | 50,4 | 68,1 |
| typhoon-ocr2-2b (referencia) | 55,8 | 63,6 |

El modelo supera a typhoon-ocr2-2b en parseo (+4,0) y a OpenThai2.1-OCR-Markdown en OCR (+3,7). Queda por detras de typhoon-ocr2-2b en OCR (-1,8) y de OpenThai2.1-OCR-Markdown en parseo (-0,5). No se incluyen tareas de VQA ni de informacion clave en esta evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,63B parametros en safetensors (2,7 GB de repo), la inferencia en precision nativa requiere aproximadamente 3-4 GB de VRAM incluyendo overhead; en cuantizacion de 8 bits o 4 bits cabria en menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; el autor recomienda GPU y advierte que `--device cpu` funciona pero es lento.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: script `inference.py` incluido en el repo, y vLLM (`vllm serve . --served-model-name nemotron-parse --trust-remote-code`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OCR (NLS) | Parseo (TEDS/NLS) | Licencia | Idiomas |
|---|---|---:|---:|---:|---|---|
| KaoOCR-Ledger-1.0b | 0,63B | no disponible | 54,0 | 67,6 | OpenMDW-1.1 | th, en |
| typhoon-ocr2-2b | 2B (aprox.) | no disponible | 55,8 | 63,6 | no disponible | th, en |
| OpenThai2.1-OCR-Markdown | no disponible | no disponible | 50,4 | 68,1 | no disponible | th, en |

KaoOCR-Ledger-1.0b ofrece el mejor equilibrio entre OCR y parseo de la comparativa con el menor numero de parametros, lo que se traduce en menores requisitos de hardware. typhoon-ocr2-2b gana en OCR puro pero pierde en estructura de tablas; OpenThai2.1-OCR-Markdown gana ligeramente en parseo pero queda por detras en OCR.

## Limitaciones y advertencias

- Modelo experimental segun su propia model card ("version experimental del laboratorio de investigacion"); no recomendado para produccion sin validacion propia.
- Los benchmarks provienen de una evaluacion propia del autor (ThaiOCRBench), no de un leaderboard independiente; pueden no ser comparables con mediciones externas.
- Solo soporta tailandes e ingles; otros idiomas no estan cubiertos.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo generativo, puede producir texto plausible no presente en la imagen, por lo que conviene validar la salida en documentos criticos.
- La licencia OpenMDW-1.1 aparece con identificador `other`; es necesario revisar el texto completo de la licencia antes de uso comercial.
- Requiere `--trust-remote-code` y codigo personalizado (`nemotron_parse/`), lo que implica ejecutar codigo del autor y auditar su seguridad antes de desplegarlo.
- No se especifican la longitud de contexto ni los tipos de cuantizacion soportados, lo que limita la planificacion de despliegues de alta concurrencia.
- El post-procesador debe ejecutarse desde la carpeta del repositorio, lo que complica la integracion en contenedores sin ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0b
- Modelo base (1.0a): https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0a
- Modelo General-1.0a de la misma familia: https://huggingface.co/kaopanboonyuen/KaoOCR-General-1.0a
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada (el repo de HF incluye `inference.py` y `nemotron_parse/`)
- Demo: no disponible en la informacion proporcionada
