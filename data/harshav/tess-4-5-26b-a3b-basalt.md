# harshav/Tess-4.5-26B-A3B-Basalt

## Resumen

Tess 4.5 26B A3B for Basalt es una conversion no oficial del checkpoint Tess 4.5 26B A3B de Continuity Research (migtissera), que a su vez es un fine-tune del modelo Inkling 2 Mini de Thinking Machines Lab. El modelo original es un transformer de arquitectura Mixture of Experts (MoE) con 26B parametros totales y 3B parametros activos, y esta empaquetado en este repositorio para el runtime Basalt.

La relevancia de esta release es que redistribuye el checkpoint en un formato optimizado para GPU Blackwell, combinando cuantizacion NVFP4 y MXFP8 en los expertos enrutados, manteniendo las proyecciones de atencion de texto en BF16. El paquete pesa 20.210.354.275 bytes e incluye el projector de vision, tokenizer y chat template, lo que permite inferencia multimodal de imagen y texto.

El modelo esta etiquetado para ingles, con licencia Apache 2.0. Se trata de un artefacto de archivo no verificado: el autor no ha publicado resultados de calidad ni de velocidad de inferencia para esta conversion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con proyector de vision |
| Parametros totales | 26B (segun el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-19), MXFP8 (expertos enrutados, capas 20-23), BF16 (proyecciones de atencion de texto y drafter DSpark), F32 (drafter DSpark) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario de Basalt (`.basalt`), 20.210.354.275 bytes; incluye `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 26B parametros totales y 3B activos, segun la nomenclatura del checkpoint. La release de Basalt preserva las proyecciones de atencion de texto en BF16 y cuantiza los expertos enrutados de forma mixta: NVFP4 para las capas 0 a 19 y MXFP8 para las capas 20 a 23. El paquete incluye un drafter DSpark embebido (en BF16 y F32, procedente de `mtp.safetensors`), lo que sugiere soporte de decodificacion especulativa o multi-token prediction en el runtime Basalt.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo original es un fine-tune de Inkling 2 Mini, pero la model card de esta conversion no documenta el proceso de entrenamiento. La conversion se realizo con `tools/convert/convert.py --checkpoint DIR --inkling2-bf16-attn --out FILE`, y se indica que la revision exacta del conversor no esta disponible.

## Capacidades

- Generacion de texto en ingles.
- Inferencia multimodal imagen-texto (pipeline `image-text-to-text`), con proyector de vision incluido en el paquete.
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Decodificacion especulativa o multi-token prediction: el paquete incluye un drafter DSpark, pero no se documenta su uso ni su rendimiento.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Procesamiento de documentos con imagenes: el modelo acepta entrada de imagen y texto, por lo que puede usarse para extraer informacion de capturas, formularios o diagramas y generar resumenes en ingles.
- Generacion de descripciones y alt-text: para pipelines de accesibilidad que necesitan describir imagenes automaticamente con un modelo de 3B parametros activos, adecuado para despliegue con requisitos moderados de VRAM.
- Clasificacion y moderacion de contenido visual: combinando texto e imagen en una sola pasada para etiquetar o filtrar contenido en ingles.
- Asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada y debe validarse antes de produccion.
- Prototipado en GPU Blackwell: al estar empaquetado en NVFP4 y MXFP8 para Basalt, sirve para evaluar el runtime y la cuantizacion en hardware Blackwell antes de adoptar el modelo en produccion.
- Investigacion sobre cuantizacion mixta: el paquete permite comparar el comportamiento de NVFP4 en capas tempranas frente a MXFP8 en capas tardias, manteniendo atencion en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad frente a una referencia Tess equivalente esta "unverified" y que la velocidad de inferencia en una GPU concreta tambien esta "unverified".

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 20.210.354.275 bytes (aproximadamente 20,2 GB), por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas overhead de runtime y cache KV. No se documenta la VRAM exacta de inferencia.
- GPU recomendadas: el autor indica que se requiere una build de Basalt para Blackwell con soporte de `inkling2` y atencion en BF16, lo que apunta a GPU NVIDIA Blackwell (por ejemplo, B200 o RTX 50 series). No se confirman modelos concretos.
- Cabe en consumer GPU: no confirmado. El tamano del paquete (20,2 GB) supera la VRAM de muchas GPU consumer, aunque podria caber en modelos con 24 GB o mas si el overhead lo permite; no hay datos verificados.
- Opciones de despliegue: runtime Basalt (https://github.com/jesdga95/basalt). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; marcados como no verificados en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tess 4.5 26B A3B for Basalt (esta release) | 26B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, formato Basalt |
| Tess 4.5 26B A3B (migtissera) | 26B totales / 3B activos | no disponible | no disponible en la informacion | Hugging Face, checkpoint original |
| Inkling 2 Mini (Thinking Machines Lab) | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Conversion no oficial: el autor original del modelo y del entrenamiento es Continuity Research; esta release solo reempaqueta el checkpoint.
- Calidad no verificada: no hay evaluacion que demuestre que la conversion NVFP4/MXFP8 mantenga el rendimiento del modelo original.
- Velocidad no verificada: no se ha medido latencia ni throughput en ninguna GPU concreta.
- Revision del conversor no disponible: no se puede reproducir exactamente la conversion, aunque se incluye el SHA-256 de la configuracion fuente.
- Dependencia de hardware: requiere una build de Basalt para Blackwell con soporte de `inkling2` y atencion BF16; no funciona en runtimes convencionales sin conversion adicional.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Contexto desconocido: la longitud de contexto no esta disponible, lo que limita la planificacion de casos de uso con documentos largos.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base y el fine-tune tienen autores distintos y conviene revisar sus terminos originales.

## Enlaces

- Hugging Face: https://huggingface.co/harshav/Tess-4.5-26B-A3B-Basalt
- Modelo base (Tess 4.5 26B A3B): https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Modelo original (Inkling 2 Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Basalt: https://github.com/jesdga95/basalt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
