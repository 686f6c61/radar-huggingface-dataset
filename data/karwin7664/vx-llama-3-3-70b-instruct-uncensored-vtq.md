# karwin7664/VX-Llama-3.3-70B-Instruct-Uncensored-VTQ

## Resumen
VX-Llama-3.3-70B-Instruct-Uncensored-VTQ es una conversión a cuantización nativa GGUF del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, publicada por el usuario karwin7664 para el motor de inferencia VoltaXceed-Dense (`vxd`). El modelo base es una versión "abliterated" de Llama-3.3-70B-Instruct de Meta, en la que se han eliminado los mecanismos de rechazo para reducir las restricciones de contenido. La conversión aplica la cuantización propietaria VTQ (VoltaXceed Quantization) en varios niveles de precisión (T3, T3P5, T4) para reducir el peso del modelo de 70B a entre 26,63 GiB y 33,89 GiB.

El repositorio incluye además un drafter de decodificación especulativa (Llama-3.2-1B-Instruct cuantizado en VTQ_T4, 615 MiB) que acelera la generación en configuraciones de VRAM limitada. La relevancia de esta ficha radica en que documenta una cuantización agresiva de un modelo de 70B con verificación en hardware real (V100 32GB), lo que permite ejecutar un modelo de esta escala en una única GPU de 32 GB con throughputs de hasta 63 tok/s mediante decodificación especulativa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3 70B) |
| Parametros totales | 70B (según modelo base; no verificado en el repo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (según ejemplo de `vxd serve --ctx 16384`; el modelo base soporta más) |
| Tipos de cuantizacion | VTQ_T3 (FFN T3 + Attn T3P5 + Head T4), VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | no disponibles oficialmente; verificado EN y KO en el model card |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (VTQ nativo) |

## Arquitectura y entrenamiento
El modelo es una conversión cuantizada de Llama-3.3-70B-Instruct-abliterated, que a su vez es una versión modificada de Llama-3.3-70B-Instruct de Meta. La arquitectura subyacente es un transformer denso de 70.000 millones de parámetros con atención por grupos (GQA) y RoPE, propia de la familia Llama 3.3. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada; el model card solo documenta el proceso de cuantización y verificación.

La innovación técnica principal es la cuantización VTQ (VoltaXceed Quantization), que aplica niveles de precisión diferenciados por tipo de capa: VTQ_T3 usa T3 en las capas FFN, T3P5 en atención y T4 en la cabeza de salida, logrando 26,63 GiB; VTQ_T4 aplica T4 uniforme con ~4,13 bits por peso y SQNR de 22,3 dB, ocupando 33,89 GiB. Se incluye un drafter de decodificación especulativa (Llama-3.2-1B-Instruct en VTQ_T4) que permite verificación sin pérdida (lossless) y multiplica el throughput en configuraciones de VRAM ajustada.

## Capacidades
- Generación de texto en inglés y coreano (verificado en el model card; otros idiomas no confirmados).
- Razonamiento y generación de código (benchmarks internos con tareas de `binary_search`, `hash-map` y JSON libre).
- Decodificación especulativa con drafter companion Llama-3.2-1B para acelerar la inferencia.
- Modo "uncensored" (abliterated): el modelo base ha sido modificado para reducir rechazos de contenido.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte CUDA (tag `cuda`).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso
- Inferencia de un modelo de 70B en una única GPU de 32 GB: la variante VTQ_T3 (26,63 GiB) cabe completa en una V100 32GB o RTX 5090 32GB, permitiendo desplegar un modelo de gran escala sin infraestructura multi-GPU.
- Generación de código asistida en entornos con VRAM limitada: con el drafter Llama-3.2-1B se alcanzan 49,44 tok/s en tareas de código (`binary_search`) y 45,98 tok/s a temperatura 0,7, adecuado para autocompletado y generación de funciones.
- Generación de JSON estructurado: el benchmark `sparkDash EN Free JSON` reporta 61,23 tok/s con E[τ]=7,08, útil para pipelines de extracción de datos y salidas estructuradas.
- Procesamiento de texto en coreano: el model card verifica generación coherente en KO con throughputs de 23,50 a 48,67 tok/s según tarea, adecuado para aplicaciones multilingües EN/KO.
- Investigación sobre cuantización extrema: el repo documenta SQNR y verificación lossless de decodificación especulativa, sirviendo como referencia para estudiar el impacto de cuantizaciones de ~4 bpw en modelos de 70B.
- Despliegue en servidor local con `vxd serve`: el ejemplo de arranque con `--ctx 16384 --port 8080` permite exponer el modelo como endpoint HTTP para integración en aplicaciones internas.
- Experimentación con modelos abliterated: para investigadores que estudian el efecto de la eliminación de mecanismos de rechazo en modelos de gran escala.

## Benchmarks y rendimiento
Los benchmarks publicados son de throughput en hardware real (V100 32GB, best-of-3, temperatura 0,0 salvo indicación):

| Configuración | Suite | Temp | Throughput (tok/s) | E[τ] / Notas |
|---|---|---:|---:|---|
| V100 32GB · VTQ_T3 (AR puro) | sparkDash EN Code | 0,0 | 15,41 | 1,00 (baseline, 100% VRAM) |
| V100 32GB · VTQ_T3 + Llama-3.2-1B | sparkDash EN Structured (1→200) | 0,0 | 63,36 | E[τ]=6,89, lossless |
| V100 32GB · VTQ_T3 + Llama-3.2-1B | sparkDash EN Code (binary_search) | 0,0 | 49,44 | E[τ]=5,61, lossless |
| V100 32GB · VTQ_T3 + Llama-3.2-1B | sparkDash EN Prose (hash-map) | 0,0 | 27,56 | E[τ]=3,15, lossless |
| V100 32GB · VTQ_T3 + Llama-3.2-1B | sparkDash EN Free JSON | 0,0 | 61,23 | E[τ]=7,08, lossless |
| V100 32GB · VTQ_T3 + Llama-3.2-1B | sparkDash-KO Structured | 0,0 | 48,67 | E[τ]=4,88, lossless |
| V100 32GB · VTQ_T3 + Llama-3.2-1B | sparkDash-KO Code | 0,0 | 44,10 | E[τ]=5,00, lossless |
| V100 32GB · VTQ_T3 + Llama-3.2-1B | sparkDash-KO Prose | 0,0 | 23,50 | E[τ]=2,71, lossless |
| V100 32GB · VTQ_T3 + Llama-3.2-1B | sparkDash EN Code | 0,7 | 45,98 | E[τ]=5,61, lossless |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 26,63 GiB para VTQ_T3 y 33,89 GiB para VTQ_T4 (más ~615 MiB del drafter companion).
- GPU recomendadas: V100 32GB o RTX 5090 32GB para VTQ_T3 con drafter (100% en VRAM); A6000 48GB o A100 80GB para VTQ_T4 completo; configuración híbrida 3-way en 32GB para VTQ_T4.
- Cabe en GPU consumer: sí, en RTX 5090 32GB con VTQ_T3; no en GPUs de 24GB sin configuración híbrida (no documentada para 24GB).
- Opciones de despliegue: motor VoltaXceed-Dense (`vxd serve`), con soporte de drafter especulativo y parámetro `--ctx`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,41 tok/s en AR puro y hasta 63,36 tok/s con decodificación especulativa en V100 32GB (ver tabla de benchmarks).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Llama-3.3-70B-Instruct-Uncensored-VTQ | 70B (denso) | 16.384 (config. ejemplo) | Hasta 63,36 tok/s con drafter en V100 32GB | llama3.3 | Hugging Face (GGUF VTQ) |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B (denso) | no disponible | no disponible | llama3.3 | Hugging Face (pesos originales) |
| Llama-3.3-70B-Instruct (Meta) | 70B (denso) | 128K (según Meta) | no disponible en esta ficha | llama3.3 | Hugging Face / Meta |

La comparativa se limita a las alternativas identificables en la información proporcionada; no se dispone de datos de rendimiento de los modelos base para comparar directamente.

## Limitaciones y advertencias
- El modelo es "abliterated" (uncensored): se han reducido los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o dañino; requiere filtros adicionales en producción.
- Riesgo de alucinación propio de los modelos Llama 3.3, no evaluado en esta conversión.
- Idiomas verificados solo EN y KO; el comportamiento en castellano u otros idiomas no está documentado.
- La licencia llama3.3 impone restricciones de uso comercial (política de licencia de Llama 3.3 de Meta); revisar los términos antes de uso en producción.
- La cuantización VTQ (~4,13 bpw en T4) introduce pérdida de precisión respecto al modelo original; el SQNR de 22,3 dB en T4 es el único dato de calidad publicado.
- El recuento de parámetros no está verificado en el repo (aviso explícito de Hugging Face); el tamaño de 70B se infiere del modelo base.
- Dependencia del motor propietario VoltaXceed-Dense (`vxd`): no hay compatibilidad documentada con ecosistemas estándar como llama.cpp o vLLM, lo que limita la portabilidad.
- El contexto de 16.384 tokens es la configuración de ejemplo; no se confirma el máximo soportado tras la cuantización.
- Repositorio con 0 likes y 831 descargas; madurez y soporte comunitario limitados.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-Llama-3.3-70B-Instruct-Uncensored-VTQ
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter companion: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
