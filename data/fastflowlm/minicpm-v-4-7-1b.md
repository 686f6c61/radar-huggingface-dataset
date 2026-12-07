# FastFlowLM/MiniCPM-V-4.7-1B

## Resumen

MiniCPM-V-4.7-1B es la variante de 1.000 millones de parametros de la familia MiniCPM-V 4.7, desarrollada por OpenBMB. Se trata de un modelo multimodal de tipo image-text-to-text (vision-lenguaje) disenado especificamente para inferencia en dispositivo (on-device), con soporte para imagenes individuales, multiples imagenes y comprension de video. El repositorio aqui descrito, publicado por FastFlowLM, no contiene los pesos originales en formato transformers, sino una conversion de los mismos al formato propietario `.q4nx` para su ejecucion sobre NPU AMD (aie_next) mediante el runtime FastFlowLM.

La relevancia de esta ficha radica en dos factores. Primero, el modelo base de OpenBMB apunta a una frontera de Pareto entre capacidad y eficiencia: en modo Instruct, la variante 1B mejora las capacidades base de MiniCPM-V 4.6 y, segun la model card, supera de forma sustancial a Qwen3.5 0.8B tanto en puntuacion global como en eficiencia de inferencia. Segundo, esta publicacion concreta demuestra la viabilidad de ejecutar un MLLM de 1B parametros en hardware de consumo con aceleracion NPU, algo poco habitual en el ecosistema.

Arquitectonicamente combina un codificador visual con compresion temprana de tokens (intra-ViT, heredada de LLaVA-UHD v4) y un LLM de 1B parametros. El contexto, los idiomas y los datos exactos de entrenamiento no estan detallados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + LLM); compresion intra-ViT temprana basada en LLaVA-UHD v4 |
| Parametros totales | 1B (variante 1B de MiniCPM-V 4.7) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0 (bloques de 32, escala fp16) en este repo; el modelo base ofrece GGUF, BNB, AWQ, GPTQ y FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.q4nx` (layout propietario de FastFlowLM, no cargable por transformers); el modelo base en safetensors/GGUF/BNB/AWQ/GPTQ |

## Arquitectura y entrenamiento

El modelo sigue el diseno de la familia MiniCPM-V: un codificador visual seguido de un LLM. La innovacion arquitectonica destacada es la compresion temprana de tokens visuales dentro del propio ViT (intra-ViT early compression, tecnica de LLaVA-UHD v4), que reduce el coste computacional en las capas posteriores del codificador. Ademas, soporta compresion mixta de tokens visuales 4x/16x, permitiendo al desarrollador ajustar el equilibrio entre detalle visual y coste de inferencia segun la tarea.

En cuanto al entrenamiento, la model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se menciona la publicacion de Self-Replay Fine-Tuning (SRFT), un metodo de ajuste fino de bajo coste orientado a extender capacidades sin provocar olvido catastrofico, util para personalizacion posterior. La conversion de este repositorio parte del checkpoint BF16 original (revision `ad9bf379feb71204c888b22923d63322452407f9`).

## Capacidades

- Comprension de imagen individual y de multiples imagenes (image-text-to-text).
- Comprension de video.
- Generacion de texto y razonamiento multimodal en modo Instruct.
- Compresion configurable de tokens visuales (4x/16x) para balancear detalle y latencia.
- Despliegue en iOS, Android y HarmonyOS, con soporte day-0 para plataformas de chips de Rockchip, Houmo, Intel, AMD y Arm.
- Compatibilidad con frameworks de inferencia SGLang, vLLM, llama.cpp y Ollama (sobre el modelo base).
- Ajuste fino mediante SWIFT y LLaMA-Factory, y soporte de SRFT.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual en movil: el modelo puede procesar capturas de pantalla o fotos en el propio dispositivo (iOS, Android, HarmonyOS) sin enviar datos a la nube, aprovechando su tamano de 1B y el soporte on-device.
- Descripcion de imagenes para accesibilidad: generar descripciones en lenguaje natural de fotos capturadas por la camara, ejecutandose en el terminal gracias a la cuantizacion Q8_0 y al runtime FastFlowLM sobre NPU.
- Analisis de documentos y formularios: extraer y resumir informacion de una o varias imagenes de documentos, con la compresion 16x para reducir coste cuando el detalle fino no es critico.
- Comprension de video en local: resumir o responder preguntas sobre clips de video en equipos de borde, apoyandose en la eficiencia del codificador visual comprimido.
- Inferencia en NPU AMD: desplegar el modelo en portatiles o mini-PC con NPU AMD (aie_next) mediante `flm pull minicpm-v-4.7:1b` o `flm pull minicpm-v-4.7-q8:1b`, sin GPU dedicada.
- Prototipado de agentes visuales: usar el modelo como componente de percepcion en pipelines de agentes que operan sobre capturas de pantalla o imagenes, con latencia baja en hardware de consumo.
- Personalizacion por dominio: ajustar el modelo base con SRFT o LLaMA-Factory para tareas verticales (por ejemplo, inspeccion visual o lectura de etiquetas) manteniendo las capacidades originales.

## Benchmarks y rendimiento

La model card incluye graficos comparativos (frontera de Pareto rendimiento-eficiencia y rendimiento global en modo Instruct) pero no proporciona cifras numericas en texto. La unica afirmacion cuantitativa es que la variante 1B "supera sustancialmente a Qwen3.5 0.8B en puntuacion global y eficiencia de inferencia".

| Benchmark | MiniCPM-V 4.7 1B | Referencia |
|---|---|---|
| Puntuacion global (Instruct) | no disponible (solo grafico) | Qwen3.5 0.8B: inferior segun la model card |
| Eficiencia de inferencia | no disponible (solo grafico) | Qwen3.5 0.8B: inferior segun la model card |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 4,4 GB en total (dos carpetas, BF16 y Q8_0). La variante Q8_0 requiere aproximadamente 1-1,5 GB para el LLM mas el vision tower en BF16; la variante BF16 requiere aproximadamente el doble. Estimaciones orientativas, no confirmadas por el autor.
- GPU/NPU recomendadas: NPU AMD (aie_next) mediante FastFlowLM; tambien plataformas de Rockchip, Houmo, Intel y Arm segun la model card del modelo base.
- Cabe en hardware de consumo: si, por diseno (on-device). No se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: FastFlowLM (`flm pull`); en el modelo base, SGLang, vLLM, llama.cpp, Ollama y transformers.
- Latencia y throughput: no disponibles en cifras; la model card solo indica ventaja de eficiencia frente a Qwen3.5 0.8B.
- Nota: los pesos de este repo no son cargables por transformers; requieren el runtime FastFlowLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B (este) | 1B | no disponible | Si (imagen, multi-imagen, video) | Apache-2.0 | HF (OpenBMB y FastFlowLM) |
| Qwen3.5 0.8B | 0.8B | no disponible | no disponible | no disponible | no disponible |
| MiniCPM-V 4.6 | no disponible | no disponible | Si | Apache-2.0 | HF (OpenBMB) |

Segun la model card, MiniCPM-V 4.7 1B supera a Qwen3.5 0.8B en puntuacion global y eficiencia. No se dispone de datos numericos para una comparacion detallada.

## Limitaciones y advertencias

- Los pesos de este repositorio estan en formato `.q4nx` y no son cargables por transformers; solo funcionan con el runtime FastFlowLM.
- La informacion sobre contexto, idiomas y datos de entrenamiento no esta disponible, lo que dificulta evaluar su idoneidad para casos con requisitos estrictos.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de OCR o lectura de documentos con imagenes de baja calidad.
- Al ser un modelo de 1B, su capacidad de razonamiento complejo y conocimiento factual es limitada frente a modelos de mayor tamano.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- No se detallan restricciones adicionales de uso comercial mas alla de la licencia Apache-2.0.
- Las cifras de rendimiento solo estan disponibles como graficos, sin valores numericos verificables.
- La fecha de creacion del repo (2026-12-07) y la ausencia de descargas/likes sugieren una publicacion muy reciente; la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/FastFlowLM/MiniCPM-V-4.7-1B
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- GitHub MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- GitHub FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Documentacion de despliegue: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md
- Guia MiniCPM-V 4.7: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_v4dot7_en.md
- API: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/api.md
- Demo: https://huggingface.co/spaces/openbmb/MiniCPM-V-4.7-Demo
- Cookbook: https://github.com/OpenSQZ/MiniCPM-V-CookBook
- Blog SRFT: https://openbmb.cn/en/blog/self-replay-fine-tuning
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
