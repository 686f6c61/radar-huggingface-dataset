# bojrodev/BojroPromptMaster_uncensored_v3-8B

## Resumen

BojroPromptMaster Uncensored v3 (8B) es un ajuste fino de tipo LoRA sobre dphn/Dolphin3.0-Llama3.1-8B, desarrollado por bojrodev, especializado en ingenieria de prompts para generadores de imagenes. Su proposito concreto es transformar ideas breves del usuario en prompts positivos detallados y formateados para SDXL/Pony, Flux.1 y Z-Image Turbo (Qwen), eliminando preambulos y prompts negativos de la salida.

El modelo parte de la arquitectura Llama 3.1 de 8B parametros (8.030.277.696 pesos segun metadatos del Hub) con ventana de contexto de 128.000 tokens, heredada del modelo base. Se entrena con aproximadamente 12.000 pares equilibrados SFW/NSFW y Anime/Realismo durante 2 epocas mediante rsLoRA (r=32, alpha=64) con perdida solo sobre el turno del asistente, usando Unsloth.

Su relevancia practica radica en que actua como capa intermedia entre un cliente Android (Bojro Resolver) y un backend de generacion de imagenes: el usuario escribe una idea corta, el LLM la expande siguiendo una plantilla de sistema especifica por motor de imagen y el resultado se envia directamente al pipeline de difusion. La distribucion incluye la linea completa de cuantizaciones GGUF, lo que permite ejecutarlo en GPU de consumo junto al generador de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino con rsLoRA |
| Parametros totales | 8.030.277.696 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B) |
| Tipos de cuantizacion | GGUF completo: Q2_K a F16/BF16 (Q4_K_M ~4,9 GB, Q6_K ~6,6 GB, Q8_0 ~8,5 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF (safetensors no listado en la informacion disponible) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Dolphin3.0-Llama3.1-8B, que a su vez deriva de Llama 3.1 8B, un transformer decoder-only denso con atencion por grupos (GQA) y contexto nativo de 128.000 tokens. El ajuste se realizo con rsLoRA (rank 32, alpha 64) mediante Unsloth, con perdida calculada unicamente sobre el turno del asistente, lo que concentra el aprendizaje en el formato de salida de prompt positivo.

El dataset de entrenamiento consta de aproximadamente 12.000 pares equilibrados entre contenido SFW/NSFW y estilos Anime/Realismo, entrenados durante 2 epocas. No se informa del numero de tokens totales procesados ni de si hubo etapas adicionales de RLHF o DPO especificas para este ajuste. La plantilla de chat es ChatML (`<|im_start|>` / `<|im_end|>`), y el autor recomienda temperatura 0,7-0,75, top-p 0,9 y penalizacion de repeticion 1,1-1,15.

## Capacidades

- Generacion de prompts positivos detallados para SDXL, Pony, Flux.1 y Z-Image Turbo (Qwen).
- Adaptacion del formato de salida segun el motor destino: etiquetas y estilo para SDXL/Pony, prosa natural con camara y luz para Flux, narrativa centrada en materiales y atmosfera para Z-Image.
- Salida estricta sin preambulos ni prompts negativos, orientada a consumo directo por el pipeline de imagen.
- Modo sin censura (uncensored), entrenado con pares SFW y NSFW.
- Conversacion multi-turno en ingles con plantilla ChatML.
- Compatible con endpoints OpenAI (`endpoints_compatible` en los metadatos del Hub).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Cliente Android de generacion de imagenes: el modelo actua como capa de expansion de prompts dentro de Bojro Resolver, recibiendo una idea corta del usuario y devolviendo un prompt listo para el backend de difusion.
- Generacion de prompts para Flux.1: con el prompt de sistema "Flux Photographic Director", traduce ideas en prosa natural con indicaciones de camara y luz para el encoder T5-XXL.
- Generacion de prompts para SDXL/Pony: con el prompt de sistema correspondiente, produce etiquetas y formato de estilo adaptados a Anime, Pony o Realismo.
- Prompts narrativos para Z-Image Turbo: con el prompt de sistema "Z-Image Narrative Engine", genera descripciones densas en texturas y efectos atmosfericos para el encoder Qwen.
- Despliegue local en estacion de trabajo: con la cuantizacion Q4_K_M (~4,9 GB) cabe en GPU de 8-12 GB junto al generador de imagenes, permitiendo un flujo 100 % local sin API externa.
- Integracion via servidor compatible con OpenAI: se carga el GGUF en LM Studio, Ollama o llama.cpp, se expone `http://<IP>:<PUERTO>/v1` y el cliente apunta a ese endpoint.
- Prototipado de pipelines de imagen: permite iterar rapidamente sobre estilos y motores cambiando solo el prompt de sistema, sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~4,9 GB con Q4_K_M, ~6,6 GB con Q6_K, ~8,5 GB con Q8_0; el repo completo ocupa 77,6 GB por incluir toda la linea GGUF.
- GPU recomendadas: el autor indica que Q4_K_M es rapido en GPU de 8-12 GB junto a la generacion de imagenes; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con Q4_K_M segun la model card.
- Opciones de despliegue: LM Studio, Ollama, llama.cpp y servidor compatible con OpenAI; la libreria declarada es Unsloth.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BojroPromptMaster Uncensored v3 8B | 8,03B | 128k | Ingenieria de prompts para difusion | Llama 3.1 Community | GGUF en el Hub |
| dphn/Dolphin3.0-Llama3.1-8B (base) | 8B | 128k | LLM conversacional general sin censura | Llama 3.1 Community | Hub |
| Llama 3.1 8B Instruct | 8B | 128k | LLM general instruido | Llama 3.1 Community | Hub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacitacion declarada para castellano ni otros idiomas.
- El ajuste esta especializado en generacion de prompts: su rendimiento en tareas generales de razonamiento o codigo puede degradarse respecto al modelo base.
- El modo uncensored y el entrenamiento con pares NSFW implican riesgo de generar contenido inapropiado; requiere moderacion en entornos publicos.
- Riesgo de alucinacion en detalles visuales inventados que no estaban en la idea original del usuario.
- Licencia Llama 3.1 Community: impone restricciones de uso comercial y obligaciones de atribucion; revisar antes de produccion.
- El modelo depende de la plantilla ChatML y de los prompts de sistema especificos; usarlo con otra plantilla puede degradar la calidad de salida.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para esos escenarios.
- El repo incluye todas las cuantizaciones (77,6 GB); descargar solo el GGUF necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bojrodev/BojroPromptMaster_uncensored_v3-8B
- Modelo base: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- Aplicacion cliente (Android): https://github.com/bojrodev/Resolver-Stable-Diffusion-Client-for-android
- Unsloth: https://github.com/unslothai/unsloth
- Portfolio del autor: https://bojrodev.github.io/Portfolio/
