# ggufvault/code-any-shape-4b-i1-GGUF

## Resumen

`ggufvault/code-any-shape-4b-i1-GGUF` es una cuantizacion en formato GGUF del modelo `Dyfcalid/code-any-shape-4b`, un modelo multimodal de 4,54 B de parametros orientado a generacion de codigo para modelado 3D, CAD y programacion en Blender. La ficha corresponde al repositorio de cuantizaciones de ggufvault, no al modelo original, y esta construida con llama.cpp usando una calibracion iMatrix (perfil `kaggle_27b_q8`, corpus `bartowski_v6`) con cuantizacion no lineal `IQ4_XS` y proteccion en tensores de salida y embeddings con `Q8_0`. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, lo que situa al modelo base en la familia Qwen 3.5 y confirma su naturaleza vision-language (image-to-3d).

El modelo resuelve un nicho concreto: convertir instrucciones en lenguaje natural o imagenes en codigo ejecutable de geometria procedural (scripts de Blender, CAD, modelado 3D). El repositorio esta disenado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con una plantilla de chat ChatML compatible con `--jinja` y formato de tool calling. Con 1.817 descargas y licencia Apache 2.0, es una opcion relevante para equipos que necesitan ejecutar un generador multimodal de codigo geometrico en hardware de consumo sin depender de API en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal vision-language) |
| Parametros totales | 4.205.751.296 segun metadatos del Hub; la model card indica 4,54 B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF, iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano `ggufvault/code-any-shape-4b-GGUF` |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `Qwen3_5ForConditionalGeneration`, una variante multimodal de la familia Qwen 3.5 que combina un modelo de lenguaje con capacidad de procesamiento de imagen y video, como se deduce de la plantilla Jinja2 embebida, que incluye tokens `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`. El linaje declarado parte de `Qwen/Qwen3.5-4B` y fue afinado por Dyfcalid sobre el dataset `Dyfcalid/CAS-600K` para tareas de code-any-shape: sintesis de programas de geometria, scripting de Blender, CAD y modelado procedural. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta ficha corresponde a la cuantizacion, no al entrenamiento. ggufvault aplica cuantizacion no lineal `IQ*` con calibracion iMatrix basada en el corpus `bartowski_v6` (mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico de cadena de pensamiento y codigo, construida a partir de `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). Los tensores de salida y de embedding quedan protegidos en `Q8_0` para mitigar la degradacion de calidad habitual en cuantizaciones agresivas. El repositorio ocupa 2,7 GB.

## Capacidades

- Generacion de codigo y sintesis de programas, con enfasis en geometria procedural, CAD y scripting de Blender.
- Modelado 3D e image-to-3D: generacion de geometria a partir de imagenes o descripciones textuales.
- Capacidades vision-language heredadas de la arquitectura Qwen 3.5 (procesamiento de imagen y video mediante tokens `<|vision_start|>`).
- Soporte de tool calling / function calling con el formato `<tool_call>` documentado en la model card.
- Modo conversacional multi-turno con plantilla ChatML de Qwen y soporte de "thinking-ready" (etiquetas think).
- Razonamiento matematico y problemas de cadena de pensamiento (corpus de calibracion incluye GSM8K).
- Idioma ingles unicamente.
- Integracion directa con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Generacion de assets 3D en Blender: el modelo puede traducir una descripcion textual de un objeto (mueble, pieza mecanica) a un script Python de `bpy` listo para ejecutar en Blender. Es adecuado porque el afinado cubre modelado procedural y scripting de Blender de forma especifica.
- Conversion de imagen a malla 3D: dado un concepto visual o una imagen de referencia, el modelo puede emitir el codigo o parametros geometricos para reconstruir una forma. Util en prototipado rapido de producto.
- Automatizacion de diseno CAD parametrico: integrado en una pipeline que recibe requerimientos de ingenieria en lenguaje natural y devuelve scripts CAD con dimensiones, reduciendo trabajo manual repetitivo.
- Asistentes de codigo para desarrolladores graficos: un chatbot local que ayuda a escribir scripts de Blender, OpenSCAD o Three.js, ejecutable en portatil con una cuantizacion IQ4_XS.
- Agentes de pipeline de generacion de assets: el soporte de tool calling permite que un agente orqueste llamadas a ejecutables de Blender o renderizadores en varios pasos para construir una escena completa.
- Prototipado 3D en entornos sin conexion: gracias al formato GGUF y a su tamano de 4,5 B, puede desplegarse en Ollama o LM Studio en estaciones de trabajo sin GPU de datacenter y sin acceso a internet, algo relevante en entornos industriales o de defensa.
- Ensenanza de programacion geometrica: como herramienta de asistencia que explica y genera codigo de formas basicas, util en cursos de graficos por computador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos del modelo afinado ni de la cuantizacion en la informacion disponible. La model card enlaza una figura de resultados tomados tal cual de `Qwen/Qwen3.5-4B`, pero no se trasladan valores numericos concretos al repositorio.

## Requisitos de hardware

- VRAM estimada en IQ4_XS: aproximadamente 2,5-3,5 GB para los pesos, mas overhead de contexto KV y buffers; el repo pesa 2,7 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; tambien en portatiles con 8 GB de VRAM usando cuantizaciones IQ4_XS.
- GPU de datacenter recomendadas para mayor throughput: A10, L4, L40S, A100 y H100.
- Despliegue mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio expone endpoints compatibles (`endpoints_compatible`) y la plantilla Jinja admite `--jinja`.
- La cuantizacion alternativa en el repo hermano (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) permite ajustar calidad frente a memoria: `Q8_0` ronda los 5 GB de pesos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/code-any-shape-4b-i1-GGUF | ~4,5 B (4.205 M segun Hub) | no disponible | imagen/video | Apache 2.0 | GGUF en Hugging Face |
| Dyfcalid/code-any-shape-4b | ~4,5 B | no disponible | imagen/video | Apache 2.0 | pesos originales en Hugging Face |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | imagen/video | Apache 2.0 (segun el linaje indicado) | Hugging Face |
| ggufvault/code-any-shape-4b-GGUF | ~4,5 B | no disponible | imagen/video | Apache 2.0 | K-quants GGUF en Hugging Face |

La comparativa se limita a variantes del mismo modelo y su ancestro, dado que no se dispone de datos de rendimiento de modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el uso en castellano no esta garantizado por el autor.
- Riesgo de alucinacion en codigo geometrico: los scripts de Blender o CAD generados pueden contener llamadas invalidar o parametros fuera de rango y deben validarse antes de ejecutarse en produccion.
- La cuantizacion IQ4_XS introduce perdida de calidad respecto a los pesos en `bf16`/`fp16` del modelo original; para tareas sensibles conviene usar Q8_0 o Q6_K.
- Es un modelo de 4,5 B: el rendimiento en razonamiento complejo y en contextos largos sera inferior al de modelos de mayor tamano; no se documenta la longitud de contexto en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen en caso de explotacion comercial intensiva.
- La ficha describe una cuantizacion comunitaria (ggufvault) no oficial: no hay garantia de mantenimiento ni soporte del autor original.
- Usar solo con la plantilla ChatML de Qwen (`<|im_start|>`, `<|im_end|>`) con `--jinja` activado para tool calling; un formato incorrecto degrada notablemente la calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/code-any-shape-4b-i1-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Repositorio hermano de K-quants: https://huggingface.co/ggufvault/code-any-shape-4b-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de afinado: https://huggingface.co/datasets/Dyfcalid/CAS-600K
- Autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
