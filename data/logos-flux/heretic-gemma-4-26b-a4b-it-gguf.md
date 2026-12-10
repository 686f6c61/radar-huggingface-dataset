# logos-flux/heretic-gemma-4-26B-A4B-it-GGUF

## Resumen

heretic-gemma-4-26B-A4B-it-GGUF es la cuantizacion en formato GGUF de heretic-gemma-4-26B-A4B-it, un modelo derivado de google/gemma-4-26B-A4B-it al que se le ha aplicado la tecnica de abliteration mediante la herramienta Heretic. El autor de la cuantizacion y del modelo base es logos-flux. El objetivo del modelo es reducir el comportamiento de rechazo (refusal) del Gemma 4 original: segun la model card, pasa de 100/100 rechazos en el modelo original a 28/100 en esta variante, con una divergencia KL de 0,0924 respecto al original.

El modelo conserva la arquitectura y capacidades del Gemma 4 de Google, incluyendo entrada de imagen (pipeline image-text-to-text), pero con las capas de seguridad alineadas relajadas de forma deliberada. Esta cuantizacion GGUF esta pensada para ejecucion local con llama.cpp, con varios niveles de cuantizacion que van de 16,8 GB (Q4_K_M) a 12,4 GB (IQ3_M), mas un proyector de vision F16 de 1,2 GB necesario para entrada de imagen.

El modelo tiene 25.233.142.046 parametros totales segun los safetensors del modelo base, y la nomenclatura A4B sugiere una arquitectura con aproximadamente 4.000 millones de parametros activos, aunque este dato no se confirma de forma explicita en la informacion disponible. La licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (arquitectura gemma4 en llama.cpp); nomenclatura A4B sugiere componente MoE con ~4B parametros activos (no confirmado explicitamente) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (16,8 GB), IQ4_XS (13,9 GB), Q3_K_M (13,3 GB), IQ3_M (12,4 GB); proyector de vision F16 (1,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien existe BF16 safetensors y NVFP4 para vLLM en repos separados |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, un modelo multimodal (texto e imagen) de Google con 25.233.142.046 parametros totales. La nomenclatura A4B apunta a una arquitectura con mezcla de expertos (MoE) de aproximadamente 4.000 millones de parametros activos, aunque la informacion proporcionada no detalla la composicion exacta de la arquitectura ni los datos de entrenamiento originales (numero de tokens, composicion del dataset, fases de RLHF/DPO), que se remiten a la model card de Gemma 4.

Sobre esa base, logos-flux aplico abliteration con la herramienta Heretic, una tecnica que modifica los pesos para reducir la tendencia del modelo a rechazar peticiones, minimizando el dano colateral medido como divergencia KL respecto al modelo original. El resultado reportado es de 28 rechazos de cada 100 frente a 100 de cada 100 del original, con KL de 0,0924. La cuantizacion GGUF se genero con llama.cpp commit 04a0341 (2026-12-06): conversion a BF16 con convert_hf_to_gguf.py y posterior llama-quantize. El Q4_K_M se genero sin importance matrix; IQ4_XS, Q3_K_M e IQ3_M usan una imatrix calculada sobre el modelo Q8_0 con 120 fragmentos de 512 tokens del dataset de calibracion de bartowski. Algunos tensores usan el tipo de cuantizacion de reserva que elige llama.cpp (60 de 658 en el Q4_K_M).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Gemma 4.
- Entrada de imagen (image-text-to-text): requiere cargar el proyector de vision mmproj F16 de 1,2 GB.
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base, sin datos especificos en la informacion disponible.
- Respuestas a peticiones que el modelo original rechaza: el comportamiento de rechazo se ha reducido deliberadamente a 28/100.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, presumiblemente heredado del modelo base instruct.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Integracion con ComfyUI mediante el nodo Gemma4 Describe para generar prompts, captions, tags e instrucciones de edicion a partir de imagenes o texto.

## Casos de uso

- Generacion de prompts para modelos de imagen y video en ComfyUI: el nodo Gemma4 Describe usa este modelo para convertir una imagen, un prompt escrito o ambos en un prompt optimizado para modelos como Krea 2, MiniMax H3 o LTX-2.5, con presets editables.
- Etiquetado y captioning de datasets de entrenamiento: el modelo puede generar captions y tags para imagenes, util para preparar datasets de LoRA o fine-tuning de modelos de difusion.
- Descripcion de imagenes en pipelines locales: con llama-mtmd-cli y el proyector de vision se puede describir una imagen en hardware de consumo, sin depender de APIs externas.
- Asistente conversacional local sin filtros de rechazo: para prototipos de investigacion donde se necesita que el modelo responda a peticiones que el Gemma 4 original rechaza, con la responsabilidad de uso en el operador.
- Investigacion sobre alineacion y abliteration: sirve como referencia practica para estudiar el efecto de la abliteration (28/100 rechazos, KL 0,0924) frente al modelo original en tareas controladas.
- Instrucciones de edicion de imagen: el nodo permite generar instrucciones de edicion a partir de una imagen y un prompt, integrable en flujos de trabajo de edicion asistida.
- Despliegue en estaciones de trabajo con GPU de 16-24 GB: las cuantizaciones IQ3_M y Q3_K_M caben en tarjetas de 16 GB para texto, con margen para contexto y proyector de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que ninguna cuantizacion se ha comparado con el modelo BF16 ni entre si, y que solo se verifico cada archivo con un prompt de texto e imagen en llama-mtmd-cli sobre CPU. El unico dato de rendimiento reportado es la tasa de rechazo (28/100 frente a 100/100 del original) y la divergencia KL de 0,0924.

## Requisitos de hardware

- VRAM estimada: el uso de memoria es el tamano del archivo mas la cache de contexto, mas 1,2 GB si se carga el proyector de vision.
- Q4_K_M (16,8 GB): para tarjetas de 24 GB, o 16 GB con parte del modelo en CPU.
- IQ4_XS (13,9 GB): cabe en una tarjeta de 16 GB para texto; ajustado con el proyector de vision cargado.
- Q3_K_M (13,3 GB): para tarjetas de 16 GB.
- IQ3_M (12,4 GB): la mas pequena; deja mas espacio para contexto y proyector de vision en 16 GB.
- GPU recomendadas: no se especifican modelos concretos; las notas de encaje son estimaciones por tamano de archivo, no mediciones en tarjeta de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB y 24 GB segun la cuantizacion.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli) con una build que soporte la arquitectura gemma4; requiere --jinja. No se ha probado en Ollama ni LM Studio. Existe una variante NVFP4 para vLLM en repositorio separado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada de imagen | Licencia | Notas |
|---|---|---|---|---|---|
| heretic-gemma-4-26B-A4B-it-GGUF | 25,2B totales | no disponible | Si (con mmproj) | Apache 2.0 | Abliterated; 28/100 rechazos; cuantizaciones GGUF de 12,4 a 16,8 GB |
| google/gemma-4-26B-A4B-it | 25,2B totales | no disponible | Si | Apache 2.0 (segun modelo base) | Modelo original; 100/100 rechazos; sin abliteration |
| heretic-gemma-4-26B-A4B-it (BF16) | 25,2B totales | no disponible | Si | Apache 2.0 | Mismo modelo en safetensors BF16, sin cuantizar |
| heretic-gemma-4-26B-A4B-it-NVFP4 | 25,2B totales | no disponible | Si | Apache 2.0 | Misma variante en NVFP4 para vLLM |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El comportamiento de seguridad del modelo original se ha reducido a proposito: responde a muchas peticiones que el original rechaza y sus respuestas no se verifican en cuanto a precision o seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones de precision; el autor indica que las respuestas no estan comprobadas.
- La abliteration puede degradar capacidades del modelo base; la model card no reporta benchmarks que lo cuantifiquen.
- Las notas de encaje en memoria son estimaciones por tamano de archivo, no mediciones reales en tarjeta de 16 GB.
- Ninguna cuantizacion se ha comparado con el modelo BF16 ni entre si; solo se verifico un prompt de texto e imagen en CPU.
- No probado en Ollama ni LM Studio.
- Requiere una build de llama.cpp reciente que soporte la arquitectura gemma4.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el operador es responsable del uso y del contenido generado.
- El Q4_K_M se genero sin importance matrix, lo que puede afectar la calidad frente a cuantizaciones con imatrix.

## Enlaces

- Repositorio GGUF: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it-GGUF
- Modelo base BF16 safetensors: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it
- Variante NVFP4 para vLLM: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it-NVFP4
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Nodo ComfyUI Gemma4 Describe: https://github.com/Logos-Flux/comfyui-gemma4-describe
- Dataset de calibracion de bartowski: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
