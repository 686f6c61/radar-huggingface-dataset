# 3MPER0RR/NemoChonk-Nano-95B-A7B-BF16-MXFP4-3MPER0RR-Abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-BF16-MXFP4-3MPER0RR-Abliterated-GGUF es una conversión a formato GGUF del checkpoint abliterado de KitaniAI, derivado a su vez del modelo Mistral NemoChonk Nano 95B A7B Preview de Mistral AI. Se trata de un modelo de mezcla de expertos (MoE) con 95.200 millones de parámetros totales y 6.700 millones activos por token, lo que permite una inferencia mucho más económica que un modelo denso de tamaño equivalente. La conversión, realizada por el usuario 3MPER0RR, preserva los pesos de expertos en MXFP4 y exporta el resto de tensores en BF16 y F32.

El modelo está pensado para su uso en `llama.cpp` y herramientas compatibles, con una ventana de contexto heredada de la especificación original de hasta 1 millón de tokens. La variante "Abliterated" indica que se ha aplicado una técnica de abliteración para eliminar direcciones de rechazo en el espacio de activaciones, lo que suele reducir las negativas del modelo a responder ciertas peticiones. El pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales, aunque la model card advierte que el soporte de imagen no ha sido validado de forma independiente para esta conversión concreta.

La relevancia de esta ficha radica en que documenta una conversión comunitaria reciente (diciembre de 2026) de un modelo MoE de gran tamaño a un formato cuantizado híbrido que cabe en 55,8 GiB, lo que lo hace desplegable en hardware de gama alta de consumo o en servidores con una o dos GPU profesionales. No obstante, al tratarse de una conversión sin validación de inferencia extremo a extremo, debe evaluarse con cautela antes de usarla en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NemoChonk (MoE, identificada como `nemochonk` por el lector GGUF) |
| Parámetros totales | 95,2B (98.492.739.727 según metadatos del Hub) |
| Parámetros activos | 6,7B |
| Longitud de contexto | Hasta 1M tokens (especificación upstream; el soporte real depende de la implementación) |
| Tipos de cuantización | Híbrida: MXFP4 (expertos), BF16 y F32 (resto de tensores); no es una cuantización uniforme tipo Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (2 shards, 55,784 GiB totales) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos denominada NemoChonk, con 512 expertos enrutados y 6,7B de parámetros activos sobre un total de 95,2B. Esta proporción de activación (aproximadamente el 7% del total) es coherente con diseños MoE de tipo sparse, donde cada token activa solo un subconjunto de expertos, reduciendo el coste computacional por token frente a un modelo denso del mismo tamaño. La conversión GGUF conserva los pesos de expertos originales en MXFP4 (58 tensores, 46,219 GiB, ~82,88% del almacenamiento) y exporta los 405 tensores restantes en BF16 (9,367 GiB) y 612 tensores en F32 (0,180 GiB), sumando 1.075 tensores en total.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La variante "Abliterated" implica una modificación post-entrenamiento orientada a suprimir comportamientos de rechazo, pero la model card no detalla el método exacto ni el impacto en capacidades. La conversión fue validada estructuralmente con el lector GGUF de `llama.cpp` (cabeceras, metadatos de arquitectura, enumeración de tensores y auditoría de distribución), pero no se ha realizado una evaluación de perplejidad, benchmarks ni inferencia extremo a extremo.

## Capacidades

- Generación de texto conversacional (pipeline declarado: `image-text-to-text`).
- Razonamiento y generación de código: capacidades esperables por herencia del modelo base Mistral, aunque no validadas en esta conversión.
- Capacidades multimodales (entrada de imagen): el pipeline lo declara, pero la model card advierte que el soporte de imagen no ha sido validado independientemente para este GGUF.
- Soporte de tool calling / function calling: no disponible (no confirmado en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingües: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Contexto largo: hasta 1M tokens según especificación upstream, sujeto a la implementación de inferencia.

## Casos de uso

- **Inferencia local en hardware de gama alta**: con 55,8 GiB en dos shards, el modelo puede cargarse en una GPU con 64-80 GB de VRAM o en un sistema con dos GPU de 48 GB, usando `llama.cpp` con soporte de arquitectura NemoChonk. Es adecuado para desarrolladores que quieren probar un MoE de 95B sin infraestructura de centro de datos.
- **Procesamiento de documentos largos**: la ventana de hasta 1M tokens (si la implementación la soporta) permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- **Asistentes conversacionales autoalojados**: el pipeline conversacional y la variante abliterada lo hacen apto para despliegues donde se quiere un asistente con menos restricciones de rechazo, siempre que se asuma la responsabilidad sobre el contenido generado.
- **Experimentación con arquitecturas MoE sparse**: investigadores pueden estudiar el comportamiento de un MoE con 512 expertos y 6,7B activos en un formato cuantizado híbrido, comparando la calidad frente al checkpoint original en safetensors.
- **Prototipado de pipelines multimodales**: si se valida el soporte de imagen, podría emplearse en tareas de descripción de imágenes o VQA, aunque requiere verificación previa.
- **Evaluación de conversiones comunitarias**: este repositorio sirve como caso de estudio para auditar cómo una conversión híbrida BF16+MXFP4 afecta al rendimiento respecto al modelo base, dado que el autor documenta la distribución de tensores pero no los benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 56 GiB solo para los pesos (55,784 GiB en dos shards), más overhead de contexto KV y buffers de runtime; con contexto largo, la VRAM adicional puede ser considerable.
- **GPU recomendadas**: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 24 GB no son suficientes por separado; se requeriría al menos 2x A6000 48 GB o similar).
- **¿Cabe en consumer GPU?**: no en una sola GPU de consumo; en configuraciones multi-GPU de gama alta (2x RTX 4090 con offload parcial a CPU) podría ser viable con `llama.cpp`, a costa de latencia.
- **Opciones de despliegue**: `llama.cpp` (requiere build reciente con soporte de arquitectura `nemochonk`), y potencialmente servidores compatibles con GGUF; vLLM, TGI u Ollama no están confirmados para esta arquitectura.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B (este GGUF) | 95,2B | 6,7B | Hasta 1M (upstream) | Mistral 5 Ecosystem Open Weight | GGUF (BF16+MXFP4) |
| NemoChonk Nano 95B A7B Abliterated (KitaniAI) | 95,2B | 6,7B | Hasta 1M (upstream) | Mistral 5 Ecosystem Open Weight | Safetensors |
| Mistral NemoChonk Nano 95B A7B Preview | 95,2B | 6,7B | Hasta 1M | Mistral 5 Ecosystem Open Weight | Safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Validación incompleta**: la conversión solo ha sido validada estructuralmente con el lector GGUF; no hay evaluación de perplejidad, benchmarks ni inferencia extremo a extremo. El soporte de imagen no está verificado.
- **Cuantización no uniforme**: el layout híbrido BF16+MXFP4 no equivale a una cuantización estándar; el comportamiento de calidad puede diferir del checkpoint original y no es directamente comparable con Q4_K_M.
- **Abliteración**: la variante "Abliterated" reduce los rechazos del modelo, lo que puede aumentar el riesgo de generar contenido inapropiado o sesgado; requiere filtros y políticas de uso adicionales en producción.
- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Riesgo de alucinación**: no cuantificado; los modelos de este tamaño suelen alucinar en contextos largos y tareas factuales, pero no hay datos específicos.
- **Idiomas**: no se especifican los idiomas soportados; el rendimiento multilingüe es incierto.
- **Licencia**: `mistral-5-ecosystem-open-weight-license`; deben revisarse los términos exactos en `LICENSE.md` antes de uso comercial, ya que la etiqueta del Hub es `other`.
- **Soporte de runtime**: depende de una build reciente de `llama.cpp` con arquitectura `nemochonk`; otras herramientas (vLLM, TGI, Ollama) no están confirmadas.
- **Contexto de 1M**: es una especificación upstream; el soporte real en esta conversión GGUF no está verificado y puede verse limitado por la VRAM disponible.

## Enlaces

- Hugging Face: https://huggingface.co/3MPER0RR/NemoChonk-Nano-95B-A7B-BF16-MXFP4-3MPER0RR-Abliterated-GGUF
- Modelo base (KitaniAI): https://huggingface.co/kitaniai/NemoChonk-Nano-95B-A7B-Abliterated
- Modelo original (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
