# cody-li/gemma4-2b-atc-finetune-32-64-v3-merged-16bit

## Resumen

`cody-li/gemma4-2b-atc-finetune-32-64-v3-merged-16bit` es un ajuste fino (fine-tuning) del modelo Gemma 4 E2B en su variante instruct, publicado por el usuario `cody-li` (la model card atribuye el desarrollo a "xl-24") sobre el checkpoint base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`. Se trata de un modelo multimodal de tipo image-text-to-text y text-generation, con pipeline `image-text-to-text`, orientado a conversacion y generacion de texto en ingles.

El repositorio contiene los pesos ya fusionados (merged) en precision de 16 bits y en formato safetensors, con un total de 5.123.178.051 parametros segun los metadatos del Hub y un tamano de repositorio de 10,3 GB. El ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, lo que segun la model card permitio un entrenamiento "2x mas rapido". La licencia declarada es Apache 2.0.

Su relevancia es limitada pero concreta: es un ejemplo de fine-tuning ligero de un modelo Gemma 4 de 2B (etiqueta E2B) con soporte de vision, empaquetado en 16 bits para su despliegue directo con `transformers` y compatible con Text Generation Inference. El nombre del repositorio sugiere un ajuste orientado a un dominio ATC con hiperparametros 32-64 y version v3, aunque la model card no detalla el dataset ni la tarea exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, multimodal image-text-to-text; detalles de capas y atencion no publicados en la informacion disponible) |
| Parametros totales | 5.123.178.051 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en 16 bits (merged-16bit); el modelo base de origen estaba cuantizado en 4 bits (bnb-4bit) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, un checkpoint de la familia Gemma 4 en variante E2B e instruct, previamente cuantizado en 4 bits mediante bitsandbytes y optimizado por Unsloth. Sobre esa base se aplico un ajuste fino supervisado con Unsloth y TRL, y posteriormente se fusionaron los adaptadores con los pesos base para producir un checkpoint unico en 16 bits (`merged-16bit`). La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

No se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth para acelerar el entrenamiento. El pipeline declarado es `image-text-to-text`, lo que implica que el modelo conserva la capacidad multimodal (entrada de imagen y texto) heredada de la base Gemma 4. No hay informacion disponible sobre mecanismos de decodificacion especulativa, atencion lineal u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (tag `conversational`).
- Procesamiento de entradas multimodal image-text-to-text, heredado del modelo base Gemma 4.
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada; se asume lo heredado de Gemma 4 E2B-it, pero no se documenta.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (modo thinking, vision, audio): vision si (pipeline image-text-to-text); modo thinking y audio no disponibles.

## Casos de uso

- Asistente conversacional en ingles para dominios tecnicos: el modelo puede mantener dialogos multi-turno en ingles gracias a su formato conversacional y a la herencia instruct de Gemma 4, aunque la longitud de contexto no esta documentada.
- Clasificacion y descripcion de imagenes en ingles: al ser un modelo image-text-to-text, puede recibir una imagen y generar una descripcion o respuesta textual, util para pipelines de etiquetado automatico.
- Prototipado rapido de aplicaciones multimodales: su tamano de 5,1B parametros en 16 bits permite desplegarlo en una unica GPU consumer de gama alta para pruebas de concepto.
- Fine-tuning adicional sobre dominio especifico: al estar en formato safetensors y con licencia Apache 2.0, sirve como punto de partida para nuevos ajustes con Unsloth o TRL.
- Evaluacion de tecnicas de fusion de adaptadores: el checkpoint merged-16bit es un ejemplo reproducible de merge de LoRA/QLoRA sobre un base cuantizado en 4 bits.
- Despliegue con Text Generation Inference: la etiqueta `text-generation-inference` y `endpoints_compatible` indican compatibilidad con TGI y con Inference Endpoints de Hugging Face para servir el modelo via API.
- Generacion de texto en ingles en entornos con restricciones de licencia permisiva: Apache 2.0 facilita su integracion en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 10-11 GB solo para pesos (5,12B parametros x 2 bytes), mas overhead de activaciones y KV cache; se recomienda al menos 16 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, aproximadamente 3-4 GB de pesos.
- GPU recomendadas: NVIDIA A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia en 16 bits con margen; RTX 3090 (24 GB) tambien es viable.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y, con cuantizacion 4/8 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 12GB.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI, segun tags `text-generation-inference` y `endpoints_compatible`), Hugging Face Inference Endpoints. No se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cody-li/gemma4-2b-atc-finetune-32-64-v3-merged-16bit | 5,12B | no disponible | Apache 2.0 | Hugging Face (2 descargas) | Fine-tuning de Gemma 4 E2B-it, multimodal, solo ingles |
| unsloth/gemma-4-E2B-it-unsloth-bnb-4bit | no disponible (base E2B) | no disponible | no disponible en la informacion | Hugging Face | Modelo base cuantizado en 4 bits del que deriva |
| Gemma 4 E2B-it (original) | no disponible | no disponible | no disponible en la informacion | Hugging Face | Modelo instruct de referencia de la familia |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Gemma 4 y entrenarse en ingles, es previsible sesgo hacia contenido en ingles y sesgos heredados del modelo base.
- Riesgo de alucinacion: no evaluado; como todo modelo generativo de 2B, el riesgo es relevante en tareas factuales.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones de contexto largo con garantias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que la licencia del modelo base Gemma 4 sea compatible, ya que la model card no la detalla.
- Caveats para produccion: el modelo tiene solo 2 descargas y 0 likes, sin benchmarks publicados ni documentacion del dataset de fine-tuning; el nombre "atc-finetune-32-64-v3" sugiere un ajuste muy especifico cuyo dominio no se explica. No se recomienda su uso en produccion sin evaluacion propia.
- El checkpoint se publica en 16 bits a partir de un base cuantizado en 4 bits, lo que puede implicar perdida de calidad respecto al Gemma 4 E2B-it original en precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-2b-atc-finetune-32-64-v3-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
