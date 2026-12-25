# mzl163/SenseNova-Decision-4B-v1.2

## Resumen

SenseNova-Decision-4B-v1.2 es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario mzl163. Por su identificador y sus etiquetas, se presenta como un "decision model" orientado a la generacion de decisiones tipadas (typed decisions), es decir, salidas estructuradas y tipadas en lugar de texto libre, aunque la model card no desarrolla el mecanismo concreto.

El modelo tiene 4.000 millones de parametros segun su nombre, usa la arquitectura qwen3_5 (familia Qwen 3.5 de Alibaba) y se distribuye en formato safetensors bajo la libreria transformers, con soporte conversacional y compatibilidad con endpoints. La licencia declarada en los metadatos de la ficha es Apache 2.0.

Es relevante para desarrolladores que necesitan un modelo pequeno, multimodal y con salidas estructuradas para pipelines de decision automatizada (enrutado, clasificacion, seleccion de acciones en agentes). No obstante, la informacion publicada es minima: no hay model card descriptiva, ni datos de entrenamiento, ni benchmarks, ni cifras de descargas o likes, por lo que la evaluacion tecnica queda limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text, segun etiquetas) |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (tag de la ficha); el campo de licencia de la API aparece como no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura identificada en las etiquetas como qwen3_5, dentro de la familia Qwen 3.5, y acepta entradas de imagen y texto para producir salidas de texto (pipeline image-text-to-text). Se distribuye en safetensors y es compatible con transformers y con endpoints de inferencia. No se ha publicado informacion sobre el numero de parametros activos (no hay indicacion de que sea MoE), la dimension del contexto, la composicion del dataset de entrenamiento, el numero de tokens vistos ni el uso de tecnicas de alineacion como RLHF o DPO.

Tampoco hay detalles sobre el mecanismo de "decision tipada": las etiquetas sugieren que el modelo produce decisiones con esquema o tipo definido, pero no se documenta si se implementa mediante un tokenizador especial, gramaticas restringidas, cabeceras adicionales o entrenamiento especifico de salida estructurada. No consta informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modo de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto conversacional en formato chat (tag conversational).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Generacion de decisiones tipadas o estructuradas (tag typed-decisions), presumiblemente para enrutado o seleccion de acciones.
- Integracion con transformers y con endpoints compatibles de Hugging Face.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta cobertura multilingue ni idiomas concretos.
- No se documenta vision mas alla de la entrada de imagen, ni capacidades de audio o modo thinking.

## Casos de uso

- Enrutado de peticiones en un asistente multimodal: el modelo recibe la imagen y el texto del usuario y devuelve una decision tipada (por ejemplo, tipo de tarea o herramienta a invocar) en lugar de texto libre, lo que simplifica el parseo en el orquestador.
- Clasificacion de tickets con captura de pantalla: en soporte tecnico, se adjunta una captura de error y una descripcion; el modelo emite una categoria estructurada que alimenta el sistema de colas.
- Moderacion de contenido visual con salida estructurada: el modelo evalua una imagen junto con el contexto textual y produce una decision categorica que se registra en el pipeline de moderacion.
- Preprocesado de documentos escaneados en flujos de negocio: extraer la decision de clasificacion documental (tipo de documento, accion siguiente) antes de pasar a un OCR o a un sistema de extraccion mayor.
- Seleccion de accion en agentes con presupuesto reducido: al tener 4B de parametros, puede desplegarse como "router" barato que decide que modelo o herramienta grande debe atender cada turno.
- Prototipado rapido en entornos de investigacion: al estar en safetensors y con transformers, permite cargar el modelo en una GPU consumer para experimentos de decision multimodal sin infraestructura dedicada.
- Evaluacion comparativa de modelos pequenos multimodales: como baseline de 4B para medir calidad de salidas estructuradas frente a alternativas mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para los 4B de parametros, mas el overhead de activaciones y del codificador visual, lo que sitúa el total realista en torno a 10-12 GB.
- En cuantizacion de 8 bits, el peso baja a unos 4-5 GB; en 4 bits, a unos 2,5-3 GB, aunque los tipos de cuantizacion no estan documentados oficialmente.
- GPU recomendadas para produccion: A100 40 GB o H100 para mayor margen y throughput; L40S o A10G como opciones intermedias.
- GPU consumer: cabe en RTX 4090 (24 GB) con holgura en bf16; en RTX 3090 (24 GB) tambien; en GPUs de 12 GB solo con cuantizacion. No hay datos para GPUs de 8 GB.
- Opciones de despliegue: transformers como via oficial; vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible (no hay pesos GGUF publicados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Decision-4B-v1.2 | 4B | no disponible | Si (imagen-texto) | Apache 2.0 (tag) | Hugging Face, safetensors |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | Si | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | Si | Apache 2.0 | Hugging Face |
| InternVL 2.5 (variantes 1B-8B) | 1B-8B | no disponible en esta ficha | Si | MIT (en la mayoria de variantes) | Hugging Face |

La comparativa se limita a la categoria (modelos multimodales pequenos) porque no hay datos de rendimiento publicados para SenseNova-Decision-4B-v1.2. No se dispone de informacion sobre el contexto ni sobre benchmarks de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa de calidad no es posible.

## Limitaciones y advertencias

- Ausencia de model card: no hay descripcion del entrenamiento, del dataset, de la tokenizacion ni del esquema de decisiones tipadas, lo que impide auditar el comportamiento del modelo.
- Cero descargas y cero likes en el momento de la publicacion: no hay evidencia de uso comunitario ni de validacion externa.
- No se conocen sesgos, pero al no haber documentacion de datos de entrenamiento no es posible evaluar sesgos demograficos, culturales o de idioma.
- Riesgo de alucinacion no cuantificado: sin benchmarks ni evaluaciones publicadas no se puede estimar la fiabilidad en tareas de decision.
- La licencia aparece como Apache 2.0 en los tags, pero el campo de licencia de la API figura como no disponible; conviene verificar el archivo LICENSE del repositorio antes de uso comercial.
- La arquitectura qwen3_5 puede no estar soportada en versiones antiguas de transformers; es necesario comprobar la version minima requerida.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con poca VRAM.
- La fecha de creacion y actualizacion es la misma (2026-12-25), lo que sugiere una publicacion muy reciente y sin mantenimiento posterior conocido.

## Enlaces

- Hugging Face: https://huggingface.co/mzl163/SenseNova-Decision-4B-v1.2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
