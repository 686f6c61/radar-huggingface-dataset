# kapitoshkina-ai/LingSante-3.1-air-VL-WHT128-HLUT4

## Resumen

LingSante-3.1-air-VL-WHT128-HLUT4 es una versión cuantizada a 4 bits del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por el usuario kapitoshkina-ai. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de visión y lenguaje, orientado a razonamiento médico multimodal, que ha sido recomprimido desde los 232,57 GiB en BF16 del modelo original hasta 65,56 GiB mediante una técnica propietaria denominada WHT128-HLUT4 con calibración LDLQ.

La relevancia de esta ficha radica en que demuestra un pipeline de cuantización agresiva (4 bits) aplicado específicamente a las matrices de los expertos enrutados de un MoE, manteniendo el resto de componentes (ViT, atenciones, embeddings, routers) en BF16/FP32 sin pérdida. El resultado es un modelo que cabe en hardware de gama alta pero no convencional, con motores de inferencia específicos para AMD MI50 (gfx906), Blackhole P150A y TPU v6e.

El modelo hereda las capacidades del original: procesamiento de imagen y texto, contexto multimodal y arquitectura híbrida de atención (KDA y MLA). No obstante, su naturaleza experimental, la ausencia de benchmarks publicados y la dependencia de runtimes propios limitan su uso en producción general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl) con 42 capas: 35 de Kimi Delta Attention (KDA) y 7 de Absorbed Gated MLA; ViT Qwen3VLMoeVisionModel de 27 capas y 1152 dim |
| Parametros totales | 124,85B (modelo original); 20,10B reportados en safetensors del repo cuantizado |
| Parametros activos | 5,5B (top-8 de 512 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | WHT128-HLUT4 (4 bits, codebook Lloyd-Max gaussiano de 16 niveles) solo en expertos enrutados; BF16/FP32 en el resto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelo base original bajo MIT) |
| Formato de pesos | safetensors (16 shards, ≤4,39 GiB cada uno), sin archivos .part ni .py |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 42 capas que combinan dos mecanismos de atención: 35 capas de Kimi Delta Attention (KDA, atención lineal) y 7 capas de Absorbed Gated MLA (atención latente multi-cabeza con compuerta). Cada capa MoE dispone de 512 expertos enrutados con top-8 activación más un experto compartido, con dimensión oculta de 2560 e intermedia de 768. El componente visual es un ViT de 27 capas y 1152 dimensiones con 3D M-RoPE [8,12,12].

La versión cuantizada aplica rotación Rademacher WHT128, calibración LDLQ en FP64 con reverse-Cholesky sobre la matriz de Hessiana rotada, y un codebook Lloyd-Max gaussiano simétrico de 16 niveles. Solo se cuantizan las 61.440 matrices de los expertos enrutados (96,75% de los parámetros), mientras que ViT, embeddings, lm_head, capas densas, atenciones, routers y layer norms se copian bit a bit desde el original en BF16/FP32. La SQNR media de calibración es de 15,097 dB (mínimo 12,749 dB, máximo 19,073 dB). No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto) orientado a dominio médico.
- Procesamiento de imágenes mediante ViT de 27 capas con RoPE 3D.
- Razonamiento multi-paso sobre entradas visuales y textuales combinadas.
- Conversación multi-turno (pipeline image-text-to-text, tag conversational).
- No se ha documentado soporte explícito de tool calling ni function calling.
- No se ha documentado soporte de agentes autónomos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking, audio ni otras modalidades adicionales.

## Casos de uso

- Investigación en razonamiento médico multimodal: el modelo puede analizar pares imagen-texto (radiografías, informes) y generar descripciones razonadas, aprovechando el entrenamiento declarado en dominio médico del modelo base.
- Inferencia en hardware AMD MI50: el runtime C++17/HIP incluido permite desplegar el modelo en GPUs gfx906 con decodificación mediante `__builtin_amdgcn_fdot2` y transformada WHT128 en LDS de 64 KiB, útil para laboratorios con hardware AMD de generación anterior.
- Despliegue en aceleradores Blackhole P150A: el diseño de residencia estática (100,88/180 MiB de L1 SRAM por tarjeta) permite ejecutar el modelo en dos tarjetas Tenstorrent con estados KDA y cabeceras HLUT4 fijados en SRAM.
- Verificación en TPU Trillium v6e: el runtime companion permite ejecutar el modelo en TPU con doble buffer de expertos top-8 en VMEM (23,20 MiB) y validación KLD contra el original BF16 con 64 sondas.
- Estudio de técnicas de cuantización post-entrenamiento: el modelo sirve como caso de referencia para evaluar WHT + LDLQ + codebook Lloyd-Max en MoE multimodales, con métricas de SQNR por matriz publicadas.
- Prototipado de asistentes clínicos con revisión humana: dado el dominio médico declarado, puede emplearse en entornos de investigación para generar borradores de informes que un profesional revisa, nunca como dispositivo médico.
- Benchmarking de eficiencia hardware: comparar throughput y latencia entre MI50, P150A y TPU v6e con el mismo checkpoint cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de cuantización: SQNR media de 15,097 dB (mínimo 12,749 dB, máximo 19,073 dB) sobre las 61.440 matrices de expertos, y verificación KLD con 64 sondas en TPU v6e contra el original BF16, sin valores numéricos de dicha verificación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 65,56 GiB de pesos cuantizados, más overhead de estados KDA (17,50 MiB), routers (50 MiB), cabeceras HLUT4 (1,88 MiB) y KV latente MLA (31,50 MiB) según el diseño del autor.
- GPU recomendadas: AMD Instinct MI50 (gfx906) como objetivo principal del runtime HIP; el tamaño total no cabe en GPUs de consumo convencionales de 24 GB.
- Aceleradores alternativos: 2× Blackhole P150A (Tenstorrent) con 100,88/180 MiB de L1 SRAM por tarjeta; Cloud TPU Trillium v6e-8 con 250 GiB de HBM.
- No cabe en GPU de consumo estándar (RTX 4090 de 24 GB, etc.) sin sharding o descarga parcial; el repo de 70,4 GB excede la VRAM de cualquier consumer GPU actual.
- Opciones de despliegue: motores propios del autor (C++17/HIP para gfx906, TT-Metalium para Blackhole, Pallas para TPU v6e). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL-WHT128-HLUT4 (este) | 124,85B / 5,5B | No disponible | 4 bits (WHT128-HLUT4) en expertos | Apache-2.0 | Hugging Face, runtimes propios |
| inclusionAI/LingSante-3.1-air-VL (base) | 124,85B / 5,5B | No disponible | BF16 (232,57 GiB) | MIT | Hugging Face |
| Alternativas MoE multimodales de escala similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre benchmarks comparativos con otros modelos, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- No es un dispositivo médico: la model card indica explícitamente que las salidas requieren revisión por personal cualificado.
- Riesgo de alucinación inherente a modelos generativos, agravado por la cuantización a 4 bits (SQNR mínimo de 12,749 dB en algunas matrices).
- La cuantización solo cubre expertos enrutados; el resto del modelo conserva precisión original, pero la pérdida en expertos puede afectar a dominios especializados.
- Dependencia de runtimes propios (C++17/HIP, TT-Metalium, Pallas): no hay soporte documentado para stacks estándar como vLLM, llama.cpp u Ollama, lo que dificulta su integración en producción.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo original ni frente a alternativas.
- Licencia Apache-2.0 en el derivado, pero el modelo base es MIT y el NOTICE debe preservarse; verificar obligaciones de atribución antes de uso comercial.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: madurez y soporte comunitario muy limitados.
- El tag de fecha de creación (2026-12-04) es posterior a la fecha actual, lo que sugiere posible inconsistencia en los metadatos del repo.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/LingSante-3.1-air-VL-WHT128-HLUT4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Motor C++17/HIP para gfx906: https://github.com/bespokeontology/lingsante-air-vl-mi50-p150a
- Runtime TPU v6e: https://github.com/bespokeontology/lingsante-air-vl-tpu
