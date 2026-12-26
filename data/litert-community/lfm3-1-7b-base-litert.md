# litert-community/LFM3-1.7B-Base-LiteRT

## Resumen

LFM3-1.7B-Base-LiteRT es la conversion a LiteRT-LM del checkpoint preentrenado LiquidAI/LFM3-1.7B-Base, publicada por la comunidad litert-community para ejecucion en dispositivos (on-device). El modelo original pertenece a la familia LFM3 de Liquid AI y cuenta con 1,73 mil millones de parametros distribuidos en 24 capas, con un vocabulario de 128.000 tokens y soporte para 16 idiomas. Esta version empaqueta los pesos en ficheros `.litertlm` cuantizados (int8 y mixto int4) listos para ejecutarse en CPU, GPU y NPU de telefonos y portatiles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 1,7B en hardware de consumo y movil sin salida a la nube, con cache KV configurable de 2.048 o 4.096 tokens y decodificacion de aproximadamente 32 tokens por segundo en una GPU de Galaxy S26. No obstante, al tratarse del checkpoint base (no la version postentrenada), Liquid AI lo recomienda solo para tareas que requieran ajuste fino intensivo, como asistentes de dominio o de idioma especificos; para chat, tool calling y agentes remite a LFM3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion con ventana deslizante y 6 capas de atencion global, en 24 capas |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Configurable segun fichero: cache KV de 2.048 tokens o de 4.096 tokens |
| Tipos de cuantizacion | int8 per-channel; mixto int4 (proyecciones gate y up del MLP en int4 blockwise con bloques de 32 pesos, resto en int8 per-channel) |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | .litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

LFM3-1.7B-Base emplea una arquitectura hibrida que combina convoluciones cortas con compuerta y atencion de ventana deslizante junto con atencion global. De las 24 capas, 13 son convoluciones cortas con compuerta, 5 son capas de atencion con ventana deslizante y 6 emplean atencion global. Esta mezcla busca reducir el coste computacional frente a un transformer de atencion completa, algo especialmente relevante en despliegue on-device. El vocabulario es de 128.000 tokens, compartido entre la tabla de embedding y la de salida (shared embedding / output table).

Los ficheros publicados incluyen firmas de prefill de 1.024, 256, 64, 16, 4 y 1 tokens, el `tokenizer.json` del repositorio original byte a byte, la plantilla de chat de LFM3-1.7B con las ediciones descritas en las notas de conversion, y un canal de pensamiento delimitado por etiquetas think. Los ficheros no declaran sampler ni tipo de activacion: LiteRT-LM selecciona el token mas probable en cada paso y, en GPU, ejecuta activaciones en fp16. No disponemos en la informacion proporcionada de detalles sobre el corpus de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion y continuacion de texto, orientada a tareas de continuacion y prompts few-shot propios de un modelo base.
- Razonamiento y conocimiento general del modelo preentrenado, sin postentrenamiento conversacional especifico.
- Capacidad multilingue en 16 idiomas, incluido espanol, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Canal de pensamiento mediante etiquetas think.
- Ejecucion on-device en CPU, GPU y NPU de telefonos y portatiles, con cache KV de 2.048 o 4.096 tokens.
- No se documenta en la informacion disponible soporte de tool calling, uso de agentes, vision, audio ni razonamiento multi-paso especifico; Liquid AI recomienda para ello la version LFM3-1.7B.

## Casos de uso

- Asistente de dominio ajustado por fine-tuning: al ser un modelo base de 1,73B, sirve como punto de partida para adaptar a un dominio o idioma concreto con datos propios, ejecutable despues en movil o portatil.
- Continuacion de texto en aplicaciones offline: integrado en apps de escritura, autocompletado o generacion de borradores, funciona sin conexion en CPU o GPU local.
- Prompting few-shot en el dispositivo: soporta prompts few-shot en los 16 idiomas, util para clasificacion o extraccion ligera sin salida a la nube.
- Prototipado de asistentes de voz o texto en moviles: la decodificacion de aproximadamente 32 tokens/s en GPU de Galaxy S26 y 1,44 GB en disco lo hace viable para apps de consumo.
- Investigacion sobre tecnicas de postentrenamiento: Liquid AI lo recomienda explicitamente para experimentar con nuevos metodos de postentrenamiento o datos propietarios.
- Evaluacion comparativa de cuantizacion on-device: los ficheros int8 y mixto int4 permiten medir el equilibrio entre tamano, precision y velocidad en distintos hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. Los unicos datos de rendimiento y calidad proporcionados son:

| Metrica | Valor |
|---|---|
| Prefill (1.024 tokens) en Galaxy S26, int8 | 752,2 tokens/s; primer token en 1,39 s |
| Prefill (1.024 tokens) en Galaxy S26, mixed int4 | 329,6 tokens/s; primer token en 3,16 s |
| Decodificacion en Galaxy S26 CPU, int8 | 31,13 tokens/s |
| Decodificacion en Galaxy S26 CPU, mixed int4 | 35,11 tokens/s |
| Decodificacion en Galaxy S26 GPU, mixed int4 | 32,48 tokens/s (32,40–32,63 en cuatro ejecuciones del 2026-11-18) |
| Decodificacion en Galaxy S26 GPU, int8 | 28,61 tokens/s |
| Acierto top-token frente al modelo fuente, int8 | 98 % |
| Acierto top-token frente al modelo fuente, mixed int4 | 93 % |
| GSM8K medio (sobre 100), int8 | 72,3 |
| GSM8K medio (sobre 100), mixed int4 | 69,0 |
| GSM8K, modelo fuente en bfloat16 (referencia) | 69 |

## Requisitos de hardware

- VRAM o almacenamiento: 1,44 GB para los ficheros mixtos int4 y 1,80 GB para los int8; el espacio adicional requerido depende de la cache KV (2.048 o 4.096 tokens).
- CPU: cualquiera de los ficheros funciona en CPU; int8 ofrece mejor prefill y mixto int4 mejor decodificacion.
- GPU: la version `LFM3-1.7B-Base_mixed_int4_ekv2048_gpu_composite_v0210.litertlm` esta optimizada para GPU con LiteRT-LM 0.21.0 o superior; probada en Mac M4 Max (WebGPU) y en Pixel 11 Pro. Con LiteRT-LM 0.19.1 y 0.20.1 falla al cargar en GPU de Mac con un error de `ShortConvStep` (`conv_L_cache` en [2, 4] frente a 7).
- NPU: existen paquetes AOT precompilados para Snapdragon SM8850 y Google Tensor G6.
- Cabe en GPU de consumo y en telefonos modernos; no requiere hardware de datacenter.
- Opciones de despliegue: LiteRT-LM (0.19.1, 0.20.1 y 0.21.0), con ejecucion en CPU, GPU (WebGPU) y NPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: en Galaxy S26, aproximadamente 32 tokens/s en GPU y 31–35 tokens/s en CPU segun cuantizacion (ver tabla de benchmarks).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de la misma categoria, salvo las referencias internas de la propia familia:

| Modelo | Parametros | Formato / despliegue | Uso recomendado | Licencia |
|---|---|---|---|---|
| LFM3-1.7B-Base-LiteRT | 1,73B | .litertlm on-device | Base para fine-tuning; continuacion y few-shot | lfm1.0 |
| LFM3-1.7B-LiteRT | 1,7B (derivado de LFM3-1.7B) | .litertlm on-device | Chat, tool calling y agentes | lfm1.0 |
| LiquidAI/LFM3-1.7B-Base | 1,73B | pesos originales (formato no detallado en la info) | Punto de partida para conversion/ajuste | lfm1.0 |

No se conocen en la informacion disponible datos de rendimiento ni de comparacion con modelos de terceros de tamano equivalente.

## Limitaciones y advertencias

- Es un modelo base, no un asistente postentrenado: no esta optimizado para chat, tool calling ni agentes; para esos usos Liquid AI remite a LFM3-1.7B.
- Riesgo de alucinacion propio de un modelo preentrenado de 1,73B sin postentrenamiento; los propios datos de GSM8K (69–72,3 sobre 100) indican precaucion en tareas de razonamiento.
- La cuantizacion reduce la fidelidad: el mixto int4 baja al 93 % de acuerdo top-token y a 69,0 en GSM8K frente al 98 % y 72,3 del int8.
- La ventana efectiva esta limitada por la cache KV del fichero elegido (2.048 o 4.096 tokens), muy por debajo de lo que el vocabulario y el modelo podrian soportar en otras configuraciones.
- Compatibilidad de motor: la version GPU composite exige LiteRT-LM 0.21.0 o superior y falla al cargar en versiones anteriores en Mac GPU.
- Licencia lfm1.0 (other): conviene revisar las condiciones del fichero LICENSE antes de un uso comercial en produccion.
- Los ficheros no declaran sampler ni tipo de activacion; el comportamiento dependera del motor de ejecucion (seleccion greedy de token y activaciones fp16 en GPU).
- El repositorio ocupa 25,8 GB por incluir multiples cuantizaciones y paquetes NPU; hay que seleccionar el fichero adecuado al hardware.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Version postentrenada: https://huggingface.co/LiquidAI/LFM3-1.7B
- Version LiteRT-LM de la postentrenada: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/LICENSE
- Fichero GPU mixto int4 (v0210): https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/LFM3-1.7B-Base_mixed_int4_ekv2048_gpu_composite_v0210.litertlm
- Fichero CPU int8: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/LFM3-1.7B-Base_int8_ekv2048.litertlm
