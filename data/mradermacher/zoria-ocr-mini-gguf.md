# mradermacher/Zoria-OCR-Mini-GGUF

## Resumen

Zoria-OCR-Mini-GGUF es la version cuantizada en formato GGUF de Zoria-OCR-Mini, un modelo especializado en reconocimiento optico de caracteres (OCR) y reconocimiento de texto manuscrito (HTR) para ucraniano. El modelo original lo desarrolla zoria-lm y esta cuantizacion la publica mradermacher, un conocido creador de cuantizaciones GGUF para llama.cpp. El modelo resuelve la digitalizacion de documentos ucranianos, incluyendo texto manuscrito, y anade capacidades de analisis de layout documental.

Con 8.953.803.264 parametros (aproximadamente 9.000 millones) en pesos completos, es un modelo multimodal que combina un encoder visual (proyectado mediante un fichero mmproj) con un modelo de lenguaje base. Su relevancia radica en cubrir un nicho poco atendido: OCR y HTR de alta calidad para ucraniano, un idioma con menos recursos que el ingles o el castellano. La cuantizacion permite desplegarlo en hardware de consumo, con versiones que van desde 4,0 GB hasta 18,0 GB.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de document AI. El modelo se entreno sobre el dataset UkrainianCatholicUniversity/rukopys.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (encoder visual + modelo de lenguaje); arquitectura interna no disponible |
| Parametros totales | 8.953.803.264 (aprox. 9.000 millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mas mmproj Q8_0 y f16 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas), con ficheros mmproj para la parte multimodal |

## Arquitectura y entrenamiento

La informacion disponible indica que Zoria-OCR-Mini es un modelo multimodal con un componente visual (mmproj) y un modelo de lenguaje de aproximadamente 9.000 millones de parametros en precision completa. Los tags de la model card indican capacidades de OCR, HTR (handwritten text recognition), document-ai y layout-analysis, lo que sugiere que el encoder visual esta entrenado para procesar imagenes de documentos y extraer tanto texto como estructura. La arquitectura interna concreta (tipo de encoder visual, atencion, si hay mecanismos especificos de layout) no esta detallada en la informacion proporcionada.

El entrenamiento se realizo sobre el dataset UkrainianCatholicUniversity/rukopys, orientado a documentos ucranianos. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Esta version GGUF es una cuantizacion estatica del modelo original zoria-lm/Zoria-OCR-Mini realizada por mradermacher; no incluye cuantizaciones ponderadas por imatrix segun la model card.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Reconocimiento de texto manuscrito (HTR).
- Analisis de layout documental (estructura de paginas, bloques de texto).
- Procesamiento multimodal de imagen y texto (via fichero mmproj).
- Generacion de texto conversacional segun el tag `conversational` del Hub.
- Soporte de ucraniano como idioma principal.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general fuera de documentos, audio ni modo de razonamiento explicito. Si la model card original emplea etiquetas think, esta cuantizacion no las detalla.

## Casos de uso

- Digitalizacion de archivos manuscritos ucranianos: el modelo convierte imagenes de documentos historicos o manuscritos en texto editable, aprovechando su entrenamiento sobre el dataset rukopys orientado a caligrafia ucraniana.
- Procesamiento de formularios y expedientes administrativos: mediante layout-analysis, puede segmentar y extraer campos de documentos escaneados, util en back-offices de gestion documental.
- Integracion en pipelines de document AI autoalojados: al estar en GGUF, se puede ejecutar con llama.cpp o servidores compatibles en infraestructura propia, sin enviar documentos sensibles a la nube.
- Reconocimiento de correspondencia historica o eclesiastica: el dataset de origen (UkrainianCatholicUniversity) sugiere buen ajuste a documentos de archivo de ese ambito.
- Archivado masivo con coste controlado: las cuantizaciones Q4_K_S (5,5 GB) y Q4_K_M (5,8 GB) permiten procesar lotes de imagenes en GPUs de consumo con un compromiso razonable de calidad.
- Aplicaciones de accesibilidad o transcripcion de notas manuscritas en ucraniano: transcripcion de cuadernos y apuntes para su posterior indexacion o busqueda.
- Validacion de OCR en investigacion sobre idiomas de bajos recursos: sirve como linea base cuantizada para comparar calidad de HTR en ucraniano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead del fichero mmproj (0,7-1,0 GB). Orientativamente: Q2_K ~4,0 GB + 0,7 GB; Q4_K_M ~5,8 GB + 0,7-1,0 GB; Q8_0 ~9,6 GB + 0,7-1,0 GB; f16 ~18,0 GB + 1,0 GB.
- GPU recomendadas: para Q4_K_M, una GPU con 8-10 GB de VRAM (RTX 3060 Ti/3070, RTX 4060 Ti 16 GB, RTX 4070); para Q8_0, una GPU de 12-16 GB (RTX 4080, RTX 4090); para f16, una GPU de 24 GB o mas (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q6_K con GPUs de 8-12 GB; Q8_0 en GPUs de 16 GB o superiores.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF (por ejemplo Ollama o llama-server) usando el fichero mmproj para la parte multimodal; el modelo original es de libreria transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El repositorio completo ocupa 83,5 GB, aunque solo es necesario descargar la cuantizacion deseada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como alternativas genericas de la misma categoria (OCR/HTR multimodal con soporte de idiomas eslavos) cabria considerar modelos como Qwen2.5-VL o los modelos OCR de PaddleOCR, pero no hay datos de rendimiento en esta informacion que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zoria-OCR-Mini-GGUF | ~9.000 M | No disponible | Apache 2.0 | GGUF en HF |
| Alternativas OCR/HTR ucraniano | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ucraniano; no se documenta soporte para otros idiomas, incluido el castellano.
- No hay resultados de benchmarks publicados, por lo que la calidad real en OCR/HTR no esta cuantificada en la informacion disponible.
- Riesgo de alucinacion en la transcripcion de texto manuscrito ambiguo o de baja calidad, algo comun en modelos generativos aplicados a OCR.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar la precision de reconocimiento; la model card advierte de "lower quality" en Q3_K_M.
- La cuantizacion Q3_K_M aparece marcada como de menor calidad; para produccion se recomiendan Q4_K_S, Q4_K_M o superiores.
- No hay cuantizaciones ponderadas por imatrix disponibles segun la model card.
- La longitud de contexto no esta documentada, lo que limita la planificacion de documentos muy extensos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset rukopys.
- El repositorio completo es muy pesado (83,5 GB); descargar solo la cuantizacion necesaria y el mmproj correspondiente.

## Enlaces

- Cuantizacion GGUF: https://huggingface.co/mradermacher/Zoria-OCR-Mini-GGUF
- Modelo base: https://huggingface.co/zoria-lm/Zoria-OCR-Mini
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Zoria-OCR-Mini-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de entrenamiento: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
