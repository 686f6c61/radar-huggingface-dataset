# elrashid/Qwen2.5-1.5B-Instruct-GPTQ-3bit

## Resumen

Qwen2.5-1.5B-Instruct-GPTQ-3bit es una cuantizacion de 3 bits del modelo instructivo Qwen2.5-1.5B-Instruct, desarrollado originalmente por Alibaba Qwen y adaptado por el usuario elrashid mediante GPTQ. El objetivo es reducir el peso en memoria del modelo base (1.461.827.072 parametros) para facilitar su despliegue en entornos con recursos limitados, manteniendo la estructura del transformer denso original y la licencia Apache 2.0.

El modelo hereda las capacidades del Qwen2.5-1.5B-Instruct: generacion de texto, razonamiento basico, codigo y soporte multilingue, aunque la cuantizacion agresiva a 3 bits puede degradar la calidad respecto al original en tareas sensibles. Es relevante para quienes necesitan ejecutar un modelo instructivo pequeno en GPUs de gama baja o en CPU, a costa de una posible perdida de precision.

La ficha se basa en los metadatos de Hugging Face y en la model card del autor, que documenta el proceso de cuantizacion (GPTQModel 7.12.2, group size 128, calibracion con allenai/c4). No se han publicado resultados de benchmarks especificos para esta version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.461.827.072 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, segun la documentacion oficial de Qwen) |
| Tipos de cuantizacion | GPTQ de 3 bits, group size 128 |
| Idiomas soportados | no disponibles en la informacion proporcionada (el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-1.5B-Instruct: un transformer denso decoder-only con atencion por cabezas y normalizacion RMSNorm, disenado para instrucciones y conversacion. Esta version no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento con GPTQ (GPTQModel 7.12.2, torch 2.13.0, transformers 5.20.2), usando group size 128 y un conjunto de calibracion basado en allenai/c4 (revision 1588ec454efa1a09f29cd18ddd04fe05fc8653a2, seed 0). El autor deja constancia del numero de piezas de calibracion y del tiempo de cuantizacion en el archivo `calibration_record.txt`.

No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card oficial de Qwen2.5-1.5B-Instruct, no incluida aqui. La innovacion tecnica de esta ficha es exclusivamente la compresion a 3 bits, que reduce el tamano del repositorio a 1.0 GB.

## Capacidades

- Generacion de texto instructivo y conversacional multi-turno.
- Razonamiento basico y resolucion de problemas de complejidad moderada.
- Generacion y explicacion de codigo en lenguajes habituales.
- Matematicas elementales y de nivel medio.
- Soporte multilingue heredado del modelo base (no confirmado en esta ficha).
- Posible soporte de tool calling y function calling heredado del modelo base (no verificado en esta cuantizacion).
- Capacidad de seguir instrucciones con formato de chat.
- No se documentan modos especiales como thinking mode, vision o audio en la informacion disponible.

## Casos de uso

- Prototipado rapido en local: permite probar un modelo instructivo en una GPU de gama baja o en CPU gracias a su reducido tamano (1.0 GB en repositorio), ideal para validar prompts antes de escalar a modelos mayores.
- Asistente de documentacion tecnica: generar resumenes y respuestas sobre APIs o librerias en entornos con recursos limitados, aceptando cierta perdida de precision por la cuantizacion a 3 bits.
- Generacion de codigo en herramientas de desarrollo: autocompletar funciones o explicar fragmentos en editores con integracion local, sin depender de servicios en la nube.
- Educacion y demostraciones: ejecutar ejemplos de conversacion y razonamiento en aulas o talleres con hardware modesto.
- Preprocesamiento de texto: clasificacion, extraccion de entidades o reformateo de documentos en pipelines por lotes donde el throughput importa mas que la precision absoluta.
- Chatbot de bajo coste: desplegar un asistente conversacional en una Raspberry Pi o servidor sin GPU, asumiendo limitaciones en tareas complejas.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir la degradacion de calidad frente al modelo base de 16 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,0 GB para los pesos en 3 bits, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, como GTX 1650, RTX 3050 o superiores; tambien A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: GPTQ requiere un runtime compatible, como vLLM, Text Generation Inference (TGI) o AutoGPTQ; no es directamente compatible con llama.cpp u Ollama sin conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Qwen2.5-1.5B-Instruct-GPTQ-3bit | 1.461.827.072 | no disponible | GPTQ 3 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 millones aprox. | 32.768 tokens (segun documentacion oficial) | FP16/BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct-GPTQ-Int4 | 1.500 millones aprox. | 32.768 tokens (segun documentacion oficial) | GPTQ 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF | 1.500 millones aprox. | 32.768 tokens (segun documentacion oficial) | GGUF (varias) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 3 bits con group size 128 puede degradar la coherencia, el razonamiento y la fidelidad en tareas largas respecto al modelo base.
- Riesgo de alucinacion inherente a modelos de 1.5B parametros, potencialmente agravado por la cuantizacion.
- No se documentan los idiomas soportados en esta version; el comportamiento multilingue puede diferir del modelo base.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificar el valor efectivo antes de usarla en produccion.
- Aunque la licencia es Apache 2.0, el autor remite a la licencia del modelo fuente; conviene revisar los terminos de Qwen2.5-1.5B-Instruct para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validacion por la comunidad.
- No es compatible directamente con llama.cpp u Ollama; requiere runtimes que soporten GPTQ.
- No apta para tareas que exijan alta precision sin una evaluacion previa frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Qwen2.5-1.5B-Instruct-GPTQ-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- GPTQModel: https://github.com/ModelCloud/GPTQModel
