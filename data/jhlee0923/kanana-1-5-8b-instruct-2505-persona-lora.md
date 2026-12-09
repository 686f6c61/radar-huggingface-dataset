# jhlee0923/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

Kanana-1.5-8b-instruct-2505-Persona-LORA es un ajuste fino mediante LoRA del modelo kanana-1.5-8b-instruct-2505, desarrollado originalmente por Kakao Corp y adaptado por el usuario jhlee0923. El objetivo declarado del autor es dotar al modelo base de un comportamiento de "persona", es decir, un estilo conversacional y de rol especifico, manteniendo la arquitectura y capacidades del modelo original. El repositorio tiene un tamano de 0,1 GB, lo que confirma que se distribuyen unicamente los pesos del adaptador LoRA y no el modelo completo.

El modelo base kanana-1.5-8b-instruct-2505 es un transformer decoder-only de aproximadamente 8 mil millones de parametros, entrenado por Kakao Corp con soporte para coreano e ingles y optimizado para instrucciones. Este adaptador hereda esas capacidades y anade un sesgo de estilo conversacional, pero no altera la ventana de contexto ni la arquitectura subyacente.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino personal publicado con licencia Apache 2.0, sin benchmarks, sin documentacion tecnica detallada y sin descargas ni interacciones registradas. Resulta util como ejemplo de pipeline de fine-tuning con Unsloth y TRL, pero no debe considerarse un modelo de produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base kanana-1.5-8b-instruct-2505) |
| Parametros totales | Aproximadamente 8 mil millones (modelo base); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; al ser un adaptador LoRA se puede fusionar con el modelo base y cuantizar a los formatos que este soporte |
| Idiomas soportados | Ingles (declarado en la model card); el modelo base soporta coreano e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena sobre kanana-1.5-8b-instruct-2505, un transformer decoder-only de aproximadamente 8 mil millones de parametros. El ajuste se realiza con LoRA, una tecnica de bajo rango que congela los pesos originales e inserta matrices de descomposicion de rango reducido en las capas de atencion y proyeccion, reduciendo drasticamente el coste de entrenamiento y el tamano del artefacto resultante (0,1 GB en este repositorio).

Segun la model card, el entrenamiento se ejecuto con Unsloth, que optimiza los kernels de atencion y reduce el uso de memoria, y con la libreria TRL para el bucle de entrenamiento supervisado. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO ni hiperparametros como rango, alpha o learning rate. Tampoco se documenta ninguna innovacion arquitectonica adicional; el adaptador no modifica la arquitectura del modelo base.

## Capacidades

- Generacion de texto conversacional con un estilo de persona definido por el ajuste fino.
- Razonamiento e instrucciones generales heredados del modelo base kanana-1.5-8b-instruct-2505.
- Generacion de codigo y matematicas basicas, en la medida en que lo soporte el modelo base.
- Soporte multilingue limitado al ingles segun la model card, aunque el modelo base esta entrenado para coreano e ingles.
- Compatibilidad con text-generation-inference y transformers, segun las etiquetas del repositorio.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento multi-paso.
- No se documenta vision, audio ni modo de pensamiento (thinking).

## Casos de uso

- Prototipado de asistentes conversacionales con personalidad: el adaptador permite experimentar con un tono y rol concretos sin reentrenar el modelo completo, cargando el LoRA sobre el modelo base en transformers.
- Chatbots de marca o comunidad: util para validar si un estilo de persona mejora la percepcion del usuario antes de invertir en un ajuste completo.
- Investigacion sobre control de estilo: sirve como caso de estudio de como un LoRA de bajo rango modifica el comportamiento conversacional sin tocar los pesos base.
- Generacion de dialogos para guiones o videojuegos: el sesgo de persona puede producir respuestas mas consistentes con un personaje concreto en tareas de escritura creativa.
- Evaluacion de pipelines de fine-tuning: ejemplo reproducible de entrenamiento con Unsloth y TRL que puede servir de plantilla para otros adaptadores.
- Pruebas de regresion de calidad: comparar el adaptador contra el modelo base para medir cuanto se degradan capacidades como el razonamiento o el codigo tras el ajuste de persona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA, el requisito real lo marca el modelo base de 8 mil millones de parametros. En fp16 se estiman unos 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16; RTX 3090, RTX 4080 o RTX 4060 Ti 16 GB para cuantizacion 8 o 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 u 8 bits en tarjetas con al menos 8 GB de VRAM.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, text-generation-inference tras fusionar el LoRA, vLLM y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kanana-1.5-8b-instruct-2505-Persona-LORA | ~8B (base) + adaptador | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| kakaocorp/kanana-1.5-8b-instruct-2505 | ~8B | No disponible | No disponible en esta ficha | Hugging Face (modelo base) |
| Meta Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face, amplia adopcion |
| Mistral 7B Instruct | 7B | 32K | Apache 2.0 | Hugging Face, amplia adopcion |

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad, sesgos ni alucinacion para este adaptador.
- El ajuste de persona puede degradar capacidades del modelo base, como el razonamiento o la generacion de codigo, sin que el autor lo documente.
- La model card solo declara ingles; el comportamiento en castellano no esta verificado.
- El repositorio no incluye el modelo base, por lo que es obligatorio descargarlo por separado y cargar el adaptador con PEFT.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales que deben revisarse.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No se documentan limitaciones de contexto ni restricciones de seguridad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/jhlee0923/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
