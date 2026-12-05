# efe-T/delta-hybrid-423m-32k

## Resumen

Delta-hybrid-423m-32k es un modelo de lenguaje preentrenado de 423,2 millones de parámetros desarrollado por el usuario efe-T y publicado en Hugging Face. Se trata de una arquitectura híbrida que combina capas de memoria basadas en la regla delta con compuertas (gated delta-rule) y capas de atención GQA con ventana deslizante, en una proporción 2:1 y un total de 24 capas. El modelo está entrenado sobre FineWeb-Edu con una longitud de contexto de hasta 32.768 tokens.

El modelo aborda el problema del coste cuadrático de la atención tradicional en contextos largos: al intercalar capas de memoria lineal con capas de atención de ventana limitada (W=2048), busca mantener la eficiencia computacional en secuencias largas sin renunciar por completo a la atención local. Está entrenado en dos fases (una a 4K de contexto y otra a 32K) y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones.

Por su tamaño, es un modelo pequeño orientado a experimentación, investigación en arquitecturas híbridas y despliegue en hardware modesto. No obstante, la información pública disponible es muy limitada: no hay resultados de benchmarks, ni datos sobre idiomas soportados, ni documentación de rendimiento más allá de la pérdida de validación reportada (3,1333, PPL 22,95 a T=32768).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 16 capas gated delta-rule + 8 capas GQA con sliding-window attention (W=2048) |
| Parámetros totales | 423,2M (281,5M sin embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint.pt` con `model_state_dict`); no se documentan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue un layout de 24 capas con el patrón `DDADDADDADDADDADDADDADDA`, donde cada bloque de tres capas contiene dos capas de memoria gated delta-rule y una capa de atención GQA. La dimensión del modelo es d=1024, con 8 cabezas de consulta y 2 cabezas KV (GQA), y una ventana de atención deslizante de 2048 tokens. La combinación de capas de memoria lineal (delta-rule) con atención local busca reducir el coste de la atención en secuencias largas manteniendo capacidad de modelado local.

El entrenamiento se realizó sobre el dataset `karpathy/fineweb-edu-100B-gpt2-token-shards` con un vocabulario de 50.384 tokens (BPE de 50K). Se estructuró en dos fases: la primera de 30 minutos a 4K de contexto y la segunda de 30 minutos a 32K. En total, el modelo procesó 540.573.696 tokens en 60 minutos de entrenamiento (1.833 pasos). La pérdida de validación reportada a T=32768 es de 3,1333 (perplejidad 22,95). Se utilizaron kernels FlashAttention 3 (varlen) para la atención y FlashQLA para las capas delta. El entrenamiento usa el optimizador NorMuon junto con estados de optimizador para embeddings, cabeza y parámetros escalares y de timescale. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva a partir de un modelo base preentrenado (no ajustado por instrucciones).
- Modelado de lenguaje con contexto largo de hasta 32.768 tokens.
- Capacidad de continuación de texto y modelado de documentos largos gracias a la ventana extendida.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües: no disponibles (el dataset FineWeb-Edu es predominantemente en inglés).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve como banco de pruebas para estudiar el comportamiento de capas gated delta-rule combinadas con atención de ventana deslizante en contextos largos, comparando su eficiencia frente a transformers puros.
- Modelado de documentos largos: con 32K de contexto, puede procesar artículos, informes o transcripciones extensas para tareas de continuación o resumen extractivo, aunque al ser un modelo base requiere ajuste para tareas concretas.
- Fine-tuning para clasificación de texto: su tamaño de 423M permite ajustarlo en una sola GPU consumer para tareas de clasificación o etiquetado sobre textos largos.
- Generación de texto especializado tras ajuste: partiendo de los checkpoints preentrenados, se puede afinar para dominios concretos (legal, científico, técnico) con costes de cómputo reducidos.
- Experimentación con decodificación y eficiencia: útil para medir throughput y latencia de arquitecturas híbridas frente a atención completa en secuencias de 32K.
- Educación y reproducción de experimentos: el modelo incluye checkpoints reanudables con estados de optimizador y RNG, lo que facilita reproducir el entrenamiento y estudiar la dinámica de entrenamiento en dos fases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación a T=32768: 3,1333 (perplejidad 22,95) sobre FineWeb-Edu.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,85 GB solo para pesos (423M × 2 bytes); con overhead de activaciones y KV cache para 32K de contexto, el consumo puede aumentar de forma significativa.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en bf16 con contexto moderado; para contexto completo de 32K se recomienda 16 GB o más.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090, siempre que se gestione el KV cache para contextos largos.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch (`checkpoint.pt`) con código propio (`HGpt`, `checkpoint_io`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La integración requeriría adaptar el código de carga.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| delta-hybrid-423m-32k | 423,2M | 32.768 | MIT | Hugging Face (checkpoint PyTorch) |
| Modelos comparables de ~400M | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (híbridos delta-rule + atención) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no ajustado por instrucciones: no sigue instrucciones de forma fiable sin fine-tuning adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no documentados; el dataset FineWeb-Edu es mayoritariamente en inglés, por lo que el rendimiento en castellano es incierto.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), lo que impide evaluar su calidad relativa.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repo ocupa 27,7 GB, lo que sugiere la presencia de múltiples checkpoints; el peso real del modelo es mucho menor.
- No se documenta compatibilidad con herramientas de despliegue estándar (vLLM, llama.cpp), lo que añade fricción para producción.
- El entrenamiento reportado es muy corto (60 minutos, 540M tokens), lo que limita la calidad del modelo frente a modelos entrenados con billones de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efe-T/delta-hybrid-423m-32k
- Dataset FineWeb-Edu (karpathy/fineweb-edu-100B-gpt2-token-shards): no disponible como enlace directo en la información proporcionada
- Paper de gated delta-rule: no disponible en la información proporcionada
- Repositorio de código (HGpt, checkpoint_io): no disponible en la información proporcionada
