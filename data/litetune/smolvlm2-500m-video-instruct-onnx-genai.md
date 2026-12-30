# litetune/smolvlm2-500m-video-instruct-onnx-genai

## Resumen

SmolVLM2-500M-Video-Instruct para ONNX Runtime GenAI es una conversion cuantizada y empaquetada del modelo multimodal de Hugging Face `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`, publicada por el usuario litetune. El objetivo es ejecutar un modelo de vision y lenguaje de tan solo 500 millones de parametros en dispositivos locales sin GPU dedicada, usando ONNX Runtime GenAI 0.20.0 como motor de inferencia. El paquete se ofrece en cuatro variantes precompiladas: dos para CPU (int4 e int8) y dos para GPU via WebGPU (fp16 e int4).

El modelo original combina un codificador de imagen SigLIP con el decodificador de lenguaje SmolLM2, un diseno heredado de Idefics3, y acepta imagenes y texto para producir respuestas en texto. Esta version concretamente fue convertida y verificada sobre imagenes individuales; el soporte de video no fue convertido ni comprobado por el publicador, pese a la denominacion Video del modelo base. Es relevante porque permite desplegar inferencia multimodal en navegador, movil o equipos de escritorio modestos con pesos que caben en menos de 1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto basada en Idefics3: codificador visual SigLIP + decodificador de lenguaje SmolLM2 |
| Parametros totales | 500 millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de la model card usa `max_length=4096` para prompt + imagen + respuesta |
| Tipos de cuantizacion | int4 e int8 para CPU; fp16 e int4 para WebGPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime-genai); ficheros `model.onnx` y `model.onnx.data` |

Adicionalmente, el repositorio ocupa 2.3 GB e incluye cuatro carpetas descargables: `cpu-int4/` (843 MB), `cpu-int8/` (994 MB), `webgpu-fp16/` (1.21 GB) y `webgpu-int4/` (724 MB). Todas incluyen el codificador visual.

## Arquitectura y entrenamiento

El modelo base adoptado es `SmolVLM2-500M-Video-Instruct` de Hugging Face, construido sobre la arquitectura Idefics3: un codificador de imagen SigLIP que transforma la imagen en tokens visuales y un decodificador de lenguaje SmolLM2 de 500 millones de parametros que procesa conjuntamente texto y tokens visuales. La version publicada en este repositorio es una conversion con cuantizacion realizada con litetune 0.13.1 (`litetune convert onnx`) y verificada con `litetune verify` sobre ONNX Runtime GenAI 0.20.0. El modelo fuente corresponde a la revision `4cde9d20`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO ni innovaciones de entrenamiento del modelo base. Si se documenta la metodologia de evaluacion de la conversion: se compararon las respuestas de cada fichero cuantizado con el modelo original en Transformers en precision float32 sobre 500 fotos del conjunto de validacion VizWiz, cada una con su pregunta y una instruccion para responder con una palabra, frase corta o "unanswerable". Se midieron ademas comprobaciones de cordura (respuestas no vacias, no repetidas, sin tokens especiales y tokenizacion coherente alrededor de la imagen).

## Capacidades

- Generacion de texto a partir de imagenes y consignas de texto (image-text-to-text).
- Comprension visual para responder preguntas cortas sobre fotografias.
- Aceptacion de multiples imagenes en la conversacion a traves del procesador multimodal (`processor(prompt, images=...)`).
- Soporte de plantilla de chat (`apply_chat_template`) con estructura `role`/`content` y partes de tipo `image` y `text`.
- Inferencia en streaming por token mediante `tokenizer.create_stream()` en ONNX Runtime GenAI.
- Ejecucion on-device en CPU (x86/ARM, probado en Apple M5 Pro) y en GPU a traves de WebGPU.
- El modelo base declara soporte de video, pero el publicador indica explicitamente que la entrada de video no fue convertida ni comprobada en este repositorio.
- No se documenta tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Atencion al cliente con imagenes adjuntas: un cliente envia una foto de un producto defectuoso y el modelo responde con una descripcion corta; el peso int4 (843 MB) cabe en portatiles y permite ejecucion sin servidor remoto.
- Aplicaciones moviles y de navegador con inferencia local: las variantes `webgpu-int4/` (724 MB) y `webgpu-int8/` no estan disponibles en el repositorio; la opcion WebGPU documentada es `webgpu-int4/` con 724 MB, ejecutable desde un movil o navegador moderno mediante ONNX Runtime WebGPU, evitando costes de API y problemas de privacidad al no enviar imagenes a terceros.
- Clasificacion y etiquetado de imagenes asistido por pregunta: usar el modelo con consignas tipo "que objeto aparece" o "que color tiene" para preetiquetar imagenes en pseudo-etiquetados de bajo coste antes de revision humana.
- Accesibilidad: describir fotografias o recibir respuestas a preguntas sobre una imagen para usuarios con discapacidad visual, ejecutandose en dispositivos de gama baja.
- Prototipado rapido y notebooks de investigacion: comparar arquitecturas multimodales pequenas contra modelos mayores usando la misma API de ONNX Runtime GenAI con pocos requisitos de memoria.
- Sistemas embebidos y de borde: desplegar en dispositivos ARM sin GPU, usando `cpu-int8/` o `cpu-int4/`, para monitorizacion de camaras locales con consultas textuales cortas.
- Verificacion de calidad de imagen y documentos: preguntas como "es legible el texto" o "que tipo de documento es" en fase de filtrado previo, aprovechando el bajo coste y la ejecucion local.

## Benchmarks y rendimiento

La model card proporciona una evaluacion propia de fidelidad de la cuantizacion sobre 500 fotos del conjunto de validacion de VizWiz. El modelo original sin ajuste a la tarea obtiene baja precision, por lo que esta tabla mide si la conversion cambia el comportamiento, no si el modelo es bueno en la tarea.

| Modelo | Precision exacta en VizWiz (500 fotos) | Cambio vs. original (puntos porcentuales) |
|---|---|---|
| Original (Transformers, fp32) | 14.2 % | — |
| `cpu-int4/` | 14.0 % | -0.2 (sin diferencia clara) |
| `cpu-int8/` | 12.4 % | -1.8 (sin diferencia clara) |
| `webgpu-fp16/` | 14.8 % | +0.6 (sin diferencia clara) |
| `webgpu-int4/` | 13.8 % | -0.4 (sin diferencia clara) |

El publicador reporta intervalos de confianza al 95 % con prueba de McNemar emparejada; los cambios observados estan dentro de la incertidumbre del test. La model card recorta la tabla tras el calculo del intervalo para `cpu-int8/`, por lo que la ultima fila queda incompleta en la documentacion publicada.

No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K, VQAv2, MMMU) en la informacion disponible ni resultados de throughput o latencia medidos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia:
  - `cpu-int4/`: 843 MB en disco, ejecucion en RAM; probablemente cabe en menos de 1,5 GB de RAM durante la inferencia, aunque no se reporta la memoria en ejecucion.
  - `cpu-int8/`: 994 MB en disco.
  - `webgpu-int4/`: 724 MB en disco, usando GPU via WebGPU.
  - `webgpu-fp16/`: 1.21 GB en disco, usando GPU via WebGPU.
- GPU recomendadas: no se documentan GPUs discretas concretas (A100, H100, RTX 4090). El unico entorno probado es la GPU de un Apple M5 Pro con `onnxruntime-ep-webgpu==0.6.0`.
- Cabe en hardware consumer: si; con menos de 1 GB en disco, es apto para portatiles, equipos de escritorio, telefonos y navegadores modernos, aunque las pruebas publicadas se limitaron a un Apple M5 Pro.
- Opciones de despliegue:
  - ONNX Runtime GenAI 0.20.0 (`onnxruntime-genai`).
  - `onnxruntime-ep-webgpu==0.6.0` para las carpetas WebGPU, registrando el proveedor con `og.register_execution_provider_library(...)`.
  - Integracion en Android, iOS, web o Flutter segun la documentacion de litetune enlazada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos experimentales comparativos entre este paquete y otras distribuciones del mismo modelo o variantes. Las alternativas identicas de fondo son los propios ficheros de este repositorio:

| Variante | Tamanio en disco | Backend | Cambio en precision (VizWiz) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cpu-int4/` | 843 MB | CPU | -0.2 pp | Apache 2.0 | Publico en Hugging Face |
| `cpu-int8/` | 994 MB | CPU | -1.8 pp | Apache 2.0 | Publico en Hugging Face |
| `webgpu-fp16/` | 1.21 GB | GPU WebGPU | +0.6 pp | Apache 2.0 | Publico en Hugging Face |
| `webgpu-int4/` | 724 MB | GPU WebGPU | -0.4 pp | Apache 2.0 | Publico en Hugging Face |

Comparativa con otros modelos de categoria similar (por ejemplo, LFM2.5-VL-450M o InternVL3-1B, mencionados de pasada en los enlaces de la model card) no disponible en detalle; la model card enlaza a una pagina con mediciones, pero no aporta las cifras aqui.

## Limitaciones y advertencias

- La denominacion Video del modelo base no corresponde en este repositorio: la entrada de video no fue convertida ni verificada por el publicador.
- El modelo original obtiene 14,2 % de precision exacta en VizWiz, por debajo de un umbral razonable para uso en produccion con respuestas exactas; se trata de un modelo muy pequeno.
- Riesgo alto de alucinacion y respuestas imprecisas en preguntas visuales complejas, dado su tamano de 500 M parametros y su bajo rendimiento en el unico test publicado.
- La model card no detalla sesgos ni cobertura multilingue; la lista de idiomas no esta disponible, por lo que se recomienda validar en castellano antes de usar.
- En las pruebas se ha medido solo en un Apple M5 Pro; el comportamiento en Windows, Linux o Android no esta documentado.
- Los cambios de precision tras cuantizacion estan dentro del margen de error en VizWiz, pero no se ha verificado su impacto en otras tareas (reconocimiento de texto, conteo, tareas de razonamiento multimodal).
- Licencia Apache 2.0 permite uso comercial, siempre que se conserve el aviso de licencia y atribucion; el paquete no incluye garantias y el autor no declara soporte.
- Las llamadas al modelo deben respetar la API de ONNX Runtime GenAI 0.20.0; cambios de version pueden romper la compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha; no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litetune/smolvlm2-500m-video-instruct-onnx-genai
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Pagina del modelo en litetune.dev: https://litetune.dev/models/smolvlm2-500m
- Mediciones comparativas: https://litetune.dev/measurements#three-picture-models-lfm25-vl-450m-smolvlm2-500m-and-internvl3-1b
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Documentacion de despliegue en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Sitio de litetune: https://litetune.dev
