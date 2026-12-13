# 230398-tb/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es una cuantizacion estatica en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario 230398-tb. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) construido sobre una base de la familia Qwen3.5 y destilado a partir de DeepSeek-V4-Pro, segun indican las etiquetas de la model card (distillation, deepseek, qwen3_5). El sufijo "heretic" y las etiquetas "uncensored", "decensored" y "abliterated" indican que el modelo ha sido modificado para eliminar o reducir los mecanismos de rechazo y alineacion de seguridad del modelo original.

La relevancia de esta publicacion es doble. Por un lado, ofrece versiones GGUF listas para usar en llama.cpp y herramientas compatibles, con un rango de cuantizaciones que va desde Q2_K (4,0 GB) hasta f16 (18,5 GB), lo que permite desplegarlo en hardware de consumo. Por otro lado, el modelo base incorpora capacidades declaradas de razonamiento, matematicas, STEM, uso de herramientas y function calling, ademas de soporte multimodal mediante los ficheros mmproj incluidos en el repositorio.

El modelo cubre seis idiomas (ingles, chino, coreano, japones, espanol y ruso) y se distribuye bajo licencia Apache 2.0. No obstante, la ausencia de una model card tecnica detallada en el repositorio de cuantizacion limita la verificacion de muchos parametros de arquitectura, entrenamiento y rendimiento, que se marcan como no disponibles a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (familia declarada en las etiquetas); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (aprox. 9,2 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-f16 y mmproj-Q8_0 para el componente multimodal |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica); el modelo base se distribuye en safetensors |
| Tamano del repositorio | 85,1 GB (incluye todas las cuantizaciones) |
| Libreria declarada | transformers |
| Modelo base | xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "qwen3_5", que situa el modelo en la familia Qwen3.5 de Alibaba. Con 9,2 mil millones de parametros y sin indicacion de mezcla de expertos, se trata presumiblemente de un transformer denso, aunque no se confirma el numero de capas, dimensiones ocultas ni mecanismos de atencion. La presencia de ficheros mmproj en el repositorio GGUF confirma que el modelo base incorpora un componente multimodal (vision), aunque no se especifica el codificador visual empleado.

En cuanto al entrenamiento, las etiquetas de la model card mencionan destilacion desde DeepSeek-V4-Pro, SFT (supervised fine-tuning), RL (reinforcement learning) con GSPO y MTP (multi-token prediction). Tambien se declara el uso de Unsloth en el pipeline. No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineacion. La modificacion "heretic/abliterated" implica un post-procesado orientado a eliminar direcciones de rechazo en el espacio de activaciones, tecnica habitual en los modelos "uncensored", pero no se documenta el metodo exacto aplicado.

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas.
- Razonamiento explicito: las etiquetas "reasoning" y "thinking" sugieren soporte de modo de razonamiento con etiquetas think, aunque no se documenta su formato exacto.
- Matematicas y STEM: etiquetas "math" y "stem" indican entrenamiento especifico en estas areas.
- Generacion de codigo: implicita en las capacidades de razonamiento y STEM, aunque no se detalla el rendimiento.
- Tool calling y function calling: declarado explicitamente en las etiquetas.
- Capacidades multimodales: los ficheros mmproj confirman soporte de entrada de imagenes en el modelo base.
- Destilacion de DeepSeek-V4-Pro: se espera que herede parte de los patrones de razonamiento del modelo profesor.
- Modo "uncensored": el modelo ha sido modificado para reducir rechazos, lo que cambia su comportamiento en consultas sensibles.

## Casos de uso

- Asistente conversacional autoalojado: con cuantizaciones desde 4 GB (Q2_K) hasta 9,9 GB (Q8_0), el modelo puede desplegarse en un portatil o estacion de trabajo con GPU de consumo y ofrecer conversacion multi-turno en varios idiomas sin depender de APIs externas.
- Generacion de codigo en local: la combinacion de capacidades STEM y function calling permite integrarlo en entornos de desarrollo con llama.cpp u Ollama para autocompletado y generacion de fragmentos de codigo, manteniendo el codigo fuente fuera de servicios en la nube.
- Investigacion sobre alineacion y seguridad: al ser una variante "abliterated", resulta util para estudiar como cambia el comportamiento del modelo al eliminar los mecanismos de rechazo, comparandolo con el modelo base alineado.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede emplearse para tareas de extraccion de informacion de capturas, diagramas o formularios escaneados en un pipeline multimodal local.
- Traduccion y atencion multilingue: el soporte de en, zh, ko, ja, es y ru lo hace adecuado para prototipos de traduccion o asistencia en centros de soporte con clientes de esos idiomas.
- Educacion y tutoria en matematicas: las etiquetas math y stem sugieren utilidad para generar explicaciones paso a paso de problemas, con la salvedad de que debe verificarse la correccion de los resultados.
- Experimentacion con agentes: el soporte declarado de tool calling y razonamiento multi-paso permite construir agentes que invoquen APIs o funciones externas en entornos controlados de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,0 GB; Q3_K_S ~4,5 GB; Q4_K_S ~5,6 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,7 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB. A estas cifras hay que sumar el fichero mmproj (~0,7-1,0 GB) si se usa la entrada multimodal y el espacio para el contexto KV cache.
- GPU de consumo: cabe en tarjetas con 8 GB o mas en cuantizaciones Q4 y Q5; una RTX 3060 de 12 GB, RTX 4070 o RTX 4090 pueden ejecutar Q8_0 con holgura.
- GPU profesionales: A100, H100 o L40S permiten ejecutar f16 y servir varias peticiones concurrentes.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI con transformers.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (GGUF, este) | 9,2 B | no disponible | Apache 2.0 | GGUF | Destilado, multimodal, sin censura |
| Qwen3.5 9B (base original) | ~9 B | no disponible | Apache 2.0 | safetensors/GGUF | Modelo alineado de referencia |
| Llama 3.1 8B Instruct | 8 B | 128K | Llama 3.1 Community | safetensors/GGUF | Alternativa densa ampliamente soportada |
| Mistral 7B Instruct | 7,3 B | 32K | Apache 2.0 | safetensors/GGUF | Referencia ligera con licencia permisiva |

Los datos de contexto y rendimiento de los modelos comparados deben verificarse en sus respectivas fichas; la informacion disponible para este modelo no permite una comparacion cuantitativa de benchmarks.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar rechazos ("abliterated"), lo que puede producir respuestas a consultas sensibles que el modelo original rechazaria; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La ausencia de model card tecnica en el repositorio de cuantizacion impide verificar la longitud de contexto real, el proceso de entrenamiento y la calidad de la destilacion.
- Riesgo de alucinacion inherente a los modelos de 9 B, especialmente en tareas de matematicas y datos factuales; se recomienda verificacion externa.
- El rendimiento multilingue puede ser desigual: el espanol figura entre los idiomas declarados, pero no hay evaluacion publicada.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base no ofrece garantias sobre el comportamiento del modelo modificado; conviene revisar los terminos del modelo base.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente el rendimiento; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria del funcionamiento de estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/230398-tb/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
