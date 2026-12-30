# litert-community/LFM2.5-VL-450M

## Resumen

LFM2.5-VL-450M es un modelo de lenguaje y vision (VLM) de pequeno tamano desarrollado originalmente por LiquidAI y redistribuido por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo. El modelo combina un decodificador de texto de arquitectura hibrida (familia "liquid", con componentes de tipo SSM/atención lineal) con un codificador de vision, y esta disenado para tareas image-text-to-text en entornos con recursos muy limitados: moviles, portatiles, CPUs y GPUs de consumo.

La relevancia de esta release concreta es que empaqueta el modelo base en un unico fichero de 0,41-0,42 GB en cuantizacion int4, ejecutable con el runtime LiteRT-LM de Google (el sucesor de TensorFlow Lite) tanto en CPU como en GPU WebGPU y, mediante paquetes AOT especificos, en NPUs de movil como Snapdragon SM8850 o Google Tensor G6. El repositorio incluye ademas variantes int8 y ficheros con un parche conocido como `fixB` que corrige un fallo grave del grafo de vision estandar.

Conviene senalar que la model card documenta de forma muy explicita problemas conocidos en varias de las variantes publicadas (respuestas posicionales incorrectas por recorte de imagen, repeticiones en bucle con int8 en ciertas versiones del runtime), por lo que la eleccion del fichero concreto y de la version de LiteRT-LM es critica en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (familia "liquid"; componentes SSM/atencion lineal segun tags del repo) con codificador de vision y adaptador de vision |
| Parametros totales | 450M (segun denominacion del modelo; desglose no disponible) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 e int8 (ficheros `.litertlm`); existe tambien un paquete web int4 de 407 MB |
| Idiomas soportados | No disponible |
| Licencia | `lfm-open-license-v1.0` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | LiteRT-LM (`.litertlm`), con variantes precompiladas AOT para NPU y paquetes de cache dividida |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-VL-450M, un VLM de la familia LFM2.5 de LiquidAI. Los tags del repositorio lo describen como `hybrid`, `liquid`, `vision` y `vlm`, lo que indica una arquitectura hibrida que mezcla capas de atencion con capas de estado recurrente o atencion lineal, junto con un codificador de vision y un adaptador que proyecta las representaciones visuales al espacio del decodificador de texto. El pipeline declarado es `image-text-to-text`.

Esta release de litert-community es una conversion cuantizada (relacion `base_model_relation: quantized`) del modelo original al formato LiteRT-LM. Cada fichero `.litertlm` empaqueta el codificador de vision, el adaptador de vision y los metadatos de placeholders de imagen de LFM2, de modo que una unica llamada `litert-lm run ... --attachment photo.png` ejecuta el flujo completo texto+imagen. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (image-text-to-text).
- Descripcion de imagenes (captioning) y preguntas sobre colores.
- OCR de sujetos grandes y dominantes en la imagen.
- Preguntas posicionales (localizar, contar, enumerar) solo con los ficheros `fixB`; en los grafos de vision estandar el modelo solo recibe el cuarto superior de la imagen.
- Ejecucion en dispositivo (on-device) en CPU, GPU WebGPU y NPU de movil mediante paquetes precompilados.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de accesibilidad en movil: el modelo cabe en 0,41 GB en int4 y puede ejecutarse en CPU o NPU de telefono (Snapdragon SM8850, Tensor G6), lo que permite describir escenas o leer texto de carteles a usuarios con discapacidad visual sin conexion a la nube.
- OCR en el borde para digitalizacion de documentos sencillos: con los ficheros `fixB`, el modelo puede leer texto de un sujeto dominante en la imagen; es adecuado porque evita enviar documentos sensibles a servidores externos.
- Clasificacion y enrutado de imagenes en aplicaciones de campo: un tecnico fotografia un componente y el modelo responde que es, todo ello en un portatil o un movil sin GPU dedicada, gracias al bajo requisito de memoria.
- Demo interactiva en navegador: el paquete web int4 de 407 MB se carga desde la rama `web` en la LiteRT-LM Web chat demo, lo que permite probar el modelo sin instalacion local (con Vision en CPU bajo Experimental si la carga falla).
- Prototipado rapido de pipelines VLM en Python: la CLI `uvx --from litert-lm==0.20.0 litert-lm run ...` permite lanzar el modelo desde Hugging Face en un solo comando, util para validar prompts y adjuntos antes de integrar en una app.
- Inferencia en edge con presupuesto de memoria minimo: el fichero int4 de 0,42 GB puede convivir con otras aplicaciones en dispositivos de 2-4 GB de RAM, algo inviable para VLMs de miles de millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,41-0,42 GB para el fichero int4 y algo mas para int8; el repo completo ocupa 8,5 GB por las multiples variantes.
- CPU: soportada de forma nativa; la model card cita pruebas en x86 Linux, arm64 y Mac.
- GPU: WebGPU en Mac (probado en M4 Max con litert-lm 0.20.0 desde PyPI); con `--backend gpu` se recomienda usar LiteRT-LM 0.20.0 y los ficheros `_v0200`, porque la 0.19.2 produce texto corrupto sin error.
- NPU de movil: paquetes AOT precompilados para Snapdragon SM8850 y Google Tensor G6 (no se probaron los ficheros `_v0200` en telefono).
- Consumer GPU: al ser de 0,41 GB cabe en practicamente cualquier GPU de consumo, aunque el runtime documentado no menciona CUDA ni ROCm.
- Opciones de despliegue: LiteRT-LM CLI (`litert-lm run`, Python 3.10+), LiteRT-LM Web chat demo (WebGPU/CPU) y la libreria Android `litert`.
- Latencia y throughput: no disponibles como cifras; la model card solo reporta fidelidad de conversion (error 4e-7 frente al original en un Galaxy S26 con LiteRT 2.2.0) y comportamientos anecdotico en pruebas manuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/LFM2.5-VL-450M | 450M | no disponible | si | lfm-open-license-v1.0 | Hugging Face (litertlm) |
| litert-community/LFM2.5-VL-3B | ~3B | no disponible | si | no disponible en la info | Hugging Face (litertlm) |
| LiquidAI/LFM2.5-VL-450M | 450M | no disponible | si | lfm-open-license-v1.0 | Hugging Face (modelo base) |

El modelo de 3B de la misma familia sirve como alternativa de mayor calidad con mayor huella de memoria; el modelo base de LiquidAI es la referencia sin cuantizar, mientras que esta release aporta el empaquetado LiteRT-LM listo para runtime en dispositivo.

## Limitaciones y advertencias

- Fallo critico en grafos de vision estandar: en `_int8`, `_int8_v0200`, `_int4` e `_int4_v0200`, solo llega al modelo el cuarto superior de la imagen (medido en litert-lm 0.16.0, 0.17.0, 0.19.1, 0.21.0 y 0.22.0.dev20261221), con respuestas erroneas y sin error visible. Para preguntas sobre imagenes hay que usar los ficheros `fixB`.
- Bucle de repeticion con int8 en CPU con LiteRT-LM 0.21.0: la variante `_int8_v0200` puede repetir palabras durante minutos; la propia model card cita el caso "the light that is blue is blue is blue ...". Se recomienda `_int4_fixB_v0200` o `_int8_fixB`.
- En GPU con litert-lm 0.19.2 (PyPI, Mac M4 Max) los ficheros `_int4_fixB_v0200` y `_int8_v0200` produjeron texto corrupto sin error; usar la 0.20.0.
- Descargas incompletas: la CLI puede dejar ficheros truncados en `~/.litert-lm/cache/huggingface/...` y reutilizarlos sin verificar el tamano, provocando fallos (bus error, exit 138 en Mac o log `too large for file size`).
- Licencia `lfm-open-license-v1.0` con restricciones: no disponible el detalle, pero es una licencia "open" propia que debe revisarse antes de uso comercial.
- Idiomas y sesgos: no disponibles en la informacion proporcionada; al ser un modelo de 450M es esperable una capacidad limitada en textos largos y razonamiento complejo.
- Riesgo de alucinacion y OCR: la model card solo garantiza OCR de sujetos grandes y dominantes; no hay datos de exactitud ni de evaluaciones formales.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Modelo hermano de 3B: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Fichero int4 recomendado: https://huggingface.co/litert-community/LFM2.5-VL-450M/blob/main/LFM2.5-VL-450M_int4_fixB_v0200.litertlm
- LiteRT-LM (runtime): https://github.com/google-ai-edge/litert-lm
- LiteRT-LM Web chat demo: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=hf://litert-community/LFM2.5-VL-450M@web/LFM2.5-VL-450M_int4_fixB.litertlm
- Benchmark de fidelidad de conversion citado en la model card: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
