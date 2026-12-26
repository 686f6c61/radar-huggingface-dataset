# hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen

hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4 es una version cuantizada en NVFP4 de gemma-4-26B-A4B-it, el modelo instructivo multimodal de Google Gemma 4 con arquitectura Mixture-of-Experts (MoE) de 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. El modelo base es capaz de procesar imagenes y texto (image-text-to-text) y esta orientado a conversacion; esta variante ha sido modificada mediante tecnicas de "abliteration" para eliminar restricciones de contenido ("uncensored") y posteriormente comprimida a 4 bits de punto flotante (NVFP4) mediante compressed-tensors, reduciendo el repositorio a 16,5 GB.

Su relevancia practica radica en que combina tres propiedades poco frecuentes en una misma ficha: un MoE multimodal grande, un formato de cuantizacion de bajo nivel nativo para GPUs Blackwell (NVFP4) y una licencia Apache 2.0. El autor es hletrd, un perfil de comunidad sin documentacion tecnica publicada en el repositorio; los datos disponibles provienen de los metadatos de Hugging Face (tags, licencia, tamanos y enlace al modelo base). No hay descargas masivas (128 descargas) ni validacion externa de calidad.

Es importante senalar que el repositorio tiene acceso restringido (gated) y exige aceptar condiciones en Hugging Face, y que el modelo deriva de un modelo de Google cuyos pesos originales estan sujetos a la politica de uso de Gemma; cualquier uso comercial debe verificar ambas licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE), multimodal (image-text-to-text) |
| Parametros totales | 26B (segun nomenclatura A4B del modelo base; recuento no verificado) |
| Parametros activos | ~4B por token (indicado en el nombre A4B; no verificado) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4, 4-bit), formato compressed-tensors; metadatos adicionales indican 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (ficha del espacio; verificar politicas del modelo base Gemma) |
| Formato de pesos | safetensors (cuantizado NVFP4 / compressed-tensors), libreria transformers |

## Arquitectura y entrenamiento

El modelo hereda del base google/gemma-4-26B-A4B-it una arquitectura Transformer con capas MoE: de los 26B parametros totales, solo una fraccion (~4B) se activa por token, lo que reduce el coste computacional por inferencia manteniendo capacidad representacional. Incorpora entrada de imagenes y texto (pipeline image-text-to-text), por lo que dispone de un codificador visual adicional no detallado en la ficha. La cuantizacion NVFP4 (4 bits de coma flotante con escalas por bloque) es el formato nativo de las GPU NVIDIA Blackwell, y el modelo se publica en safetensors compatibles con transformers y compressed-tensors.

No se dispone de informacion sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, uso de RLHF/DPO, ni innovaciones especificas (por ejemplo, decodificacion especulativa o atencion lineal). La modificacion "uncensored/abliterated" se ha aplicado mediante tecnicas de abliteration (intervencion en las direcciones de refusal del modelo) de forma no documentada, lo que implica alteraciones no auditadas del comportamiento original. El tag arXiv:2607.02770 apunta a un paper asociado a Gemma 4, pero no se incluye el articulo.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta conversational).
- Razonamiento multimodal: procesamiento de imagen + texto (image-text-to-text).
- Razonamiento, matematicas y generacion de codigo como parte de un modelo instructivo (it).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: el campo "idiomas" no esta e indicado como no disponible.
- Comportamiento "uncensored": se espera menor rechazo en solicitudes topicas, pero sin garantias ni documentacion de la intervencion.

## Casos de uso

- **Generacion de texto en chat local**: el modelo puede servir como asistente conversacional en equipos con GPU Blackwell, aprovechando la cuantizacion FP4 para reducir memoria frente al modelo original en bf16.
- **Procesamiento de imagenes con descripcion textual**: como modelo image-text-to-text, se puede usar para transcribir o describir imagenes en aplicaciones de accesibilidad o etiquetado automatico, dentro de los limites de contexto desconocidos.
- **Investigacion sobre cuantizacion NVFP4**: este repositorio sirve para evaluar la perdida de calidad de un MoE multimodal al ser comprimido a FP4 con compressed-tensors, comparando contra el base en bf16.
- **Estudio de safety y abliteration**: los investigadores pueden analizar como varia la tasa de rechazo y la coherencia de respuestas en un modelo multimodal tras aplicar abliteration, documentando sesgos inducidos.
- **Prototipado de agentes conversacionales**: al tratarse de un modelo instructivo con pesos en transformers y tag endpoints_compatible, puede integrarse en prototipos de agentes siempre que se valide manualmente el comportamiento en tool calling.
- **Inferencia en servidores internos con acceso restringido**: la naturaleza gated permite usarlo en entornos controlados donde el acceso se gestiona via Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: segun el tamano del repositorio (16,5 GB), la inferencia en FP4 requiere aproximadamente 16-20 GB de VRAM, mas overhead de activaciones y KV cache (no disponible el contexto para calcularlo).
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 50xx) para NVFP4 nativo; en otras arquitecturas la decodificacion FP4 puede requerir de-cuantizacion o kernels compatibles.
- GPU consumer: cabe en GPUs de 24 GB o mas (RTX 4090, RTX 5090) si hay soporte de de-cuantizacion NVFP4 o si se convierte a otro formato; no confirmado.
- Opciones de despliegue: transformers con compressed-tensors; vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4 | 26B MoE (~4B activos) | no disponible | NVFP4 safetensors | Apache 2.0 (verificar base) | Gated, 128 descargas |
| google/gemma-4-26B-A4B-it | 26B MoE (~4B activos) | no disponible | bf16 safetensors | Politica Gemma | Modelo base, mas validado |
| No disponible: no se dispone de datos de otros MoE multimodales comparables (por ejemplo variantes Qwen-VL MoE) en la informacion proporcionada | | | | | |

## Limitaciones y advertencias

- La intervencion "uncensored/abliterated" puede degradar la coherencia, aumentar alucinaciones y eliminar barreras de seguridad; no hay evaluaciones publicadas sobre su impacto.
- No hay benchmarks ni idiomas documentados: el rendimiento real y el soporte multilingue son desconocidos.
- La licencia Apache 2.0 de la ficha debe contrastarse con la licencia real del base google/gemma-4-26B-A4B-it (politica Gemma); puede haber restricciones de uso comercial no reflejadas.
- El repositorio es gated: el uso requiere aceptar condiciones y puede no ser redistribuible libremente.
- La cuantizacion FP4 introduce perdida de precision; los casos de codigo y matematicas son los mas sensibles.
- El tag "8-bit" junto a "nvfp4/fp4" sugiere configuracion mixta no documentada.
- No hay garantia de soporte en vLLM, llama.cpp u otros motores.
- El autor no aporta model card detallada ni informacion de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper referenciado (tag): arxiv:2607.02770
