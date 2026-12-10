# mradermacher/LogiDoc-2B-GGUF

## Resumen

LogiDoc-2B es un modelo vision-language de pequeno tamano (1.942.653.248 parametros, aproximadamente 2B) desarrollado por el usuario Raja526, orientado a la extraccion de informacion documental en el ambito de la cadena de suministro. El modelo combina capacidades de vision y lenguaje para procesar documentos logisticos (albaranes, facturas, conocimientos de embarque, etiquetas) y extraer datos estructurados. Segun las etiquetas de la model card, el entrenamiento emplea RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO, una tecnica de ajuste por refuerzo que busca mejorar la precision en tareas de extraccion verificable.

La ficha que nos ocupa corresponde a la cuantizacion GGUF publicada por mradermacher, que convierte los pesos originales en safetensors a formatos optimizados para llama.cpp y otros runners compatibles con GGUF. Se ofrecen 13 cuantizaciones estaticas, desde Q2_K (1,1 GB) hasta f16 (4,0 GB), ademas de dos ficheros mmproj (Q8_0 y f16) necesarios para el procesamiento multimodal de imagenes. El modelo base es Raja526/LogiDoc-2B.

Su relevancia radica en la especializacion: frente a modelos genericos de mayor tamano, LogiDoc-2B apunta a un nicho concreto (documentos de supply chain) con un coste computacional muy bajo, lo que permite desplegarlo en hardware de consumo. No obstante, la informacion publica disponible es escasa: no se detallan la longitud de contexto, la licencia ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal; detalles no disponibles) |
| Parametros totales | 1.942.653.248 (aproximadamente 2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelo base), GGUF (esta cuantizacion) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo vision-language con soporte para transformers y pesos en safetensors. El recuento de parametros (1.942.653.248) sugiere un modelo de aproximadamente 2B, probablemente construido sobre un backbone de lenguaje pequeno con un adaptador o proyector visual, aunque no se especifica la composicion exacta ni el modelo de vision empleado.

En cuanto al entrenamiento, las etiquetas de la model card indican el uso de RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO, un esquema de ajuste por refuerzo en el que las recompensas se calculan de forma programatica sobre tareas verificables, lo habitual en extraccion de campos estructurados. El dataset de entrenamiento es Raja526/LogiDoc-2B-Dataset. No se especifican el numero de tokens, la composicion del corpus, ni si hubo fases de SFT o DPO previas. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Procesamiento multimodal de documentos: acepta imagenes (via mmproj) y texto para extraer informacion.
- Extraccion de datos estructurados de documentos logisticos: albaranes, facturas, etiquetas de envio y documentos de cadena de suministro.
- Generacion de texto conversacional (etiqueta conversational en la model card).
- Razonamiento orientado a tareas verificables, fruto del entrenamiento con RLVR/GRPO.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta language: en.
- Modo thinking explicito, vision adicional o audio: no disponible.

## Casos de uso

- Digitalizacion de albaranes y notas de entrega: el modelo puede recibir la imagen del documento y devolver los campos clave (numero de pedido, referencias, cantidades) en formato estructurado, reduciendo la entrada manual en almacenes.
- Extraccion de datos de facturas logisticas: procesaria facturas de transporte para obtener importes, fechas y conceptos, integrándose en un pipeline de contabilidad.
- Lectura de etiquetas de envio: a partir de una foto de la etiqueta, extraeria direccion, codigo de seguimiento y peso, util para sistemas de clasificacion automatizada en muelles de carga.
- Procesamiento de conocimientos de embarque (bill of lading): extraccion de partes, puertos de origen y destino y descripcion de mercancias para sistemas de gestion aduanera.
- Validacion documental en cadena de suministro: comparar los datos extraidos de un documento con los registros del ERP para detectar discrepancias, aprovechando el ajuste por recompensas verificables.
- Despliegue en el borde (edge): gracias a su tamano de aproximadamente 2B y cuantizaciones desde 1,1 GB, puede ejecutarse en dispositivos con recursos limitados dentro de una nave o terminal de almacen.
- Asistente conversacional de consultas documentales: responder preguntas sobre el contenido de documentos logisticos en un chat interno, dado el caracter conversational del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q4_K_M (1,4 GB de pesos mas overhead), aproximadamente 2,5-3 GB con Q8_0 (2,2 GB de pesos) y aproximadamente 4,5-5 GB con f16 (4,0 GB). A esto hay que sumar el fichero mmproj (0,5 GB en Q8_0 o 0,8 GB en f16) para el procesamiento de imagenes.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y runners compatibles con GGUF; el modelo base en safetensors puede servirse con transformers y, presumiblemente, con vLLM o TGI si el soporte multimodal esta implementado (no confirmado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LogiDoc-2B (esta ficha) | aproximadamente 2B | no disponible | no disponible | Vision-language para documentos de supply chain |
| Qwen2-VL-2B | aproximadamente 2B | 32K (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica) | Vision-language generalista |
| Florence-2 (base) | aproximadamente 0,23B | no disponible | MIT (segun documentacion publica) | Vision generalista para tareas de vision |
| Donut (base) | aproximadamente 0,2B | no disponible | MIT (segun documentacion publica) | Extraccion documental OCR-free |

Nota: los datos de los modelos comparativos provienen de su documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia de categoria. No se dispone de benchmarks comparativos de LogiDoc-2B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset especifico de supply chain, puede generalizar mal fuera de ese dominio.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en extraccion de campos es critico validar las salidas contra el documento original.
- Limitaciones de contexto o idioma: solo ingles segun la model card; la longitud de contexto no esta documentada, lo que impide planificar documentos de muchas paginas.
- Restricciones de licencia: la licencia no esta indicada, lo que impide confirmar si el uso comercial esta permitido. Es un bloqueante para produccion hasta aclararlo.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S pueden degradar notablemente la precision en extraccion; se recomienda Q4_K_M o superior para tareas sensibles.
- Madurez: el repositorio de la cuantizacion tiene 0 descargas y 0 likes en el momento de la consulta, y no hay benchmarks publicados; conviene evaluar el modelo en el caso de uso concreto antes de adoptarlo.
- Dependencia del fichero mmproj: para procesar imagenes es imprescindible descargar el mmproj correspondiente ademas del GGUF del modelo.

## Enlaces

- Cuantizacion GGUF: https://huggingface.co/mradermacher/LogiDoc-2B-GGUF
- Modelo base: https://huggingface.co/Raja526/LogiDoc-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/Raja526/LogiDoc-2B-Dataset
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#LogiDoc-2B-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
