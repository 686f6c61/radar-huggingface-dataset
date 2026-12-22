# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit es una conversion a MLX en cuantizacion de 8 bits del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, realizada por el usuario divinetribe. El modelo original pertenece a la familia LitAgent de AllenAI y esta construido sobre la arquitectura Qwen3_5ForConditionalGeneration (etiqueta qwen3_5), con 9,7 mil millones de parametros y capacidad de procesamiento de imagen y texto (image-text-to-text). Esta version concreta conserva intacta la torre de vision y aplica cuantizacion de 8 bits con tamano de grupo 64, lo que reduce el peso a la mitad respecto a bf16 con una perdida de calidad calificada por el autor como casi nula.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~9,7B en Macs con Apple Silicon (M1 o superior) y 24 GB o mas de memoria unificada, algo inviable con la version en bf16. El repositorio ocupa 10,4 GB repartidos en 2 shards y 1260 tensores, y se distribuye con la libreria mlx-vlm. Para entornos Windows, Linux o GPU Nvidia/AMD el autor recomienda la build GGUF alternativa. El modelo base esta orientado a tareas de agente y SFT (supervised fine-tuning), segun se deduce de su nomenclatura "LitAgent-Single-SFT".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal con torre de vision |
| Parametros totales | 9,7B (segun model card; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, group size 64 (esta build); existe build GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 10,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un backbone de lenguaje con una torre de vision para tareas image-text-to-text. En esta conversion MLX la torre de vision se mantiene intacta y solo se cuantiza el resto a 8 bits con grupo de 64, de modo que las capacidades visuales no se degradan por la cuantizacion del encoder.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El sufijo "SFT" en el nombre indica que el modelo base paso por una fase de supervised fine-tuning, y "Single" sugiere una variante orientada a tareas de agente individuales, pero no hay detalles tecnicos publicados en la informacion disponible. La conversion se realizo con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generacion de texto en modo conversacional (chat template aplicado via mlx-vlm).
- Comprension de imagenes y respuesta en texto (image-text-to-text): descripcion de escenas, formas, colores y texto presente en la imagen.
- Razonamiento aritmetico basico verificado en pruebas del autor (17 x 23 = 391).
- Capacidad multimodal con torre de vision intacta tras la cuantizacion.
- Soporte de inferencia solo texto pasando num_images=0 sin argumento image.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Asistente local en Mac con vision: el modelo puede responder preguntas sobre capturas de pantalla, fotos o diagramas directamente en un MacBook con 24 GB de memoria unificada, sin depender de la nube, gracias a la torre de vision intacta y a los 10,4 GB de peso en 8 bits.
- Descripcion automatica de imagenes para accesibilidad: generar alt-text y descripciones breves de fotografias o graficos en un flujo local, aprovechando la capacidad image-text-to-text verificada en la model card.
- Extraccion de texto en imagenes (OCR ligero): el modelo leyo correctamente el texto "MLX 42" en la imagen de prueba, por lo que sirve para digitalizar etiquetas, tickets o carteles en entornos sin conexion.
- Prototipado de agentes multimodales en investigacion: al ser un modelo SFT orientado a agentes, es adecuado para experimentar con flujos de un solo paso sobre entradas visuales y textuales en Apple Silicon.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir el impacto de la cuantizacion 8-bit con group size 64 frente al modelo bf16 original en tareas de vision y texto.
- Integracion en LM Studio (motor MLX) para uso de escritorio: el autor indica compatibilidad con LM Studio en Mac, lo que permite desplegar el modelo como asistente local con interfaz grafica sin escribir codigo.
- Calculo y consultas aritmeticas sencillas en conversacion: la prueba de multiplicacion sugiere utilidad como asistente basico de calculo dentro de un chat multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos pruebas cualitativas (una aritmetica y una de vision, ambas superadas) y metricas de velocidad en un MacBook Pro M5 de 128 GB: 58,5 tokens/s en texto y 58,3 tokens/s con imagen, con un pico de memoria de 11,4 GB.

## Requisitos de hardware

- Memoria unificada: 24 GB o mas en Apple Silicon (M1 o superior), segun la model card.
- Pico de memoria medido: 11,4 GB en un M5 de 128 GB durante inferencia multimodal.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4, M5); no aplica a Nvidia/AMD en esta build MLX, para lo cual existe la build GGUF del mismo autor.
- Cabe en Mac consumer con 24 GB o mas de memoria unificada; no se indica soporte para GPUs consumer Nvidia en esta variante.
- Opciones de despliegue: mlx-vlm (Python) y LM Studio con motor MLX en Mac; la build GGUF cubre llama.cpp/Ollama en Windows y Linux.
- Throughput medido: 58,5 tokens/s en texto y 58,3 tokens/s con imagen (decodificacion greedy, M5 de 128 GB). Latencia no reportada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, las alternativas directas son:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LitAgent-Single-SFT-9B-MLX-8bit (este) | 9,7B | no disponible | other | MLX, safetensors, 10,4 GB |
| LitAgent-Single-SFT-9B (base, bf16) | 9,7B | no disponible | other | safetensors, sin cuantizar |
| LitAgent-Single-SFT-9B-GGUF | 9,7B | no disponible | other | GGUF para llama.cpp/Ollama |

## Limitaciones y advertencias

- La licencia "other" heredada de allenai impone condiciones no detalladas en la informacion disponible; es necesario revisar los terminos del modelo base antes de uso comercial.
- El recuento de parametros (9,7B) no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; estas carencias son un caveat importante para produccion.
- Las pruebas del autor son cualitativas y muy limitadas (una multiplicacion y una imagen sintetica); no hay evidencia de rendimiento en tareas complejas de vision o razonamiento.
- La cuantizacion 8-bit con group size 64 introduce una perdida no medida frente al bf16 original; el autor la califica de casi nula sin aportar metricas.
- Esta build es exclusiva para Apple Silicon con mlx-vlm o LM Studio; en otras plataformas hay que usar la build GGUF.
- El modelo esta orientado a SFT de un solo paso ("Single"); no se documenta soporte de agentes multi-paso ni tool calling.
- El repositorio tiene solo 225 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
