# litetune/qwen2.5-0.5b-instruct-onnx-genai

## Resumen

`litetune/qwen2.5-0.5b-instruct-onnx-genai` es una distribucion de Qwen2.5-0.5B-Instruct, el modelo instructivo de 0,5 mil millones de parametros de la familia Qwen2.5 de Alibaba, convertido y cuantizado a ONNX para ejecutarse con ONNX Runtime GenAI 0.20.0. Lo publica el proyecto litetune, centrado en flujos de trabajo de ajuste fino, conversion y verificacion para despliegue en dispositivo (on-device).

El repositorio no contiene un unico modelo, sino seis carpetas (variantes) optimizadas para distintos backends: tres para CPU en precision fp32, int8 e int4, y tres para WebGPU en fp16, int8 e int4. El objetivo es habilitar la inferencia local de un modelo de texto conversacional en portatiles, moviles, navegador y apps Flutter sin depender de GPU dedicada ni de servicios en la nube.

Su relevancia reside en el contexto: la model card indica una ventana de 32.768 tokens y soporte de mas de 29 idiomas para la serie Qwen2.5, lo que lo convierte en una opcion atractiva cuando se necesita un asistente ligero, multilingue y desplegable en entornos con recursos muy limitados (por ejemplo, la variante `cpu-int4` ocupa 407 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), modelo base Qwen2.5-0.5B-Instruct convertido a ONNX |
| Parametros totales | Aproximadamente 0,5 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | fp32, fp16, int8, int4 (segun carpeta) |
| Idiomas soportados | Mas de 29 idiomas (segun model card del modelo base); detalle no disponible en el repo |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con `model.onnx.data`), libreria `onnxruntime-genai` |

Variantes y tamano exacto en disco (segun la model card):

| Carpeta | Backend | Precision | Tamano |
|---|---|---|---|
| `cpu-fp32/` | CPU | fp32 | 2,00 GB |
| `cpu-int8/` | CPU | int8 | 729 MB |
| `cpu-int4/` | CPU | int4 | 407 MB |
| `webgpu-fp16/` | WebGPU | fp16 | 1,00 GB |
| `webgpu-int8/` | WebGPU | int8 | 685 MB |
| `webgpu-int4/` | WebGPU | int4 | 372 MB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros ajustado para instrucciones. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO; tan solo indica que es la version instruction-tuned del modelo Qwen2.5-0.5B. El contexto indicado es de 32.768 tokens y la serie declara soporte de mas de 29 idiomas.

La aportacion del repo no es un reentrenamiento, sino la conversion y cuantizacion a ONNX para ONNX Runtime GenAI 0.20.0 a partir de `Qwen/Qwen2.5-0.5B-Instruct` (revision `7ae55760`). Las variantes `webgpu-fp16` y `webgpu-int8` activan `enableMatmulFp32Accumulation` en `genai_config.json` para acumular las operaciones MatMul en float32 en WebGPU. El proceso se realizo con litetune 0.13.3 (`litetune convert onnx`) y se valido con `litetune verify`.

Las validaciones indicadas comprueban que cada variante responde sin salidas vacias, repetidas ni tokens especiales, y que el runtime y el modelo original tokenizan el prompt de forma identica. Tambien se midio fidelidad respecto al original en un conjunto de 1.000 frases de `dair-ai/emotion`; estos resultados se recogen en la seccion de benchmarks.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (la model card muestra `apply_chat_template` con `add_generation_prompt=True`).
- Instrucciones multi-turno (rol `user`/`assistant`).
- Razonamiento general y respuesta a preguntas en el rango de un modelo de 0,5B.
- Generacion de codigo basica (no cuantificada ni verificada explicitamente en la informacion disponible).
- Capacidades multilingues declaradas por la serie (mas de 29 idiomas).
- Ejecucion en dispositivo sin GPU dedicada en las variantes `cpu-*`, y aceleracion por GPU via WebGPU en las variantes `webgpu-*`.
- Generacion en streaming (ejemplo con `tokenizer.create_stream()` y `generate_next_token()`).
- No se declaran capacidades de vision, audio, tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente local en aplicaciones de escritorio: cargando `cpu-int4/` (407 MB) con `onnxruntime-genai` se puede ofrecer un chat conversacional en un portatil sin GPU, con un consumo de disco y memoria reducido.
- Chat en navegador: las variantes `webgpu-int4/` (372 MB) o `webgpu-int8/` (685 MB) permiten ejecutar el modelo cliente-side via WebGPU usando `onnxruntime-ep-webgpu`, evitando enviar datos del usuario a un servidor.
- Apps moviles y Flutter: la model card indica que `flutter_edge_ai_onnx` lee las carpetas `cpu-*`, por lo que se puede integrar un asistente offline en una app Android/iOS.
- Clasificacion y etiquetado ligero de texto: la propia validacion del autor usa el modelo para clasificar emociones en frases (seis etiquetas), un escenario realista de enrutado o moderacion local.
- Generacion de resumenes breves y borradores: con la ventana de 32.768 tokens del modelo base se pueden procesar documentos cortos y resumirlos o reformularlos en local antes de enviarlos a un sistema mayor.
- Prototipado y pruebas offline en entornos sin red: utilidad para desarrolladores que quieren probar prompts, plantillas de chat y flujos de generacion en entornos aislados o en CI sin acceso a APIs externas.
- Educacion y demos: como modelo de tamano reducido y coste nulo por inferencia, es adecuado para talleres sobre ONNX Runtime, WebGPU o despliegue en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar (MMLU, HumanEval, GSM8K, etc.). La unica evaluacion mostrada por el autor es una prueba de fidelidad de la conversion en clasificacion de emociones sobre 1.000 frases del dataset `dair-ai/emotion`:

| Modelo / carpeta | Precision en emociones | Cambio vs original (puntos) | Diferencia clara |
|---|---|---|---|
| Original (Qwen2.5-0.5B-Instruct, fp32 en Transformers) | 41,7 % | — | — |
| `cpu-fp32/` | 41,7 % | 0,0 | No |
| `cpu-int8/` | 43,6 % | +1,9 | Si |
| `cpu-int4/` | 44,5 % | +2,8 | Si |
| `webgpu-fp16/` | 41,7 % | 0,0 | No |
| `webgpu-int8/` | 42,9 % | +1,2 | Si |
| `webgpu-int4/` | 43,8 % | +2,1 | No |

La model card aclara que esta prueba mide si la conversion ha alterado las respuestas del modelo, no una mejora real de calidad. Diferencias positivas indican que la variante acerto mas que el original en esa tarea concreta; las categorias "no clara" quedan dentro del intervalo de incertidumbre.

## Requisitos de hardware

- VRAM/RAM estimada por variante: `cpu-fp32` ~2,00 GB, `cpu-int8` ~729 MB, `cpu-int4` ~407 MB en disco; para WebGPU, `webgpu-fp16` ~1,00 GB, `webgpu-int8` ~685 MB, `webgpu-int4` ~372 MB. Estas cifras son el tamano de los pesos; la memoria total en ejecucion anadira la del contexto (hasta 32.768 tokens) y los buffers intermedios.
- GPU recomendadas: no disponibles en la informacion proporcionada. Las variantes `webgpu-*` requieren un backend WebGPU funcional (navegador compatible o runtime que exponga WebGPU). El autor valido en la GPU de un Apple M5 Pro.
- En GPU consumer: al ser un modelo de ~0,5B, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 4090 o integrada) siempre que el runtime exponga WebGPU; no se han publicado pruebas especificas con tarjetas concretas.
- CPU: validado en un Apple M5 Pro con ONNX Runtime GenAI 0.20.0; en principio cualquier CPU x86/ARM con ONNX Runtime deberia ejecutar las variantes `cpu-*`, aunque no hay mediciones publicadas.
- Opciones de despliegue: `onnxruntime-genai==0.20.0` (Python), `onnxruntime-ep-webgpu==0.6.0` para WebGPU, y `flutter_edge_ai_onnx` para apps Flutter. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para estos ficheros ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos/despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| `litetune/qwen2.5-0.5b-instruct-onnx-genai` | ~0,5B | 32.768 | ONNX (6 variantes CPU/WebGPU) | Apache 2.0 | Enfoque on-device; validacion de fidelidad publicada |
| `Qwen/Qwen2.5-0.5B-Instruct` (original) | ~0,5B | 32.768 | Safetensors (Transformers) | Apache 2.0 (segun model card del base) | Modelo base del anterior; requiere runtime de transformers |
| Otros modelos instructivos de ~0,5B (por ejemplo, familias como TinyLlama o Qwen2-0.5B-Instruct) | ~0,5B | Variable (no disponible en la informacion proporcionada) | Mayoritariamente safetensors/GGUF | Variable (no disponible) | No se dispone de datos concretos en la informacion proporcionada |

La comparativa detallada con modelos concretos no esta disponible en la informacion proporcionada; solo se dispone del enlace al modelo base Qwen2.5-0.5B-Instruct en Hugging Face.

## Limitaciones y advertencias

- Rendimiento base limitado: al ser un modelo de 0,5B, la calidad en razonamiento, matematicas, codigo y tareas complejas es inferior a la de modelos de mayor tamano; la precision de 41,7 % en clasificacion de emociones del original muestra ese techo.
- Riesgo de alucinacion: inherente a modelos de lenguaje pequenos; los datos no reportan tasas especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; cabria esperar los del modelo base Qwen2.5-0.5B-Instruct.
- Contexto y prompts: la model card indica que `max_length` cuenta prompt y respuesta juntos, por lo que el uso practico de la ventana de 32.768 tokens requiere configurarlo explicitamente.
- Compatibilidad de runtime: los ficheros dependen de ONNX Runtime GenAI 0.20.0 (y `onnxruntime-ep-webgpu` 0.6.0 en WebGPU); versiones distintas pueden no cargarlos.
- WebGPU: la model card no afirma compatibilidad con todos los navegadores; solo se ha validado en la GPU de un Apple M5 Pro. Las variantes `webgpu-fp16` e `webgpu-int8` dependen de acumulacion en float32 de las MatMul.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- Idiomas: se declara soporte de mas de 29 idiomas para la serie, pero no se ha verificado la calidad en castellano ni en idiomas distintos del ingles en la informacion proporcionada.
- Datos incompletos: no se publican benchmarks estandar (MMLU, HumanEval, GSM8K), ni latencias, ni throughput, ni GPU concretas validadas mas alla del Apple M5 Pro.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/qwen2.5-0.5b-instruct-onnx-genai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Ficha en litetune.dev: https://litetune.dev/models/qwen2-5-0-5b-instruct
- Repositorio litetune (GitHub): https://github.com/DenisovAV/litetune
- Documentacion sobre apps (Android, iOS, web, Flutter): https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Documentacion de `verify`: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
