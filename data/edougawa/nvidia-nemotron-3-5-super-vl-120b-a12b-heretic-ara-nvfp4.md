# edougawa/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-heretic-ara-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-heretic-ara-NVFP4 es un checkpoint cuantizado en precisión mixta NVFP4/FP8 de un modelo vision-lenguaje de NVIDIA, editado posteriormente mediante la técnica Heretic ARA (Arbitrary-Rank Ablation) para eliminar restricciones de rechazo. Lo publica el usuario edougawa sobre el trabajo de spiritfather, que a su vez parte del modelo original nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16. El objetivo es ofrecer una variante "abliterated" (sin mecanismos de negativa) del Nemotron 3.5 Super VL, cuantizada para caber en una única NVIDIA DGX Spark de 128 GB de memoria unificada con vLLM.

La arquitectura es híbrida (nemotron_h_omni): combina capas Mamba con atención y capas MoE, más una torre de visión para entrada de imagen y salida de texto. El nombre comercial indica 120B-A12B, es decir, 120 mil millones de parámetros totales con 12 mil millones activos por token (MoE); sin embargo, el recuento real de safetensors reportado es de 65.769.840.138 parámetros, dato que conviene tener presente frente a la nomenclatura del modelo. El contexto máximo declarado es de 1.048.576 tokens, aunque solo se ha probado hasta 262.144.

Su relevancia actual es doble: por un lado, demuestra un flujo de cuantización NVFP4 con destilación consciente de cuantización (QAD) sobre hardware Blackwell; por otro, aplica una edición de ablación sobre solo 19 tensores, lo que permite injertar el cambio como delta sobre los pesos cuantizados de NVIDIA sin recalibrar todo el modelo. Es un caso de estudio interesante para quienes trabajan con cuantización selectiva y edición de comportamiento en modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h_omni (híbrida Mamba + atención + MoE, con torre de visión) |
| Parametros totales | 65.769.840.138 (según safetensors); nomenclatura comercial 120B |
| Parametros activos | 12B (según nomenclatura A12B) |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings); probado hasta 262.144 |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos MoE), FP8 W8A8 per-tensor (Mamba, atención, lm_head), BF16 (embeddings, routers, torre de visión, proyector, resto de MTP); KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (88 shards, formato unificado ModelOpt, quant_algo: MIXED_PRECISION) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de la familia Nemotron 3.5 que intercala capas Mamba (state space model) con capas de atención y capas MoE. La torre de visión, el proyector, el tokenizer, la plantilla de chat y el código personalizado se mantienen sin cambios respecto al original. Incluye una cabeza MTP (multi-token prediction) que se conserva y cuantiza, y que se ha verificado con decodificación especulativa en vLLM (longitud media de aceptación de 3,75 de 4 con 3 tokens especulativos).

El entrenamiento original de NVIDIA no se detalla en la información disponible. Lo que sí se documenta es el proceso de cuantización: NVIDIA partió de su checkpoint BF16 y aplicó QAD sobre 32 GPUs GB300 para producir su versión NVFP4. Sobre esa base, este checkpoint injerta la edición Heretic ARA como delta: W = dequant(W_nvidia_nvfp4_qad) + (W_heretic_bf16 - W_nvidia_bf16). La edición ARA modifica exactamente 19 tensores de las capas 41 a 53 (6 out_proj de Mamba, 1 o_proj de atención y 6 capas MoE con fc2_latent_proj y shared_experts.down_proj); el resto es byte-idéntico (4.053 tensores idénticos verificados). Cada tensor modificado se recuantiza en el formato que usaba NVIDIA: BF16 sin pérdida para fc2_latent_proj, FP8 E4M3 con escala por barrido MSE (error relativo del 2,5-2,6 %) para Mamba y atención, y NVFP4 con escala por bloque (error relativo ≈7 %, típico de FP4) para los expertos compartidos.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activable y presupuesto de tokens configurable (por ejemplo, medium_effort para reducir consumo).
- Entrada de imagen y salida de texto: pipeline image-text-to-text con torre de visión intacta.
- Razonamiento matemático y científico de alta dificultad (se mencionan GPQA y AIME en la model card).
- Decodificación especulativa mediante cabeza MTP, con aceleración verificada en vLLM.
- Contexto muy largo (hasta 1M tokens declarados, probado a 256K), útil para documentos extensos y conversaciones multi-turno.
- Comportamiento "uncensored"/"abliterated": la edición ARA elimina los mecanismos de rechazo del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con contexto probado de 262.144 tokens, el modelo puede ingerir contratos, expedientes o bases de código completas en una sola pasada y responder preguntas sobre ellos sin fragmentación.
- Análisis de imágenes técnicas: la torre de visión permite extraer información de diagramas, capturas de pantalla o documentación escaneada y generar descripciones o resúmenes textuales.
- Razonamiento científico asistido: con presupuesto de tokens amplio (≥64K) y temperatura 1.0, está orientado a problemas de matemáticas y ciencia de alta dificultad, adecuado para investigación exploratoria.
- Despliegue en un único nodo DGX Spark: al caber en 128 GB de memoria unificada con vLLM y kernels Blackwell NVFP4, permite servir un modelo de gran tamaño en infraestructura compacta.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con el original.
- Evaluación de cuantización selectiva: el diseño delta sobre 19 tensores y la recuantización por grupos lo convierten en banco de pruebas para medir el impacto de la cuantización mixta NVFP4/FP8.
- Prototipado de asistentes conversacionales con contexto largo: la ventana de 1M tokens y la plantilla de chat permiten mantener historiales muy extensos en aplicaciones de atención al cliente o tutoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de proceso (longitud media de aceptación de 3,75 de 4 en decodificación especulativa, error relativo de recuantización del 2,5-2,6 % en FP8 y ≈7 % en NVFP4) y recomendaciones de muestreo basadas en pruebas internas de GPQA/AIME, pero no incluye tablas de resultados comparativos.

## Requisitos de hardware

- VRAM/memoria estimada: 75,0 GB de pesos (69,9 GiB) en 88 shards; con KV cache FP8 y estado Mamba en FP16, requiere holgura adicional, por lo que el objetivo declarado es una DGX Spark de 128 GB de memoria unificada.
- GPU recomendadas: NVIDIA DGX Spark (128 GB, objetivo principal); GPUs Blackwell con soporte de kernels NVFP4 para aprovechar la cuantización nativa.
- GPU de consumo: no disponible; el tamaño de pesos (75 GB) excede la VRAM de las RTX 4090 (24 GB) y similares, por lo que no cabe en una sola GPU consumer.
- Despliegue: vLLM es el runtime de referencia, con configuración específica (--mamba-ssm-cache-dtype float16, --enable-mamba-cache-stochastic-rounding, --mamba-cache-philox-rounds 5, --kv-cache-dtype fp8, --speculative-config con método mtp). También es compatible con transformers.
- Latencia y throughput: no disponible; solo se documenta la aceleración relativa de la decodificación especulativa (aceptación media 3,75 de 4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (edougawa) | 65,77B reales (120B-A12B comercial) | 1.048.576 | NVFP4 + FP8 mixta | openmdw-1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | 120B-A12B | 1.048.576 | BF16 | openmdw-1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 | 120B-A12B | 1.048.576 | NVFP4 + QAD | openmdw-1.1 | Hugging Face |
| spiritfather/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-heretic-ara | 120B-A12B | 1.048.576 | BF16 | openmdw-1.1 | Hugging Face |

La comparativa se limita a la propia línea genealógica del modelo, ya que no se dispone de datos de rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- La edición Heretic ARA elimina los mecanismos de rechazo del modelo original; esto puede producir respuestas ante solicitudes que el modelo base rechazaría, con implicaciones legales y éticas en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe equilibrado.
- El contexto declarado es de 1.048.576 tokens, pero solo se ha probado hasta 262.144; más allá de ese límite el comportamiento no está validado.
- La licencia openmdw-1.1 (etiquetada como "other") debe revisarse antes de uso comercial; las condiciones concretas no se detallan en la información proporcionada.
- El recuento real de parámetros (65,77B) difiere de la nomenclatura comercial (120B-A12B), lo que puede afectar a estimaciones de memoria y planificación de despliegue.
- El despliegue requiere configuraciones específicas de vLLM (estado Mamba en FP16, KV cache FP8, decodificación especulativa MTP); una configuración genérica puede degradar la calidad o la estabilidad.
- La cuantización NVFP4 introduce un error relativo de aproximadamente el 7 % en los expertos compartidos modificados, lo que puede afectar a tareas sensibles a la precisión numérica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edougawa/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-heretic-ara-NVFP4
- Modelo base (parent): https://huggingface.co/spiritfather/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-heretic-ara
- Modelo original NVIDIA BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
