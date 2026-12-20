# BlinkDL/rwkv7-g1

## Resumen

RWKV7-G1, tambien conocido como "GooseOne", es una familia de modelos de lenguaje de tipo RNN pura (no transformer) desarrollada por BlinkDL. Se publica como modelos BASE preentrenados con datos web, codigo, datos sinteticos y datos de instrucciones, chat y razonamiento, por lo que estan pensados para post-entrenamiento y ajuste fino. La arquitectura RWKV-7 sustituye la atencion cuadratica por un mecanismo recurrente con estado constante, lo que permite inferencia con velocidad y VRAM constantes independientemente de la longitud de la secuencia.

La relevancia actual del modelo radica en su eficiencia: segun el autor, con el motor Albatross en una RTX 5090 alcanza 145+ token/s en decodificacion fp16 con batch 1, 10250+ token/s con batch 960 y 11289 token/s en prefill con batch 1, siempre con velocidad y memoria constantes. La familia cubre varios tamanos (0.1B, 0.4B, 1.5B, 2.9B y 7.2B), con soporte multilingue en 12 idiomas, licencia Apache 2.0 y disponibilidad en formatos safetensors, GGUF y paquetes para movil y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (RNN pura recurrente, sin atencion cuadratica) |
| Parametros totales | Familia de 0.1B, 0.4B, 1.5B, 2.9B y 7.2B (configuraciones L12-D768, L24-D1024, L24-D2048, L32-D2560 y L32-D4096) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado recurrente de tamano fijo; el autor no publica una ventana maxima) |
| Tipos de cuantizacion | fp16 en el repo; versiones GGUF y modelos moviles disponibles en repos de terceros |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), safetensors y GGUF |

## Arquitectura y entrenamiento

RWKV-7 es una arquitectura de red neuronal recurrente pura que mantiene un estado de tamano constante en lugar de una cache KV creciente. Esto elimina el coste cuadratico de la atencion y permite decodificacion con velocidad y VRAM constantes, como demuestran las cifras del autor en RTX 5090. La variante "rwkv7a" incorpora DeepEmbed, segun la model card.

El preentrenamiento combina datos web, codigo, datos sinteticos y datos de instrucciones, chat y razonamiento. Los datasets citados son FineWeb-Edu, DCLM-baseline-1.0, SlimPajama-627B, The Pile, StarCoderData y OSCAR-2301. No se publica el numero total de tokens de entrenamiento ni detalles de RLHF o DPO en la informacion disponible. La model card incluye plantillas especificas para chat, modo think, function calling, agentes y relleno de codigo (FIM) con el token especial "✿", que se tokeniza siempre como un unico token.

## Capacidades

- Generacion de texto causal en 12 idiomas (en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar).
- Razonamiento con modo think, incluyendo variantes de longitud ("think", "think a bit", "think a lot") y un "fake think" recomendado por el autor.
- Function calling y tool calling mediante plantillas JSON documentadas, con temperatura 0 y top-p 0 para mayor determinismo.
- Soporte de agentes y razonamiento multi-paso, con plantillas especificas para tool_call y tool_response.
- Relleno de codigo (FIM) para texto y codigo en modelos G1c y posteriores.
- Generacion de codigo y datos sinteticos, dado que StarCoderData forma parte del entrenamiento.
- Inferencia en movil y escritorio mediante RWKV Chat, y despliegue en Ollama via GGUF.
- Eficiencia constante: velocidad y VRAM no crecen con la longitud de la secuencia.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con coste de memoria constante gracias a su estado recurrente, lo que abarata sesiones largas frente a transformers con cache KV creciente.
- Generacion de codigo en produccion: soporta FIM y tool calling, por lo que puede integrarse en pipelines de CI/CD para autocompletar codigo, generar tests o invocar herramientas externas mediante JSON.
- Agentes autonomos: las plantillas de tool_call y tool_response permiten construir agentes multi-paso que consultan APIs (calendario, clima, precios) y encadenan resultados.
- Despliegue en movil y edge: los modelos de 0.1B a 1.5B en GGUF caben en dispositivos moviles mediante RWKV Chat o rwkv-mobile, con inferencia local sin nube.
- Procesamiento de documentos largos en streaming: al mantener estado constante, es adecuado para resumir o clasificar flujos de texto continuos sin penalizacion por longitud.
- Razonamiento en entornos con VRAM limitada: el modo think y las variantes de longitud permiten ajustar el esfuerzo de razonamiento segun el presupuesto de computo.
- Servicio de alto throughput por lotes: con 10250+ token/s en batch 960 en RTX 5090, es apto para tareas de generacion masiva offline como etiquetado o aumentacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a UncheatableEval para evaluar el rendimiento en modelado de lenguaje. Si se publican cifras de rendimiento de inferencia en RTX 5090 con el motor Albatross:

| Escenario | Rendimiento |
|---|---|
| Decodificacion fp16 bsz1 | 145+ token/s |
| Decodificacion fp16 bsz960 | 10250+ token/s |
| Decodificacion fp16 bsz320 | 9650+ token/s |
| Prefill fp16 bsz1 | 11289 token/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 bytes por parametro en fp16 (unos 14,4 GB para el 7.2B, 5,8 GB para el 2.9B, 3 GB para el 1.5B, 0,8 GB para el 0.4B y 0,2 GB para el 0.1B), mas el estado recurrente de tamano fijo. Las versiones GGUF reducen el requisito segun la cuantizacion.
- GPU recomendadas: RTX 5090 para el 7.2B en fp16 con el motor Albatross; A100 y H100 para despliegues de mayor escala; RTX 4090 y similares para el 7.2B cuantizado o modelos de 1.5B a 2.9B en fp16.
- Cabe en GPU de consumo: si, el 0.1B a 1.5B en fp16 y el 7.2B en GGUF cuantizado.
- Opciones de despliegue: Albatross (motor eficiente del autor), paquete pip `rwkv`, llama.cpp via GGUF, Ollama (repos shoumenchougou y mollysama), rwkv-mobile y RWKV Chat.
- Latencia y throughput: 145+ token/s en bsz1 y 11289 token/s en prefill con RTX 5090, con velocidad y VRAM constantes independientemente de la longitud.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1 | RNN pura (RWKV-7) | 0.1B a 7.2B | No disponible (estado constante) | Apache 2.0 | HF, GGUF, Ollama, movil |
| Mamba / SSM comparables | SSM | Variable | Variable | Variable | No disponible en la informacion |
| Transformers de 7B (p. ej. Llama) | Transformer | 7B | 8K-128K segun modelo | Variable | No disponible en la informacion |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Son modelos BASE preentrenados: requieren post-entrenamiento o ajuste fino para uso conversacional fiable.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados en la informacion disponible.
- El tokenizer se ve afectado por espacios al final del prompt: el autor advierte de que hay que eliminar espacios finales o se obtienen respuestas en otro idioma.
- No se documenta una longitud de contexto maxima; el estado recurrente es de tamano fijo y puede perder informacion en secuencias muy largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es base y no incluye garantias de seguridad.
- El autor recomienda usar siempre los ultimos modelos de la familia, ya que versiones posteriores mejoran en todo.
- La decodificacion requiere parametros especificos (temp, top-p, penalizaciones) para funcionar bien; no son ajustes genericos de transformer.

## Enlaces

- Hugging Face: https://huggingface.co/BlinkDL/rwkv7-g1
- Web y demo Gradio: https://rwkv.com/
- GUI recomendada (Albatross): https://github.com/BlinkDL/Albatross/blob/main/faster3a_2607/app4b.py
- RWKV Chat web: https://rwkv.halowang.cloud/
- RWKV Chat repo: https://github.com/RWKV-APP/RWKV_APP
- Safetensors: https://huggingface.co/RWKV
- GGUF (coleccion): https://huggingface.co/collections/shoumenchougou/rwkv7-gxx-gguf
- GGUF y modelos moviles: https://huggingface.co/HaloWang/rwkv-weights y https://huggingface.co/mollysama/rwkv-mobile-models
- Ollama: https://ollama.com/shoumenchougou y https://ollama.com/mollysama
- Script pth a GGUF: https://github.com/shoumenchougou/rwkv-pth-to-gguf
- Script antiguo pth a GGUF: https://github.com/MollySophia/rwkv-mobile/blob/master/converter/convert_rwkv_pth_to_gguf.py
- Entrenamiento: https://github.com/BlinkDL/RWKV-LM y https://github.com/Joluck/RWKV-PEFT
- Inferencia eficiente (Albatross): https://github.com/BlinkDL/Albatross
- Paquete pip rwkv: https://pypi.org/project/rwkv/
- Inferencia movil: https://github.com/MollySophia/rwkv-mobile
- Mejores practicas para agentes: https://agent.objects.rwkvos.com/en
- Ejemplo de evaluacion: https://github.com/BlinkDL/Albatross/blob/main/faster3a_2605/eval_gpqa_diamond.py
- Guia de prompts: https://github.com/BlinkDL/RWKV-LM/blob/main/RWKV-v7/RWKV7-G1x-templates.txt
- UncheatableEval: https://huggingface.co/spaces/Jellyfish042/UncheatableEval
