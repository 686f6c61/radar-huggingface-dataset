# JW-Hubs/gemma-4-12B-it-W4A16-AutoRound

## Resumen

Gemma 4 12B IT W4A16 AutoRound es una version cuantizada a 4 bits de los pesos (activaciones en 16 bits) del modelo multimodal google/gemma-4-12B-it, publicada por el usuario JW-Hubs. El objetivo es reducir el peso del modelo base para facilitar su despliegue en entornos con VRAM limitada sin renunciar a las capacidades multimodales de texto, imagen y audio del modelo original. La cuantizacion se ha realizado con el framework AutoRound de Intel, en modo RTN (`iters: 0`), y se distribuye en tres formatos: AutoRound estandar, AWQ y GPTQ.

El modelo base, Gemma 4 12B Unified, emplea una arquitectura multimodal sin codificadores separados: en lugar de un ViT o un encoder de audio dedicado, proyecta parches de imagen y formas de onda de audio directamente al espacio de embeddings del transformer decoder-only mediante capas lineales ligeras. Esto lo hace especialmente adecuado para cuantizacion weight-only, ya que las capas de proyeccion multimodal se mantienen en precision completa (`quant_nontext_module: False`), preservando la calidad de las entradas no textuales.

La relevancia de esta publicacion radica en que ofrece una via practica para servir un modelo multimodal de 12B en una unica GPU de 48 GB (la cuantizacion se genero en una NVIDIA L40) con vLLM, manteniendo las capas de vision y audio intactas. La licencia declarada es Apache 2.0. Nota: el recuento de parametros reportado en safetensors (1.059.782.656) resulta inconsistente con la denominacion "12B" del modelo base; se reproduce tal cual en la tabla de especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal unificado (sin encoder de vision/audio separado; proyeccion lineal de parches de imagen y audio al espacio de embeddings) |
| Parametros totales | 1.059.782.656 segun safetensors (la denominacion comercial del base es 12B; dato inconsistente) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), group_size 128, simetrica; variantes AutoRound, AWQ y GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensor_type: q4) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con arquitectura multimodal "unified": no incorpora un codificador visual tipo ViT ni un encoder de audio tipo Whisper. En su lugar, los parches de imagen y las formas de onda de audio se proyectan directamente al espacio de embeddings del LLM mediante capas lineales ligeras, de modo que texto, imagen y audio se procesan de forma nativa en un unico decodificador. Esta decision de diseno reduce el numero de modulos y hace que la cuantizacion weight-only afecte principalmente al tronco del transformer.

Sobre el proceso de cuantizacion: se aplico AutoRound de Intel con `group_size: 128`, simetria activada, `iters: 0` (modo RTN, requerido segun el autor para la estabilidad de las capas multimodales nativas de Gemma 4), `nsamples: 256` y `seqlen: 2048`. La clave es `quant_nontext_module: False`, que mantiene las capas de proyeccion lineal de vision y audio en precision completa. El entorno empleado fue PyTorch 2.10.0+cu128, CUDA 12.8 y una NVIDIA L40 de 48 GB. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base (Gemma 4 12B IT, ajustado para instrucciones).
- Procesamiento de imagen: entrada de parches visuales proyectados directamente al espacio de embeddings del LLM.
- Procesamiento de audio: entrada de formas de onda proyectadas de forma nativa, sin encoder dedicado.
- Capacidades multimodales conservadas tras la cuantizacion gracias a la proteccion de las capas no textuales.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un asistente multimodal en una unica GPU de 48 GB: la cuantizacion W4A16 reduce el peso del modelo base y permite servirlo con vLLM usando la imagen `vllm-openai:gemma4-unified` como API compatible con OpenAI.
- Analisis de imagenes en produccion con VRAM contenida: al mantener las proyecciones visuales en precision completa, el modelo puede recibir imagenes y responder preguntas sobre ellas sin el coste de memoria de un ViT separado.
- Transcripcion y comprension de audio integrada: la entrada nativa de formas de onda permite construir pipelines de audio a texto y de preguntas sobre audio en el mismo endpoint que el texto.
- Atencion al cliente multimodal: un unico modelo puede gestionar conversaciones de texto, adjuntos de imagen (capturas, fotos de producto) y notas de voz, simplificando la infraestructura frente a pipelines con varios modelos especializados.
- Prototipado e investigacion en entornos academicos: el formato safetensors cuantizado y la licencia Apache 2.0 facilitan la experimentacion con modelos multimodales en laboratorios con GPUs de gama alta pero no de ultima generacion.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicarse variantes AutoRound, AWQ y GPTQ del mismo base, permite medir el impacto de cada formato en la calidad multimodal y en el throughput.
- Servicio de inferencia con API compatible con OpenAI: el ejemplo de Docker con `--port 8000` y `--quantization autoround` permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 7,8 GB en safetensors cuantizados a 4 bits; para inferencia con KV cache y contexto de 4096 tokens conviene reservar margen adicional, aunque no se dispone de una cifra oficial.
- GPU empleada para la cuantizacion: NVIDIA L40 (48 GB).
- GPU recomendadas: L40, A100, H100 para produccion; cabe en GPUs consumer de gama alta con VRAM suficiente, aunque no se confirma en la informacion disponible.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:gemma4-unified` y `--quantization autoround` (o `awq` / `gptq` segun la variante), `--max-model-len 4096`, `--trust-remote-code`.
- Otros motores (llama.cpp, Ollama, TGI): no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| JW-Hubs/gemma-4-12B-it-W4A16-AutoRound | 1.059.782.656 segun safetensors (base 12B) | no disponible (ejemplo a 4096) | Texto, imagen, audio | Apache 2.0 | safetensors q4 |
| google/gemma-4-12B-it (base) | 12B (segun denominacion) | no disponible | Texto, imagen, audio | no disponible en esta ficha | safetensors |
| JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-AWQ | idem | idem | Texto, imagen, audio | Apache 2.0 | AWQ |
| JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-GPTQ | idem | idem | Texto, imagen, audio | Apache 2.0 | GPTQ |

No se dispone de datos de rendimiento comparado con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de safetensors (1.059.782.656) no cuadra con la denominacion "12B" del modelo base; conviene verificar el checkpoint antes de dimensionar infraestructura.
- La cuantizacion a 4 bits puede degradar la calidad en tareas sensibles, especialmente en razonamiento y generacion de codigo, aunque las capas multimodales se hayan protegido.
- El autor indica que el modo RTN (`iters: 0`) es obligatorio para la estabilidad en Gemma 4; otras configuraciones de AutoRound podrian no funcionar correctamente.
- Requiere una imagen de vLLM especifica (`gemma4-unified`) y `--trust-remote-code`; no se confirma compatibilidad con llama.cpp, Ollama o TGI.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base.
- La licencia declarada es Apache 2.0, pero conviene revisar los terminos del modelo base google/gemma-4-12B-it antes de uso comercial.
- El modelo tiene pocas descargas (37) y 0 likes; es una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/JW-Hubs/gemma-4-12B-it-W4A16-AutoRound
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante AWQ: https://huggingface.co/JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-AWQ
- Variante GPTQ: https://huggingface.co/JW-Hubs/gemma-4-12B-it-W4A16-AutoRound-GPTQ
- AutoRound (Intel): no disponible en la informacion proporcionada
- vLLM: no disponible en la informacion proporcionada
