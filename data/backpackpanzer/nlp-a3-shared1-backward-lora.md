# BACKPACKPANZER/nlp-a3-shared1-backward-lora

## Resumen

`BACKPACKPANZER/nlp-a3-shared1-backward-lora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`, publicado por el usuario BACKPACKPANZER y atribuido en la model card a Hengshuo Liu. No se trata de un modelo independiente, sino de un conjunto de pesos delta que debe cargarse junto con el modelo base de Meta para funcionar. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que contiene únicamente los pesos del adaptador y no los del modelo completo.

El adaptador se ha entrenado con el conjunto de datos `timdettmers/openassistant-guanaco` en una direccion concreta que el autor denomina "response to instruction" (etiquetada como "backward"). La model card indica que existe un adaptador "forward" complementario y que para el "backward" debe usarse un prompt especifico (`backward_user`) definido en el cuaderno de entrenamiento enviado como parte de la asignatura. El contexto de publicacion es academico: se trata de la tarea 3 de una asignatura de PLN, no de un lanzamiento de producto.

La relevancia de esta ficha es limitada y debe entenderse en su justo termino: el autor no reclama ninguna mejora en benchmarks, no publica resultados de evaluacion y el repositorio no registra descargas ni interacciones. Es util como referencia para estudiar tecnicas de ajuste fino con LoRA/QLoRA y para reproducir el flujo de carga con PEFT y cuantizacion 4-bit, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only del modelo base Llama-2-7b-chat |
| Parametros totales | No disponible (el adaptador es un delta; el base tiene 7 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama-2-7b-chat) |
| Tipos de cuantizacion | El ejemplo de carga usa QLoRA 4-bit NF4 con doble cuantizacion y compute dtype bfloat16; no se detallan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-2-7b-chat-hf`, revision `f5db02db724555f92da89c216ac04704f23d4590`, un transformer decoder-only de 7 000 millones de parametros con atencion causal. El entrenamiento se realizo con QLoRA: el modelo base se carga en 4 bits con cuantizacion NF4 y doble cuantizacion, y solo se actualizan los pesos de bajo rango introducidos por LoRA. El repositorio incluye la configuracion y los registros de entrenamiento, aunque la model card no reproduce sus hiperparametros en el texto disponible.

El conjunto de datos empleado es `timdettmers/openassistant-guanaco`, un corpus de instrucciones conversacionales en ingles. La particularidad del adaptador es la direccion de entrenamiento: el autor lo describe como "response to instruction" y lo etiqueta como "backward", en contraposicion a un adaptador "forward" complementario. Para usarlo correctamente hay que emplear el prompt `backward_user` definido en el cuaderno de la asignatura, y no la plantilla de chat estandar del tokenizer, que es la que corresponde al adaptador "forward". La model card no declara mejoras en benchmarks ni innovaciones tecnicas adicionales (no hay decodificacion especulativa, atencion lineal ni tecnicas similares documentadas).

## Capacidades

- Generacion de texto conversacional en el dominio del corpus de instrucciones empleado (OpenAssistant Guanaco).
- Ajuste de estilo de respuesta segun la direccion de entrenamiento "backward" (respuesta a instruccion), condicionado al uso del prompt `backward_user`.
- Carga mediante PEFT y `PeftModel.from_pretrained` sobre el modelo base cuantizado en 4 bits.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el corpus de entrenamiento es mayoritariamente en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Estudio de tecnicas de ajuste fino eficiente: el adaptador sirve para reproducir un flujo completo de QLoRA (carga en 4 bits, aplicacion del delta LoRA, evaluacion cualitativa) en un entorno de laboratorio o docencia.
- Investigacion sobre direccionalidad en el ajuste por instrucciones: permite comparar el comportamiento del adaptador "backward" frente al "forward" sobre el mismo corpus, aislando el efecto de la direccion de entrenamiento.
- Experimentos de prompt engineering: al requerir un prompt especifico (`backward_user`), es util para estudiar como la plantilla de entrada condiciona la salida de un adaptador entrenado con una convencion concreta.
- Docencia y trabajos academicos: sirve como ejemplo reproducible de publicacion de adaptadores PEFT con configuracion y registros de entrenamiento incluidos.
- Pruebas de integracion de PEFT en pipelines propios: valida el uso de `PeftModel` junto con `BitsAndBytesConfig` y `device_map` en una GPU unica.
- Evaluacion comparativa de adaptadores de bajo rango: puede emplearse como linea base secundaria en estudios sobre el impacto del rango y la cuantizacion en la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card declara explicitamente que no se reclama ninguna mejora en benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: con el base en 4-bit NF4 (como en el ejemplo de carga) el modelo completo ronda los 4-5 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda disponer de al menos 8-10 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas para la carga en 4 bits (RTX 3060 12 GB, RTX 4070, RTX 4090); A100 o H100 solo si se quiere cargar el base en bfloat16 completo, lo que eleva el requisito a unos 14-16 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion 4-bit; en bfloat16 completo requiere al menos 16 GB.
- Opciones de despliegue: PEFT + transformers (flujo documentado en la model card), vLLM o TGI fusionando previamente el adaptador con el base, y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este adaptador (sobre Llama-2-7b-chat) | 7 000 M (base) + delta LoRA | No disponible | llama2 | safetensors (PEFT) | Entrenado con QLoRA sobre OpenAssistant Guanaco; sin benchmarks |
| meta-llama/Llama-2-7b-chat-hf | 7 000 M | 4 096 tokens (segun especificacion publica de Llama 2) | llama2 | safetensors | Modelo base sin ajuste adicional; referencia de comparacion |
| Adaptadores LoRA genericos sobre Llama-2-7b-chat | 7 000 M (base) + delta | Heredado del base | llama2 | safetensors (PEFT) | Alternativas de la misma categoria; rendimiento dependiente del corpus y de la configuracion |

No se dispone de datos de rendimiento comparativo para este adaptador, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y aceptar las condiciones de acceso de `meta-llama/Llama-2-7b-chat-hf` para poder cargarse.
- Dependencia de un prompt no estandar (`backward_user`): usar la plantilla de chat normal produce un comportamiento distinto al previsto por el autor.
- Ausencia total de evaluacion: no hay benchmarks, ni comparaciones cuantitativas, ni validacion independiente; el propio autor declara que no reclama mejoras.
- Riesgo de alucinacion y sesgos heredados del modelo base Llama-2-7b-chat y del corpus OpenAssistant Guanaco, sin mitigaciones documentadas.
- Idiomas: el corpus de entrenamiento es mayoritariamente en ingles; el rendimiento en castellano no esta caracterizado.
- Licencia llama2: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligaciones de atribucion y clausulas de uso aceptable) que deben revisarse antes de cualquier despliegue productivo.
- Proyecto academico sin mantenimiento: cero descargas y cero interacciones en el momento de la consulta; no hay garantia de soporte ni de actualizaciones.
- No apto como componente de produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BACKPACKPANZER/nlp-a3-shared1-backward-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/timdettmers/openassistant-guanaco
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
