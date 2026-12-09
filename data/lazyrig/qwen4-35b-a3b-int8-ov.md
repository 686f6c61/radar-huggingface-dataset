# LazyRig/Qwen4-35B-A3B-int8-ov

## Resumen

Qwen4-35B-A3B-int8-ov es una version cuantizada a INT8 del modelo Qwen4-35B-A3B de Qwen (Alibaba), exportada al formato OpenVINO IR por el usuario LazyRig. Se trata de una compresion weight-only simetrica (INT8_SYM, ratio 1.0) de los pesos originales en BF16, pensada para ejecutar el modelo sobre hardware Intel (CPU, iGPU y GPU Arc) mediante el stack OpenVINO y OpenVINO GenAI. El repositorio ocupa 57,2 GB y el export resultante son 53,33 GiB.

El modelo base es un modelo MoE (mezcla de expertos) de 35.000 millones de parametros totales con 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. El pipeline declarado es image-text-to-text, lo que indica que el modelo original es multimodal (acepta imagen y texto como entrada). La licencia es Apache-2.0, heredada del modelo original.

La relevancia de esta ficha radica en que ofrece una via de despliegue del modelo Qwen4 en entornos Intel sin necesidad de GPUs NVIDIA, manteniendo la fidelidad numerica de los pesos originales gracias a una cuantizacion simetrica INT8. No obstante, la informacion publica disponible sobre el modelo base (contexto, datos de entrenamiento, benchmarks) es muy limitada en la model card, por lo que muchos campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text; detalles no disponibles |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simetrica weight-only (INT8_SYM, ratio 1.0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (export de 53,33 GiB); tokenizer y detokenizer fuera del alcance de cuantizacion |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B manteniendo la capacidad de representacion de un modelo de 35B. El pipeline image-text-to-text indica que incorpora un codificador visual y procesa entradas multimodales (imagen y texto). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion: se convirtieron los pesos BF16 oficiales (revision 849378c) a OpenVINO IR con compresion INT8 simetrica weight-only, usando Optimum Intel (commit c38cbc0), Transformers 5.26.0 y NNCF 3.5.0. La cuantizacion solo afecta a los pesos, no a las activaciones, y los grafos de tokenizer y detokenizer quedan fuera del alcance de la compresion. El resultado es un export de 53,33 GiB validado con OpenVINO 2027.0.0 y OpenVINO GenAI 2027.0.0 sobre Windows con una Intel Arc Pro B60 de 24 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text): el modelo base es multimodal.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4-35B-A3B.
- Capacidad de mezcla de expertos: solo se activan 3B parametros por token, lo que reduce el coste computacional.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en infraestructura Intel sin GPU NVIDIA: el formato OpenVINO IR permite ejecutar el modelo en CPU, iGPU o GPU Intel Arc mediante OpenVINO GenAI, aprovechando la compresion INT8 para reducir requisitos de memoria frente a los pesos BF16 originales.
- Asistente multimodal en estaciones de trabajo: al ser image-text-to-text, puede emplearse para responder preguntas sobre imagenes y documentos escaneados en entornos de escritorio con GPU Arc Pro B60 (24 GB), el hardware validado por el autor.
- Procesamiento de documentos con imagen y texto: extraccion de informacion de capturas, formularios o graficos combinando la entrada visual con instrucciones textuales.
- Chatbot conversacional con contexto largo: el pipeline conversational y la arquitectura MoE permiten gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada en esta ficha.
- Prototipado e investigacion en hardware Intel: util para equipos que quieran evaluar Qwen4-35B-A3B en plataformas Intel antes de comprometerse con un despliegue en produccion.
- Inferencia en el borde o en servidores sin aceleradores dedicados: la cuantizacion INT8 reduce el peso del modelo (53,33 GiB) y facilita su ejecucion en entornos con memoria limitada, siempre que se disponga de OpenVINO 2027.0.0 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el export INT8 ocupa 53,33 GiB en disco; en memoria se requiere espacio para los pesos cuantizados mas el estado de inferencia. El autor lo valido en una Intel Arc Pro B60 de 24 GB, lo que sugiere que el modelo puede ejecutarse en 24 GB con la configuracion probada (posiblemente con offloading o gestion de memoria de OpenVINO).
- GPU recomendadas: Intel Arc Pro B60 (24 GB) es el hardware validado. Otras GPU Intel Arc con suficiente memoria podrian funcionar, aunque no se confirma.
- Cabe en GPU de consumo: no confirmado; el tamano del export (53,33 GiB) supera la VRAM de la mayoria de GPU de consumo, por lo que se requeriria offloading a CPU o memoria compartida.
- Opciones de despliegue: OpenVINO y OpenVINO GenAI (version 2027.0.0 o nightly del 4 de diciembre de 2026 o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-int8-ov (este) | 35B | 3B | no disponible | Apache-2.0 | OpenVINO IR INT8 | Hugging Face, 48 descargas |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | BF16 (safetensors presumiblemente) | Hugging Face |
| Otros modelos MoE de ~35B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria en terminos de rendimiento o benchmarks.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base; se recomienda consultar la documentacion oficial de Qwen4-35B-A3B.
- La cuantizacion INT8 weight-only puede introducir una degradacion leve de la calidad respecto a los pesos BF16 originales; no se han publicado evaluaciones comparativas en esta ficha.
- El modelo esta empaquetado exclusivamente para OpenVINO; no es directamente utilizable con otras librerias (Transformers, vLLM, llama.cpp) sin conversion adicional.
- Requiere versiones muy recientes de OpenVINO (2027.0.0) y OpenVINO GenAI (2027.0.0), ademas de paquetes nightly si se usan prebuilt; esto puede limitar la compatibilidad con entornos existentes.
- El hardware validado es una Intel Arc Pro B60 de 24 GB en Windows; el comportamiento en otras plataformas (Linux, CPU) no esta confirmado.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion al modelo original Qwen.
- El repositorio tiene solo 48 descargas y 2 likes, lo que indica una validacion comunitaria muy limitada; no se recomienda para produccion sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int8-ov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision BF16 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
- Commit de Optimum Intel usado: https://github.com/huggingface/optimum-intel/commit/c38cbc0d79968547d5a1aac43d3432129c5cec1b
