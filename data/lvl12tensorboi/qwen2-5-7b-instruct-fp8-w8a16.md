# lvl12tensorboi/Qwen2.5-7B-Instruct-FP8-W8A16

## Resumen

Qwen2.5-7B-Instruct-FP8-W8A16 es una cuantizacion del modelo Qwen2.5-7B-Instruct, publicado por el usuario lvl12tensorboi. Se trata de una copia del modelo original de Alibaba Qwen en la que unicamente los pesos se han comprimido a formato FP8 (8 bits en coma flotante), mientras que las activaciones permanecen en BF16. El resultado es un modelo W8A16 que reduce aproximadamente a la mitad el espacio ocupado por los pesos respecto al original en BF16, manteniendo los calculos en 16 bits.

El modelo no introduce ninguna innovacion arquitectonica propia: hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con 7.600 millones de parametros, ventana de contexto de 32.768 tokens y capacidades de generacion de texto, razonamiento, codigo y tool calling. La cuantizacion se realizo con llm-compressor 0.15.0 mediante redondeo al vecino mas cercano (round to nearest) con una escala por fila de pesos, sin calibracion con texto de muestra y dejando `lm_head` a tamano completo.

La relevancia de esta ficha es acotada: el autor declara que el modelo se creo para un estudio sobre como la cuantizacion afecta a la conformidad de los modelos (la tendencia a abandonar la propia respuesta cuando otros agentes discrepan). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado del repo es de 0.0 GB, lo que sugiere que los pesos podrian no estar subidos o que el dato es incorrecto. No debe confundirse con una cuantizacion oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.600 millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no verificada en esta copia) |
| Tipos de cuantizacion | FP8 en pesos (W8), activaciones BF16 (A16); escala por fila de pesos; `lm_head` sin cuantizar |
| Idiomas soportados | no disponible (la model card no los declara; el modelo base soporta multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | compressed-tensors (no se especifica safetensors en la informacion disponible) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-7B-Instruct original: un transformer decoder-only denso con 7.600 millones de parametros, atencion por causalidad estandar con RoPE y capas MLP con activacion SwiGLU. No hay innovaciones propias en esta copia; toda la arquitectura y el entrenamiento provienen del modelo base de Alibaba Qwen, que fue entrenado con datos multilingues y ajustado con instrucciones y preferencias (RLHF/DPO) segun la documentacion oficial de Qwen2.5.

La unica transformacion aplicada es la cuantizacion de pesos: cada peso se redondea al valor FP8 mas cercano, con una escala por fila, sin texto de calibracion y dejando la capa de salida `lm_head` en su precision original. El autor indica que todas las copias del estudio se generaron con el mismo procedimiento para que solo cambie el numero de bits, lo que permite comparaciones controladas. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset de cuantizacion, porque no hubo calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de matematicas de nivel medio.
- Generacion y explicacion de codigo en multiples lenguajes de programacion.
- Soporte de tool calling / function calling segun el formato de Qwen2.5-Instruct.
- Capacidad de seguir instrucciones estructuradas y formatos JSON.
- Capacidades multilingues heredadas del modelo base (no declaradas explicitamente en esta copia).
- No incluye vision, audio ni modo de razonamiento extendido (thinking mode); esas capacidades no forman parte de Qwen2.5-7B-Instruct.
- El objetivo declarado del autor es estudiar la conformidad bajo cuantizacion, no el uso general en produccion.

## Casos de uso

- Estudio de robustez ante presion social: el modelo sirve para experimentos en los que varios agentes simulados discrepan y se mide la frecuencia con la que el modelo cambia su respuesta; es el proposito original del autor.
- Comparacion de cuantizaciones: al compartir procedimiento con otras copias del mismo estudio, permite aislar el efecto del numero de bits sobre el comportamiento.
- Prototipado de chatbots en entornos con VRAM limitada: la reduccion de pesos a FP8 facilita desplegar un modelo de 7B en GPUs de 16 GB con vLLM.
- Generacion de codigo en pipelines internos: hereda la capacidad de Qwen2.5-7B-Instruct para completar funciones y explicar codigo, util en asistentes de desarrollo no criticos.
- Extraccion de informacion estructurada: con contexto de hasta 32.768 tokens puede procesar documentos largos y devolver JSON, aunque conviene validar la salida.
- Experimentos academicos de alineacion y sesgo: la copia cuantizada permite comparar como cambia la tasa de alucinacion o de conformidad respecto al modelo en BF16.
- Fine-tuning ligero sobre la copia cuantizada: no recomendado en general, pero posible con tecnicas compatibles con compressed-tensors para tareas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el autor no reporta comparaciones numericas entre las distintas copias del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB para los pesos en FP8, mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB con contexto moderado.
- GPU recomendadas: NVIDIA H100, H200, L40S y A100 (soporte nativo de FP8 en las arquitecturas Hopper y Ada Lovelace); en Ampere el FP8 se emula o se convierte, con menor ventaja.
- GPU de consumo: cabe en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con contexto reducido; en GPUs sin soporte FP8 nativo el beneficio de velocidad es limitado.
- Opciones de despliegue: vLLM es el backend indicado por el autor (`vllm serve lvl12tensorboi/Qwen2.5-7B-Instruct-FP8-W8A16`); llama.cpp y Ollama no soportan de forma nativa el formato compressed-tensors FP8 de este repo, por lo que requeririan conversion a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-FP8-W8A16 (este) | 7.600 M | 32.768 | FP8 pesos / BF16 activaciones | Apache 2.0 | Repo con 0 descargas; pesos posiblemente ausentes (0.0 GB) |
| Qwen/Qwen2.5-7B-Instruct (original) | 7.600 M | 32.768 | BF16 | Apache 2.0 | Oficial, ampliamente descargado |
| Qwen2.5-7B-Instruct-AWQ (oficial) | 7.600 M | 32.768 | INT4 (W4A16) | Apache 2.0 | Oficial, soportado por vLLM y TGI |
| Qwen2.5-7B-Instruct-GPTQ-Int8 (oficial) | 7.600 M | 32.768 | INT8 (W8A16) | Apache 2.0 | Oficial, soportado por vLLM |

La diferencia practica frente a las cuantizaciones oficiales es el formato: FP8 frente a INT4/INT8. Las versiones oficiales estan mantenidas por el equipo de Qwen y tienen verificacion de calidad; esta copia es un experimento de un tercero sin benchmarks publicados.

## Limitaciones y advertencias

- El repositorio reporta 0.0 GB de tamano, lo que sugiere que los pesos podrian no estar disponibles o que el dato es erroneo; verificar antes de intentar descargarlo.
- No hay benchmarks que validen la perdida de calidad frente al modelo en BF16; el redondeo round-to-nearest sin calibracion suele degradar mas que metodos con calibracion.
- El modelo hereda los sesgos y el riesgo de alucinacion de Qwen2.5-7B-Instruct, y la cuantizacion puede amplificarlos.
- La model card no declara los idiomas soportados; no asumir cobertura multilingue sin probarla.
- El contexto de 32.768 tokens es el del modelo base, pero no se ha verificado que la copia cuantizada lo mantenga en la practica.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor no ofrece garantias ni soporte; es un artefacto de investigacion.
- No usar como sustituto de las cuantizaciones oficiales de Qwen en produccion sin una evaluacion propia.
- El soporte de FP8 depende del hardware; en GPUs sin FP8 nativo el rendimiento puede ser peor que con INT8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lvl12tensorboi/Qwen2.5-7B-Instruct-FP8-W8A16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Coleccion del estudio "Conformity under quantization": https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
