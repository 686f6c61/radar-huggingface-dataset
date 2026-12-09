# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits (6,661 bits por peso) del modelo denso Jumping-Omni-Qwen3.8-27B-Uncensored, publicado por el usuario master-is-six. Se trata de una conversion orientada a Apple Silicon que preserva el modelo multimodal (image-text-to-text) del original, incluyendo la torre de vision, y que segun la model card mantiene el rendimiento del modelo padre: 10/10 en tool calling con JSON estricto, 93,3% en HumanEval y 0/12 en rechazos. El modelo base parte de la familia Qwen 3.5 (tag `qwen3_5`) y ha sido sometido a un proceso de abliteration y post-entrenamiento para eliminar restricciones de rechazo, de ahi la etiqueta "uncensored".

Con 27.356.728.560 parametros totales (unos 27,36 B) y un tamano de repositorio de 22,8 GB, esta pensado para ejecutarse de forma nativa en Macs con memoria unificada de 32 a 64 GB o superior. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino. La relevancia actual radica en que permite ejecutar localmente un modelo denso de 27B con capacidades de vision y tool calling en hardware de consumo Apple, sin depender de servicios en la nube.

La model card lo posiciona como "Tier S" dentro de su categoria de 27B y lo describe como un modelo "todo terreno" para Mac, con soporte directo en LM Studio y en `mlx_vlm` para entrada de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), familia Qwen 3.5 |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card recomienda 8K-16K en Mac de 32 GB y 32K-64K en Mac de 64 GB+ |
| Tipos de cuantizacion | MLX 6-bit (6,661 bpw); el ecosistema del modelo base ofrece GGUF (IQ3_M a Q8_0), MLX 4-bit, W4A16-INT4 y FP8 block-128 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 27,36 B de parametros con capacidad multimodal de entrada (image-text-to-text), lo que implica la presencia de una torre de vision que, segun la model card, se preserva al 100% en esta conversion MLX. El modelo base pertenece a la familia Qwen 3.5 y ha sido post-entrenado y abliterado por el autor para reducir los rechazos (0/12 en la evaluacion citada). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO especificas.

La innovacion tecnica principal de esta ficha concreta es la cuantizacion MLX a 6,661 bits por peso, que la model card describe como "casi sin perdida" y que ha sido verificada con `mlx_vlm`. El modelo padre ofrece variantes en multiples formatos (GGUF con imatrix, MLX 4-bit, W4A16, FP8 y BF16), lo que sugiere un pipeline de publicacion orientado a distintos entornos de despliegue.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en ingles y chino.
- Generacion de codigo, con 93,3% en HumanEval segun la model card del modelo padre.
- Tool calling / function calling con salida JSON estricta (10/10 en la evaluacion citada).
- Capacidades multimodales de vision: entrada de imagenes y descripcion o analisis de las mismas (pipeline image-text-to-text).
- Modo "uncensored" / abliterated: el modelo ha sido post-entrenado para minimizar rechazos.
- Integracion con LM Studio y con `mlx_vlm` para inferencia multimodal en Apple Silicon.
- Soporte de agentes y razonamiento multi-paso a traves de tool calling (segun las etiquetas del repositorio).

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y revisar codigo en un flujo de trabajo offline, aprovechando su 93,3% en HumanEval y su soporte de tool calling para integrarse con editores o terminales.
- Automatizacion de agentes con function calling: gracias a su salida JSON estricta (10/10), puede orquestar llamadas a APIs y herramientas en pipelines de agentes multi-paso ejecutados en local.
- Analisis de imagenes en escritorio: al conservar la torre de vision, permite describir capturas, diagramas o documentos escaneados mediante `mlx_vlm` o LM Studio sin enviar datos a la nube.
- Prototipado de producto en Apple Silicon: desarrolladores que necesitan un modelo de 27B denso con vision y tool calling pueden validar flujos completos en un Mac de 32-64 GB antes de desplegar en servidores.
- Procesamiento de documentacion tecnica bilingue (ingles-chino): util para equipos que trabajan con documentacion en ambos idiomas.
- Generacion de contenido sin filtros editoriales: el caracter abliterated lo hace adecuado para entornos de investigacion o creacion donde se requiere baja tasa de rechazo, siempre con las cautelas legales correspondientes.
- Inferencia privada y sensible: al ejecutarse localmente, permite tratar datos confidenciales (codigo propietario, imagenes internas) sin salir del dispositivo.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del modelo padre y se citan sin verificacion independiente:

| Benchmark | Resultado |
|---|---|
| Tool calling (JSON estricto) | 10/10 |
| HumanEval | 93,3% |
| Tasa de rechazo | 0/12 |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni de benchmarks multimodales para esta variante MLX 6-bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21,21 GiB en disco para los pesos MLX 6-bit; se recomienda Mac con 32 GB de memoria unificada como minimo y 64 GB o mas para contexto largo.
- Contexto recomendado: 8K-16K en Mac de 32 GB; 32K-64K en Mac Studio de 64 GB o superior.
- GPU recomendadas: Apple Silicon (serie M). No esta pensado para GPUs NVIDIA; para esas plataformas el autor publica variantes W4A16 (19,18 GiB, cabe en 24 GB con margen de KV) y FP8 block-128 (~28,8 GiB, para RTX 5090/4090/H100).
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada; no en GPUs de consumo con VRAM dedicada de 24 GB en este formato MLX.
- Opciones de despliegue: `mlx_lm.server`, `mlx_vlm` (para vision), LM Studio (motor MLX). Para otras plataformas, las variantes GGUF del modelo padre permiten llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit | 27,36 B (denso) | No disponible (recomendado 8K-64K) | Si | Apache 2.0 | MLX safetensors |
| Jumping-Omni-Qwen3.8-27B-Uncensored (BF16) | 27,36 B (denso) | No disponible | Si | Apache 2.0 | Safetensors BF16 |
| Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit | 27,36 B (denso) | No disponible | Si | Apache 2.0 | MLX safetensors |
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27,36 B (denso) | No disponible | Si | Apache 2.0 | GGUF |

Las alternativas de la misma categoria (modelos densos de ~27B con vision) no se detallan en la informacion proporcionada; los unicos comparables documentados son las otras variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- El proceso de abliteration y post-entrenamiento "uncensored" reduce los rechazos, lo que puede aumentar la probabilidad de generar contenido inapropiado, ofensivo o inseguro; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y podria ser inferior.
- La longitud de contexto maxima no se especifica; las recomendaciones de la model card (8K-16K o 32K-64K) son orientativas segun la memoria disponible.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede implicar obligaciones adicionales segun la jurisdiccion y el caso de uso.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de los benchmarks declarados.
- La inferencia multimodal por CLI requiere `mlx_vlm`; `mlx_lm.server` es solo texto.
- El formato MLX limita el despliegue a Apple Silicon; para otras plataformas es necesario usar las variantes GGUF, W4A16 o FP8 del modelo padre.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Variante FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Checksums: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit/blob/main/SHA256SUMS.txt
- Manifiesto del modelo: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit/blob/main/MODEL_MANIFEST.json
