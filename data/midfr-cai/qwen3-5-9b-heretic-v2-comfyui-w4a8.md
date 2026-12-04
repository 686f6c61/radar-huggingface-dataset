# MidFR-CAI/Qwen3.5-9B-heretic-v2-ComfyUI-W4A8

## Resumen

Qwen3.5-9B-heretic-v2-ComfyUI-W4A8 es una cuantizacion GPTQ del modelo trohrbaugh/Qwen3.5-9B-heretic-v2, un fine-tune "heretic" (descensurado) de la familia Qwen3.5 de 9B parametros de Alibaba. El autor, MidFR-CAI, lo publica en el formato nativo de ComfyUI `asym_w4a8_int8` para que funcione como reemplazo directo de `qwen3.5_9b_w4a8_gptq.safetensors`, el potenciador de prompts de imagen MiniMax H3.

El objetivo del artefacto no es servir como modelo conversacional general, sino como text encoder cuantizado dentro de un flujo de ComfyUI: se carga en `ComfyUI/models/text_encoders/` y se selecciona en el nodo `CLIPLoader` con tipo `minimax`. La cuantizacion reduce el peso del repositorio a 7,3 GB, manteniendo las torres de vision y las normas en BF16.

La relevancia es acotada pero practica: permite ejecutar un modelo de 9B en GPUs de consumo para generacion y edicion de prompts de imagen, con un error de calibracion medido (proxy de error de salida por capa de 0,0012 para GPTQ frente a 0,0047 para round-to-nearest). No hay datos publicados de benchmarks de calidad ni de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, con torre de vision y modulo mtp) |
| Parametros totales | 9B (nominal, segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 GPTQ (`asym_w4a8_int8`, group size 16, ConvRot 256, codebook Lloyd-Max, escalas de grupo FP8); `embed_tokens`/`lm_head` en `int8_tensorwise`; vision tower, normas y `in_proj_a/b` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ComfyUI text encoder) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune "heretic" de Qwen3.5-9B, es decir, una variante con las capas de rechazo y alineacion de seguridad atenuadas o eliminadas. La model card no detalla el proceso de entrenamiento del fine-tune original, ni el volumen de tokens, ni si hubo RLHF o DPO. El repositorio incluye una torre de vision y un modulo `mtp.*` copiado del Qwen/Qwen3.5-9B original (no presente en el repo heretic y no usado por ComfyUI).

La innovacion tecnica de esta ficha es la cuantizacion: lineales del modelo de lenguaje en `asym_w4a8_int8` con GPTQ y calibracion sobre 16 muestras del system prompt del potenciador de edicion MiniMax H3 mas 112 muestras de wikitext-2 de 2048 tokens cada una. Las escalas de grupo son FP8 y se aplica ConvRot (rotacion de Hadamard) con tamano 256. El resultado es un proxy de error medio por capa de 0,0012, aproximadamente cuatro veces menor que el round-to-nearest (0,0047). Los tensores conservan nombres, dtypes y formas del fichero original, lo que garantiza compatibilidad directa.

## Capacidades

- Generacion de texto y enriquecimiento de prompts de imagen en el ecosistema ComfyUI (caso de uso principal declarado).
- Edicion de prompts mediante instrucciones, segun el system prompt del edit-enhancer MiniMax H3 usado en calibracion.
- Procesamiento de vision: la torre visual se mantiene en BF16, por lo que conserva capacidad multimodal del modelo base.
- Modelo descensurado ("heretic"): menor tendencia a rechazar peticiones, lo que implica menor alineacion de seguridad.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Potenciacion de prompts en ComfyUI: cargar el safetensors en `CLIPLoader` (tipo `minimax`) para reescribir y enriquecer prompts de imagen antes de pasarlos al pipeline de difusion; es el proposito declarado del artefacto.
- Edicion iterativa de prompts: usar el modelo como edit-enhancer para transformar instrucciones breves en descripciones detalladas, aprovechando la calibracion especifica sobre ese system prompt.
- Sustitucion directa del fichero oficial: reemplazar `qwen3.5_9b_w4a8_gptq.safetensors` sin cambios en el grafo, ya que mantiene nombres, dtypes y formas de tensor.
- Flujos de generacion de imagen en GPU de consumo: el peso de 7,3 GB permite cargar el text encoder en tarjetas de 12-16 GB junto al modelo de difusion, algo inviable con pesos BF16.
- Experimentacion con modelos descensurados: investigacion sobre comportamiento de modelos sin capas de rechazo en tareas creativas, con la advertencia de seguridad correspondiente.
- Generacion de descripciones visuales: si se explota la torre de vision en BF16, puede emplearse para captioning o descripcion de imagenes de referencia dentro del mismo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es el error de calibracion de la cuantizacion: proxy de error medio por capa de 0,0012 (GPTQ) frente a 0,0047 (round-to-nearest).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 7,3 GB en disco; en inferencia se necesita espacio adicional para el contexto y las activaciones, por lo que se recomienda al menos 10-12 GB de VRAM para el text encoder.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080, A100 o H100; cualquier GPU con 12 GB o mas deberia poder cargarlo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070 Ti y superiores, siempre que quede VRAM libre para el modelo de difusion.
- Despliegue: ComfyUI (ruta `models/text_encoders/`, nodo `CLIPLoader` con tipo `minimax`). El formato `asym_w4a8_int8` es nativo de ComfyUI; no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-heretic-v2-ComfyUI-W4A8 | 9B | no disponible | W4A8 GPTQ (ComfyUI) | Apache 2.0 | Hugging Face |
| trohrbaugh/Qwen3.5-9B-heretic-v2 (base) | 9B | no disponible | BF16 | no disponible | Hugging Face |
| qwen3.5_9b_w4a8_gptq.safetensors (oficial ComfyUI) | 9B | no disponible | W4A8 GPTQ | no disponible | ComfyUI |

## Limitaciones y advertencias

- Modelo "heretic": la atenuacion de la alineacion de seguridad aumenta el riesgo de generar contenido inapropiado, ofensivo o danino; no recomendado en produccion orientada al usuario final sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de 9B y agravado por la cuantizacion a 4 bits en los pesos.
- Perdida de calidad por cuantizacion: aunque el error medido es bajo (0,0012), es un proxy de calibracion y no una evaluacion de calidad generativa.
- El modulo `mtp.*` se copia del Qwen3.5-9B original y no se usa en ComfyUI; no debe asumirse su funcionalidad.
- Compatibilidad limitada: el formato `asym_w4a8_int8` esta pensado para ComfyUI; otros runtimes pueden no cargarlo.
- Idiomas y contexto no declarados: no hay informacion sobre cobertura linguistica ni ventana de contexto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base heretic puede arrastrar obligaciones o restricciones no documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/MidFR-CAI/Qwen3.5-9B-heretic-v2-ComfyUI-W4A8
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
