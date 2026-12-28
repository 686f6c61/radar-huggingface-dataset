# litert-community/InternVL3-1B

## Resumen

InternVL3-1B es el modelo de vision-lenguaje mas pequeno de la familia InternVL3, desarrollado originalmente por OpenGVLab y convertido por la comunidad litert-community al formato LiteRT-LM (`.litertlm`) para inferencia on-device. Combina un codificador visual InternViT-300M con un decodificador de lenguaje Qwen2.5-0.5B, lo que permite procesar imagenes y texto completamente offline en dispositivos moviles y de borde.

La conversion cuantiza el decodificador a int4 (bloque-32 simetrico con OCTAV) y el codificador visual a int8, reduciendo el peso del archivo a aproximadamente 739 MB. El modelo acepta imagenes de 448x448 (que se traducen a 256 tokens visuales) y mantiene una ventana de contexto de 2048 tokens.

Su relevancia radica en que demuestra que un VLM funcional puede ejecutarse en un telefono de gama alta con latencias de decodificacion superiores a 100 tokens por segundo en GPU, habilitando casos de uso como descripcion de imagenes, accesibilidad y analisis visual en tiempo real sin conexion a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: InternViT-300M (vision) + pixel-shuffle + MLP projector + Qwen2.5-0.5B (decoder) |
| Parametros totales | ~1B (base: OpenGVLab/InternVL3-1B); vision encoder ~300M + decoder ~0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (KV cache) |
| Tipos de cuantizacion | Decoder int4 (simetrico, blockwise-32 + OCTAV), embeddings INT8 externalizados, encoder visual int8 |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo unico de ~739 MB |

## Arquitectura y entrenamiento

InternVL3-1B sigue el patron de la familia InternVL3: un encoder de vision InternViT-300M seguido de un modulo de pixel-shuffle y un projector MLP que traduce las caracteristicas visuales al espacio de embeddings del decoder de lenguaje. El decoder es Qwen2.5-0.5B, un transformer de 24 capas y dimension 896. Cada imagen se redimensiona a 448x448 con normalizacion ImageNet integrada en el encoder, y se convierte en 256 tokens visuales.

La version publicada por litert-community es una conversion cuantizada y reescrita del modelo base OpenGVLab/InternVL3-1B. El 15 de noviembre de 2026 se reemplazo el archivo por uno cuyo grafo de prefill/decode fue reescrito para GPU sin modificar los pesos. El vocabulario tiene 151.674 tokens (no multiplo de 4), lo que provoca un aviso de `TopK` en backend GPU porque los ids 151672 y 151673 corresponden a las etiquetas `<box>` y `</box>`. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y descripcion de imagenes (pipeline image-text-to-text).
- Razonamiento visual basico: responder preguntas sobre el contenido de una imagen.
- Inferencia totalmente offline en dispositivos de borde.
- Soporte de ejecucion en CPU o GPU segun el backend seleccionado en LiteRT-LM.
- Capacidad multimodal limitada a una imagen de entrada por prompt (448x448).
- No se indica soporte de tool calling, function calling ni agentes en la informacion disponible.
- No se indica modo de razonamiento explicito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Descripcion de imagenes para accesibilidad: el modelo genera una frase descriptiva de una foto en un telefono, util para lectores de pantalla en entornos sin conexion.
- Analisis visual en campo: tecnicos que fotografian equipos o componentes y necesitan una identificacion basica en zonas sin cobertura.
- Asistentes moviles de preguntas y respuestas sobre fotos: el usuario adjunta una imagen y pregunta por detalles concretos dentro de la ventana de 2048 tokens.
- Clasificacion y etiquetado rapidos en el dispositivo: procesar lotes de imagenes localmente para evitar envio a la nube y cumplir con requisitos de privacidad.
- Prototipado de aplicaciones VLM en Android: validar pipelines multimodales con LiteRT-LM antes de pasar a modelos mas grandes como InternVL3-2B.
- Educacion y demos offline: explicar el contenido de diagramas o fotografias en entornos sin conectividad.
- Filtrado previo en pipelines de vision: usar el modelo como primera etapa para descartar imagenes irrelevantes antes de un modelo mayor en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de rendimiento en dispositivo:

| Dispositivo | Runtime | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 (archivo anterior) | LiteRT-LM 0.16.0 | GPU | 85,4 tok/s | 1456 tok/s | 150 ms |
| Galaxy S26 (archivo anterior) | LiteRT-LM 0.16.0 | CPU | 81,7 tok/s | 359 tok/s | 680 ms |
| Galaxy S26 (archivo actual) | LiteRT-LM v0.19.0 | GPU | 111,9 tok/s | 1941 tok/s (1024 tokens) | no disponible |

En el archivo anterior se reportaron 1063 operadores delegados en GPU (2026-08-24).

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa ~739 MB; cabe en memoria en dispositivos con al menos 1-2 GB libres.
- GPUs recomendadas: no se indican GPUs de escritorio; el caso principal es el movil de borde (Galaxy S26 como referencia).
- Cabe en GPU consumer: si, como archivo de ~739 MB; en GPU de escritorio no hay mediciones publicadas en la informacion disponible.
- Opciones de despliegue: LiteRT-LM (`pip install litert-lm`), ejecutable `litert-lm` CLI con `--from-huggingface-repo`; backends `--backend cpu|gpu` y `--vision-backend cpu|gpu`.
- Latencia: TTFT de 150 ms (GPU) y 680 ms (CPU) en Galaxy S26 con el archivo anterior; throughput GPU de 111,9 tok/s en el archivo actual.
- Advertencias tecnicas: con `--backend gpu --vision-backend gpu` en Mac falla el encoder visual por delegacion incompleta (operadores BROADCAST_TO y GATHER_ND); en backend GPU aparece el aviso `TopK requires src tensor C dimension to be divisible by 4.` por el vocabulario; con `--top-k 1` la redaccion de respuestas varia entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3-1B (litert-community) | ~1B (300M vision + 0.5B decoder) | 2048 | `.litertlm` | Apache-2.0 | HF (litert-community) |
| OpenGVLab/InternVL3-1B | ~1B | no disponible en esta ficha | safetensors (original) | Apache-2.0 | HF (OpenGVLab) |
| InternVL3-2B-LiteRT (litert-community/InternVL3-2B) | mayor que 1B | no disponible | `.litertlm` | no disponible en esta ficha | HF (litert-community) |

No se dispone de datos de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- Ventana de contexto de solo 2048 tokens: limita conversaciones largas y descripciones extensas.
- Entrada visual fija a una imagen de 448x448: pierde detalle en imagenes de alta resolucion o documentos con texto pequeno.
- No se declaran idiomas soportados; el rendimiento multilingue no esta garantizado.
- Riesgo de alucinacion propio de un VLM de ~1B en tareas de descripcion detallada.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base OpenGVLab/InternVL3-1B.
- Vocabulario no multiplo de 4 genera un aviso de `TopK` en backend GPU y puede alterar la seleccion del token en decodificacion greedy.
- Backend GPU del encoder visual incompleto en Mac (operadores BROADCAST_TO y GATHER_ND no soportados por el delegado GPU).
- Con `--top-k 1` se observo variabilidad en la redaccion entre ejecuciones, no diagnosticada por el autor.
- Las mediciones de rendimiento corresponden a un dispositivo concreto (Galaxy S26) y a versiones especificas de LiteRT-LM; no son extrapolables sin verificacion.
- Requiere Python 3.10 o superior para litert-lm 0.20.0/0.20.1; en macOS con Python 3.9.6 el `pip install` falla.
- Posibles errores de descarga (bus error, exit status 138, o `too large for file size`) segun se advierte en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/InternVL3-1B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B
- Version 2B: https://huggingface.co/litert-community/InternVL3-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/internvl3-1b/CARD.md
- Imagen de ejemplo COCO: http://images.cocodataset.org/val2017/000000039769.jpg
