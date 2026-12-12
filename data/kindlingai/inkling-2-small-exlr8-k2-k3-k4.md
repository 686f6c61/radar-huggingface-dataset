# kindlingai/inkling-2-small-exlr8-k2-k3-k4

## Resumen

Inkling-2-Small EXLR8 (K2/K3/K4, mul1) es una cuantización multiancho del modelo multimodal thinkingmachines/Inkling-2-Small-MXFP8, publicada por kindlingai en el formato propietario de trellis EXLR8. El modelo base es un Mixture-of-Experts multimodal no bucleado de 48 capas que acepta entradas de imagen y texto y genera texto, con atención híbrida (40 capas locales de ventana deslizante de 1024 tokens y 8 capas globales) y routing top-8 sobre 384 expertos por capa.

La relevancia de esta ficha concreta no está en el modelo base, sino en el trabajo de compresión: los 18.432 slots de experto (48 capas x 384 expertos) se almacenan en tres anchos de trellis (K2, K3 y K4), de modo que el ancho de servicio se selecciona en tiempo de carga mediante un manifiesto. Cada ancho ofrece un compromiso distinto entre fidelidad de pesos y tamaño, con errores de Frobenius relativos verificados de 0,26 (K2), 0,13 (K3) y 0,067 (K4).

El repositorio ocupa 691,1 GB e incluye pesos densos no-expertos prepackados en MXFP8, la torre de visión en BF16/FP32 exacta, un drafter MTP de 5 capas y ficheros de índice pre-sliced para tensor-parallel de 1, 2, 3, 4 y 8 rangos. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal no bucleado (Inkling2ForConditionalGeneration), atención híbrida 5:1 local/global con AttnRes |
| Parametros totales | no disponible (repo de 691,1 GB; 18.432 slots de experto en 48 capas) |
| Parametros activos | top-8 de 384 expertos enrutados por capa, 0 expertos compartidos; total efectivo no disponible |
| Longitud de contexto | ventana deslizante local de 1024 tokens en 40 capas; contexto global no disponible |
| Tipos de cuantizacion | EXLR8 trellis K2, K3 y K4 (codebook mul1, redondeo FP8 E4M3); expertos no-expertos en MXFP8; resto en BF16/FP32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (trellis EXLR8 con sufijo .mul1, densos MXFP8, visión BF16/FP32, drafter MTP) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 48 capas, todas ellas capas MoE enrutadas (hidden_size 4608, intermediate_size 2304, 384 expertos enrutados por capa, top-8, sin expertos compartidos, 18 unidades de 128 canales por proyección y 36 bloques hidden-side). La atención es híbrida: 40 capas locales con sliding_window_size de 1024 y 8 capas globales en L5, L11, L17, L23, L29, L35, L41 y L47, con consultas de residuo de atención por profundidad (AttnRes) conservadas en FP32.

La cuantización la realiza la herramienta exlr8enc con codebook mul1 (0x83DCD12D), rotación Hadamard por bloques de 128, shrinkage hessiano tau = 8000 y shrink_min_erank = 200. Los pesos trellis deben decodificarse con el codebook mul1 y redondearse a FP8 E4M3 (round-to-nearest-even, saturante) antes de aplicar la transformada Hadamard y los vectores laterales. Los 241 tensores no-expertos (wq_du, wo_ud, wk_dv, wv_dv, gate_attn y unembed) están prepackados en MXFP8 nativo; routers, convoluciones cortas, normas, embedding, attention sinks y AttnRes se conservan en BF16/FP32. La torre de visión de 23 capas (422 tensores) se mantiene exacta en BF16/FP32 y el drafter MTP de 5 capas (3,42 GB) se copia literal del checkpoint upstream. No se especifican en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline image-text-to-text), con torre de visión de 23 capas preservada en precisión completa.
- Razonamiento multi-paso mediante el drafter MTP de 5 capas incluido, que permite decodificación especulativa.
- Routing MoE top-8 sobre 384 expertos por capa, con tres anchos de trellis seleccionables en carga para ajustar calidad y huella.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal en producción con presupuesto de VRAM ajustado: cargar el manifiesto K2 reduce el tamaño de los expertos a costa de mayor error de pesos (Frobenius relativo 0,26), adecuado para tareas de clasificación o resumen donde la fidelidad exacta no es crítica.
- Servicio de alta fidelidad en clústeres con tensor-parallel: usar los índices pre-sliced tp2, tp4 u tp8 con el manifiesto K4 (error 0,067) para repartir los 18.432 slots de experto entre GPUs y mantener calidad cercana al modelo base.
- Evaluación comparativa de cuantizaciones: los tres anchos K2/K3/K4 con auditoría matemática de 18.432/18.432 expertos permiten medir el impacto del ancho de trellis en benchmarks sin reentrenar.
- Procesamiento de documentos con imagen y texto: la torre de visión en BF16/FP32 exacta y la ventana local de 1024 tokens permiten extraer información de capturas, formularios o diagramas en flujos por lotes.
- Decodificación especulativa de baja latencia: el drafter MTP de 5 capas incluido en el repo permite acelerar la generación en entornos donde la latencia por token es crítica.
- Investigación en compresión de MoE: el formato EXLR8 con codebook mul1, rotación Hadamard y shrinkage hessiano sirve como referencia reproducible para estudiar la relación entre ancho de trellis y error de pesos en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de fidelidad de pesos:

| Ancho | Error Frobenius relativo (min / p50 / p95 / max) | Mediana herr por capa (mediana / max-p95 / max global) |
|---:|---|---|
| K2 | 0,2617 / 0,2618 / 0,3234 / 0,3606 | 0,02961 / 0,04393 / 0,04741 |
| K3 | 0,1320 / 0,1320 / 0,1642 / 0,1829 | 0,00734 / 0,01104 / 0,01192 |
| K4 | 0,0669 / 0,0670 / 0,0834 / 0,0929 | 0,00188 / 0,00283 / 0,00306 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo completo ocupa 691,1 GB, pero el ancho de trellis seleccionado y el tensor-parallel reducen la huella efectiva.
- GPU recomendadas: no disponible en la información proporcionada; el soporte de tensor-parallel 1, 2, 3, 4 y 8 sugiere despliegue multi-GPU en entornos de datacenter.
- Cabe en GPU de consumo: no disponible; el tamaño del repo y la presencia de 384 expertos por capa hacen improbable el despliegue en una sola GPU consumer sin cuantización adicional.
- Opciones de despliegue: el formato EXLR8 requiere un loader compatible que decodifique trellis con el codebook mul1 y redondee a FP8 E4M3; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/inkling-2-small-exlr8-k2-k3-k4 | no disponible (MoE 48 capas, 384 expertos/capa) | local 1024, global no disponible | EXLR8 K2/K3/K4 + MXFP8 | apache-2.0 | Hugging Face, 92.882 descargas |
| thinkingmachines/Inkling-2-Small-MXFP8 | no disponible | no disponible | MXFP8 | no disponible en la información proporcionada | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos de la misma categoría para una comparativa más amplia.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- El formato EXLR8 es propietario y requiere un loader específico que implemente la decodificación trellis con codebook mul1 y el redondeo FP8 E4M3; no es compatible con runtimes estándar sin adaptación.
- El ancho K2 introduce un error de Frobenius relativo medio de 0,26, lo que puede degradar tareas que exigen fidelidad numérica alta.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de factualidad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar el LICENSE del repositorio para condiciones adicionales.
- El repositorio de 691,1 GB exige almacenamiento considerable y planificación de descarga por capas y anchos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- La fecha de creación (2026-12-08) y el pipeline image-text-to-text sugieren un modelo reciente; la ausencia de benchmarks publicados limita la evaluación objetiva en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/inkling-2-small-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Especificación del formato EXLR8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Repositorio EXLR8: https://github.com/kindlingai/exlr8
