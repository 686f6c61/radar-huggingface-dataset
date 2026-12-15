# AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED

## Resumen

Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED es una cuantización de precisión mixta del modelo AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16, publicado por el usuario AEON-7. Se trata de un modelo multimodal de 27.000 millones de parámetros basado en la familia Qwen3.5/Qwen3.8, con capacidad de visión, razonamiento, generación de código y llamada a herramientas, al que se le ha aplicado un proceso de "abliteration" para eliminar rechazos y restricciones de contenido. El objetivo declarado es ofrecer un modelo "willfully compliant" (deliberadamente complaciente) que mantenga coherencia y capacidad de programación.

La versión distribuida aquí no es un volcado completo a NVFP4, sino una "lattice" (retícula) de precisión mixta: las capas MLP 0-55 usan NVFP4 W4A4, las capas MLP 56-63 usan FP8 completo, y el tower de visión, la cabeza MTP, los embeddings, el lm_head y las "tripas" GDN permanecen en BF16. El autor justifica esta decisión con datos: un bake previo con solo las últimas 8 `down_proj` en FP8 hacía caer la puntuación de código en AEON Bench a 0.694, mientras que pasar todo el MLP de las últimas 8 capas a FP8 la elevó a 0.833.

El modelo está orientado a despliegue en hardware Blackwell (DGX Spark/GB10, RTX 5090, RTX PRO 6000) mediante imágenes vLLM de AEON, y soporta decodificación especulativa con el drafter AEON DFlash2. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (GDN) + atención completa, con MTP (multi-token prediction) y tower de visión; etiquetas del autor: "hybrid-attention", "linear-attention", "mamba", "gated-deltanet" |
| Parametros totales | 27B (tamaño nominal del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el autor menciona "long-context" y "chunked-prefill", pero sin cifra concreta) |
| Tipos de cuantizacion | NVFP4 W4A4 (MLP capas 0-55), FP8 (MLP capas 56-63, atención softmax, writers GDN), BF16 (visión, MTP, embeddings, lm_head, GDN guts) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, ~23.8 GB; repo de 24.7 GB) |

## Arquitectura y entrenamiento

El modelo parte de un stack híbrido que combina Gated DeltaNet (atención lineal, del tipo Mamba/GDN) con capas de atención softmax completa, más una cabeza MTP (multi-token prediction) y un tower de visión heredado del modelo base. Según la model card, la ablación de rechazos se realizó buscando coherencia en lugar de obsesionarse con un KL bajo, y se conservaron intactos los "órganos de capacidad": visión, MTP, embeddings, lm_head y las partes internas de GDN. La cabeza MTP se injertó desde el BF16 Ultimate tras la exportación con ModelOpt (15 tensores, 0.791G).

El proceso de cuantización se realizó con NVIDIA ModelOpt. La retícula de precisión mixta se diseñó tras observar que las capas 56-63 concentraban picos de L2 residual y fallos de sintaxis/assert en pruebas de código cuando sus proyecciones `gate`/`up` se dejaban en NVFP4. No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento con modo "thinking" (etiquetas think).
- Generación de código y soporte de pruebas unitarias (el autor reporta 0.833 en AEON Bench unit tests para esta retícula).
- Capacidad multimodal de imagen a texto (image-text-to-text) mediante tower de visión.
- Llamada a funciones y herramientas (tool calling / function calling).
- Flujos agénticos y razonamiento multi-paso (etiquetas "agentic").
- Decodificación especulativa mediante el drafter AEON DFlash2 (opcional, con acceso restringido).
- Multilingüe (inglés y chino declarados).
- Compatible con OpenAI (etiqueta "openai-compatible") y despliegue en vLLM.
- Contenido sin rechazos ("refusal-removed", "uncensored", "unfiltered").

## Casos de uso

- Generación de código en producción: el modelo mantiene las últimas 8 capas MLP en FP8 precisamente para conservar fidelidad de código (0.833 en AEON Bench), por lo que es adecuado para pipelines de CI/CD donde se necesita sintaxis y asserts correctos.
- Asistentes agénticos con tool calling: las etiquetas "agentic", "function-calling" y "openai-compatible" permiten integrarlo en orquestadores que requieran llamadas a herramientas y razonamiento multi-paso.
- Atención al cliente automatizada: el soporte multilingüe (en, zh) y la ventana de contexto larga (sin cifra publicada) permiten conversaciones multi-turno con historial extenso.
- Análisis de imágenes y documentos: el tower de visión en BF16 permite tareas de image-text-to-text, como extracción de información de capturas o descripción de imágenes.
- Razonamiento con modo thinking: útil en tareas de matemáticas, planificación y depuración donde se requiera traza de razonamiento antes de la respuesta.
- Despliegue en DGX Spark / GB10 o RTX 5090: el formato mixto (~23.8 GB) está pensado para hardware Blackwell con vLLM, lo que permite servir el modelo en una sola GPU consumer de gama alta o en un equipo DGX Spark.
- Aceleración con decodificación especulativa: combinado con el drafter AEON DFlash2, el autor reporta +21% de tok/s a T=0.6 y +35% a T=1.0 frente al DFlash2 estándar en un DGX Spark, útil para reducir latencia en producción.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AEON Bench (unit tests de código) | 0.833 | Retícula actual (últimas 8 capas MLP en FP8 completo) |
| AEON Bench (unit tests de código) | 0.694 | Bake previo (solo `down_proj` en FP8, `gate`/`up` en NVFP4) |
| Velocidad con drafter DFlash2 | +21% tok/s a T=0.6; +35% a T=1.0; 3.2× frente a sin drafter | Medido en un DGX Spark con la etapa lk3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores son mediciones internas del autor y no son comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa ~23.8 GB en 4 shards; se necesita al menos esa cantidad de VRAM más overhead de KV cache y activaciones. No se proporciona una cifra exacta de VRAM en la model card.
- GPU recomendadas: DGX Spark / GB10, RTX 5090, RTX PRO 6000 (hardware Blackwell, sm_120/sm_121a). El modelo base BF16 (~54 GB) está pensado para H200 o multi-GPU.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) y RTX PRO 6000, según el autor.
- Opciones de despliegue: vLLM (imágenes "AEON vLLM Ultimate"), con soporte de chunked-prefill y decodificación especulativa mediante el drafter DFlash2. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se proporcionan cifras absolutas de latencia; solo las mejoras relativas del drafter (+21% a T=0.6, +35% a T=1.0, 3.2× sin drafter) medidas en un DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED | 27B | No disponible | AEON Bench 0.833 (código) | Apache 2.0 | Público en HF |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 | 27B | No disponible | No disponible | Apache 2.0 | Público en HF (~54 GB) |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-MXFP4-MXFP6-ROCm | 27B | No disponible | No disponible | Apache 2.0 | Gated (acceso anticipado) |
| AEON-7/AEON-DFlash2-Qwen3.8-27B (drafter) | ~1.9G NVFP4 / ~3.85G BF16 | No disponible | +21% tok/s a T=0.6 frente a DFlash2 estándar | No disponible | Gated |

No se dispone de datos de benchmarks públicos para comparar con alternativas de la misma categoría (otros modelos de 27B o modelos multimodal de código abierto). La comparativa se limita a las variantes del mismo autor.

## Limitaciones y advertencias

- El modelo ha sido "abliterated" para eliminar rechazos ("refusal-removed", "uncensored"): puede generar contenido que otros modelos rechazarían, lo que implica riesgos de seguridad y de cumplimiento normativo en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks públicos de fiabilidad.
- La ventana de contexto exacta no está publicada; el autor menciona "long-context" pero sin cifra.
- El autor reporta que los "bucles de contexto largo" observados al principio eran un problema de configuración de serving, no de los pesos, y que se corrigen con ajustes de arranque; conviene validar la configuración de vLLM antes de producción.
- La cuantización mixta NVFP4/FP8 puede degradar capacidades no medidas en AEON Bench (razonamiento, matemáticas, visión); solo se reporta el impacto en código.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden tener implicaciones legales o éticas que el usuario debe evaluar.
- El drafter DFlash2 y la variante ROCm tienen acceso restringido (gated) y requieren suscripción a LotusMake.
- El recuento de parámetros de 27B está sin verificar según la propia metadata de Hugging Face; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- El modelo está optimizado para hardware Blackwell (sm_120/sm_121a); en GPUs anteriores el rendimiento de NVFP4 puede no ser el esperado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Modelo base BF16: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16
- Variante ROCm MXFP4-MXFP6: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-MXFP4-MXFP6-ROCm
- Drafter DFlash2: https://huggingface.co/AEON-7/AEON-DFlash2-Qwen3.8-27B
- Página del autor en LotusMake: https://lotusmake.com/c/aeon-forge
- Soporte/suscripción LotusMake: https://lotusmake.com/support
- Nota: los resultados de búsqueda web sobre "Aeon" corresponden a la revista aeon.co y a Aeon Athletics, sin relación con este modelo.
