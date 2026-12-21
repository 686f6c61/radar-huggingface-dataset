# dipongkar01/chakma-v3-gemma4-e4b-gguf

## Resumen

chakma-v3-gemma4-e4b-gguf es un ajuste fino (finetune) del modelo Gemma 4 E4B-it de Google, publicado por el usuario dipongkar01 en formato GGUF para su uso con llama.cpp. El modelo se presenta como un vision-language model conversacional, con soporte multimodal (texto e imagen) gracias a un archivo mmproj separado. El repositorio contiene dos archivos: una cuantizacion Q4_K_M del modelo de lenguaje y un proyector multimodal en F16.

El modelo fue entrenado y convertido a GGUF mediante Unsloth, una libreria que acelera el ajuste fino y la exportacion de modelos. Con 7.518.069.290 parametros totales segun los metadatos del Hub y un tamano de repositorio de 6,3 GB, se posiciona en la categoria de modelos pequenos-medianos aptos para inferencia local. La model card no ofrece informacion sobre el dataset de ajuste, la licencia ni los idiomas soportados, por lo que muchos datos tecnicos quedan como no disponibles.

Su relevancia radica en que demuestra el flujo de trabajo tipico de la comunidad open source: partir de un modelo base de Google, ajustarlo con Unsloth y distribuirlo en GGUF para ejecucion local con llama.cpp y llama-mtmd-cli, incluyendo capacidades de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B-it; familia transformer multimodal) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), F16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Por la nomenclatura (Gemma 4 E4B-it) y la etiqueta vision-language-model, se trata de un modelo multimodal de la familia Gemma 4 de Google, con un componente de lenguaje y un proyector visual (mmproj) que permite procesar imagenes junto con texto. El sufijo "E4B" sugiere una variante de eficiencia de 4 mil millones de parametros, aunque los metadatos del Hub reportan 7.518.069.290 parametros totales en los pesos, lo que probablemente incluye el proyector multimodal y otros componentes.

El ajuste fino y la conversion a GGUF se realizaron con Unsloth, segun declara la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card menciona que el entrenamiento fue "2x faster" con Unsloth, pero no aporta mas detalles sobre el proceso.

## Capacidades

- Generacion de texto conversacional en ingles (la model card esta en ingles).
- Procesamiento multimodal: soporte de vision mediante el archivo `gemma-4-E4B-it.F16-mmproj.gguf`, que se carga junto al modelo de lenguaje con `llama-mtmd-cli`.
- Uso con llama.cpp: compatible con `llama-cli` (solo texto) y `llama-mtmd-cli` (multimodal), ambos con la opcion `--jinja` para plantillas de chat.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante APIs compatibles con OpenAI.
- Soporte de plantillas de chat Jinja, lo que facilita integraciones conversacionales.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local con vision: el modelo puede recibir imagenes y texto mediante `llama-mtmd-cli` y mantener conversaciones multi-turno, adecuado para entornos sin conexion donde se requiera analisis basico de imagenes.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran probar flujos de vision-lenguaje en local sin depender de APIs en la nube pueden usar este GGUF con llama.cpp como base.
- Clasificacion y descripcion de imagenes en pipelines de datos: el modelo puede generar descripciones textuales de imagenes para etiquetado o indexacion, aprovechando el proyector mmproj.
- Educacion y experimentacion: util como ejemplo didactico de finetune con Unsloth y exportacion a GGUF, replicable para otros modelos base.
- Integracion en servidores compatibles con OpenAI: gracias a la etiqueta `endpoints_compatible`, puede desplegarse detras de un servidor local que exponga una API tipo OpenAI para aplicaciones existentes.
- Evaluacion comparativa de cuantizaciones: la cuantizacion Q4_K_M permite medir el impacto de la compresion en calidad frente al modelo bf16 original en tareas de vision y texto.
- Chat de soporte en ingles: para usuarios que necesiten un asistente conversacional en ingles ejecutandose en hardware modesto, siempre que se valide la calidad del ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4_K_M y 7.518.069.290 parametros totales, el archivo de pesos ocupa aproximadamente 4-4,5 GB; sumando el proyector mmproj en F16 y el contexto de trabajo, se estiman entre 6 y 8 GB de VRAM para uso multimodal.
- GPU recomendadas: no hay datos especificos del autor; por tamano, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090, y en GPUs de datacenter como A100 o H100 sin problemas.
- Caben en consumer GPU: si, en GPUs con 8 GB o mas de VRAM para la cuantizacion Q4_K_M; el modo solo texto reduce el requisito al no cargar el mmproj.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y Ollama con limitaciones: la model card advierte que Ollama no soporta archivos mmproj separados, por lo que para vision hay que crear un modelo unificado bf16 desde el modelo merged con un Modelfile. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Gemma 4 E4B-it de Google seria el comparable directo, pero no se dispone de sus especificaciones en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| chakma-v3-gemma4-e4b-gguf | 7.518.069.290 | no disponible | no disponible | GGUF | Hugging Face |
| Gemma 4 E4B-it (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; antes de cualquier uso comercial es imprescindible verificar los terminos del modelo base Gemma 4 y del repositorio.
- No se documentan los idiomas soportados; la model card esta en ingles y no hay evidencia de soporte multilingue.
- No se especifica la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo bf16 original; la calidad del ajuste fino no ha sido validada con benchmarks publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Ollama no soporta el archivo mmproj separado, lo que limita el despliegue multimodal directo con esa herramienta.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- No se documenta el dataset de ajuste fino, por lo que no se pueden evaluar sesgos introducidos durante el entrenamiento.
- El modelo esta etiquetado como conversacional; no hay evidencia de soporte para tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dipongkar01/chakma-v3-gemma4-e4b-gguf
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
