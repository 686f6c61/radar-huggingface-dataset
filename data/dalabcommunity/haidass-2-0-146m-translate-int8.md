# DALabCommunity/Haidass-2.0-146M-Translate-INT8

## Resumen

Haidass-2.0-146M-Translate-INT8 es un checkpoint cuantizado a INT8 del modelo de traduccion automatica Haidass-2.0-146M-Translate, desarrollado por DALabCommunity. Se trata de un modelo de lenguaje pequeno (146,87 millones de parametros) especializado en traduccion bidireccional ingles-chino simplificado, publicado bajo licencia Apache 2.0. Esta version INT8 reduce el peso de 560,38 MiB (FP32) a 144,65 MiB, un factor de compresion de 3,87x, manteniendo e incluso mejorando ligeramente las metricas de calidad de traduccion respecto al original.

La relevancia de esta release radica en su enfoque de cuantizacion "weight-only" en PyTorch puro, sin dependencias de librerias externas de cuantizacion. El modelo es cargable directamente con `transformers` (requiere `trust_remote_code=True`) y funciona en CPU, CUDA, Apple Silicon MPS y Ascend NPU. Esto lo hace especialmente util para despliegues en entornos con recursos limitados o en hardware no convencional donde las soluciones basadas en llama.cpp no estarian disponibles.

La arquitectura subyacente no es un transformer estandar: incorpora convolucion causal Canon, una tabla de busqueda exacta de n-gramas (bigramas y trigramas), residual de valor en la primera capa, puertas sigmoideas por cabeza y RoPE parcial. Esta arquitectura personalizada impide el soporte nativo en llama.cpp, lo que justifica la existencia de esta release INT8 en PyTorch puro como alternativa de despliegue compacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con convolucion causal Canon, tabla de n-gramas exacta, residual de valor en primera capa, puertas sigmoideas por cabeza y RoPE parcial (31 capas) |
| Parametros totales | 146.874.706 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (inferido del ejemplo de uso: `2048 - inputs["input_ids"].shape[1]`) |
| Tipos de cuantizacion | INT8 simetrico per-channel (pesos int8 + escalas float16) en proyecciones lineales; INT8 per-row en `embed_tokens`/`lm_head` y `ngram.table`; normas, convoluciones Canon, puertas de cabeza, pesos de residual de valor y claves de n-gramas en FP32/INT64 |
| Idiomas soportados | Ingles (en) y chino simplificado (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer de 31 capas con varias modificaciones respecto al transformer clasico: convolucion causal Canon, una tabla de busqueda exacta de bigramas y trigramas, un residual de valor aplicado en la primera capa, puertas sigmoideas por cabeza de atencion y RoPE parcial. El checkpoint INT8 cuantiza unicamente las proyecciones lineales (`qkv_proj`, `o_proj`, `gate_up_proj`, `down_proj`) con INT8 simetrico per-channel y escalas float16, mientras que los componentes sensibles (normas, convoluciones Canon, puertas de cabeza, pesos de residual de valor y claves de n-gramas) permanecen en FP32/INT64 para preservar la calidad. El embedding atado y la cabeza de salida (`embed_tokens`/`lm_head`) y la tabla de n-gramas se cuantizan con INT8 per-row.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card se centra en el esquema de cuantizacion y en los resultados de evaluacion, no en los detalles del preentrenamiento del modelo base.

## Capacidades

- Traduccion automatica bidireccional ingles-chino simplificado (EN→ZH y ZH→EN) mediante prompt de instruccion en formato chat.
- Generacion de texto condicionada por plantilla de chat (`apply_chat_template`).
- Decodificacion greedy determinista (`do_sample=False`, `num_beams=1`) optimizada para traduccion.
- Inferencia en CPU, CUDA, Apple Silicon MPS y Ascend NPU sin librerias externas de cuantizacion.
- Compatibilidad verificada con `transformers` 4.57+ y 5.2+.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada a los dos idiomas declarados (en, zh).

## Casos de uso

- Traduccion de documentacion tecnica EN↔ZH en pipelines de CI/CD: el modelo puede integrarse como paso de traduccion automatizada en flujos de publicacion de documentacion, con inferencia en CPU y un peso de solo 144,65 MiB que permite ejecutarlo en runners sin GPU.
- Traduccion en el borde (edge) y dispositivos con recursos limitados: al funcionar en CPU y MPS con PyTorch puro, es adecuado para aplicaciones de escritorio o moviles que necesiten traduccion local sin conexion.
- Preprocesamiento multilingue en pipelines de datos: traduccion de corpus EN↔ZH antes de entrenar o evaluar otros modelos, aprovechando la decodificacion greedy determinista para resultados reproducibles.
- Servicio de traduccion de bajo coste en produccion: con 146M de parametros y cuantizacion INT8, el coste por token es minimo y permite desplegar multiples instancias en una sola GPU o en flotas de CPU.
- Traduccion de interfaces de usuario y contenido dinamico: el formato chat permite integrarlo en backends de aplicaciones web para traducir cadenas de UI o mensajes de usuario en tiempo real.
- Evaluacion y experimentation con arquitecturas no estandar: al ser PyTorch puro con `trust_remote_code=True`, sirve como banco de pruebas para estudiar el impacto de la cuantizacion en arquitecturas con n-gramas y convoluciones Canon.
- Traduccion en entornos con hardware Ascend NPU: es una de las pocas opciones de traduccion cuantizada que declara soporte explicito para NPU de Ascend sin runtime C++ personalizado.

## Benchmarks y rendimiento

Resultados en FLORES+ devtest (200 filas: 100 EN→ZH + 100 ZH→EN), decodificacion greedy, SacreBLEU 2.6.0:

| Variante | Tamano `model.safetensors` | Ratio | EN→ZH BLEU | EN→ZH chrF++ | ZH→EN BLEU | ZH→EN chrF++ | Exact vs FP32 (EN→ZH / ZH→EN) |
|---|---:|---:|---:|---:|---:|---:|---|
| FP32 (original) | 560,38 MiB | 1,00x | 35,43 | 25,00 | 20,63 | 51,07 | 100,0% / 100,0% |
| BF16 | 282,64 MiB | 1,98x | 35,62 | 25,10 | 20,72 | 51,14 | 93,0% / 87,0% |
| **INT8 (W8)** | **144,65 MiB** | **3,87x** | **35,75** | **25,17** | **21,30** | **51,45** | **74,0% / 78,0%** |
| INT4 Mixed (W4 g=64 + W8 Emb/N-gram) | 94,35 MiB | 5,94x | 34,78 | 25,11 | 19,24 | 50,31 | 9,0% / 12,0% |
| INT4 Mixed (W4 g=128 + W8 Emb/N-gram) | 92,69 MiB | 6,05x | 34,96 | 25,68 | 18,54 | 49,72 | 10,0% / 11,0% |
| INT4 All (W4 g=64) | 78,69 MiB | 7,12x | 34,74 | 24,81 | 18,10 | 49,98 | 8,0% / 12,0% |

La tasa de salida vacia fue del 0,0% en todas las variantes y la tasa de truncamiento del 0,0% en INT8. El checkpoint INT8 supera ligeramente al FP32 en todas las metricas de calidad (por ejemplo, +0,32 BLEU en EN→ZH y +0,67 BLEU en ZH→EN), lo que sugiere un efecto regularizador de la cuantizacion en este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en INT8 (peso de 144,65 MiB mas overhead de activaciones y cache); el ejemplo de uso emplea `use_cache=False`, lo que reduce aun mas el consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el modelo es viable en GTX 1050 Ti, RTX 3050, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (CPU, CUDA, MPS, Ascend NPU). No es compatible con llama.cpp ni con formatos GGUF debido a la arquitectura personalizada (convolucion Canon, n-gramas, RoPE parcial). No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Haidass-2.0-146M-Translate-INT8 | 146,87M | 2048 | en, zh | Apache 2.0 | safetensors INT8 | Arquitectura personalizada, PyTorch puro |
| Haidass-2.0-146M-Translate (FP32) | 146,87M | 2048 | en, zh | Apache 2.0 | safetensors FP32 | Checkpoint original, 560,38 MiB |
| Haidass-2.0-146M-Translate-INT4 | 146,87M | 2048 | en, zh | Apache 2.0 | safetensors INT4 mixto | 94,35 MiB, mayor perdida de calidad (exact vs FP32: 9-12%) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como NLLB-200 o M2M-100.

## Limitaciones y advertencias

- Solo soporta dos idiomas (ingles y chino simplificado); no es un modelo multilingue general.
- La cuantizacion INT8 produce una coincidencia exacta con FP32 del 74,0% en EN→ZH y del 78,0% en ZH→EN; aunque las metricas BLEU y chrF mejoran, las salidas no son identicas al original.
- La arquitectura personalizada requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; conviene auditar el codigo antes de usarlo en produccion.
- No es compatible con llama.cpp ni GGUF, lo que limita las opciones de despliegue a `transformers` (o runtimes que soporten `trust_remote_code`).
- No se documentan sesgos especificos del modelo ni tasas de alucinacion en la informacion disponible; como todo modelo de traduccion, puede producir traducciones incorrectas en dominios especializados o texto ambiguo.
- La ventana de contexto de 2048 tokens limita la traduccion de documentos largos en una sola pasada; sera necesario segmentar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y este checkpoint comparten licencia; conviene verificar los terminos del modelo base por si hubiera condiciones adicionales no reflejadas en la model card.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (checkpoint INT8): https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate-INT8
- Modelo base FP32: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate
- Checkpoint INT4: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate-INT4
