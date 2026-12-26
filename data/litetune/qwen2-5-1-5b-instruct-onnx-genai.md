# litetune/qwen2.5-1.5b-instruct-onnx-genai

## Resumen

`litetune/qwen2.5-1.5b-instruct-onnx-genai` es una conversion a formato ONNX Runtime GenAI del modelo instructivo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicada por litetune (version 0.13.1 de su herramienta) y orientada a ejecucion on-device. El repositorio no contiene un modelo nuevo: es el checkpoint original (`Qwen/Qwen2.5-1.5B-Instruct`, revision `989aa798`) convertido y cuantizado en cinco carpetas separadas por execution provider (CPU y WebGPU) y precision (int4, int8 y fp16), listas para cargarse con la libreria `onnxruntime-genai`.

El interes practico esta en que ofrece variantes muy compactas: la carpeta `webgpu-int4` ocupa 1.033.064.472 bytes (aproximadamente 0,96 GiB) y la `cpu-int4` 1.138.215.783 bytes, lo que permite desplegar un modelo de 1.500 millones de parametros en portatiles, navegadores o dispositivos con aceleracion GPU via WebGPU sin salir del ecosistema ONNX. Cada carpeta incluye una medicion de coste de conversion frente al modelo en float32 de transformers sobre una tarea de clasificacion de emociones, con intervalos de confianza del 95 por ciento.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial. El repositorio es muy reciente (creado el 26 de diciembre de 2026) y tiene un uso publico minimo (15 descargas, 0 likes), por lo que conviene tratarlo como una conversion experimental de terceros y no como un artefacto oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); artefacto exportado a ONNX Runtime GenAI |
| Parametros totales | 1.500 millones (modelo base; el repo no indica el recuento tras cuantizacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct declara 32.768 tokens, pero la model card de esta conversion no lo especifica) |
| Tipos de cuantizacion | int4, int8 y fp16 (carpetas `cpu-int4`, `cpu-int8`, `webgpu-fp16`, `webgpu-int4`, `webgpu-int8`) |
| Idiomas soportados | No disponible (el campo de idiomas del repo aparece vacio; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (carpetas por execution provider para `onnxruntime-genai`); el repo ocupa 9,2 GB en total |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso de 1.500 millones de parametros, con atencion por cabezas agrupadas y embeddings de tokens compartidos (tied embeddings), segun la ficha del modelo base. La model card de esta conversion no documenta detalles adicionales de arquitectura ni de entrenamiento; no se indica numero de tokens de preentrenamiento, composicion del dataset ni si se aplicaron fases de RLHF, DPO o similares. Todo el proceso de post-entrenamiento corresponde al checkpoint original de Qwen, no a litetune.

La innovacion tecnica de este repositorio es el proceso de conversion y verificacion. litetune 0.13.1 exporta el modelo a carpetas ONNX separadas por execution provider (CPU y WebGPU) y precision, y aplica la herramienta `litetune verify`, que comprueba: (1) que el modelo responde (sin salidas vacias, degeneradas ni tokens especiales), (2) que el runtime y la referencia renderizan los mismos tokens de prompt, y (3) el coste de conversion medido como la diferencia de exact-match frente al modelo float32 en transformers sobre filas retenidas de una tarea de emociones con seis etiquetas. Las mediciones se realizaron en un Mac con Apple Silicon, con las carpetas `webgpu-*` ejecutadas en su GPU; no se incluyeron carpetas `cuda-*` porque no pudieron medirse en ese entorno. Solo se publican los ficheros que superaron los controles y cuyo coste de conversion no fue estadisticamente resuelto en negativo.

## Capacidades

- Generacion de texto en modo chat/instructivo, heredada de Qwen2.5-1.5B-Instruct.
- Plantilla de chat y llamadas a herramientas (tool calls), documentadas por litetune en su guia de uso en aplicaciones.
- Ejecucion local on-device mediante `onnxruntime-genai`, con backend CPU o WebGPU segun la carpeta elegida.
- Capacidades multilingues del modelo base (la conversion no aporta ni restringe idiomas, pero la ficha no las enumera).
- Integracion con Flutter mediante el paquete `flutter_edge_ai_onnx`, que lee las carpetas `cpu-*`.
- No se documentan en esta ficha capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes locales en portatil: cargando `cpu-int4` con `onnxruntime-genai` se obtiene un modelo de 1.138.215.783 bytes que corre en CPU sin GPU dedicada, adecuado para chats offline y resumenes de documentos.
- Aplicaciones web con WebGPU: la carpeta `webgpu-int4` (1.033.064.472 bytes) permite inferencia en el navegador o en apps de escritorio con WebGPU, evitando el envio de datos a servidores.
- Apps moviles con Flutter: `flutter_edge_ai_onnx` lee las carpetas `cpu-*`, lo que facilita integrar generacion de texto en Android/iOS sin un runtime propietario.
- Clasificacion y extraccion ligera: la model card documenta pruebas de clasificacion de emociones con seis etiquetas; el modelo puede usarse para tareas de etiquetado corto o extraccion estructurada por lotes.
- Agentes con tool calling en entornos con recursos limitados: el modelo base soporta llamadas a herramientas, y la conversion mantiene ese comportamiento en formato ONNX GenAI, segun la documentacion de litetune.
- Prototipado rapido de pipelines: al ser un unico repositorio con cinco variantes, permite comparar coste/calidad entre int4, int8 y fp16 en el mismo entorno antes de decidir el despliegue.
- Fine-tuning posterior: la model card remite a litetune.dev para ajustar el modelo con datos propios y medir el coste de la conversion en el fichero final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica publicada es el coste de conversion frente al modelo float32 en una tarea de emociones con exact-match, con intervalos del 95 por ciento (McNemar, 1.000 filas):

| Carpeta | Execution provider | Tamano (bytes) | Coste de conversion (float menos fichero) | Estado |
|---|---|---|---|---|
| `cpu-int4` | CPU | 1.138.215.783 | -0,0420 ±0,0198 | resuelto (el fichero puntua por encima del float) |
| `cpu-int8` | CPU | 2.028.066.196 | +0,0030 ±0,0065 | no resuelto |
| `webgpu-fp16` | WebGPU | 3.107.423.714 | -0,0050 ±0,0071 | no resuelto |
| `webgpu-int4` | WebGPU | 1.033.064.472 | -0,0420 ±0,0196 | resuelto (el fichero puntua por encima del float) |
| `webgpu-int8` | WebGPU | 1.908.329.121 | -0,0070 ±0,0076 | no resuelto |

Un coste negativo indicaria que el fichero obtuvo una puntuacion superior al modelo float32 en la tarea; un coste no resuelto implica que la diferencia no sale del intervalo y no se puede atribuir a la conversion.

## Requisitos de hardware

- VRAM estimada: las variantes int4 rondan 1 GB de peso (1,033 a 1,138 GB), las int8 entre 1,9 y 2,0 GB y la fp16 unos 3,1 GB; a eso hay que sumar el cache KV, cuyo tamano depende del contexto elegido.
- GPU recomendadas: cualquier GPU con soporte WebGPU para las carpetas `webgpu-*` (la medicion se hizo en GPU de Apple Silicon); para `cpu-*` no se requiere GPU. No hay carpetas CUDA publicadas en este repositorio.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM para fp16 e int8, y en tarjetas de 2 GB o integradas para int4; tambien en CPU sin acelerador.
- Opciones de despliegue: `onnxruntime-genai` (runtime principal y unico documentado), con soporte desde Flutter mediante `flutter_edge_ai_onnx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litetune/qwen2.5-1.5b-instruct-onnx-genai` | 1,5B | No disponible en la ficha | ONNX (cpu/webgpu, int4/int8/fp16) | Apache 2.0 | Hugging Face, 15 descargas |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5B | 32.768 tokens (segun el modelo base) | Safetensors (transformers) | Apache 2.0 | Hugging Face, modelo oficial |
| Otras conversiones ONNX de Qwen2.5-1.5B-Instruct | 1,5B | Depende del exportador | ONNX | Apache 2.0 | No disponible en la informacion proporcionada |

La diferencia frente al oficial esta en el formato: el de Qwen va en safetensors para transformers, mientras que esta conversion va en carpetas ONNX por provider y precision, pensadas para ejecucion local. No se dispone de datos comparativos de rendimiento ni de otras conversiones equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar el modelo base de Qwen, arrastra los sesgos del preentrenamiento original, no analizados aqui.
- Riesgo de alucinacion: propio de un modelo de 1,5B; no hay evaluaciones de fidelidad publicadas para esta conversion.
- Contexto e idioma: la model card no especifica longitud de contexto ni lista de idiomas; antes de usarlo en produccion hay que verificar el limite real con `onnxruntime-genai` y el soporte de idiomas del checkpoint base.
- Licencia: Apache 2.0 permite uso comercial; al ser un modelo modificado (convertido y cuantizado), la model card indica que se mantiene la copia de la licencia en `LICENSE`.
- Es una conversion de terceros, muy reciente y con 0 likes, sin validacion independiente fuera de las comprobaciones de litetune; conviene auditar la salida antes de exponerla a usuarios finales.
- No hay carpetas CUDA medidas ni publicadas; el rendimiento en GPU NVIDIA no esta documentado.
- Las metricas de conversion se limitan a una unica tarea (clasificacion de emociones con seis etiquetas) y 1.000 filas, por lo que no garantizan la calidad en otras tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litetune/qwen2.5-1.5b-instruct-onnx-genai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Herramienta litetune: https://litetune.dev
- Codigo de litetune: https://github.com/DenisovAV/litetune
- Documentacion de `litetune verify`: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Guia de uso en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Mediciones de la familia Qwen: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
