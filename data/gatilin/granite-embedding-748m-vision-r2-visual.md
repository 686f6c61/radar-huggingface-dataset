# gatilin/granite-embedding-748m-vision-r2-visual

## Resumen

`gatilin/granite-embedding-748m-vision-r2-visual` es un repositorio derivado que contiene unicamente el codificador visual y el conector Q-Former con ventana extraidos del modelo multimodal `ibm-granite/granite-embedding-748m-vision-r2` de IBM, en la revision `7998c8b63ecc66aa266005eff1bba8b920c1b2d5`. No es un modelo de embeddings completo: es una extraccion de componentes visuales pensada para reutilizar el front-end de vision por separado, conservando los nombres de tensor originales y el codigo de modelado y procesamiento upstream.

El problema que resuelve es acotado pero practico: permite a desarrolladores e investigadores cargar el tower de vision y el conector sin arrastrar el backbone de texto ni el pipeline de retrieval completo. El autor valida que los 473 tensores coinciden estrictamente con la implementacion upstream y que dos imagenes de COCO128 procesadas en CPU FP32 producen salidas finitas, aunque no se realizo ninguna prueba de equivalencia con el modelo completo ni benchmark de retrieval.

Es relevante por su caracter de pieza reutilizable dentro del ecosistema Granite: quien quiera construir un pipeline multimodal propio (por ejemplo, un encoder de imagenes para un sistema de busqueda o un clasificador visual) puede partir de este componente en lugar de recortar manualmente el modelo original. El repo ocupa 0,9 GB y los pesos safetensors suman 436.488.816 parametros, coherente con un encoder visual mas conector, no con los 748M del nombre del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual (tower de vision) mas conector Q-Former con ventana, extraidos de un transformer multimodal |
| Parametros totales | 436.488.816 (safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente visual; no gestiona contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor valida solo FP32 en CPU) |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El componente contiene el codificador visual y el conector Q-Former con ventana del modelo base `ibm-granite/granite-embedding-748m-vision-r2`. El procesamiento de imagen se realiza con `ModernVBertNaflexQformerImageProcessor` (modulo `native.processing_modernvbert_granite_naflex_qformer`), configurado a partir de `processor_config.json`. El flujo de uso es: el procesador genera pixel values, formas espaciales y mascara de atencion; estos se pasan al tower de vision; sus hidden states y las formas espaciales se pasan al conector Q-Former. La salida del conector no es el embedding final de retrieval.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. El autor solo documenta el proceso de extraccion: los 473 tensores coinciden estrictamente con la implementacion upstream, se verificaron rangos descargados del mirror oficial de ModelScope contra la lectura de salida, y los hashes y tamanos LFS del mirror y de Hugging Face coinciden en metadatos, aunque el shard original completo no se re-hash independientemente. El SHA-256 del archivo extraido es `4cd5202761bc08ffd34966c17796ccd668479c9db7636f6c5f344781f7ea3deb`.

## Capacidades

- Extraccion de caracteristicas visuales: genera hidden states a partir de imagenes procesadas con el image processor oficial.
- Conector Q-Former con ventana: transforma los hidden states del tower de vision y las formas espaciales en una representacion intermedia.
- Reutilizacion de componentes: mantiene nombres de tensor originales y codigo de modelado y procesamiento upstream, lo que facilita la integracion en pipelines propios.
- Procesamiento por lotes con mascara de atencion y formas espaciales, segun el flujo documentado.
- No incluye el backbone de texto ni el pipeline completo de embeddings: no genera texto, no hace retrieval por si mismo y no produce el embedding final de recuperacion.
- Soporte de tool calling, agentes, razonamiento multi-paso, thinking mode, audio o capacidades multilingues: no disponible (fuera del alcance de este componente).
- Idiomas: metadatos limitados a ingles; el componente visual no tiene comportamiento linguistico propio.

## Casos de uso

- Construccion de un encoder visual propio: cargar el tower de vision y el conector con `load_components(".")` para alimentar un pipeline multimodal casero, aprovechando que los tensores coinciden con la implementacion upstream.
- Investigacion sobre conectores Q-Former: estudiar o modificar el conector con ventana sin tener que aislarlo manualmente del modelo completo, gracias a los nombres de tensor preservados.
- Prototipado de sistemas de busqueda de imagenes: usar las representaciones intermedias del conector como entrada a un cabezal de retrieval propio, sabiendo que la salida del conector no es el embedding final.
- Extraccion de caracteristicas para clasificacion o clustering de imagenes: procesar lotes con el image processor oficial y reutilizar los hidden states del tower de vision como features.
- Audicion y verificacion de reproducibilidad: el repo incluye `validation.json`, `extraction.json` y `tensor_mapping.json`, utiles para auditar la correspondencia con el modelo upstream antes de integrarlo en produccion.
- Experimentacion en CPU: el autor valida el flujo completo en CPU FP32 con dos imagenes de COCO128, lo que permite pruebas de integracion sin GPU.
- Base para distillation o adaptacion visual: partir del encoder extraido y anadir cabezales o fine-tuning especifico sin cargar el modelo completo de 748M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se realizo ninguna prueba de benchmark de retrieval ni de equivalencia con el modelo completo; la validacion se limita a la coincidencia estricta de los 473 tensores y a la produccion de salidas finitas en CPU FP32 con dos imagenes de COCO128.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 436,5M parametros en FP32 equivalen a unos 1,7 GB de pesos; en FP16, unos 0,9 GB; en int8, unos 0,4 GB. Estas cifras son calculos a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponible. El autor solo documenta ejecucion en CPU FP32.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los pesos, aunque no hay confirmacion oficial ni requisitos de memoria de activaciones publicados.
- Opciones de despliegue: carga mediante el codigo incluido (`component.load_components`) y el image processor nativo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un componente visual de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/granite-embedding-748m-vision-r2-visual | 436,5M (solo vision y conector) | no aplica | Componente visual extraido | Apache 2.0 | Hugging Face |
| ibm-granite/granite-embedding-748m-vision-r2 | 748M (modelo completo) | no disponible | Embedding multimodal completo | Apache 2.0 (segun modelo base) | Hugging Face |
| Alternativas de encoder visual puro (p. ej. CLIP ViT) | no disponible | no disponible | Encoder vision-lenguaje | variable | Hugging Face |

La comparacion directa con el modelo base es la mas relevante: este repo contiene solo una parte del mismo (436,5M de 748M parametros) y no reproduce el pipeline de retrieval. No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo completo: no incluye el backbone de texto ni el pipeline de embeddings, y la salida del conector no es el embedding final de retrieval.
- No se realizo prueba de equivalencia con el modelo completo ni benchmark de retrieval; la validacion se limita a coincidencia de tensores y salidas finitas en dos imagenes.
- El shard original completo no se re-hash independientemente; la verificacion se apoya en metadatos de hashes y tamanos LFS del mirror de ModelScope y de Hugging Face.
- Idiomas: metadatos limitados a ingles; no hay informacion sobre comportamiento en otros idiomas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica directamente a un componente visual, pero las representaciones intermedias pueden degradarse fuera de la distribucion de entrenamiento del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del codigo upstream incluido.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Para produccion, es necesario construir y validar el pipeline completo alrededor de estos componentes, incluido el cabezal de retrieval o la tarea final.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatilin/granite-embedding-748m-vision-r2-visual
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Revision upstream fijada: `7998c8b63ecc66aa266005eff1bba8b920c1b2d5`
- Archivos de validacion y procedencia en el repo: `validation.json`, `extraction.json`, `tensor_mapping.json`, `LICENSE`, `requirements.txt`, `processor_config.json`
- Paper, blog o demo adicionales: no disponible
