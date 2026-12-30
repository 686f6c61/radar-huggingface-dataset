# mateobivol/startup-posting-instagram

## Resumen

`mateobivol/startup-posting-instagram` es un adaptador LoRA publicado por el usuario mateobivol sobre el modelo base `unsloth/Mistral-Small-3.2-24B-Instruct-2506-unsloth-bnb-4bit`, una version cuantizada en 4 bits de Mistral Small 3.2 24B Instruct. El adaptador esta entrenado para generar publicaciones de Instagram con el estilo de fundadores y empleados de startups que han tenido exito viral, dentro del ambito de marketing y escritura creativa.

Se trata de un fine-tuning ligero con QLoRA de 4 bits mediante Unsloth, con un conjunto de datos pequeno (443 ejemplos de entrenamiento y 79 de validacion) y dos epocas de entrenamiento. El resultado es un adaptador de aproximadamente 0,4 GB que se carga sobre el modelo base cuantizado, sin necesidad de duplicar los pesos completos.

Su relevancia practica es acotada pero clara: permite disponer de un modelo especializado en copy para redes sociales que se puede intercambiar en caliente junto a adaptadores hermanos para LinkedIn y Twitter sobre el mismo modelo base, reutilizando una unica instancia desplegada. El repositorio no ha recibido descargas ni likes y no incluye informacion sobre idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer Mistral Small 3.2 24B Instruct (modelo base cuantizado en 4 bits con bitsandbytes) |
| Parametros totales | Adapter LoRA de rango 16 sobre base de 24B; numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Mistral Small 3.2) |
| Tipos de cuantizacion | Entrenado en 4 bits (QLoRA); pesos del adaptador en safetensors. Cuantizaciones adicionales del modelo base no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); biblioteca `peft` |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Mistral Small 3.2 24B Instruct en su variante pre-cuantizada a 4 bits de Unsloth, siguiendo la tecnica QLoRA: los pesos base permanecen congelados en 4 bits y se anaden matrices de bajo rango (r=16, alpha=32) entrenables. La configuracion de entrenamiento reportada es: tasa de aprendizaje 0,0001, 2 epocas, NEFTune con ruido 5.0 y enmascaramiento de perdida solo sobre la respuesta (response-only loss masking), lo que concentra el ajuste en el texto generado por el asistente y no en el prompt.

El conjunto de datos consta de 443 ejemplos de entrenamiento y 79 de validacion, descritos como publicaciones virales curadas de fundadores y empleados de startups para Instagram, con cero coincidencias detectadas por un filtro de "AI-slop". Las metricas reportadas por el autor son `train_loss=1.2897` y `eval_loss=1.5999`, con un pico de VRAM de 36,84 GB durante el entrenamiento en una NVIDIA A100-SXM4-80GB. No se documenta el numero de tokens vistos, la composicion detallada del dataset, ni si hubo fases de RLHF o DPO posteriores al SFT.

Una caracteristica de diseno destacada es la capacidad de intercambio en caliente (hot-swap) junto a los adaptadores hermanos `mateobivol/startup-posting-linkedin` y `mateobivol/startup-posting-twitter` sobre el mismo modelo base compartido.

## Capacidades

- Generacion de texto orientada a escritura creativa y copy para redes sociales, especificamente publicaciones de Instagram.
- Imitacion de estilo de fundadores y empleados de startups con enfoque en contenido viral y marketing.
- Adaptador ligero cargable con `peft` sobre el modelo base cuantizado en 4 bits.
- Intercambio en caliente con adaptadores hermanos (LinkedIn, Twitter) sobre una unica instancia del modelo base.
- Capacidades heredadas del modelo base Mistral Small 3.2 Instruct (razonamiento, codigo, tool calling, multilingue) en la medida en que el fine-tuning LoRA no las degrade; no estan documentadas de forma especifica en el repositorio.
- No se documenta soporte explicito de agentes, modo de razonamiento extendido, vision, audio ni function calling en la model card.

## Casos de uso

- Generacion de calendario editorial para Instagram: el adaptador produce borradores de publicaciones con tono de startup a partir de un tema o una idea de producto, reduciendo el tiempo de redaccion del equipo de marketing.
- Creacion de contenido para cuentas de fundadores: se emplea para redactar publicaciones con narrativa personal y de construccion en publico, replicando el estilo del dataset de publicaciones virales.
- Prototipado rapido de campanas: permite generar varias variantes de un mismo mensaje para test A/B de captions y hooks sin cambiar de modelo base.
- Eliminacion de "AI-slop": el filtro aplicado al dataset busca reducir el estilo generico de texto generado por IA, util en equipos que publican contenido escrito asistido por modelos.
- Servicio multi-plataforma con un solo despliegue: combinado con los adaptadores de LinkedIn y Twitter, un unico modelo base cuantizado atiende la generacion de contenido para tres redes intercambiando el adaptador segun la peticion.
- Asistencia a agencias o freelancers de social media: el adaptador se integra en un flujo de generacion de borradores que despues revisa un editor humano antes de publicar.
- Generacion de ideas y hooks para Reels o carruseles: se usa como generador de titulares y primeras lineas a partir de un brief de producto o de una noticia del sector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas por el autor son de entrenamiento y validacion: `train_loss=1.2897`, `eval_loss=1.5999` y un pico de VRAM de 36,84 GB en una NVIDIA A100-SXM4-80GB.

## Requisitos de hardware

- Inferencia: el adaptador pesa aproximadamente 0,4 GB y se suma a los pesos del modelo base cuantizado en 4 bits de 24B, que dominan el consumo de VRAM.
- Entrenamiento reportado: 36,84 GB de pico de VRAM en una NVIDIA A100-SXM4-80GB con QLoRA de 4 bits.
- GPU recomendadas: A100 de 40 o 80 GB, H100 o L40S para entrenamiento y despliegue en servidor; el modelo base de 24B en 4 bits requiere del orden de 14-16 GB solo para los pesos, mas la cache KV segun la longitud de contexto, por lo que en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) es posible con contextos moderados y cuantizacion adicional si se requiere.
- Opciones de despliegue: biblioteca `peft` sobre transformers es la via directa; el modelo base de Unsloth es compatible con llama.cpp y Ollama si se convierte a GGUF con la cuantizacion del adaptador adaptada, y con vLLM o TGI para despliegue de alto rendimiento con soporte de adaptadores LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mateobivol/startup-posting-instagram` | Adaptador LoRA r=16 sobre base de 24B | No disponible | Copy para Instagram de startups | Apache-2.0 | Hugging Face, peft |
| `mateobivol/startup-posting-linkedin` | Adaptador LoRA sobre el mismo base | No disponible | Copy para LinkedIn de startups | No disponible en la informacion | Hugging Face, peft |
| `mateobivol/startup-posting-twitter` | Adaptador LoRA sobre el mismo base | No disponible | Copy para Twitter de startups | No disponible en la informacion | Hugging Face, peft |
| Modelo base `unsloth/Mistral-Small-3.2-24B-Instruct-2506-unsloth-bnb-4bit` | 24B (4 bits) | No disponible en la informacion proporcionada | Instruccion generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo del adaptador frente a alternativas externas.

## Limitaciones y advertencias

- Dataset muy pequeno (443 ejemplos de entrenamiento y 79 de validacion): el adaptador puede sobreajustarse al estilo y a los temas concretos del conjunto curado.
- `eval_loss=1.5999` frente a `train_loss=1.2897` sugiere una brecha entre entrenamiento y validacion que conviene vigilar en produccion.
- No hay informacion sobre idiomas soportados; el dataset de publicaciones virales de startups probablemente sea mayoritariamente en ingles y el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion heredado del modelo base, agravado por el tono persuasivo del dominio de marketing; se recomienda revision humana antes de publicar.
- Sesgos heredados tanto del modelo base como del dataset de publicaciones virales, que puede sobrerrepresentar estilos y temas concretos del ecosistema startup.
- La licencia del adaptador es Apache-2.0, pero conviene verificar las condiciones del modelo base y de la variante cuantizada de Unsloth antes de un uso comercial.
- El repositorio no registra descargas ni likes, y no hay documentacion de evaluaciones independientes.
- El adaptador solo puede usarse junto al modelo base Mistral Small 3.2 24B Instruct en la variante cuantizada indicada; no es un modelo autonomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mateobivol/startup-posting-instagram
- Modelo base: https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-unsloth-bnb-4bit
- Adaptador hermanoLinkedIn: https://huggingface.co/mateobivol/startup-posting-linkedin
- Adaptador hermano Twitter: https://huggingface.co/mateobivol/startup-posting-twitter
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
