# Dingudori/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

Dingudori/kanana-1.5-8b-instruct-2505-Persona-LORA es un adaptador de tipo LoRA publicado en Hugging Face por el usuario Dingudori, obtenido mediante ajuste fino del modelo base kakaocorp/kanana-1.5-8b-instruct-2505 de Kakao Corp. El repositorio tiene un tamano de 0,1 GB, lo que confirma que se trata de pesos delta (adaptador) y no de un modelo completo. El ajuste se realizo con la libreria Unsloth, segun la model card, y esta orientado por el propio nombre del repositorio a perfiles de personalidad ("Persona").

Es relevante para desarrolladores porque demuestra el flujo habitual de personalizacion ligera: partir de un instruct model de 8.000 millones de parametros con licencia Apache 2.0, aplicar LoRA sobre un conjunto de datos pequeno y publicar solo el adaptador, reduciendo drastica­mente el almacenamiento y facilitando el despliegue combinado. No obstante, la documentacion disponible es minima: no se detallan el dataset de entrenamiento, la configuracion exacta de LoRA ni los hiperparametros.

La ficha se ha elaborado con la informacion publica del repositorio y de la model card; cualquier dato no confirmado se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer autoregresivo (base: kakaocorp/kanana-1.5-8b-instruct-2505) |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 8.000 millones segun su nombre) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada en el repositorio) |
| Tipos de cuantizacion | No disponible (compatible con cuantizacion de los pesos base; el repositorio solo contiene safetensors) |
| Idiomas soportados | Ingles (tag `en`); el multilingue depende del modelo base, no documentado aqui |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA) entrenado sobre kakaocorp/kanana-1.5-8b-instruct-2505. Los tags del repositorio incluyen `llama`, `trl` y `unsloth`, lo que indica que el ajuste se realizo con TRL y Unsloth sobre una arquitectura de la familia Llama (el modelo base Kanana 1.5 se construye sobre Llama-3.1-8B segun la informacion publica de Kakao, aunque el repositorio no lo detalla). El entrenamiento se ejecuto en memoria optimizada por Unsloth, segun menciona la model card, lo cual reduce el tiempo y la VRAM de ajuste.

No se han publicado en el repositorio el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni los hiperparametros del LoRA (rango, alpha, modulos objetivo). Tampoco se documenta ninguna innovacion tecnica adicional; el ejercicio es una adaptacion de estilo/persona sobre un instruct model existente.

## Capacidades

- Generacion de texto en ingle­s condicionada por la persona aprendida (por ejemplo, tono, estilo o rol).
- Ajuste fino ligero sobre un instruct model, que deberia conservar las capacidades heredadas del base (razonamiento, codigo, matematicas), aunque sin evaluacion publica en este repositorio.
- Compatibilidad con `transformers` y `text-generation-inference` (tag del repo), asi como con el pipeline de Unsloth.
- Soporte de tool calling y agentes: no documentado en este repositorio (depends del base).
- Capacidades multilingues: solo se declara ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Personalizacion de asistentes conversacionales: cargando el adaptador junto al base kanana-1.5-8b-instruct-2505 se obtiene un chatbot con una persona concreta (por ejemplo, soporte amable o tono formal), util para prototipar multiples perfiles sin duplicar el modelo completo.
- Estilo editorial en generacion de contenido: para aplicar una voz consistente a articulos o fichas tecnicas en ingle­s, el adaptador mantiene el conocimiento del model base y solo modifica el registro estilistico.
- Pruebas A/B de perfiles en producto: al ser un adaptador de ~0,1 GB, se pueden intercambiar personas en un mismo servidor de inferencia con un solo modelo base, facilitando la experimentacion.
- Generacion de dialogos sinteticos con rol: util para crear datasets de conversacion con personas especificas que luego sirven para entrenar otros modelos.
- Prototipos academicos de investigacion sobre LoRA: sirve como ejemplo reproducible de ajuste con Unsloth/TRL y comparacion de hiperparametros de bajo rango.
- Integracion en demos de Hugging Face Spaces o TGI: compatible con el tag `endpoints_compatible`, permite desplegar un endpoint con la persona aplicada para pruebas de usuario.
- Educacion y talleres: ejemplo didactico de fine-tuning ligero de un modelo de 8B en hardware consumer gracias a las optimizaciones de Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; para el modelo base de 8B el adaptador anade un coste minimo (decenas de MB), pero el modelo base en FP16 requiere del orden de 16 GB de VRAM, aunque esta cifra no se documenta oficialmente en esta ficha.
- GPU recomendadas: no disponible en el repositorio; por el tamano del base, cabria en A100, H100, L40S o RTX 4090 (en esta ultima con cuantizacion), pero no es un dato publicado.
- Cabe en consumer GPU: presumiblemente RTX 4090 / 3090 con cuantizacion 4-bit o 8-bit; sin confirmacion del autor.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tags del repositorio); Unsloth para entrenamiento. vLLM, llama.cpp u Ollama no aparecen en la documentacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos publicados de este adaptador que permitan una comparativa numerica. Como referencia estructural:

| Modelo | Tam. | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dingudori/kanana-1.5-8b-instruct-2505-Persona-LORA | LoRA sobre 8B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| kakaocorp/kanana-1.5-8b-instruct-2505 (base) | 8B | no disponible en esta info | no disponible en esta info | Apache 2.0 (segun repo derivado) | Hugging Face |
| Otros LoRA de persona sobre modelos 8B | no disponible | no disponible | no disponible | variable | Hugging Face |

Los modelos de la categoria (adaptadores LoRA de persona sobre instruct models de 8B) no tienen metricas comparables publicadas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el adaptador puede reforzar estereotipos de la "persona" aprendida y sumar los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado; como modelo generativo de 8B presenta el riesgo habitual, agravado por un ajuste sin validacion publica.
- Limitaciones de contexto o idioma: solo se declara ingle­s; el contexto maximo no se especifica y depende del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar tambien la licencia del modelo base kakaocorp/kanana-1.5-8b-instruct-2505 antes de productos.
- Caveats de produccion: repositorio con 0 descargas y 0 likes y contenido minimo (sin dataset ni hiperparametros), lo que impide auditar la calidad del ajuste; el tamano del repo (0,1 GB) indica solo adaptador, no modelo completo.
- No se documenta soporte de tool calling, agentes ni function calling; no asumirlo sin evaluacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dingudori/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth (referenciado en la model card): https://github.com/unslothai/unsloth
