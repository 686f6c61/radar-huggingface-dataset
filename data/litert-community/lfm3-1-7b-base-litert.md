# litert-community/LFM3-1.7B-Base-LiteRT

## Resumen

LFM3-1.7B-Base-LiteRT es la conversion a LiteRT-LM del checkpoint preentrenado LiquidAI/LFM3-1.7B-Base, realizada por la comunidad litert-community. El modelo original es la base sobre la que Liquid AI construyo su LFM3-1.7B, con 1,73 mil millones de parametros distribuidos en 24 capas y una arquitectura hibrida que combina 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. El vocabulario cubre 128.000 tokens y el modelo declara soporte para 16 idiomas.

La relevancia de esta version radica en que permite ejecutar el modelo directamente en dispositivos (moviles, portatiles, GPUs integradas) mediante el runtime LiteRT-LM de Google, con pesos cuantizados en int8 o int4 mixto y caches KV de 2.048 o 4.096 tokens. En una GPU Galaxy S26 con LiteRT-LM 0.19.1, el archivo int4 mixto con cache de 2.048 tokens decodifica entre 32,40 y 32,63 tokens por segundo tras un prefill de 1.024 tokens.

Se trata de un modelo base, no de un modelo de chat: Liquid AI lo recomienda solo para tareas que requieran ajuste fino intensivo (asistentes de dominio, datos propietarios, nuevos metodos de post-entrenamiento). Para chat, tool calling y agentes, el autor remite a LFM3-1.7B y a su conversion litert-community/LFM3-1.7B-LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global, en 24 capas |
| Parametros totales | 1,73B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 o 4.096 tokens segun el archivo (cache KV ekv2048 / ekv4096) |
| Tipos de cuantizacion | int8 por canal; int4 mixto (proyecciones gate y up del MLP en int4 por bloques de 32 pesos, resto en int8 por canal); variante GPU composite en la misma precision int4 mixto |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | .litertlm (LiteRT-LM); pesos originales del modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida disenada por Liquid AI: de las 24 capas, 13 son convoluciones cortas con compuerta, 5 son atencion de ventana deslizante y 6 son atencion global. Esta combinacion reduce el coste de atencion cuadratico en la mayoria de capas y explica su viabilidad en dispositivos. El vocabulario es de 128.000 tokens y la ventana efectiva en estos archivos LiteRT-LM esta limitada por la cache KV a 2.048 o 4.096 tokens, muy por debajo de la ventana nominal del modelo original.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el checkpoint base recibio RLHF o DPO; al tratarse de un checkpoint preentrenado, no se espera post-entrenamiento conversacional. La conversion a LiteRT-LM anade firmas de prefill de 1.024, 256, 64, 16, 4 y 1 tokens, el tokenizer original byte a byte, la plantilla de chat de LFM3-1.7B con ediciones y un canal de pensamiento con etiquetas think. Los archivos no declaran sampler ni tipo de activacion: LiteRT-LM selecciona el token mas probable en cada paso y usa activaciones fp16 en GPU.

## Capacidades

- Generacion de texto y continuacion de texto (tarea principal del checkpoint base).
- Aprendizaje en contexto con prompts few-shot.
- Razonamiento basico y resolucion de problemas matematicos elementales (el autor reporta 69,0 de 100 en GSM8K para int4 mixto y 72,3 para int8, frente a 69 del modelo original en bfloat16).
- Multilingue en 16 idiomas declarados (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Canal de pensamiento con etiquetas think incluido en la plantilla de chat.
- Ejecucion on-device en CPU, GPU (WebGPU en Mac, GPU de movil) y NPU con paquetes AOT precompilados (Google Tensor G6 y Qualcomm SM8850).
- No es un modelo de chat ni de agentes: no se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes en este checkpoint base.

## Casos de uso

- Ajuste fino para asistentes de dominio: el checkpoint base esta pensado por Liquid AI para fine-tuning intensivo; por ejemplo, entrenar un asistente legal o medico en datos propietarios partiendo de los pesos preentrenados y desplegarlo despues en movil con LiteRT-LM.
- Continuacion de texto en aplicaciones offline de escritorio o movil: con 1,44 GB en int4 mixto y 32 tokens/s en GPU de movil, es viable integrarlo en editores, correctores o generadores de texto sin conexion.
- Clasificacion y extraccion de informacion few-shot: con prompts de pocos ejemplos y contexto de 2.048-4.096 tokens, puede usarse para etiquetado de documentos o extraccion de campos en idiomas como espanol, frances o aleman.
- Prototipado de investigacion en post-entrenamiento: util como punto de partida para probar metodos nuevos de RLHF/DPO o destilacion en un modelo de 1,73B ejecutable en hardware modesto.
- Evaluacion comparativa de cuantizacion: los pares int8 / int4 mixto y ekv2048 / ekv4096 permiten medir el impacto de la precision y del tamano de cache en calidad (acuerdo de top-token del 98 % en int8 y 93 % en int4 mixto) y velocidad.
- Despliegue en NPU de dispositivos compatibles: con los paquetes AOT para Google Tensor G6 y Qualcomm SM8850, es adecuado para aplicaciones Android que requieran inferencia acelerada sin GPU dedicada.
- Generacion de texto multilingue en kioscos o terminales embebidos: el soporte de 16 idiomas y el bajo consumo permiten asistentes de informacion en dispositivos sin backend en la nube.

## Benchmarks y rendimiento

| Metrica | int8 | int4 mixto | Modelo original (bfloat16) |
|---|---|---|---|
| Acuerdo de top-token con el modelo fuente | 98 % | 93 % | referencia |
| GSM8K (sobre 100 preguntas, media) | 72,3 | 69,0 | 69 |
| Decodificacion en GPU Galaxy S26 (tokens/s) | 28,61 | 32,48 | no disponible |
| Decodificacion en GPU Galaxy S26, archivo ekv2048 int4 mixto (4 ejecuciones, 2026-11-18) | no disponible | 32,40-32,63 | no disponible |
| Prefill en CPU Galaxy S26 (tokens/s) | 752,2 | 329,6 | no disponible |
| Tiempo al primer token tras prefill de 1.024 tokens en CPU Galaxy S26 (s) | 1,39 | 3,16 | no disponible |
| Decodificacion en CPU Galaxy S26 (tokens/s) | 31,13 | 35,11 | no disponible |

Los datos de rendimiento provienen de pruebas del autor de la conversion en un Galaxy S26 con LiteRT-LM 0.19.1 (2026-11-08 y 2026-11-18). El archivo gpu_composite_v0210 se ejecuto en una GPU de Mac M4 Max con WebGPU (LiteRT-LM 0.21.0) y en GPU de Pixel 11 Pro con una compilacion de la rama main (commit d5077e4e), sin cifras de velocidad publicadas. No hay resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 1,44 GB para los archivos int4 mixto (ekv2048 y ekv4096) y 1,80 GB para los int8; el archivo gpu_composite_v0210 ocupa 1,44 GB.
- GPU recomendadas: GPU de movil (Galaxy S26, Pixel 11 Pro), GPU de Apple M4 Max via WebGPU, y en general cualquier GPU con soporte WebGPU en LiteRT-LM 0.21.0 o superior para el archivo composite.
- Cabe en hardware consumer: si, incluidos moviles de gama alta y portatiles; en CPU se ejecuta con los archivos int4 mixto o int8.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run` y libreria Python, versiones 0.19.1 y 0.21.0 citadas), backend CPU, GPU y NPU con paquetes AOT precompilados para Google Tensor G6 y Qualcomm SM8850. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 32,40-32,63 tokens/s de decodificacion en GPU Galaxy S26 con int4 mixto ekv2048; en CPU Galaxy S26, 35,11 tokens/s de decodificacion (int4 mixto) y 752,2 tokens/s de prefill (int8). El archivo ekv4096 decodifica mas lento que ekv2048 en el Galaxy S26.
- Compatibilidad: el archivo gpu_composite_v0210 requiere LiteRT-LM 0.21.0 o superior y Python 3.11+; LiteRT-LM 0.19.1 y 0.20.1 fallan al cargarlo en GPU de Mac con el error `ShortConvStep supports conv_L_cache in [2, 4], but got 7`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-LiteRT (este) | 1,73B | 2.048 o 4.096 tokens (cache KV) | .litertlm, LiteRT-LM (CPU/GPU/NPU) | lfm1.0 | Hugging Face, litert-community |
| LiquidAI/LFM3-1.7B-Base | 1,73B | no disponible en la informacion | safetensors (modelo fuente) | lfm1.0 | Hugging Face, LiquidAI |
| litert-community/LFM3-1.7B-LiteRT | 1,73B | no disponible en la informacion | .litertlm, LiteRT-LM | lfm1.0 | Hugging Face, litert-community |
| LiquidAI/LFM3-1.7B | 1,73B | no disponible en la informacion | no disponible | lfm1.0 | Hugging Face, LiquidAI |

Las tres alternativas comparten el mismo linaje y licencia; la diferencia principal es el proposito: el modelo base para fine-tuning, LFM3-1.7B para chat y agentes, y las conversiones LiteRT para ejecucion on-device. No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base: no esta alineado para chat ni instrucciones; su uso directo en conversacion produce continuaciones, no respuestas.
- No se documenta soporte de tool calling, function calling ni agentes; para esos casos el autor recomienda LFM3-1.7B.
- La ventana efectiva en estos archivos esta limitada a 2.048 o 4.096 tokens por la cache KV, muy inferior a la ventana nominal del modelo original.
- Riesgo de alucinacion inherente a un modelo de 1,73B sin post-entrenamiento conversacional; no hay datos de evaluacion de fidelidad.
- La cuantizacion int4 mixto reduce la calidad frente a int8 (93 % frente a 98 % de acuerdo de top-token; 69,0 frente a 72,3 en GSM8K).
- La licencia lfm1.0 es "other": deben revisarse las restricciones comerciales en el archivo LICENSE antes de usarlo en produccion.
- El archivo gpu_composite_v0210 no carga en LiteRT-LM 0.19.1 ni 0.20.1 en GPU de Mac; requiere 0.21.0 o superior.
- El soporte de NPU depende de paquetes AOT especificos para Google Tensor G6 y Qualcomm SM8850; otros chips no estan cubiertos.
- No hay datos publicados de sesgos, seguridad ni evaluaciones multilingues por idioma.
- El rendimiento reportado proviene de un unico dispositivo (Galaxy S26) y puede no ser representativo de otros hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Version chat/agentes: https://huggingface.co/LiquidAI/LFM3-1.7B
- Conversion LiteRT de la version chat: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/LICENSE
