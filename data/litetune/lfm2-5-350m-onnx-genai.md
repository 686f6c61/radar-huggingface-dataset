# litetune/lfm2.5-350m-onnx-genai

## Resumen

`litetune/lfm2.5-350m-onnx-genai` es la conversion a carpetas ONNX Runtime GenAI del modelo base `LiquidAI/LFM2.5-350M`, un modelo de generacion de texto de aproximadamente 350 millones de parametros desarrollado por LiquidAI. La conversion la firma litetune (version 0.13.1) a partir del checkpoint `9921cd4d` y esta orientada a inferencia en dispositivo (on-device), sin GPU necesariamente, mediante el runtime onnxruntime-genai.

El repositorio no contiene un modelo nuevo: reempaqueta pesos cuantizados del checkpoint original en cinco variantes segun el execution provider (CPU y WebGPU) y el tipo de cuantizacion (int4, int8, fp16). Esto resulta relevante para desarrolladores que necesitan ejecutar un LLM pequeno en portatil, movil, navegador o dispositivos edge con un pipeline estandar de ONNX Runtime, sin depender de PyTorch ni de infraestructura de servidor.

El tamano del repositorio es de 2,2 GB, aunque cada carpeta individual es mucho menor (la variante WebGPU int4 ocupa unos 261 MB). La licencia es la LFM Open License v1.0 del modelo base, con los archivos modificados por conversion y cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base LiquidAI/LFM2.5-350M) |
| Parametros totales | ~350 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4, int8, fp16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | ONNX, empaquetado para onnxruntime-genai |

Carpetas incluidas y tamano en disco:

| Carpeta | Execution provider | Tamano |
|---|---|---|
| `cpu-int4/` | CPU | 299.602.971 bytes (~300 MB) |
| `cpu-int8/` | CPU | 512.152.838 bytes (~512 MB) |
| `webgpu-fp16/` | WebGPU | 730.220.572 bytes (~730 MB) |
| `webgpu-int4/` | WebGPU | 260.924.897 bytes (~261 MB) |
| `webgpu-int8/` | WebGPU | 469.280.435 bytes (~469 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `LiquidAI/LFM2.5-350M`, ni los datos de entrenamiento, numero de tokens, composicion del dataset o si se empleo RLHF o DPO. Tampoco se documentan en esta ficha innovaciones tecnicas del modelo original.

Lo que si describe el repositorio es la conversion: cada carpeta se ha verificado con el comando `litetune verify`, que comprueba la liveness del archivo (respuestas no vacias, no degeneradas ni compuestas solo de tokens especiales) y que el runtime y la referencia rendericen los mismos tokens de prompt. Despues se midio el coste de conversion frente al modelo float en transformers (float32) sobre filas reservadas de la tarea de emociones: cada frase con una instruccion para responder con una de seis palabras de emocion, evaluado por coincidencia exacta de texto. El coste se calcula como la puntuacion exacta del modelo float menos la del archivo cuantizado, con intervalo de confianza al 95 % por filas emparejadas (McNemar).

Los resultados reportados indican que ninguna diferencia frente al modelo float queda resuelta estadisticamente:

| Carpeta | Coste de conversion (float - archivo), IC 95 % | Resuelto |
|---|---|---|
| `cpu-int4/` | +0.0000 ±0.0147 | no (1000 filas) |
| `cpu-int8/` | -0.0020 ±0.0048 | no (1000 filas) |
| `webgpu-fp16/` | +0.0000 ±0.0055 | no (1000 filas) |
| `webgpu-int4/` | -0.0040 ±0.0149 | no (1000 filas) |
| `webgpu-int8/` | -0.0050 ±0.0065 | no (1000 filas) |

Cada carpeta se midio con onnxruntime-genai sobre el execution provider indicado en su nombre, en un Apple Silicon Mac (las variantes `webgpu-*` sobre su GPU). Las carpetas `cuda-*` no se pudieron medir en ese entorno y no estan incluidas.

## Capacidades

- Generacion de texto en dispositivo mediante el runtime onnxruntime-genai.
- Dos backends de ejecucion: CPU y WebGPU (este ultimo aprovecha la GPU desde navegador o aplicaciones con soporte WebGPU).
- Tres precisiones de cuantizacion por backend: int4, int8 y fp16 (solo fp16 en WebGPU).
- Soporte de plantilla de chat y de llamadas a herramientas (tool calls), segun la documentacion de litetune sobre uso en aplicaciones.
- Integracion con `flutter_edge_ai_onnx`, un paquete de Dart/Flutter que lee las carpetas `cpu-*`.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- **Inferencia en aplicaciones de escritorio o movil sin GPU**: usar `cpu-int4/` (unos 300 MB) con onnxruntime-genai para asistente de texto local; el tamano lo hace viable en portatiles modestos y telefonos.
- **Generacion de texto en navegador con WebGPU**: cargar `webgpu-int4/` (unos 261 MB) en una web o web app que soporte WebGPU, con el modelo residente en el cliente sin enviar datos al servidor.
- **Integracion en apps Flutter multiplataforma**: emplear `cpu-int4/` o `cpu-int8/` a traves de `flutter_edge_ai_onnx`, que consume las carpetas `cpu-*`, para asistentes offline embebidos en aplicaciones moviles.
- **Clasificacion y extraccion de etiquetas cortas**: el modelo se valido en tareas de respuesta con una palabra (emociones), por lo que encaja en pipelines de extraccion de sentimiento o categorizacion con prompts cerrados.
- **Prototipado rapido de agentes locales con tool calling**: la plantilla de chat y las llamadas a herramientas permiten construir un asistente con funciones locales en entornos sin red.
- **Ajuste fino y medida del coste de cuantizacion en datos propios**: litetune permite reentrenar el checkpoint convertido y medir el coste de la conversion sobre los datos concretos que se van a desplegar.
- **Evaluacion comparativa de execution providers**: las cinco carpetas permiten benchmarkear CPU frente a WebGPU y fp16 frente a int8 e int4 con el mismo modelo y runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medicion disponible es la verificacion de coste de conversion frente al modelo float32 en transformers en la tarea de emociones descrita en la seccion de arquitectura y entrenamiento; no incluye MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- **VRAM/RAM para inferencia**: estimando por el tamano de los archivos, `webgpu-int4/` requiere alrededor de 261 MB de memoria de GPU, `webgpu-int8/` unos 469 MB, `webgpu-fp16/` unos 730 MB; `cpu-int4/` unos 300 MB de RAM y `cpu-int8/` unos 512 MB de RAM, ademas de la memoria del estado KV y del runtime.
- **GPU recomendadas**: no se especifican modelos de GPU en la informacion; las variantes `webgpu-*` se midieron en la GPU de un Apple Silicon Mac. No hay carpetas `cuda-*` publicadas.
- **Cabe en GPU de consumo**: si, todas las variantes caben ampliamente en GPUs de consumo; incluso caben en dispositivos sin GPU con la variante `cpu-int4/`.
- **Opciones de despliegue**: onnxruntime-genai (runtime nativo), `flutter_edge_ai_onnx` para aplicaciones Flutter; el modelo base subyacente procede de transformers y puede usarse con otros runtimes del ecosistema LiquidAI, aunque no se documenta en esta ficha.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litetune/lfm2.5-350m-onnx-genai` | ~350M (base) | no disponible | ONNX (int4, int8, fp16) | lfm1.0 | repositorio litetune, 0 descargas y 0 likes en el momento de la consulta |
| `LiquidAI/LFM2.5-350M` | ~350M | no disponible | pesos de transformers (safetensors) | lfm1.0 | repositorio oficial de LiquidAI en Hugging Face |
| Otros modelos de ~350M en ONNX | no disponible | no disponible | ONNX | variable | no disponible |

La unica alternativa directamente comparable documentada aqui es el checkpoint original `LiquidAI/LFM2.5-350M`, del que estos archivos son una conversion cuantizada. No se aportan datos de modelos similares de otros fabricantes.

## Limitaciones y advertencias

- **Modelo pequeno de 350M parametros**: la calidad esperable esta muy por debajo de modelos de miles de millones de parametros; conviene restringir el uso a tareas acotadas (clasificacion, extraccion, asistentes simples).
- **Riesgo de alucinacion**: no se aportan evaluaciones de fidelidad ni de毒性; en un modelo de este tamano la generacion libre puede inventar contenido.
- **Contexto e idiomas no documentados**: no se especifica longitud de contexto maxima ni idiomas soportados, por lo que hay que validarlos antes de asumir capacidades multilingues o contextos largos.
- **Benchmarks ausentes**: la unica evaluacion publicada es la de coste de conversion en una tarea de emociones con 1000 filas, no comparable con benchmarks estandar.
- **Sin carpeta CUDA**: no se ofrecen variantes `cuda-*`; el despliegue en GPU NVIDIA no esta cubierto por este repositorio.
- **Licencia LFM Open License v1.0**: es una licencia propia con condiciones particulares; aunque se incluye copia en `LICENSE`, conviene revisar restricciones de uso comercial antes de poner el modelo en produccion.
- **Archivos modificados**: al ser una conversion cuantizada, la distribucion de salida puede diferir ligeramente del modelo de referencia; las pruebas de conversion reportadas no muestran diferencias resueltas, pero estan limitadas a una tarea y a 1000 filas.
- **Precision numerica**: las variantes int4 pueden perder precision en tareas de generacion larga o codigo; conviene medir sobre el dominio propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/lfm2.5-350m-onnx-genai
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia (copia en el repositorio): https://huggingface.co/litetune/lfm2.5-350m-onnx-genai/blob/main/LICENSE
- Proyecto litetune: https://litetune.dev
- Repositorio de litetune en GitHub: https://github.com/DenisovAV/litetune
- Documentacion de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Guia de uso en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Mediciones de la familia LFM2.5: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md#liquidai-lfm25
- Paquete Flutter `flutter_edge_ai_onnx`: https://pub.dev/packages/flutter_edge_ai_onnx
