# med-bsd/gemma-tounsi-beta-v1

## Resumen

Gemma Tounsi Beta v1 es un adaptador PEFT LoRA (QLoRA) que adapta el modelo Google Gemma 3 27B IT al arabe tunecino, tanto en escritura arabe (Derja) como en Arabizi (transliteracion en caracteres latinos), con algo de code-switching frances y retencion de ingles. Lo desarrolla el usuario comunitario med-bsd como proyecto independiente, no oficial de Google, y se distribuye como artefacto de investigacion en fase beta (pre-release).

El problema que aborda es la baja cobertura del arabe tunecino y del Arabizi en modelos generalistas: Gemma 3 27B IT responde de forma deficiente a prompts en Derja o Arabizi. El adaptador se entrena con QLoRA SFT sobre 4.585 filas (812.382 tokens de secuencia, 468.363 etiquetas supervisadas), con r=16, alpha=32 y dropout=0,05 sobre las proyecciones q_proj, k_proj, v_proj y o_proj. En una prueba one-shot de 150 filas, la NLL de tokens de respuesta baja de 5,9859 a 2,5047 (perplejidad de 397,78 a 12,24) y el F1 medio de tokens sube de 0,0973 a 0,1988, ganando en NLL en 150/150 filas.

Es relevante ahora porque demuestra que una adaptacion ligera y reproducible (adaptador de unos 0,1 GB) puede mejorar de forma medible el comportamiento sobre una variedad dialectal poco representada, aunque el propio autor advierte que la calidad de generacion no esta resuelta: persisten repeticiones, truncamientos, respuestas fuera de tema y un rendimiento debil en Arabizi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 27B IT) con adaptador PEFT LoRA sobre proyecciones de atencion |
| Parametros totales | 27B en el modelo base; el adaptador LoRA (r=16, alpha=32) es un artefacto de ~0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 27B IT) |
| Tipos de cuantizacion | base en 4-bit NF4 (bitsandbytes, double quant) para entrenamiento e inferencia del ejemplo; el adaptador se distribuye en safetensors |
| Idiomas soportados | arabe tunecino (Derja en escritura arabe y Arabizi), arabe, ingles, frances |
| Licencia | Gemma Terms of Use (con caveats de uso no comercial por las licencias mixtas del dataset de entrenamiento) |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`) + tokenizer y `chat_template.jinja` propios |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con QLoRA SFT sobre `google/gemma-3-27b-it` en la revision `005ad3404e59d6023443cb575daa05336842228a`. El entrenamiento usa base cuantizada en 4-bit NF4 con double quantization, LoRA con r=16, alpha=32 y dropout=0,05 aplicado a `q_proj`, `k_proj`, `v_proj` y `o_proj`. Se realizo una sola epoca sobre el dataset `med-bsd/gemma-tounsi-beta-dataset`: 4.585 filas, 812.382 tokens de secuencia y 468.363 etiquetas supervisadas, con 574 actualizaciones del optimizador y una perdida final que pasa de 5,7862 a 2,0989. El pipeline de entrenamiento es Soup 0.73.3.

La innovacion tecnica mas destacable es el contrato de prompt congelado "no-BOS" (plantilla `gemma3` de Soup): el primer token del prompt es 105 (`<start_of_turn>`) y no 2 (`<bos>`). El autor indica que anadir BOS degrada sustancialmente el rendimiento del adaptador, por lo que el tokenizer y la plantilla de chat se distribuyen en el propio repositorio del adaptador y deben cargarse desde ahi. El protocolo de evaluacion compara adaptador y base con prompts, tokenizacion, mascaras y decodificacion greedy identicos.

## Capacidades

- Generacion de texto conversacional en arabe tunecino, tanto en escritura arabe (Derja) como en Arabizi.
- Retencion de capacidades del modelo base en arabe estandar, ingles y frances, con algo de code-switching frances/tunecino.
- Generacion multiturno mediante plantilla de chat congelada `gemma3` (sin BOS).
- Decodificacion greedy reproducible con `eos_token_id` doble (`eos_token_id` del tokenizer y 106).
- No se documentan tool calling, function calling, agentes, modo thinking ni capacidades multimodales especificas del adaptador en la informacion disponible (aunque el base es `Gemma3ForConditionalGeneration`).
- Capacidad multilingue limitada a los idiomas de entrenamiento; no hay evaluacion publicada en otros idiomas.

## Casos de uso

- Chatbot de atencion al cliente en Derja: el adaptador responde a mensajes de usuarios en arabe tunecino coloquial e Arabizi, manteniendo el contexto del dialogo con la plantilla de chat congelada; util para comercios o servicios tunecinos que atienden en dialecto.
- Clasificacion y moderacion de contenido en Arabizi: al mejorar la modelizacion de tokens latinizados tunecinos (NLL de 5,99 a 2,50 en la prueba one-shot), sirve como base para etiquetar o filtrar comentarios escritos en Arabizi.
- Traduccion asistida Derja-Arabizi-frances: el modelo maneja code-switching frances/tunecino, adecuado para normalizar o reformular mensajes entre las tres variantes.
- Investigacion en dialectologia arabe: el adaptador y el dataset asociado permiten reproducir experimentos de adaptacion dialectal con QLoRA sobre un modelo de 27B, con contrato de prompt documentado.
- Prototipado de asistentes locales para ONG o administraciones tunecinas: al ser un adaptador pequeno (~0,1 GB) sobre base cuantizable en 4-bit, se puede desplegar sobre infraestructura existente del base Gemma 3 27B.
- Generacion de datos sinteticos en Derja para ampliar datasets de entrenamiento: util como generador de respuestas dialectales, siempre que se revise manualmente por las limitaciones conocidas (repeticiones, truncamientos, respuestas fuera de tema).

## Benchmarks y rendimiento

| Metrica | Gemma 3 27B IT (base) | Gemma Tounsi Beta v1 | Notas |
|---|---|---|---|
| NLL de tokens de respuesta | 5,9859 | 2,5047 | Prueba one-shot, 150 filas |
| Perplejidad | 397,78 | 12,24 | Misma prueba |
| Filas ganadas en NLL | — | 150/150 | Adaptador gana en todas |
| F1 medio de tokens | 0,0973 | 0,1988 | Misma prueba |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La prueba one-shot de 150 filas ya se ha consumido y no debe usarse para mas tuning ni seleccion de checkpoints.

## Requisitos de hardware

- VRAM estimada: el base Gemma 3 27B IT en BF16 requiere del orden de 54 GB; en 4-bit NF4 con double quantization (configuracion del ejemplo oficial) se reduce a aproximadamente 14-16 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; L40S 48 GB o A6000 48 GB para BF16 con margen; RTX 4090 24 GB viable con cuantizacion 4-bit NF4 y `device_map="auto"`.
- Consumer GPU: si cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con 4-bit NF4 y contexto moderado; no cabe en GPUs de 8-12 GB.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `accelerate` + `bitsandbytes`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de acceso: es necesario aceptar la licencia de Gemma y tener acceso a `google/gemma-3-27b-it` en Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma Tounsi Beta v1 | 27B (base) + adaptador LoRA | no disponible | Adaptacion Derja/Arabizi | Gemma Terms (uso no comercial por dataset) | Adaptador publico en HF |
| google/gemma-3-27b-it | 27B | no disponible | Modelo generalista IT | Gemma Terms | Publico en HF |
| Adaptadores dialectales arabes comunitarios | variable | no disponible | Adaptacion dialectal | variable | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores dialectales en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de generacion no resuelta: el autor documenta repeticiones, truncamientos, respuestas fuera de tema y rendimiento debil en Arabizi.
- Es un adaptador PEFT, no un modelo autonomo: requiere descargar los pesos completos de `google/gemma-3-27b-it` en la revision indicada.
- Contrato de prompt estricto: no se debe anteponer `<bos>`; el primer token debe ser 105 (`<start_of_turn>`). Usar la plantilla nativa de Gemma degrada el rendimiento.
- La prueba one-shot de 150 filas ya se consumio y no sirve para mas evaluacion ni seleccion de checkpoints.
- Licencia: Gemma Terms of Use, con caveats de uso no comercial derivados de las licencias mixtas del dataset de entrenamiento; revisar antes de uso comercial.
- El proyecto es independiente y no esta respaldado por Google; es un artefacto de investigacion en fase beta.
- No hay datos publicados de sesgos, alucinacion medida ni evaluacion en idiomas distintos de ar, en y fr.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/med-bsd/gemma-tounsi-beta-v1
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/med-bsd/gemma-tounsi-beta-dataset
