# cody-li/gemma4-12b-atc-finetune-32-64-v3-merged-16bit

## Resumen

`cody-li/gemma4-12b-atc-finetune-32-64-v3-merged-16bit` es un ajuste fino (finetune) del modelo `unsloth/gemma-4-12B-it`, publicado en Hugging Face por el usuario cody-li. Se trata de un modelo multimodal de tipo image-text-to-text (procesa imagenes y texto y genera texto) con 11.959.730.224 parametros en pesos completos, distribuido en formato safetensors de 16 bits y con un tamano de repositorio de 24,0 GB.

El modelo ha sido entrenado con Unsloth y la libreria TRL de Hugging Face, lo que segun la model card acelera el entrenamiento aproximadamente 2 veces. La nomenclatura del repositorio ("atc-finetune-32-64-v3-merged-16bit") sugiere un ajuste fino orientado a una tarea concreta de control de trafico aereo (ATC), fusionado a precision de 16 bits, aunque la model card no detalla el dataset ni el procedimiento de entrenamiento.

Su relevancia es limitada: se trata de un modelo derivado de un modelo base de terceros, con cero descargas y cero likes en el momento de la consulta, y sin documentacion tecnica publicada mas alla de la plantilla estandar de Unsloth. Resulta util como ejemplo de pipeline de finetuning multimodal con Unsloth, pero no como modelo de referencia para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (familia Gemma 4, multimodal image-text-to-text) |
| Parametros totales | 11.959.730.224 (~12 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits; compatible con cuantizacion posterior via transformers/llama.cpp) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `unsloth/gemma-4-12B-it` |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 24,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma4_unified` del modelo base `unsloth/gemma-4-12B-it`, una arquitectura transformer multimodal de la familia Gemma 4 que acepta entradas de imagen y texto y produce salida de texto. El numero de parametros totales registrado en los metadatos del Hub es de 11.959.730.224, coherente con la denominacion "12B" del nombre del repositorio.

El entrenamiento se realizo con Unsloth y TRL, segun indica la model card, con una aceleracion declarada de aproximadamente 2 veces respecto al entrenamiento estandar. El sufijo "merged-16bit" indica que los adaptadores del ajuste fino se fusionaron en los pesos base y se exportaron en precision de 16 bits. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF/DPO ni los hiperparametros utilizados. El nombre del repositorio sugiere un ajuste orientado a control de trafico aereo (ATC) con configuraciones "32-64" y version "v3", pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de formato conversacional (tag `conversational`).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`): el modelo puede recibir imagenes junto con instrucciones textuales.
- Compatibilidad con `text-generation-inference` (TGI) y con la libreria `transformers`.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Capacidad de razonamiento, codigo y matematicas: no documentada especificamente en la informacion disponible; se asume la del modelo base, sin datos verificables.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del Hub.

## Casos de uso

- Clasificacion y descripcion de imagenes en ingles: el modelo puede recibir una imagen y una instruccion textual y devolver una descripcion o etiqueta, aprovechando su pipeline image-text-to-text.
- Prototipado de asistentes multimodales: al estar basado en Gemma 4 y ser compatible con TGI y transformers, sirve para validar flujos de conversacion con imagenes antes de pasar a un modelo mayor.
- Experimentacion con finetuning multimodal: el repositorio documenta un pipeline completo de ajuste fino con Unsloth y TRL y fusion de pesos en 16 bits, util como referencia reproducible para equipos que quieran adaptar Gemma 4 a un dominio concreto.
- Evaluacion de dominios especializados: el nombre del repositorio sugiere un ajuste para control de trafico aereo; puede emplearse como punto de partida para tareas de interpretacion de imagenes y texto en ese dominio, siempre que se valide con datos propios.
- Generacion de texto en ingles en entornos de investigacion: con 12 B de parametros y licencia Apache 2.0, es adecuado para experimentos academicos sin restricciones comerciales.
- Integracion en pipelines de inferencia con TGI: la compatibilidad declarada con text-generation-inference permite desplegarlo detras de una API compatible con OpenAI para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 24 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 32 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia en 16 bits.
- En GPU de consumo: no cabe en 16 bits en una RTX 4090 (24 GB) sin cuantizacion; con cuantizacion a 8 bits o 4 bits (por ejemplo, via llama.cpp o bitsandbytes) podria caber en una RTX 4090 o RTX 3090, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y, previsiblemente, `vLLM` y `llama.cpp` tras conversion a GGUF; la model card solo menciona transformers, TGI y Unsloth.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cody-li/gemma4-12b-atc-finetune-32-64-v3-merged-16bit` | ~12 B | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face (0 descargas) |
| `unsloth/gemma-4-12B-it` (modelo base) | ~12 B | no disponible | Si | Apache 2.0 | Hugging Face |
| Gemma 4 12B instruct (familia oficial) | ~12 B | no disponible | Si | Apache 2.0 | Hugging Face / Google |

El modelo se diferencia del base unicamente por el ajuste fino y la fusion a 16 bits; no hay datos publicados que permitan comparar rendimiento con el modelo base ni con otras alternativas.

## Limitaciones y advertencias

- Modelo derivado sin documentacion tecnica: no se especifican dataset, hiperparametros ni evaluacion, por lo que su calidad frente al modelo base es desconocida.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; al no haber benchmarks publicados, no puede acotarse.
- Idioma: solo ingles segun el campo `language` del Hub; el rendimiento en castellano no esta documentado.
- Sesgos conocidos: no disponibles; se heredan los del modelo base Gemma 4, no documentados en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones de la licencia del modelo base y de los datos de entrenamiento del finetune.
- Uso en produccion: con 0 descargas y 0 likes y sin evaluacion publicada, no se recomienda su despliegue en produccion sin una validacion exhaustiva previa.
- El nombre del repositorio sugiere un dominio muy especifico (ATC); su comportamiento fuera de ese dominio no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-12b-atc-finetune-32-64-v3-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-12B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
