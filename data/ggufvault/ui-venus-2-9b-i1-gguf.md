# ggufvault/UI-Venus-2-9B-i1-GGUF

## Resumen

UI-Venus-2-9B es un modelo multimodal de tipo image-text-to-text desarrollado por inclusionAI y orientado a tareas de agente sobre interfaces graficas (GUI agent), es decir, interpretar capturas de pantalla y decidir acciones sobre entornos moviles, navegador y escritorio. Deriva de forma directa de la familia Qwen3.5 (tag `qwen3_5`) y se distribuye bajo la arquitectura `Qwen3_5ForConditionalGeneration`.

El repositorio analizado, `ggufvault/UI-Venus-2-9B-i1-GGUF`, no contiene el modelo original sino una cuantizacion GGUF en formato `IQ4_XS` generada con llama.cpp por el usuario ggufvault mediante calibracion con iMatrix. Su interes practico es que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de centro de datos.

El modelo declara 8.953.803.264 parametros en los metadatos del Hub (etiqueta de 9B, incoherente con el badge "1M" de la model card, que se considera un error de plantilla). El repo ocupa 6,1 GB y esta licenciado como "other", dato importante dado que las condiciones concretas no se explicitan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyeccion de vision a texto) |
| Parametros totales | 8.953.803.264 (metadatos del Hub); la model card indica "1M", valor inconsistente |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0; los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors dentro de inclusionAI/UI-Venus-2-9B |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForConditionalGeneration`, una variante multimodal de la familia Qwen3.5 en la que las imagenes y los videos se procesan mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) insertados en el flujo del prompt, segun se desprende de la plantilla Jinja2 embebida en el GGUF. La plantilla admite contenido mixto texto-imagen-video por mensaje y usa el formato de chat ChatML de Qwen con soporte de "thinking-ready" y de bloques `<tool_call>` para invocacion de herramientas.

No hay informacion publicada en este repositorio sobre la composicion del dataset de entrenamiento, el numero de tokens de preentrenamiento ni si hubo fases de RLHF o DPO. Lo unico documentado es el proceso de cuantizacion: calibracion con el corpus `bartowski_v6` (mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), orientada a cubrir chat multiturno, function calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML.
- Comprension de imagenes (capturas de pantalla, elementos de interfaz) y contenido de video, segun la plantilla multimodal embebida.
- Razonamiento de agente sobre GUI: interpretacion de pantallas y planificacion de acciones, segun los tags `gui`, `agent` y la documentacion del modelo base.
- Tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON.
- Modo "thinking" habilitado por la plantilla de chat (etiquetas think de Qwen).
- Generacion de codigo y resolucion de problemas matematicos elementales, segun el corpus de calibracion empleado.
- Capacidades multilingues: no disponible (no se declara cobertura de idiomas).

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo puede recibir una captura de pantalla de la aplicacion y devolver la accion siguiente (clic, scroll, escritura) para pilotar un agente de escritorio o navegador.
- Agente de automatizacion movil: interpretacion de pantallas de Android para completar tareas repetitivas de navegacion entre menus.
- Asistente de soporte con capturas: el usuario envia una imagen de su pantalla y el modelo diagnostica el problema y propone la secuencia de pasos, con function calling para consultar sistemas internos.
- Generacion y validacion de scripts de automatizacion web: dado un flujo y una captura, produce el selector o la secuencia de acciones correspondiente.
- Extraccion estructurada de informacion desde capturas de paneles y formularios, usando el formato de salida JSON via tool calling.
- Despliegue local en estaciones de trabajo sin GPU dedicada: la cuantizacion IQ4_XS de ~6 GB permite ejecutar el modelo en llama.cpp o Ollama con VRAM reducida.
- Prototipado de evaluacion de agentes GUI: al ser un GGUF compacto, sirve como referencia reproducible en pipelines de investigacion (formato LM Studio, Jan, Open WebUI).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El repositorio remite a dos imagenes del modelo base (`assets/performance_overview.png` y `assets/system_overview.png`) en `inclusionAI/UI-Venus-2-9B`, sin cifras transcritas en texto.

## Requisitos de hardware

- Tamano del repositorio: 6,1 GB, correspondiente a los ficheros GGUF en IQ4_XS con tensores de salida y embeddings en Q8_0.
- VRAM estimada: aproximadamente 7-8 GB para el fichero cuantizado con contexto moderado y overhead de KV cache; el repositorio no publica cifras de contexto.
- GPU recomendadas: gama consumer con 8-12 GB (RTX 3060 Ti, RTX 3080, RTX 4070, RTX 4090) para la variante IQ4_XS; en servidores, A100 o H100 sin restricciones. No se recomienda ejecutar el modelo base en safetensors completo en GPU consumer de 8 GB.
- Cabe en consumer GPU: si, en la variante cuantizada IQ4_XS de ~6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); tambien soporte de `--jinja` en llama.cpp para aplicar la plantilla de chat.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UI-Venus-2-9B (base, inclusionAI) | 8.953.803.264 | no disponible | safetensors / original | other | Hugging Face |
| ggufvault/UI-Venus-2-9B-i1-GGUF (este repo) | 8.953.803.264 | no disponible | GGUF IQ4_XS | other | Hugging Face |
| ggufvault/UI-Venus-2-9B-GGUF | 8.953.803.264 | no disponible | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | other | Hugging Face |

No se han encontrado en la informacion disponible modelos comparables de agentes GUI con cifras de rendimiento verificables.

## Limitaciones y advertencias

- La licencia es "other" y las condiciones concretas no se explicitan en el repositorio; conviene revisar la licencia del modelo base `inclusionAI/UI-Venus-2-9B` antes de uso comercial.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo original; los resultados pueden degradarse en tareas de lectura de texto pequeno en capturas o en razonamiento de varios pasos.
- La cuantizacion puede verse afectada por la naturaleza multimodal: los tensores de vision y proyecciones pueden ver afectados por la cuantizacion, aunque el repo reporta proteccion en salida y embeddings.
- Riesgo de alucinacion en la identificacion de elementos de interfaz cuando la captura no contiene descripcion textual suficiente.
- La model card no documenta sesgos, idiomas soportados ni limitaciones de contexto; estos datos deben considerarse desconocidos.
- El repositorio tiene 0 descargas y 0 likes en la fecha consultada; no hay evidencia comunitaria de calidad o estabilidad.
- La model card contiene un conflicto de parametros (badge "1M" frente a 8.953.803.264 en los metadatos del Hub), lo que indica que la documentacion del repositorio no ha sido revisada exhaustivamente.
- El repositorio se ha actualizado muy poco despues de su creacion (27 de diciembre de 2026), por lo que puede sufrir cambios futuros.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/ggufvault/UI-Venus-2-9B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-2-9B
- Variante K-quants: https://huggingface.co/ggufvault/UI-Venus-2-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Linaje Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
