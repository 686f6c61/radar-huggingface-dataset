# mysorato/my-sorato-ai

## Resumen

my-sorato-ai es un modelo de lenguaje y vision (vision-language model) de tipo conversacional, derivado de la familia Qwen3.5 con aproximadamente 4.000 millones de parametros (4.326.350.848 parametros segun los metadatos del Hub). Ha sido publicado por el usuario mysorato y distribuido en formato GGUF, lo que permite su ejecucion en llama.cpp y en entornos de inferencia local con recursos limitados. El modelo se presenta como un ajuste fino (finetune) convertido a GGUF mediante Unsloth.

El repositorio incluye dos artefactos: un archivo de pesos cuantizado `Qwen3.5-4B.Q4_K_M.gguf` y un proyector multimodal `Qwen3.5-4B.F16-mmproj.gguf`, lo que confirma que el modelo admite entrada de imagenes ademas de texto. El tamano total del repositorio es de 3,5 GB. La model card documenta el uso mediante `llama-cli` para texto y `llama-mtmd-cli` para multimodal, asi como una advertencia sobre la incompatibilidad actual de Ollama con archivos mmproj separados.

La relevancia de este modelo radica en su perfil de despliegue: un VLM de ~4B en GGUF que cabe en GPU de consumo y en CPU, orientado a prototipado rapido y a integraciones locales. No obstante, la informacion publicada es muy escasa (sin licencia, idiomas, pipeline ni benchmarks declarados), por lo que debe tratarse como un artefacto experimental o de uso personal mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen3.5; transformer multimodal con proyector mmproj) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (pesos), F16 (proyector multimodal mmproj) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste. Los metadatos y las etiquetas indican que se trata de un derivado de Qwen3.5 de ~4B, con soporte multimodal mediante un proyector `mmproj` en F16, y que el finetune y la conversion a GGUF se realizaron con Unsloth. La etiqueta `qwen3_5` sugiere herencia de la arquitectura de la familia Qwen3.5, pero no se aportan detalles sobre numero de capas, atencion, ventana de contexto, tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica documentada se limita al flujo de trabajo: entrenamiento acelerado con Unsloth y empaquetado en GGUF para llama.cpp, con separacion entre pesos cuantizados (Q4_K_M) y proyector multimodal (F16). No se publican detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Capacidad multimodal: procesamiento de imagenes mediante el proyector `mmproj` y `llama-mtmd-cli`.
- Compatibilidad con endpoints (`endpoints_compatible` segun las etiquetas del Hub).
- Uso con plantilla de chat Jinja (`--jinja`) en llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (thinking) o audio: no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo puede ejecutarse con `llama-cli -hf mysorato/my-sorato-ai --jinja` en una maquina de consumo, lo que permite iterar sobre prompts y plantillas de chat sin depender de APIs externas.
- Descripcion y analisis de imagenes en local: usando `llama-mtmd-cli` con el proyector `Qwen3.5-4B.F16-mmproj.gguf`, se pueden generar descripciones o responder preguntas sobre imagenes en entornos sin conexion.
- Clasificacion y extraccion de informacion a partir de imagenes de documentos: el perfil ~4B y la cuantizacion Q4_K_M permiten procesar capturas o fotos de formularios en un portatil con GPU modesta.
- Integracion en aplicaciones de escritorio o herramientas CLI: al ser GGUF compatible con llama.cpp, puede embeberse en utilidades locales de linea de comandos para tareas de resumen o generacion de texto.
- Evaluacion comparativa de tecnicas de finetune: al estar entrenado con Unsloth, sirve como caso de estudio reproducible para quienes quieran replicar el pipeline de finetune + conversion a GGUF.
- Despliegue experimental en servidores de bajo coste: la cuantizacion Q4_K_M reduce el peso a un rango manejable para instancias con poca VRAM o solo CPU, adecuado para demos internas.
- Base para experimentos de vision-lenguaje en investigacion: el par de archivos (pesos + mmproj) permite estudiar el comportamiento del proyector multimodal en tareas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M de un modelo de ~4,3B ocupa del orden de 2,5-3 GB; con el proyector F16 y el contexto de trabajo, se estima un consumo total de 3-5 GB de VRAM (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4090) para ejecucion comoda; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores con la cuantizacion Q4_K_M; tambien es viable en CPU con llama.cpp, a menor velocidad.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (con limitaciones para vision, segun la model card), y potencialmente otros runners compatibles con GGUF. vLLM y TGI no estan confirmados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| my-sorato-ai | ~4,3B | No disponible | Si (mmproj) | No disponible | GGUF |
| Qwen2.5-VL-3B (referencia de familia) | ~3,7B | No disponible en esta ficha | Si | No disponible en esta ficha | Safetensors / GGUF en terceros |
| Llama 3.2 3B | ~3,2B | No disponible en esta ficha | No (version texto) | No disponible en esta ficha | GGUF en terceros |

Nota: los datos de los modelos comparables no se han verificado en la informacion proporcionada; se incluyen solo como referencia de categoria y deben consultarse en sus fichas oficiales.

## Limitaciones y advertencias

- Informacion muy escasa: no se declara licencia, idiomas, pipeline ni contexto, lo que impide evaluar su idoneidad para uso comercial o produccion.
- Riesgo de alucinacion: al no existir benchmarks ni evaluaciones publicadas, el comportamiento factual no esta verificado.
- Licencia no disponible: no se puede asumir permiso de uso comercial; debe contactarse con el autor o consultar el repositorio original antes de desplegarlo.
- Ollama no soporta archivos mmproj separados para modelos de vision, segun la propia model card; para usar vision en Ollama hay que crear un modelo unificado a partir del bf16 fusionado.
- Modelo derivado de Qwen3.5: hereda las limitaciones y sesgos de la familia base, que no se documentan en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en bf16; para tareas sensibles a la precision conviene evaluar variantes de mayor bit-width.

## Enlaces

- Hugging Face: https://huggingface.co/mysorato/my-sorato-ai
- Unsloth (herramienta de finetune y conversion): https://github.com/unslothai/unsloth
