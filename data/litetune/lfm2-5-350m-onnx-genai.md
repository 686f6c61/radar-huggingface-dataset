# litetune/lfm2.5-350m-onnx-genai

## Resumen

LFM2.5-350M en formato ONNX Runtime GenAI es una conversión cuantizada del modelo base `LiquidAI/LFM2.5-350M`, un modelo de generación de texto instruction-tuned de la familia LFM2.5 de Liquid AI, disenada especificamente para despliegue on-device. El repositorio, publicado por litetune el 26 de diciembre de 2026, distribuye seis variantes del modelo (tres para CPU y tres para GPU via WebGPU) listas para ejecutarse con ONNX Runtime GenAI 0.20.0, con ventanas de contexto de 32.768 tokens.

El modelo base emplea una arquitectura híbrida (LFM2.5) con 350 millones de parámetros totales y está orientado a tareas de generación de texto en dispositivos con recursos limitados: moviles, navegadores, sistemas embebidos y aplicaciones de escritorio. La conversión a ONNX permite integrarlo en aplicaciones Flutter, Android, iOS o web sin necesidad de infraestructura de servidor.

La relevancia de esta ficha radica en que ofrece un camino práctico para llevar un modelo de 350M a produccion en el edge: las variantes cuantizadas ocupan entre 261 MB (int4 WebGPU) y 1,46 GB (fp32 CPU), y el autor reporta que ninguna de las seis conversiones muestra una diferencia clara de precision frente al modelo original en una prueba de clasificación de emociones con 1.000 frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida LFM2.5 (familia de modelos hibridos de Liquid AI; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 350 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | fp32, fp16, int8, int4 (segun carpeta: `cpu-fp32`, `cpu-int8`, `cpu-int4`, `webgpu-fp16`, `webgpu-int8`, `webgpu-int4`) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other`, con `license_name: lfm1.0`) |
| Formato de pesos | ONNX (formato `onnxruntime-genai`, con `model.onnx.data`) |

## Arquitectura y entrenamiento

El modelo procede de `LiquidAI/LFM2.5-350M`, revision `9921cd4d`, un modelo de texto instruction-tuned de la familia LFM2.5 de Liquid AI, descrita por el autor como una familia de modelos hibridos disenados para despliegue on-device. La model card no detalla la composicion interna de la arquitectura hibrida (mezcla concreta de atencion, SSM u otros modulos), ni el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Todos esos datos deben considerarse no disponibles en la informacion proporcionada.

La innovacion tecnica destacable de este repositorio no esta en el entrenamiento sino en la cadena de conversion y verificacion: litetune 0.13.3 convirtio y cuantizo el modelo a seis recetas (fp32, fp16, int8, int4) para CPU y WebGPU, y verifico cada carpeta con `litetune verify` sobre ONNX Runtime GenAI 0.20.0. La verificacion comprueba que el archivo responde (sin respuestas vacias, repetidas ni tokens especiales) y que el runtime y el modelo original renderizan los mismos tokens de prompt, ademas de medir la precision en una prueba de clasificacion de emociones con 1.000 frases de `dair-ai/emotion`. Las variantes `webgpu-fp16` y `webgpu-int8` activan `enableMatmulFp32Accumulation` en `genai_config.json` para acumular las MatMul en float32 en WebGPU.

## Capacidades

- Generacion de texto en ingles (unico idioma confirmado en los ejemplos de la model card; el resto no disponible).
- Modelo instruction-tuned: acepta plantillas de chat mediante `apply_chat_template`, con roles `user` y prompt de generacion.
- Generacion en streaming token a token mediante `tokenizer.create_stream()` y `generator.generate_next_token()`.
- Ejecucion on-device en CPU y en GPU via WebGPU, sin servidor.
- Integracion con Flutter mediante el paquete `flutter_edge_ai_onnx` (solo carpetas `cpu-*`).
- Capacidad de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion de texto en el dispositivo: el autor valida el modelo con una tarea de clasificacion de emociones (seis clases) sobre 1.000 frases; es un escenario realista para etiquetado local de resenas o mensajes sin enviar datos a la nube.
- Asistentes embebidos en aplicaciones Flutter: el paquete `flutter_edge_ai_onnx` lee las carpetas `cpu-*`, lo que permite incorporar generacion de texto a una app movil o de escritorio con pesos de entre 300 MB (int4) y 1,46 GB (fp32).
- Inferencia en navegador: las carpetas `webgpu-*` (261-730 MB) se ejecutan sobre la GPU del cliente mediante WebGPU y `onnxruntime-ep-webgpu`, adecuadas para demos o funciones de texto en aplicaciones web sin backend.
- Prototipado rapido de pipelines de generacion: con `pip install onnxruntime-genai==0.20.0` y la API Python de `og.Model`, se puede montar un generador de texto en pocas lineas para pruebas de concepto.
- Aplicaciones de privacidad estricta: al ejecutarse localmente (CPU o GPU del dispositivo), los prompts y las respuestas no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Generacion de respuestas cortas con contexto largo: la ventana de 32.768 tokens permite procesar documentos extensos en el dispositivo, aunque el tamano de 350M limita la calidad esperada frente a modelos mayores.
- Evaluacion comparativa de cuantizaciones: las seis variantes y sus intervalos de confianza publicados permiten medir el impacto real de int8/int4 en una tarea concreta antes de elegir el binario de produccion.

## Benchmarks y rendimiento

La model card solo publica una prueba interna de verificacion (clasificacion de emociones con 1.000 frases de `dair-ai/emotion`, respuesta exacta entre seis palabras). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

| Modelo | Precision | Cambio vs. original |
|---|---|---|
| Original (`LiquidAI/LFM2.5-350M`, fp32) | 9,0 % | — |
| `cpu-fp32/` | 9,0 % | sin diferencia clara |
| `cpu-int8/` | 9,2 % | sin diferencia clara (+0,2 puntos) |
| `cpu-int4/` | 9,0 % | sin diferencia clara |
| `webgpu-fp16/` | 9,2 % | sin diferencia clara (+0,2 puntos) |
| `webgpu-int8/` | 9,3 % | sin diferencia clara (+0,3 puntos) |
| `webgpu-int4/` | 9,4 % | sin diferencia clara (+0,4 puntos) |

Diferencias con intervalo de confianza del 95 % (original menos archivo, en puntos): `cpu-fp32` +0,0000 [-0,0038, +0,0038]; `cpu-int8` -0,0020 ±0,0048; `cpu-int4` +0,0000 ±0,0147; `webgpu-fp16` -0,0020 [-0,0073, +0,0018]; `webgpu-int8` -0,0030 [-0,0094, +0,0020]; `webgpu-int4` -0,0040 ±0,0149. En ningun caso el intervalo excluye el cero.

## Requisitos de hardware

- Tamanos de descarga por carpeta: `cpu-fp32` 1,46 GB; `cpu-int8` 512 MB; `cpu-int4` 300 MB; `webgpu-fp16` 730 MB; `webgpu-int8` 469 MB; `webgpu-int4` 261 MB.
- VRAM/RAM estimada: no disponible de forma explicita; el autor solo publica el tamano en bytes de cada carpeta. Como referencia, la variante mas pequena (261 MB) cabe en cualquier dispositivo con WebGPU; la mas grande (1,46 GB) requiere al menos esa cantidad de memoria en CPU.
- GPU recomendadas: no disponible. La unica configuracion probada es la GPU de un Apple M5 Pro Mac con `onnxruntime-ep-webgpu` 0.6.0.
- CPU probada: Apple M5 Pro Mac con ONNX Runtime GenAI 0.20.0.
- Cabe en GPU de consumo: no hay datos de pruebas en RTX 4090, A100, H100 ni similares; el modelo esta pensado para CPU y WebGPU en dispositivo.
- Opciones de despliegue: ONNX Runtime GenAI 0.20.0 (Python), `onnxruntime-ep-webgpu` 0.6.0 para WebGPU, y `flutter_edge_ai_onnx` para las carpetas `cpu-*` en Flutter. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (no se publican mediciones de velocidad).

## Comparativa con modelos similares

No se han publicado en la informacion proporcionada datos de modelos comparables con los que contrastar parametros, contexto, rendimiento y licencia. La unica comparacion disponible es frente al modelo original `LiquidAI/LFM2.5-350M`, cuyo rendimiento en la prueba de emociones es practicamente identico al de las seis variantes cuantizadas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| `LiquidAI/LFM2.5-350M` (original) | 350M | 32.768 | lfm1.0 | Transformers (safetensors, presumiblemente) |
| `litetune/lfm2.5-350m-onnx-genai` | 350M | 32.768 | lfm1.0 | ONNX (onnxruntime-genai) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La precision de 9 % en la prueba de clasificacion de emociones indica que el modelo base no es fiable en tareas de clasificacion con respuesta exacta; esa prueba solo valida que la conversion no degrada el comportamiento, no la calidad del modelo.
- Riesgo de alucinacion: no se documenta, pero un modelo de 350M tiene capacidad limitada de razonamiento y factualidad; no se recomienda para tareas que exijan precision alta sin verificacion.
- Idiomas soportados: no disponibles; los ejemplos de la model card estan en ingles.
- Licencia `lfm1.0`: es una licencia `other`; no se detallan en la informacion proporcionada las restricciones para uso comercial, por lo que debe revisarse el archivo `LICENSE` del repositorio antes de desplegar en produccion.
- Compatibilidad limitada: las variantes `webgpu-*` requieren `onnxruntime-ep-webgpu==0.6.0` y registro explicito del proveedor de ejecucion; las `cpu-*` son las unicas compatibles con `flutter_edge_ai_onnx`.
- `max_length` en la API de ONNX Runtime GenAI cuenta prompt y respuesta juntos, lo que puede truncar respuestas si no se ajusta.
- No se han publicado mediciones de latencia, throughput ni consumo de memoria en produccion.
- El repositorio ocupa 3,7 GB en total, pero solo debe descargarse la carpeta correspondiente al hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litetune/lfm2.5-350m-onnx-genai
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Ficha en litetune.dev: https://litetune.dev/models/lfm2-5-350m
- Repositorio litetune en GitHub: https://github.com/DenisovAV/litetune
- Documentacion de la verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Guia de uso en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Mediciones de LFM2.5-350M: https://litetune.dev/measurements#liquidai-lfm25
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
- Sitio de litetune: https://litetune.dev
