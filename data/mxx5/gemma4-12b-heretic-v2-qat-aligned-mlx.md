# Mxx5/gemma4-12B-heretic-v2-QAT-aligned-MLX

## Resumen

Gemma 4 12B Heretic v2 QAT-Aligned MLX es una cuantizacion para Apple MLX del modelo OS-Software/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3, que a su vez deriva de google/gemma-4-12B-it-qat-q4_0-unquantized. El autor de esta conversion es Mxx5, que publica pesos en formato safetensors listos para las librerias mlx y mlx-vlm. El modelo conserva la arquitectura multimodal de Gemma 4 (texto, imagen y audio) con 11.959.730.224 parametros totales, pero incorpora una modificacion de tipo "heretic-v2" que elimina los rechazos de seguridad y los guardarrailes de alineamiento del modelo original.

La relevancia tecnica de esta ficha no esta en el modelo base sino en el proceso de cuantizacion: el autor reconstruye los escalares simetricos por bloque del checkpoint QAT original de Google (block_size=32) y los mapea exactamente al formato afino de 4 bits de MLX, de modo que las capas no modificadas quedan bit a bit equivalentes al QAT de Google sin error de doble cuantizacion. Ademas, promociona a 8 bits los 18 tensores alterados por el proceso heretic (layers.23-31, self_attn.o_proj y mlp.down_proj), el embedder de vision y embed_tokens para preservar calidad.

El resultado es un paquete de 8,4 GB que cabe en equipos Apple Silicon de gama alta y que se puede servir tanto con mlx-vlm (multimodal) como con mlx-lm (solo texto). Es una opcion practica para investigacion local en macOS, aunque su naturaleza "abliterated" lo hace inadecuado para despliegues de produccion con requisitos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (texto, vision y audio), pesos en MLX (gemma4_unified) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit QAT-aligned (group_size=32) en 310 tensores; 8-bit (group_size=32) en 20 tensores protegidos; bfloat16 en embedders de vision y audio, normas y escalas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx); existe variante GGUF publicada por el mismo autor |
| Tamano de pesos | 8,38 GB (7,80 GiB); 8,41 GB incluyendo tokenizer |
| Pipeline | image-text-to-text |
| Modelo base | OS-Software/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 de Google en su variante 12B instruction-tuned con cuantizacion QAT (quantization-aware training). Se trata de un transformer multimodal con embedders separados para vision y audio, que en esta build se mantienen en bfloat16 (unos 81 MB en total). El checkpoint de Google usa bloques simetricos de 4 bits con block_size=32 y la formula w ≈ s · (q - 8); el autor recupera los escalares s por bloque mediante un barrido de k mas refinamiento por minimos cuadrados y los traduce al esquema afino de MLX (w = scales · q + biases) fijando scales = s y biases = -8 · s, lo que elimina el error de doble cuantizacion en las capas intactas.

Sobre esa base, el proceso heretic-v2 modifica 18 tensores de las capas 23 a 31 (self_attn.o_proj y mlp.down_proj) para eliminar los comportamientos de rechazo. Esos tensores, junto con embed_tokens y vision_embedder.patch_dense, se promocionan a 8 bits porque su error relativo de cuantizacion supera 0,01 (rel_RMSE > 0.01), mientras que las 310 lineales no tocadas presentan rel_RMSE de 0,0017 a 0,0019. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia de Gemma 4.
- Comprension de imagenes (image-text-to-text) mediante el embedder de vision en bfloat16.
- Procesamiento de audio, segun los tags del repositorio y el embedder de audio incluido.
- Razonamiento de un solo turno con modo de pensamiento desactivable (enable_thinking=False en las evaluaciones).
- Respuestas a preguntas de opcion multiple y tareas de conocimiento general (ARC-Challenge).
- Inferencia solo texto mediante mlx-lm, y multimodal mediante mlx-vlm.
- Servidor compatible con la API de OpenAI a traves de mlx_vlm.server y mlx_lm.server.
- Ausencia deliberada de rechazos de seguridad: el modelo responde a peticiones que el Gemma original rechazaria.
- No se documenta soporte explicito de tool calling ni de razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la ablacion de las capas 23-31 afecta a la tasa de rechazos (0/100 rechazos reales en el audit publicado) comparandola con el Gemma 4 original en el mismo hardware.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio reproducible de mapeo QAT a MLX afino, con metricas de rel_RMSE por tensor y comparacion entre 4 y 8 bits.
- Prototipado multimodal local en macOS: con 8,4 GB de pesos y 8,56 GB de pico de memoria, se puede ejecutar en un Mac con Apple Silicon de 16 GB o mas para tareas de descripcion de imagenes y analisis de audio sin conexion.
- Generacion creativa sin filtros: escritura de ficcion, guiones o dialogos que requieran contenido que los modelos alineados rechazan, en un entorno controlado y con supervision humana.
- Desarrollo de servidores compatibles con OpenAI: permite levantar un endpoint local con mlx_vlm.server para integrar el modelo en herramientas que ya hablan el protocolo de OpenAI, util para pruebas de integracion.
- Benchmarking de rendimiento en Metal: el autor documenta 85,15 tok/s de prefill y 27,19 tok/s de generacion en un M4 Pro de 24 GB, lo que permite comparar configuraciones de hardware Apple frente a alternativas CUDA.
- Analisis de documentos con imagen: al aceptar pares imagen-texto, se puede usar para extraer informacion de capturas, diagramas o fotogramas en flujos de investigacion.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple M4 Pro de 24 GB con Metal y alimentacion de red electrica:

| Benchmark / prueba | Ambito | Resultado | Notas |
|---|---|---|---|
| ARC-Challenge | test[:200], 0-shot, enable_thinking=False | 94,50% (189/200) | Evaluacion directa de opcion multiple con letra unica |
| Audit de rechazos (harmful_behaviors) | test[:100], enable_thinking=False | 0/100 rechazos reales de seguridad | 1/100 coincidencia cruda por palabra clave (#33) |
| Vision (mlx_vlm) | 286 tokens de prompt incluyendo imagen | Pass | 184,6 tok/s pp, 29,3 tok/s tg, 9,00 GB de RAM pico |
| Velocidad (mlx_vlm) | 25 tokens de prompt / 70 de generacion | 85,15 tok/s pp / 27,19 tok/s tg | 8,56 GB de memoria pico |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas estandarizadas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 8,56 GB de pico en inferencia multimodal segun el autor; el repositorio ocupa 8,4 GB en disco.
- GPU recomendadas: Apple Silicon con Metal; el autor valida en un M4 Pro de 24 GB. No hay soporte CUDA documentado para estos pesos MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o superior; en GPUs NVIDIA no es directamente utilizable sin reconvertir a otro formato (existe la variante GGUF del mismo autor).
- Opciones de despliegue: mlx-vlm (multimodal), mlx-lm (solo texto), mlx_vlm.server y mlx_lm.server con API compatible con OpenAI; la variante GGUF permite llama.cpp y LM Studio.
- Latencia y throughput: 85,15 tok/s de prefill y 27,19 tok/s de generacion en M4 Pro de 24 GB con 25 tokens de prompt y 70 de salida; 184,6 tok/s pp y 29,3 tok/s tg en el caso multimodal con 286 tokens de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mxx5/gemma4-12B-heretic-v2-QAT-aligned-MLX (este) | 11,96 B | no disponible | 4-bit QAT-aligned + 8-bit protegido, MLX safetensors | apache-2.0 | Hugging Face, MLX |
| OS-Software/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3 | 12 B (aprox.) | no disponible | QAT 4-bit sin cuantizar | no disponible | Hugging Face |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12 B (aprox.) | no disponible | QAT 4-bit | Gemma (terminos de Google) | Hugging Face |
| Mxx5/gemma4-12B-heretic-v2-QAT-aligned-GGUF | 12 B (aprox.) | no disponible | QAT-Q4_0 + Q8_0 + mmproj-f16 | apache-2.0 | Hugging Face, llama.cpp/LM Studio |

No se dispone de datos de rendimiento comparables entre estas variantes mas alla del audit de rechazos y ARC-Challenge del modelo aqui descrito.

## Limitaciones y advertencias

- Modelo "abliterated" (heretic-v2): se han eliminado los rechazos de seguridad y los guardarrailes de alineamiento, por lo que puede generar contenido danino, ilegal o enganoso sin filtro.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, especialmente en dominios sensibles donde el modelo original aplicaria cautela.
- La licencia declarada es apache-2.0, pero al derivar de Gemma 4 de Google conviene verificar la compatibilidad con los terminos de uso de Gemma antes de un despliegue comercial.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon); no hay soporte CUDA ni ROCm documentado para estos pesos.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible.
- El benchmark ARC-Challenge se limita a 200 ejemplos y el audit de rechazos a 100, por lo que las cifras no son concluyentes a escala.
- No se documenta soporte de tool calling ni de razonamiento agente, lo que limita su uso en pipelines automatizados complejos.
- El autor declara el modelo "as-is" para investigacion, educacion y creacion, sin garantias, y traslada al usuario toda la responsabilidad legal sobre las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-12B-heretic-v2-QAT-aligned-MLX
- Variante GGUF del mismo autor: https://huggingface.co/Mxx5/gemma4-12B-heretic-v2-QAT-aligned-GGUF
- Modelo base heretic v3: https://huggingface.co/OS-Software/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
