# hacamy123456/Meiiie-350M-v3

## Resumen

Meiiie-350M-v3 es un modelo de lenguaje decoder-only de 350,987,311 parámetros entrenado desde inicialización aleatoria por Neko Core (hacamy123456) para generación de texto en vietnamita. No utiliza pesos preentrenados de terceros, logits de profesor externo ni vocabularios ajenos, lo que lo convierte en un ejercicio de entrenamiento íntegro desde cero para un idioma concreto. Emplea una arquitectura transformer de 48 capas con dimensión oculta de 768, atención GQA (12 cabezas, 4 cabezas KV) y SwiGLU, con un contexto máximo de 1.024 tokens.

El modelo se distribuye en FP16 con un tamaño de 702,3 MB, lo que permite su ejecución en CPU de consumo a velocidades de 7,3-8,1 tokens por segundo. Ha sido entrenado sobre 3.960 millones de tokens únicos de vietnamita (11,3 tokens por parámetro), combinando prosa, literatura de dominio público y datos filtrados de FineWeb2, FinePDFs y Wikipedia en vietnamita. La versión publicada corresponde a la etapa 6A con SFT v8.2.

Su relevancia radica en la transparencia metodológica: el autor documenta el proceso de filtrado de datos (1.094.530 documentos rechazados), la ampliación de profundidad preservadora de función desde un modelo de 160M y las limitaciones actuales sin selección sesgada de resultados. Es un modelo de nicho, orientado a vietnamita y a experimentación en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, SwiGLU, SmearGate, Canon-4, Block AttnRes, Value Residual, QK-Norm, RoPE (theta = 100.000) |
| Parametros totales | 350.987.311 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | FP16 publicado (702,3 MB); sin pérdida respecto a FP32 en CPU; no se documentan otros formatos |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), `meiiie_350m_v3_stage6a_sft_v8_compact_fp16.pt` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 48 capas con `d_model = 768` y `ffn_hidden = 2.176` en las capas SwiGLU. La atención es de tipo Grouped-Query con 12 cabezas de consulta y 4 cabezas de clave/valor, con QK-Norm y RoPE de theta 100.000. Incorpora mecanismos residuales y de profundidad poco habituales en modelos pequeños: SmearGate, Canon-4 (kernel de tamaño 4), Block AttnRes (bloques de tamaño 8) y Value Residual. Dispone además de una memoria léxica Engram-65.536 (65.536 buckets, dimensión 128) que realiza búsqueda hasheada O(1) de n-gramas. El tokenizador es un BPE propio de vietnamita puro, `VN-BPE-32768-v2`, con vocabulario de 32.768 y 4,955 bytes por token.

El entrenamiento partió de un modelo previo de 160M (24 capas × 768, Engram-16.384, 1.960 millones de tokens) mediante duplicación de profundidad preservadora de función y expansión de la tabla Engram, verificado con `ΔCE = 0.000000` y `max_logit_diff = 0.000000` antes de la adaptación. La etapa 6A añadió 2.001 millones de tokens nuevos en 15.250 pasos de 131.072 tokens por paso sobre una GPU Blackwell de 96 GB, con datos de FineWeb2 vie_Latn (64,6 %), FinePDFs vie_Latn (31,3 %) y Wikipedia VI (4,1 %). Se aplicó un filtrado determinista que rechazó 1.094.530 documentos de baja calidad y una cuarentena de fugas de benchmarks (77 documentos). La optimización combinó NorMuon (pesos 2D) y AdamW (embeddings y pesos 1D), con schedule WSD, anneal de libros literarios y EMA (0,995). El ajuste posterior (SFT v8.2) partió de 18.314 filas, purgó 9.875 contaminadas o duplicadas y añadió 1.351 diálogos naturales de 4 turnos y 493 muestras de verso Lục Bát verificadas con `prosody.py`.

## Capacidades

- Generación de texto en vietnamita: prosa natural, conversación y verso clásico vietnamita (Lục Bát).
- Conversación multi-turno: el SFT incluye diálogos de 4 turnos con acuses de recibo casuales y cambios de tema.
- Razonamiento básico y respuesta a instrucciones dentro de la ventana de 1.024 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al vietnamita; no se documenta soporte de otros idiomas.
- Capacidades especiales: memoria léxica Engram para n-gramas; sin modo thinking, visión ni audio documentados.

## Casos de uso

- Generación de prosa vietnamita: el modelo produce texto narrativo y descriptivo en vietnamita gracias a su entrenamiento sobre literatura de dominio público y corpus filtrados; adecuado para borradores y contenido editorial de baja exigencia.
- Composición de verso Lục Bát: el SFT incluye muestras verificadas con `prosody.py`, por lo que puede emplearse para generar y asistir en la composición de este formato clásico vietnamita.
- Chatbots de atención al cliente en vietnamita: con 1.024 tokens de contexto puede gestionar conversaciones cortas multi-turno en entornos de CPU sin GPU dedicada, a 7,3-8,1 tok/s.
- Prototipado e investigación en PLN de vietnamita: sirve como modelo base pequeño y reproducible para experimentos de tokenización, filtrado de datos y arquitecturas residuales en un solo equipo.
- Despliegue en dispositivos de borde o sin GPU: sus 702,3 MB en FP16 permiten inferencia en CPU de consumo, útil para demos locales y entornos con restricciones de hardware.
- Educación y divulgación: la documentación detallada del pipeline de datos y entrenamiento lo hace útil como caso de estudio de entrenamiento desde cero con presupuesto frugal.
- Generación de texto con memoria léxica de n-gramas: la Engram-65.536 puede aprovecharse en tareas donde la repetición de frases y colocaciones vietnamitas es relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: perplejidad de evaluación sobre `eval_stage6.bin` (5,86M tokens, 5.056 documentos) con descenso monótono de la pérdida de entropía cruzada (2,4610 → 2,4179 → 2,3999 → 2,3803), 0 pasos omitidos y `train_eval_overlap = 0`. También se indica un rendimiento de 7,3-8,1 tok/s en CPU con FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP16; en FP32 sería de unos 1,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo está pensado para CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.), con amplio margen.
- Opciones de despliegue: PyTorch nativo (pesos `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato `.pt` requeriría conversión para estos runners.
- Latencia y throughput: 7,3-8,1 tok/s en CPU de consumo según la model card; sin datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meiiie-350M-v3 | 350,99M | 1.024 | vi | Apache 2.0 | Hugging Face (`.pt`) |
| Qwen2.5-0.5B | 494M | 32.768 | multilingue | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| SmolLM2-360M | 362M | 8.192 | ingles principalmente | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Gemma-2-2B | 2.600M | 8.192 | multilingue | Gemma license | Hugging Face (safetensors) |

La comparación directa es limitada: Meiiie-350M-v3 está especializado en vietnamita y su contexto de 1.024 tokens es muy inferior al de los modelos generalistas de tamaño similar. No se dispone de benchmarks comparativos publicados para establecer diferencias de rendimiento objetivas.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Entrenado exclusivamente en vietnamita; no se espera un rendimiento aceptable en otros idiomas.
- Riesgo de alucinación inherente a un modelo de 350M con 3,96B tokens de entrenamiento; la model card reconoce modos de fallo actuales sin cuantificarlos.
- Sesgos potenciales derivados del corpus (FineWeb2, FinePDFs, Wikipedia y literatura de dominio público), sin evaluación de sesgos documentada.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni evaluación de seguridad para producción.
- Pesos únicamente en formato `.pt`; requiere conversión para runners estándar como llama.cpp u Ollama.
- El modelo se declara como un hito intermedio hacia etapas posteriores (Stage 6B VN-Edu y RL verificable), por lo que su calidad no debe equipararse a la de modelos generalistas más grandes.
- Sin soporte documentado de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/hacamy123456/Meiiie-350M-v3
- Demo en vivo: https://meiiie.holilihu.online
- GitHub: https://github.com/meiiie/Meiiie-LLM
- Informe técnico: TECHNICAL_REPORT.md (referenciado en la model card del repositorio)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
