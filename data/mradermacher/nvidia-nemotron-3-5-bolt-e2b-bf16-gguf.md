# mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B es un modelo de lenguaje desarrollado por NVIDIA, publicado originalmente en formato BF16 bajo el identificador `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`. Esta ficha describe la version cuantizada a GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo cuenta con aproximadamente 4.647 millones de parametros totales (4,6 B) y esta disenado para tareas conversacionales y de generacion de texto multilingue.

La nomenclatura "E2B" sugiere una variante de eficiencia dentro de la familia Nemotron 3.5, orientada a un equilibrio entre capacidad y coste computacional. El modelo se entrena sobre los datasets propios de NVIDIA (`nemotron-pre-training-datasets` y `nemotron-post-training-datasets`) y declara soporte para 33 idiomas, incluido el castellano. La disponibilidad de cuantizaciones estaticas en formato GGUF (desde Q2_K hasta f16) lo hace accesible para despliegues en GPU de consumo y en CPU.

La relevancia actual de esta ficha radica en que permite evaluar rapidamente la viabilidad de desplegar un modelo de la familia Nemotron en entornos con recursos limitados, con licencia OpenMDW-1.1 y un ecosistema de cuantizaciones ya preparado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun la familia Nemotron; no confirmado en la informacion) |
| Parametros totales | 4.647.450.147 (aprox. 4,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh (33 idiomas) |
| Licencia | openmdw-1.1 (Open Model Development Workgroup) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en BF16/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Nemotron 3.5 de NVIDIA. El dato de parametros totales (4.647.450.147) proviene de los safetensors del modelo original, lo que confirma un tamano de aproximadamente 4,6 B. No se especifica si emplea atencion estandar, atencion lineal, arquitectura MoE o hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

En cuanto al entrenamiento, la model card referencia los datasets `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-datasets`, lo que indica un pipeline de preentrenamiento seguido de postentrenamiento (posiblemente con RLHF/DPO, aunque no se confirma). No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre innovaciones tecnicas como decodificacion especulativa. La presencia de ficheros `mmproj` en la publicacion GGUF sugiere capacidades multimodales (vision), aunque no se detalla su alcance.

## Capacidades

- Generacion de texto conversacional multi-turno, segun los tags `conversational` del repositorio.
- Soporte multilingue para 33 idiomas, incluidos castellano, ingles, aleman, frances, portugues, chino, japones, arabe y hindi.
- Capacidad multimodal probable (vision) por la presencia de ficheros `mmproj` en el repositorio GGUF; el alcance exacto no esta confirmado.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que facilita su integracion en APIs.
- No se documenta explicitamente soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo de razonamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones en castellano y otros 32 idiomas, adecuado para entornos de soporte con usuarios internacionales, aunque la longitud de contexto no esta confirmada.
- Generacion de contenido editorial: redaccion y resumen de textos en varios idiomas, aprovechando su naturaleza conversacional y su tamano reducido para despliegues economicos.
- Prototipado rapido en local: gracias a las cuantizaciones Q4_K_S y Q4_K_M (3,5 GB), se puede ejecutar en portatiles con GPU de consumo para pruebas de concepto sin infraestructura cloud.
- Traduccion asistida: el soporte de 33 idiomas permite usarlo como motor de traduccion en pipelines internos, con la cautela de validar calidad por idioma.
- Procesamiento de documentos con vision (si se confirma la multimodalidad): los ficheros mmproj permiten potencialmente el analisis de imagenes junto con texto, util para extraccion de informacion de capturas o formularios.
- Despliegue en entornos con recursos limitados: al caber en 3-5 GB de VRAM en cuantizaciones bajas, es viable en GPUs de gama media y en CPU mediante llama.cpp.
- Chatbot embebido en aplicaciones de escritorio o moviles: el formato GGUF y el tamano reducido facilitan la integracion en aplicaciones locales sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1-3,5 GB en Q2_K/Q4_K, 3,9 GB en Q6_K, 5,1 GB en Q8_0 y 9,4 GB en f16 (tamanos de fichero GGUF; la VRAM real depende del contexto y del backend).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para cuantizaciones Q4/Q5; 8-12 GB para Q8_0 o f16. Para el modelo base BF16 se requeriria aproximadamente 9-10 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 y superiores con cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base es compatible con transformers. No se confirma soporte de vLLM o TGI para la version GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (contexto, arquitectura) que permitan una comparativa rigurosa con alternativas de la misma categoria. La siguiente tabla recoge solo los datos confirmados de este modelo; las celdas de alternativas se marcan como no disponibles al no contar con informacion verificada en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E2B (esta ficha) | 4,6 B | no disponible | openmdw-1.1 | GGUF, BF16 |
| Alternativa de ~4-5 B (generica) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datasets de NVIDIA sin detalle publico, el riesgo de sesgos idiomaticos y culturales es plausible y debe evaluarse por caso de uso.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- La longitud de contexto no esta confirmada, lo que limita la planificacion de aplicaciones con documentos largos.
- La calidad por idioma puede variar; el soporte declarado de 33 idiomas no garantiza un rendimiento homogeneo, especialmente en idiomas de bajos recursos.
- Licencia OpenMDW-1.1: es una licencia de tipo "other"; antes de uso comercial es imprescindible revisar sus terminos en el enlace oficial, ya que puede imponer condiciones adicionales.
- Esta ficha corresponde a una cuantizacion de terceros (mradermacher); la calidad puede diferir del modelo original en BF16, especialmente en cuantizaciones Q2_K y Q3.
- No se confirma soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion sin validacion previa.
- El repositorio tiene 0 likes y 2217 descargas en el momento de la consulta; es una publicacion reciente (diciembre de 2026) sin validacion comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
