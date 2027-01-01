# IteraCompute/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-NVFP4

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1-NVFP4 es la cuantización en formato NVFP4 (`compressed-tensors`) publicada por IteraCompute del checkpoint multimodal `inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1`, un modelo de 2B parámetros de la familia Qwen3.5 que fusiona 16 expertos especializados por dominio e incluye codificador visual y cabeza especulativa MTP. El problema que resuelve es llevar un modelo imagen-texto a texto de 2B parámetros a GPUs de borde o portátiles de 2-4 GB de VRAM, algo impracticable en BF16.

La cuantización es weight-only (W4A16): se comprimen 150 matrices lineales a NVFP4 (E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32) mientras que los módulos sensibles —codificador visual, cabeza MTP, puertas DeltaNet, embeddings y normas— permanecen en BF16/FP32 nativo. El artefacto pasa de 4,24 GiB a 2,40 GiB (-43,4 %) con una SQNR de reconstrucción media de 20,491 dB.

Es relevante ahora porque, según el autor, es la primera cuantización NVFP4 en `compressed-tensors` de este modelo base en Hugging Face, y permite servir el checkpoint con vLLM en hardware de muy baja memoria. El repositorio es de nueva creación (1 de enero de 2027) y no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` con componentes DeltaNet, codificador visual y cabeza MTP especulativa |
| Parametros totales | 2B (según el nombre del modelo; recuento de parámetros no verificado en el repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | Weight-only NVFP4 (E2M1, grupo 16, escala de bloque FP8 E4M3 + escala global FP32, W4A16 Marlin/Blackwell); módulos sensibles en BF16/FP32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors con `compressed-tensors` (1 shard, 2,40 GiB / 2,58 GB) |

## Arquitectura y entrenamiento

El checkpoint base es un `Qwen3_5ForConditionalGeneration` de 2B parámetros que fusiona 16 expertos especializados por dominio mediante técnicas de model merging (el autor lo etiqueta como "uni-merge"). Incorpora un codificador visual (`model.visual.*`), una cabeza MTP de decodificación especulativa (`mtp.*`) y puertas DeltaNet (`in_proj_a/b`, `conv1d`, `A_log`), lo que indica una arquitectura híbrida con componentes de atención lineal/DeltaNet además de atención estándar.

Sobre el entrenamiento del modelo base no se proporciona información: número de tokens, composición del dataset, uso de RLHF/DPO o detalles de los 16 dominios fusionados no están disponibles. La contribución de IteraCompute se limita a la cuantización: 150 matrices lineales (0,72 GiB empaquetados) se convierten a NVFP4 y 1,68 GiB de módulos sensibles se mantienen sin tocar. La reconstrucción de pesos se midió sobre 932 tensores de salida frente a la revisión `783a2e09` del modelo base, con SQNR medio de 20,491 dB (mínimo 20,45 dB, RMSE equivalente del 9,45 %), y se verificó la ausencia de NaN/Inf y la integridad mediante `SHA256SUMS`.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text`, es decir, entrada de imagen y texto con salida de texto.
- Comprensión de imágenes mediante el codificador visual mantenido en BF16/FP32.
- Decodificación especulativa acelerada por la cabeza MTP incluida en el checkpoint.
- Conversación multi-turno (`conversational` en los tags).
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con `transformers` y despliegue en vLLM con kernels NVFP4 W4A16 (Marlin).
- No se documentan capacidades de tool calling, function calling, modo de razonamiento explícito, audio ni agentes autónomos; no disponibles.

## Casos de uso

- Asistentes visuales en portátil o dispositivo de borde: con 2,40 GiB de pesos y un objetivo de GPU de 2-4 GB, el modelo puede ejecutarse localmente para describir imágenes, responder preguntas sobre capturas de pantalla o extraer información de documentos escaneados en equipos sin GPU de datacenter.
- Clasificación y etiquetado de imágenes en línea de producción: el pipeline `image-text-to-text` permite generar descripciones o etiquetas en inglés y chino para catálogos, moderación de contenido o indexación de activos visuales, con un coste de memoria muy bajo por instancia.
- Chat multi-turno bilingüe (en/zh) en atención al cliente: el formato conversacional y los 16 dominios fusionados del checkpoint base lo hacen adecuado para asistencia textual de primer nivel, siempre que el contexto requerido quepa en la ventana configurada (el ejemplo de despliegue fija 16 384 tokens).
- Prototipado e investigación en cuantización: el repositorio sirve como referencia reproducible de NVFP4 con `compressed-tensors`, con SQNR medido y sumas SHA256, útil para comparar contra la edición MXFP4 del mismo autor o contra el BF16 original.
- Servicio con vLLM en GPU Blackwell o con soporte Marlin: el comando de arranque documentado (`vllm serve ... --dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.90`) permite levantar un endpoint compatible con la API de OpenAI para pruebas de latencia y throughput.
- Evaluación de degradación por cuantización: al mantener vision, MTP y puertas DeltaNet en precisión nativa, es un candidato adecuado para medir cuánto afecta la cuantización W4A16 a tareas de visión frente a tareas puramente textuales.
- Despliegue embebido en aplicaciones de escritorio: el autor comercializa IteraBot Desktop y una API alojada, de modo que el modelo puede integrarse como backend local en herramientas de escritorio.

## Benchmarks y rendimiento

El model-index del autor declara una entrada sin resultados (`"results": []`). No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad es la SQNR de reconstrucción de pesos: 20,491 dB de media (mínimo 20,45 dB, RMSE equivalente 9,45 %) sobre 932 tensores de salida, medida frente a `inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1@783a2e09`. El autor indica explícitamente que no reclama ninguna métrica de precisión en tareas más allá del modelo upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 2,40 GiB (2,58 GB); con caché KV y activaciones en BF16 se necesita previsiblemente algo más de 3 GB, aunque no se publica una cifra oficial.
- GPU objetivo declarada por el autor: 1x GPU de borde o portátil con 2-4 GB de memoria.
- Compatibilidad de kernels: NVFP4 W4A16 con Marlin / Blackwell según la model card; en GPUs sin soporte nativo de FP4 se depende de los kernels Marlin de vLLM.
- Cabe en GPU de consumo: sí, en el rango de 2-4 GB; no se especifican modelos concretos (RTX 4090, A100, H100) en la documentación.
- Opciones de despliegue: vLLM >= 0.8.5 con `transformers >= 4.53.0` y el paquete `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI, y el formato NVFP4 de `compressed-tensors` no es compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1-NVFP4 (este) | 2B | No disponible | NVFP4 `compressed-tensors`, 2,40 GiB | Apache-2.0 | Cuantizacion W4A16 con módulos sensibles en BF16/FP32; SQNR 20,491 dB |
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 (upstream, inclusionAI) | 2B | No disponible | BF16, 4,24 GiB | Apache-2.0 | Referencia de precisión; el autor indica 4 400+ descargas mensuales |
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1-MXFP4 (IteraCompute) | 2B | No disponible | MXFP4 `compressed-tensors` | Apache-2.0 | Edición alternativa del mismo autor; sin cifras de tamaño ni SQNR en la información disponible |

Otras alternativas de la misma categoría (modelos multimodales de 2B) no están cubiertas en la información proporcionada.

## Limitaciones y advertencias

- No hay evaluación de precisión en tareas: el autor solo verifica reconstrucción de pesos e integridad estructural; hay que evaluar en el hardware y carga de trabajo propios antes de producción.
- La cuantización W4A16 introduce un error de reconstrucción con RMSE equivalente del 9,45 %; el impacto real sobre tareas de visión o generación no está cuantificado.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- Sesgos conocidos: no disponibles; dependen del modelo base y de los 16 dominios fusionados, cuya composición no se documenta.
- Riesgo de alucinación: no evaluado en la información disponible.
- Longitud de contexto: no se declara la ventana nativa; el ejemplo usa 16 384 tokens, pero no se garantiza que el modelo base haya sido entrenado para esa longitud.
- Dependencia de infraestructura: requiere vLLM >= 0.8.5, `transformers >= 4.53.0` y `compressed-tensors`; el formato no es portable a llama.cpp ni a GGUF.
- Recuento de parámetros no verificado y repositorio sin descargas ni valoraciones: el artefacto es muy reciente y carece de validación de la comunidad.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene revisar los términos del checkpoint upstream y de los 16 modelos fusionados.
- La model card menciona servicios comerciales de IteraCompute (API alojada, IteraBot Desktop) con una comisión de pago del 8 %; son ofertas del autor, no requisitos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Edición MXFP4: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-MXFP4
- Colección de modelos FP4/FP8 de IteraCompute: https://huggingface.co/IteraCompute/collections
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio de `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
