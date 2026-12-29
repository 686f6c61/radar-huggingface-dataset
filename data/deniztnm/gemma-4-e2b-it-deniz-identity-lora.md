# deniztnm/gemma-4-E2B-it-deniz-identity-lora

## Resumen

`deniztnm/gemma-4-E2B-it-deniz-identity-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `unsloth/gemma-4-E2B-it`, una variante de Gemma 4 del proyecto Unsloth. Su proposito es muy concreto: hacer que el modelo se presente como "Deniz" cuando se le pregunta por su identidad en turco. No es un modelo autonomo, sino un delta de pesos de 0,1 GB que debe cargarse junto al modelo base.

El adaptador se entrena con Unsloth SFT sobre un dataset propio de identidad en turco (`deniztnm/deniz-identity-tr`, 308 filas repetidas dos veces) mezclado con 1.000 filas de `mlabonne/FineTome-100k`, para un total de 1.302 ejemplos tras el procesado. El entrenamiento se realizo en una unica Tesla T4 en unos 14 minutos, con LoRA de rango 8 y cuantizacion 4-bit del modelo base.

Es relevante como ejemplo de personalizacion ligera de identidad en un modelo multilingue: demuestra que con un dataset muy pequeno y hardware consumer (T4) se puede sobreescribir la auto-presentacion del modelo, aunque con el riesgo evidente de sobreajuste a la pregunta de identidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 E2B; modulos de atencion y MLP del bloque de lenguaje, capas de vision congeladas |
| Parametros totales | No disponible (adaptador LoRA; rango r = 8, alpha = 8) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenado en 4-bit; el adaptador se distribuye en safetensors (precision no especificada) |
| Idiomas soportados | Turco (tr) como idioma declarado; el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-4-E2B-it`, un modelo de la familia Gemma 4 en variante E2B (tamano efectivo de 2B, segun la nomenclatura del modelo base). El LoRA se inserta en los modulos de atencion y MLP del bloque de lenguaje, con rango r = 8, alpha = 8 y dropout 0; las capas de vision quedan congeladas.

El entrenamiento usa Unsloth SFT con perdida calculada unicamente sobre las respuestas del asistente (`train_on_responses_only`) y el modelo base cargado en 4-bit. El dataset combina `deniztnm/deniz-identity-tr` (308 filas repetidas dos veces) con 1.000 filas de `mlabonne/FineTome-100k`, barajado, resultando en 1.302 ejemplos. Se ejecuta 1 epoca, 326 pasos, batch size 1 con acumulacion de gradiente 4, learning rate 2e-4 con schedule lineal y AdamW 8-bit, todo en una Tesla T4 durante aproximadamente 14 minutos.

## Capacidades

- Generacion de texto en turco con auto-presentacion como "Deniz" ante preguntas de identidad ("Senin adin ne?" -> "Benim adim Deniz. Ben bir yapay zeka modeliyim.").
- Hereda las capacidades del modelo base Gemma 4 E2B-it (razonamiento, codigo, multilingue), aunque el adaptador solo modifica el comportamiento de identidad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base).
- Capacidades multilingues: el adaptador declara solo turco; el modelo base es multilingue.
- Capacidades especiales (vision, audio, modo think): el entrenamiento congela las capas de vision del modelo base; no se documentan capacidades adicionales en la model card.

## Casos de uso

- Asistente conversacional con identidad de marca: el adaptador permite que un asistente turco se presente consistentemente como "Deniz", util para demos o prototipos de producto donde se necesita una personalidad con nombre propio.
- Prototipado rapido de personajes: con 14 minutos de entrenamiento en una T4 y un dataset de 308 filas, sirve como plantilla para crear identidades personalizadas en otros modelos Gemma.
- Evaluacion de sobreajuste en LoRA: caso de estudio para medir hasta que punto un adaptador de rango 8 sobreescribe el comportamiento base y cuando se aplica en exceso.
- Fine-tuning educativo: ejemplo reproducible de Unsloth SFT con `train_on_responses_only` y cuantizacion 4-bit para quienes aprenden personalizacion de LLM.
- Integracion en pipelines de atencion al cliente en turco: como capa de personalizacion sobre el modelo base, siempre que se valide que las respuestas no relacionadas con la identidad siguen siendo correctas.
- Experimentos de investigacion sobre identidad y alineacion: permite estudiar como un modelo pequeno responde a preguntas de auto-conocimiento tras un ajuste minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo con el modelo base en 4-bit en una Tesla T4 (16 GB).
- GPU recomendadas: Tesla T4 (usada en el entrenamiento); el modelo base E2B en 4-bit es compatible con GPUs consumer de gama media.
- Cabe en consumer GPU: si, segun el entrenamiento en T4; no se detallan otras GPUs.
- Opciones de despliegue: carga mediante `unsloth.FastModel.from_pretrained(..., load_in_4bit=True)`; el adaptador es PEFT, por lo que tambien puede cargarse con la libreria `peft` sobre el modelo base. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deniztnm/gemma-4-E2B-it-deniz-identity-lora | Adaptador LoRA (r=8) sobre E2B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/gemma-4-E2B-it (modelo base) | E2B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Adaptadores de identidad similares | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- El dataset de identidad es muy pequeno (308 filas) y cubre solo preguntas sobre el nombre; el modelo puede aplicar la respuesta de identidad en contextos no relacionados.
- Riesgo de sobreajuste: la model card advierte explicitamente de probar prompts no relacionados antes de usar el adaptador en produccion.
- El adaptador solo declara turco como idioma; el comportamiento en otros idiomas no esta documentado.
- Requiere el modelo base `unsloth/gemma-4-E2B-it`; no es un modelo autonomo y su licencia efectiva depende tambien de la del base.
- Licencia Apache 2.0 declarada para el adaptador; verificar compatibilidad con la licencia del modelo base antes de uso comercial.
- Sin benchmarks publicados ni datos de latencia/throughput; el rendimiento en produccion no esta caracterizado.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en la misma fecha: no hay evidencia de uso o validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/deniztnm/gemma-4-E2B-it-deniz-identity-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Dataset de identidad: https://huggingface.co/datasets/deniztnm/deniz-identity-tr
- Dataset FineTome-100k: https://huggingface.co/datasets/mlabonne/FineTome-100k
