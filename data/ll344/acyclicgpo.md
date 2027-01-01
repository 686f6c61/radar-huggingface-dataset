# Ll344/AcyclicGPO

## Resumen

AcyclicGPO es un repositorio de modelos de generacion de texto publicado por el usuario Ll344 en Hugging Face, distribuido bajo licencia Apache 2.0. No se trata de un unico modelo, sino de una coleccion de 11 carpetas que contienen pesos completos e independientes: cuatro variantes de clase 1.5B (1.5B-A a 1.5B-D), cinco de clase 7B (7B-A a 7B-E) y dos etiquetadas como VL-3B (VL-3B-A y VL-3B-B). El modelo base declarado en la ficha de Hugging Face son Qwen/Qwen2.5-1.5B-Instruct y Qwen/Qwen2.5-7B-Instruct, ambos modelos densos de la familia Qwen2.5.

El repositorio ocupa 106,6 GB en total y almacena los pesos en formato safetensors, cargables con la libreria transformers. La model card es minima: unicamente describe la estructura de carpetas, aclara que la letra distingue ficheros de la misma clase de tamano y no indica una clasificacion, e incluye el comando de descarga con `hf download`. No se documenta que significa el sufijo GPO del nombre ni el metodo de entrenamiento empleado.

Su relevancia practica es limitada por el momento: la ficha no ofrece informacion sobre arquitectura interna, contexto, datos de entrenamiento, benchmarks ni idiomas soportados, y el repositorio registra 0 descargas y 0 likes. Para un evaluador tecnico, el interes principal es que agrupa variantes de 1,5B, 7B y una clase VL-3B presumiblemente multimodal bajo una misma licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos base declarados: Qwen/Qwen2.5-1.5B-Instruct y Qwen/Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible de forma explicita; clases de tamano declaradas: 1.5B, 7B y VL-3B |
| Parametros activos | No disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF declaradas) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 106,6 GB |
| Variantes incluidas | 1.5B-A, 1.5B-B, 1.5B-C, 1.5B-D, 7B-A, 7B-B, 7B-C, 7B-D, 7B-E, VL-3B-A, VL-3B-B |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de las variantes. La ficha de Hugging Face declara como modelos base Qwen/Qwen2.5-1.5B-Instruct y Qwen/Qwen2.5-7B-Instruct, lo que sugiere que las clases 1.5B y 7B derivan de la familia Qwen2.5, formada por transformers densos con atencion de tipo GQA y contexto nativo de 32.768 tokens en los modelos originales; sin embargo, el repositorio no confirma que se conserven esas caracteristicas. Las dos carpetas VL-3B no tienen modelo base declarado y su prefijo sugiere una variante de vision-lenguaje, extremo que la model card no detalla.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni el metodo que da nombre al repositorio (GPO). La model card se limita a indicar que cada carpeta contiene un modelo completo, que la letra distingue ficheros de la misma clase de tamano y que no implica un ranking. Debe consultarse el fichero LICENSE y el fichero Notice dentro de cada carpeta para terminos y atribucion.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation.
- Variantes multimodales: dos carpetas etiquetadas VL-3B-B y VL-3B-A, presumiblemente con capacidad de vision-lenguaje, aunque no se documenta.
- Razonamiento, codigo, matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Modo de razonamiento con etiquetas think: no disponible.
- Vision y audio: solo la indicacion indirecta del prefijo VL en dos variantes; no confirmado.

## Casos de uso

- Evaluacion comparativa de variantes: al contener cuatro modelos de clase 1,5B y cinco de clase 7B, el repositorio permite ejecutar pruebas A/B sobre el mismo conjunto de prompts y medir diferencias entre los sufijos A, B, C y D sin cambiar de familia base.
- Prototipado en local con modelos de 1,5B: las variantes 1.5B-A a 1.5B-D caben en una GPU de consumo con cuantizacion de 8 o 4 bits, lo que las hace utiles para pruebas de generacion de texto en estaciones de trabajo sin aceleradores de datacenter.
- Experimentacion academica sobre metodos de entrenamiento: si el nombre AcyclicGPO alude a una variante de optimizacion por preferencias, el repositorio sirve como material de partida para reproducir o comparar dicha tecnica frente a los Qwen2.5-Instruct originales, siempre que se documente el metodo.
- Fine-tuning posterior: al estar en safetensors y con licencia Apache 2.0, los modelos de 1,5B y 7B pueden usarse como punto de partida para ajuste supervisado de tareas concretas, como clasificacion de tickets o extraccion de entidades, con LoRA sobre una sola GPU.
- Integracion en pipelines con transformers: los pesos son cargables con la libreria transformers, de modo que se pueden enchufar en servicios de generacion de texto existentes sin conversion adicional.
- Exploracion de la clase VL-3B: las dos carpetas VL-3B-A y VL-3B-B podrian emplearse en tareas de descripcion de imagenes o preguntas sobre imagenes, pero antes de usarlas en produccion seria necesario verificar su arquitectura y su procesador multimodal, no disponibles en la ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para 1,5B en FP16: en torno a 3 a 4 GB de pesos, mas cache KV; en 8 bits aproximadamente 2 GB y en 4 bits aproximadamente 1 GB, con overhead adicional de ejecucion.
- VRAM estimada para 7B en FP16: en torno a 14 a 16 GB de pesos, mas cache KV; en 8 bits aproximadamente 8 GB y en 4 bits aproximadamente 4 a 5 GB.
- VRAM estimada para VL-3B: no disponible, depende del codificador visual no documentado.
- GPU recomendadas para 7B: A100, H100, L40S o RTX 4090 para FP16; RTX 3090 o RTX 4080 para cuantizacion de 8 y 4 bits.
- GPU recomendadas para 1,5B: cualquier GPU con 8 GB o mas, incluidas RTX 3060, RTX 4060 y RTX 4090; tambien es viable en CPU con cuantizacion.
- Cabe en GPU de consumo: las variantes 1,5B en practicamente cualquier GPU moderna; las variantes 7B en RTX 4090, 4080, 3090 o 4070 Ti si se cuantizan.
- Opciones de despliegue: transformers esta confirmado por la libreria declarada; vLLM, llama.cpp, Ollama y TGI no estan documentados y requeririan conversion a GGUF o configuracion adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AcyclicGPO (variantes 1.5B) | 1,5B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Repo con 11 variantes; sin benchmarks |
| AcyclicGPO (variantes 7B) | 7B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Repo con 11 variantes; sin benchmarks |
| AcyclicGPO (variantes VL-3B) | ~3B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Presunta multimodal; sin detalle |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (modelo original) | Apache 2.0 | Hugging Face, muy extendido | Modelo base declarado por el autor |
| Qwen2.5-7B-Instruct | 7B | 128K tokens (modelo original) | Apache 2.0 | Hugging Face, muy extendido | Modelo base declarado por el autor |

No se dispone de resultados de rendimiento de AcyclicGPO que permitan compararlo por calidad frente a los Qwen2.5-Instruct originales ni frente a otras alternativas de 1,5B y 7B.

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, datos de entrenamiento ni metodo (GPO), por lo que el comportamiento del modelo es impredecible sin una evaluacion propia.
- No hay benchmarks publicados, ni descargas ni likes en el repositorio; es un proyecto recien creado (creado y actualizado el 2027-01-01) sin historial de uso.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al derivar de modelos Qwen2.5 no verificados, debe medirse con evaluaciones propias antes de usar en produccion.
- El campo de idiomas no esta declarado; no se garantiza soporte multilingue en las variantes.
- Las carpetas VL-3B no tienen modelo base declarado y no se confirma que incluyan procesador visual; no asumir capacidad multimodal sin verificarla.
- La licencia Apache 2.0 es permisiva para uso comercial, pero la model card exige consultar los ficheros LICENSE y Notice de cada carpeta, que pueden anadir condiciones.
- El tamano total de 106,6 GB obliga a descargar solo la carpeta necesaria mediante `hf download --include`; no clonar el repositorio completo.
- Cada carpeta contiene un modelo completo e independiente: los ficheros de carpetas distintas no deben mezclarse.
- La letra de la carpeta no indica ranking ni calidad; no elegir variante por orden alfabetico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ll344/AcyclicGPO
- Carpeta 1.5B-A: https://huggingface.co/Ll344/AcyclicGPO/tree/main/1.5B-A
- Carpeta 1.5B-B: https://huggingface.co/Ll344/AcyclicGPO/tree/main/1.5B-B
- Carpeta 1.5B-C: https://huggingface.co/Ll344/AcyclicGPO/tree/main/1.5B-C
- Carpeta 1.5B-D: https://huggingface.co/Ll344/AcyclicGPO/tree/main/1.5B-D
- Carpeta 7B-A: https://huggingface.co/Ll344/AcyclicGPO/tree/main/7B-A
- Carpeta 7B-B: https://huggingface.co/Ll344/AcyclicGPO/tree/main/7B-B
- Carpeta 7B-C: https://huggingface.co/Ll344/AcyclicGPO/tree/main/7B-C
- Carpeta 7B-D: https://huggingface.co/Ll344/AcyclicGPO/tree/main/7B-D
- Carpeta 7B-E: https://huggingface.co/Ll344/AcyclicGPO/tree/main/7B-E
- Carpeta VL-3B-A: https://huggingface.co/Ll344/AcyclicGPO/tree/main/VL-3B-A
- Carpeta VL-3B-B: https://huggingface.co/Ll344/AcyclicGPO/tree/main/VL-3B-B
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
