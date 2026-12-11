# javiz12188/lfm25-vl-descripciones-tienda

## Resumen

lfm25-vl-descripciones-tienda es un adaptador QLoRA de tipo LoRA publicado por javiz12188 sobre el modelo base LiquidAI/LFM2.5-VL-450M, un modelo vision-language de aproximadamente 450 millones de parametros desarrollado por Liquid AI. Su proposito concreto es generar descripciones comerciales en ingles a partir de la fotografia de un producto, su nombre y su categoria, sustituyendo el estilo verboso del modelo base por textos breves orientados a ficha de tienda.

El adaptador se entrena sobre el dataset philschmid/amazon-product-descriptions-vlm con 400 ejemplos de entrenamiento, 50 de validacion y 5 de prueba reservados antes del entrenamiento. El ajuste se limita al modelo de lenguaje: los adaptadores LoRA se aplican exclusivamente a la torre textual, con el modelo base congelado y cuantizado en NF4 de cuatro bits con doble cuantizacion.

Es relevante como ejemplo reproducible de fine-tuning eficiente en recursos: el entrenamiento completo se ejecuta en una unica GPU NVIDIA Tesla T4 de Google Colab en 100 pasos y 141,23 segundos, con un pico de memoria asignada de 1435,50 MiB y un adaptador final de 22,90 MiB. El repositorio contiene unicamente el adaptador y el procesador, no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-language (modelo base LFM2.5-VL-450M) |
| Parametros totales | Aproximadamente 450M en el modelo base; 5.996.544 parametros entrenables en el adaptador (1,3187 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 de 4 bits con doble cuantizacion y calculo en FP16 para el modelo base; adaptador en safetensors |
| Idiomas soportados | Ingles |
| Licencia | LFM Open License v1.0 (lfm1.0); dataset de entrenamiento CC BY-NC 4.0; proyecto academico no comercial |
| Formato de pesos | safetensors (adaptador LoRA); el repositorio no incluye los pesos completos del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo multimodal de aproximadamente 450M parametros que procesa imagen, nombre y categoria de producto y genera texto. El fine-tuning emplea QLoRA: el modelo base se carga en cuantizacion NF4 de cuatro bits con doble cuantizacion y calculo en FP16, se congela y se entrenan unicamente adaptadores LoRA en el modelo de lenguaje, con rank 16, alpha 32 y dropout 0,05. La configuracion usa 1 epoca, learning rate 0,0002 y batch efectivo de 4, lo que produce 100 pasos de entrenamiento.

Los datos proceden de philschmid/amazon-product-descriptions-vlm (revision f08a021c69c51d6894cfe39206448e7785d6156b), con 400 ejemplos de entrenamiento y 50 de validacion en ingles. Los cinco productos de prueba (indices 5, 36, 38, 100 y 200) se reservaron antes del entrenamiento y se verifico la ausencia de solapamiento por indice, nombre normalizado y huella exacta de imagen; no se comprobaron duplicados visuales aproximados. No se documenta uso de RLHF ni DPO. El entrenamiento se ejecuto en una GPU NVIDIA Tesla T4 con un pico de memoria asignada de 1435,50 MiB, una duracion de 141,23 segundos y un adaptador resultante de 22,90 MiB.

## Capacidades

- Generacion de descripciones comerciales de producto en ingles a partir de imagen, nombre y categoria.
- Redaccion breve orientada a ficha de tienda: la longitud media generada baja de 145,2 a 37,2 palabras frente a una referencia de 34 palabras.
- Inclusión de llamada a la accion (CTA) en el texto: 4 de 5 productos tras el ajuste, frente a 0 de 5 antes.
- Comprension de imagen y texto (pipeline image-text-to-text) heredada del modelo base LFM2.5-VL-450M.
- Generacion determinista con los parametros documentados (do_sample False, repetition_penalty 1.05, max_new_tokens 200).
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, matematicas o modo thinking: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles; el adaptador se entrena y evalua solo en ingles.

## Casos de uso

- Catalogacion de tienda online: dado un lote de fotografias con nombre y categoria, el adaptador genera descripciones de unas 37 palabras listas para revision y publicacion, con una longitud cercana a la referencia de 34 palabras.
- Migracion de fichas de producto: al reescribir catalogos heredados, el modelo produce textos breves y homogeneos que reducen el trabajo editorial manual antes de la revision humana.
- Prototipado rapido en equipos pequenos: el adaptador de 22,90 MiB se carga sobre el modelo base cuantizado en una GPU de gama baja, lo que permite iterar sobre el estilo de las descripciones sin reentrenar el modelo completo.
- Generacion de variantes de copy comercial: con decodificacion determinista se obtiene una version estable por producto, util para comparar estilos o alimentar flujos de aprobacion.
- Enriquecimiento de metadatos en pipelines de e-commerce: la salida puede alimentar campos de descripcion corta en un CMS, siempre con validacion posterior de atributos como seguridad, durabilidad o edad recomendada.
- Docencia y experimentacion con QLoRA multimodal: el repositorio documenta configuracion, semilla, indices de prueba y resultados antes/despues, lo que lo convierte en una referencia reproducible para aprender fine-tuning eficiente en una T4.
- Filtrado previo en moderacion de contenidos de catalogo: como primer paso para detectar descripciones vacias o demasiado largas antes de la revision editorial, dado que elimina los casos que alcanzan el limite de tokens (de 2/5 a 0/5).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion propia sobre cinco productos:

| Metrica | Antes | Despues |
|---|---:|---:|
| Media de palabras | 145,2 | 37,2 |
| Error medio de longitud | 111,2 | 10,4 |
| Productos con CTA detectada | 0/5 | 4/5 |
| Media de tokens generados | 186,2 | 54,4 |
| Latencia media observada (s) | 21,6643 | 3,3041 |
| Respuestas que alcanzan el limite de tokens | 2/5 | 0/5 |

Evaluacion cualitativa manual asistida por IA, cuatro criterios de 0 a 2 por producto (maximo 40):

| Criterio | Antes | Despues | Maximo |
|---|---:|---:|---:|
| Fidelidad visual | 7 | 9 | 10 |
| Identificacion del producto | 7 | 8 | 10 |
| Estilo comercial | 4 | 9 | 10 |
| Ausencia de invenciones | 2 | 4 | 10 |
| Total | 20 | 30 | 40 |

Metricas de entrenamiento: training loss 1,6272, validation loss final 1,5264, 100 pasos, 141,23 segundos, pico de memoria GPU de 1435,50 MiB. La reduccion de latencia no constituye un benchmark independiente de velocidad, ya que influyen la longitud generada y el calentamiento del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el entrenamiento QLoRA en NF4 con doble cuantizacion cupo en una Tesla T4 con un pico asignado de 1435,50 MiB, por lo que la inferencia en 4 bits deberia ser viable en GPUs consumer con 8 GB o mas.
- GPU recomendadas: NVIDIA Tesla T4 (validada en entrenamiento), RTX 3060/4060 o superiores para inferencia en 4 bits; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB de VRAM o mas al cargar el modelo base en NF4.
- Opciones de despliegue: transformers con bitsandbytes y PEFT (PeftModel.from_pretrained), cargando el procesador con AutoProcessor desde el repositorio del adaptador. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no documentada.
- Latencia y throughput: latencia media observada de 3,3041 s por producto tras el ajuste (frente a 21,6643 s antes), con max_new_tokens 200 y decodificacion determinista; no es un benchmark independiente de velocidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados en la informacion proporcionada para situar este adaptador frente a alternativas. A continuacion se comparan caracteristicas estructurales con el modelo base y con la referencia de tamano del ecosistema:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lfm25-vl-descripciones-tienda | Adaptador de 5.996.544 parametros sobre base de ~450M | No disponible | LFM Open License v1.0, uso academico no comercial | Hugging Face (adaptador y procesador) |
| LiquidAI/LFM2.5-VL-450M | ~450M | No disponible | LFM Open License v1.0 | Hugging Face |
| Alternativas de vision-language de tamano similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Evaluacion final limitada a cinco productos, con una unica epoca de entrenamiento; los resultados no permiten garantizar generalizacion.
- No garantiza exactitud factual ni fidelidad visual; puede inventar caracteristicas del producto. La puntuacion de ausencia de invenciones solo alcanza 4 sobre 10 tras el ajuste.
- Puede reproducir sesgos y patrones del dataset de Amazon utilizado para el entrenamiento.
- Requiere revision humana obligatoria de las descripciones antes de cualquier publicacion.
- Solo se ha evaluado en ingles; no hay datos de rendimiento en otros idiomas.
- La entrada debe incluir imagen, nombre y categoria; no se ha probado con otras combinaciones de entrada.
- No se ha evaluado su rendimiento en produccion ni con volumenes reales de catalogo.
- No se han verificado atributos como seguridad, durabilidad o edad recomendada.
- La licencia del modelo base es LFM Open License v1.0 y el dataset de entrenamiento es CC BY-NC 4.0; el proyecto se declara academico y no comercial, por lo que el uso comercial requiere revisar ambas licencias.
- El repositorio no redistribuye las fotografias originales ni los pesos completos del modelo base; es necesario descargar el modelo base en la revision exacta indicada.
- Los duplicados visuales aproximados entre conjuntos no se comprobaron, lo que podria inflar ligeramente los resultados de evaluacion.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/javiz12188/lfm25-vl-descripciones-tienda
- Modelo base LiquidAI/LFM2.5-VL-450M: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-VL-450M/blob/fc6221ca597f3315e4f82fc2df606783267b34ba/LICENSE
- Dataset philschmid/amazon-product-descriptions-vlm: https://huggingface.co/datasets/philschmid/amazon-product-descriptions-vlm
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
