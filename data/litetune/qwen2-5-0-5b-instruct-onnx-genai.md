# litetune/qwen2.5-0.5b-instruct-onnx-genai

## Resumen

`litetune/qwen2.5-0.5b-instruct-onnx-genai` es una conversion del modelo `Qwen/Qwen2.5-0.5B-Instruct` de Qwen a carpetas ONNX listas para su uso con ONNX Runtime GenAI, realizada con la herramienta litetune 0.13.1 por el usuario litetune. El modelo base es un transformer decoder-only de 0,5 mil millones de parametros orientado a generacion de texto e instrucciones, publicado por Alibaba bajo licencia Apache 2.0.

El repositorio no aporta pesos nuevos ni entrenamiento adicional: distribuye el checkpoint publicado (commit `7ae55760`) cuantizado a INT4 e INT8 y empaquetado en cuatro carpetas segun el execution provider de ONNX Runtime (`cpu-int4`, `cpu-int8`, `webgpu-int4`, `webgpu-int8`). El objetivo es la inferencia en dispositivo (CPU o WebGPU) con un runtime ligero y sin dependencias de PyTorch.

Es relevante ahora para desarrolladores que necesitan desplegar un modelo de instrucciones pequeno en entornos con memoria limitada, aplicaciones de escritorio, moviles o navegador, ya que las carpetas INT4 ocupan entre 371 MB y 407 MB. El autor publica ademas una medicion de "coste de conversion" frente al modelo en float32 mediante la herramienta `litetune verify`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), segun modelo base |
| Parametros totales | 0,5 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 e INT8 (channelwise, segun el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (carpetas para ONNX Runtime GenAI: `cpu-int4`, `cpu-int8`, `webgpu-int4`, `webgpu-int8`) |

Tamano de cada carpeta y execution provider:

| Carpeta | Execution provider | Tamano |
|---|---|---|
| `cpu-int4/` | CPU | 406.955.045 bytes |
| `cpu-int8/` | CPU | 729.150.626 bytes |
| `webgpu-int4/` | WebGPU | 371.745.255 bytes |
| `webgpu-int8/` | WebGPU | 685.432.449 bytes |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only con 0,5 miles de millones de parametros y ajuste por instrucciones. La informacion disponible no detalla el numero de capas, cabezas de atencion ni el numero de tokens de entrenamiento, ni confirma el uso de RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

El trabajo de este repositorio es exclusivamente de conversion y cuantizacion. El modelo base fue convertido con litetune 0.13.1 y verificado con `litetune verify`, que comprueba que el archivo responde (sin salidas vacias, degeneradas ni de tokens especiales) y que el runtime y la referencia tokenizan igual el prompt. La medicion se realizo sobre filas reservadas de una tarea de emociones (cada frase con instruccion de responder con una de seis palabras), con exactitud de texto y un intervalo de confianza del 95% mediante McNemar. Solo se incluyen carpetas cuya perdida frente al modelo float no resulto resuelta.

## Capacidades

- Generacion de texto y seguimiento de instrucciones (por su procedencia de un modelo `-Instruct`).
- Conversacion multiturno mediante la plantilla de chat del modelo base.
- Soporte de tool calling segun la documentacion de litetune referenciada en la model card ("chat template, tool calls").
- Capacidades multilingues: no disponible en la informacion proporcionada (dependen del modelo base).
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Vision y audio: no soportados; el pipeline es `text-generation`.
- Capacidad de ejecucion en CPU y en WebGPU a traves de ONNX Runtime GenAI, con consumo de memoria propio de un modelo de 0,5B cuantizado.

## Casos de uso

- Clasificacion de texto ligera en dispositivo: el modelo puede ejecutar tareas como la de emociones empleada en la verificacion (frases con instruccion de elegir una de seis etiquetas) directamente en CPU, explicando su idoneidad el tamano INT4 de 407 MB.
- Asistente local en aplicaciones de escritorio: con la carpeta `cpu-int4` y `onnxruntime_genai`, se puede integrar un asistente de conversacion en una app sin servidor y sin GPU dedicada.
- Inferencia en navegador o cliente pesado: la carpeta `webgpu-int4` (372 MB) permite ejecutar el modelo sobre GPU via WebGPU, adecuada para aplicaciones web que requieren procesamiento de texto sin enviar datos al servidor.
- Aplicaciones moviles y edge: el paquete `flutter_edge_ai_onnx` citado en la model card lee las carpetas `cpu-*`, lo que permite embarcar el modelo en apps Flutter.
- Generacion asistida de texto en flujos de automatizacion: el soporte de tool calling documentado permite integrar el modelo en pipelines que requieren llamadas a funciones basicas con un coste de memoria minimo.
- Experimentacion y prototipado rapido: la conversion ya empaquetada reduce el trabajo de preparar un modelo de instrucciones para pruebas con ONNX Runtime GenAI, con dos niveles de cuantizacion (INT4 mas compacto, INT8 con menor coste de conversion medido).
- Fine-tuning con datos propios: la model card indica que se puede ajustar el checkpoint y medir el coste de la conversion sobre el archivo entregado mediante litetune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye mediciones de "coste de conversion" (exactitud del float32 menos la del archivo) en la tarea de emociones:

| Carpeta | Coste de conversion (float menos archivo) | Estado |
|---|---|---|
| `cpu-int4/` | -0,0280 ± 0,0266 | resuelto, 1000 filas |
| `cpu-int8/` | -0,0190 ± 0,0134 | resuelto, 1000 filas |
| `webgpu-int4/` | -0,0210 ± 0,0259 | no resuelto, 1000 filas |
| `webgpu-int8/` | -0,0210 ± 0,0116 | resuelto, 1000 filas |

Un valor negativo indica que el archivo cuantizado obtuvo una puntuacion superior al modelo float en esas filas.

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 370-410 MB para las variantes INT4 y 685-730 MB para las INT8, segun el tamano de los archivos; hay que sumar la memoria del runtime y del contexto.
- GPU recomendadas: no disponible. Las carpetas `webgpu-*` se midieron en la GPU de un Mac con Apple Silicon; no se incluyen carpetas `cuda-*` porque el autor no pudo medirlas en su hardware.
- GPU de consumo: cabe con holgura en cualquier GPU de consumo con soporte WebGPU o en GPU integradas, dado el tamano inferior a 1 GB.
- Opciones de despliegue: ONNX Runtime GenAI (`cpu-int4`, `cpu-int8`, `webgpu-int4`, `webgpu-int8`), `flutter_edge_ai_onnx` para Flutter. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| `litetune/qwen2.5-0.5b-instruct-onnx-genai` | 0,5B | No disponible | ONNX (INT4/INT8) | Apache 2.0 | Coste de conversion medido en tarea de emociones |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5B | No disponible | Safetensors/PyTorch | Apache 2.0 | Referencia float32 de la medicion anterior |
| Otros modelos de tamano similar en ONNX | No disponible | No disponible | ONNX | No disponible | No disponible |

Comparativa ampliada con otros modelos de 0,5B o de la misma tarea: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion cuantizada de un modelo de 0,5B: la capacidad de razonamiento, codigo y conocimiento factual es la del modelo base, no se ha demostrado mejora; los datos de evaluacion se limitan a una tarea de emociones.
- Los costes de conversion se midieron con 1000 filas en una unica tarea; no son evidencia de comportamiento generalizado en otros dominios.
- Para `webgpu-int4` la diferencia frente al float no esta resuelta (intervalo de confianza amplio), por lo que no se puede afirmar equivalencia estadistica.
- Las mediciones se hicieron en un Mac con Apple Silicon; no hay datos para CUDA ni para GPU de otros fabricantes.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base.
- Riesgo de alucinacion: no se reportan evaluaciones especificas; el tamano reducido del modelo base es un factor a considerar en produccion.
- Idiomas soportados: no disponible; debe verificarse en la model card del modelo base.
- Licencia Apache 2.0 con una copia incluida en `LICENSE`; no se documentan restricciones adicionales para uso comercial, aunque los archivos estan modificados (convertidos y cuantizados) respecto al original.
- Los archivos cargados en cada carpeta deben usarse con el execution provider indicado por su prefijo; se desaconseja mezclar carpetas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/qwen2.5-0.5b-instruct-onnx-genai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- litetune (sitio): https://litetune.dev
- litetune (repositorio): https://github.com/DenisovAV/litetune
- Documentacion de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Documentacion de uso en apps (plantilla de chat, tool calls): https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Mediciones: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
