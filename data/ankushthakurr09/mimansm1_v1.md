# ankushthakurr09/MimansM1_v1

## Resumen

Mimans M1 es un modelo de lenguaje causal (decoder-only) de 514 millones de parámetros entrenado desde cero por el desarrollador independiente ankushthakurr09 sobre código, matemáticas y texto técnico. Se presenta como un experimento de preentrenamiento a pequeña escala que alcanza un hito de 5.010 millones de tokens procesados (paso global 9.551) con una pérdida final de 1,9756, empleando kernels personalizados escritos en TileLang para GPU Blackwell (sm_120) y una optimización híbrida Muon + AdamW.

La arquitectura combina atención con GQA en proporción 10:2, FFN con SwiGLU, normalización RMSNorm y un mecanismo propio denominado AttnRes Skip Gating. El contexto nativo es de 4.096 tokens, ampliable hasta 8.192, con RoPE configurado a theta 500.000, y un vocabulario de 49.152 entradas mediante BPE a nivel de byte con soporte para relleno en medio (FIM).

Su relevancia es acotada pero concreta: documenta una receta completa de entrenamiento de un modelo pequeño desde cero sobre hardware de consumo de gama alta (RTX 5090), con licencia Apache 2.0 y pesos en safetensors. No es un modelo de propósito general competitivo, sino una referencia técnica para quienes quieran replicar o estudiar pipelines de preentrenamiento de bajo presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (10:2), SwiGLU FFN, AttnRes Skip Gating y RMSNorm |
| Parametros totales | 577.260.032 según safetensors; la model card declara 514.345.526 (514M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens nativo; maximo 8.192 |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PyTorch, requiere `trust_remote_code=True` por `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 514M parámetros con atención de consultas agrupadas en ratio 10:2 (diez cabezas de consulta por cada dos de clave/valor), capa FFN con activación SwiGLU, RMSNorm y un componente propietario llamado AttnRes Skip Gating que el autor no detalla en la model card. El tokenizador es un BPE a nivel de byte con vocabulario de 49.152 entradas e incorpora tokens especiales para relleno en medio (FIM), lo que habilita tareas de completado de código en medio de un fichero. La posición se codifica con RoPE con theta de 500.000, valor habitual para favorecer la extensión de contexto más allá de la ventana nativa.

El entrenamiento se realizó desde cero sobre 5.010 millones de tokens de código, matemáticas y texto técnico, durante 9.551 pasos globales, con una pérdida final de 1,9756. La infraestructura es singular: kernels personalizados en TileLang compilados para la arquitectura Blackwell (sm_120) sobre una única NVIDIA GeForce RTX 5090, y un optimizador híbrido que combina Muon con AdamW. No se documentan fases de RLHF, DPO ni ajuste supervisado posteriores, ni la composición exacta del corpus de entrenamiento.

## Capacidades

- Generación de texto causal en inglés y en dominios técnicos.
- Generación y completado de código, con soporte de relleno en medio (FIM) gracias a los tokens especiales del tokenizador.
- Razonamiento matemático básico derivado del corpus de preentrenamiento, sin ajuste instructivo documentado.
- Completado de fragmentos de código en editores o pipelines, que es el caso de uso para el que está explícitamente diseñado.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso con planificación explícita.
- No dispone de modo de razonamiento (thinking mode), visión, audio ni otras modalidades.
- Multilingüismo limitado: la model card solo declara inglés y código.

## Casos de uso

- Autocompletado de código en el editor: el modelo está preentrenado sobre código con tokens FIM, por lo que puede insertar fragmentos en el hueco de una función existente con un contexto de hasta 4.096 tokens, suficiente para un fichero de tamaño medio.
- Generación de funciones y utilidades cortas: con 514M parámetros y una pérdida de 1,9756 sobre corpus técnico, es adecuado para producir stubs, funciones auxiliares y scripts de menos de un centenar de líneas, no para proyectos completos.
- Relleno de documentación técnica: puede completar docstrings, comentarios y secciones de README a partir de firmas de funciones y contexto circundante, aprovechando el entrenamiento sobre texto técnico.
- Prototipado de pipelines de generación de código en CI: al pesar unos 10,4 GB en safetensors y caber en una GPU de consumo, se puede desplegar como servicio interno de sugerencias en revisión de parches o generación de tests unitarios simples.
- Experimentación académica y reproducción: sirve como base para estudiar recetas de preentrenamiento de bajo presupuesto con Muon + AdamW y kernels TileLang, replicando el pipeline sobre una sola GPU Blackwell.
- Generación de expresiones y fragmentos matemáticos: para tareas de completado de fórmulas o pasos intermedios en contextos educativos, siempre con verificación humana dado el tamaño reducido del modelo.
- Base para ajuste fino posterior: al estar bajo Apache 2.0 y en safetensors, se puede partir de él para SFT o DPO en dominios concretos de código, algo que el autor no ha realizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida de entrenamiento final (1,9756) tras 5.010 millones de tokens y 9.551 pasos globales, sin evaluaciones en MMLU, HumanEval, GSM8K ni otros conjuntos estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP32): en torno a 2,3 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en BF16/FP16: aproximadamente 1,2 GB para pesos; con contexto de 4.096 tokens y GQA 10:2, la caché KV es reducida y el total se mantiene por debajo de 3 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. El modelo se entrenó en una RTX 5090 (Blackwell sm_120) y los kernels TileLang están orientados a esa arquitectura; en GPUs anteriores pueden requerir recompilación o no estar disponibles.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4080, RTX 4090 y RTX 5090, así como en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la vía documentada. No se publican pesos GGUF, por lo que llama.cpp y Ollama no están soportados de forma nativa sin conversión previa. vLLM y TGI requerirían adaptar el código personalizado del modelo.
- Latencia y throughput estimados: no disponible. No se publican mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mimans M1 | 514M (577M en safetensors) | 4.096 (hasta 8.192) | Apache 2.0 | Hugging Face, safetensors con `custom_code` | Preentrenado desde cero, sin benchmarks publicados |
| Qwen2.5-Coder-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face, safetensors y GGUF | Ajustado para código, benchmarks publicados, ecosistema amplio |
| StarCoder2-3B | 3B | 16.384 | BigCode OpenRAIL-M | Hugging Face, safetensors | Mayor tamaño y contexto, licencia con restricciones de uso |
| SmolLM2-360M | 360M | 8.192 | Apache 2.0 | Hugging Face, safetensors y GGUF | Modelo pequeño de propósito general con evaluación publicada |

La comparación directa favorece a las alternativas establecidas en contexto, ecosistema de despliegue y disponibilidad de evaluaciones. Mimans M1 aporta únicamente el interés de su receta de entrenamiento reproducible y su licencia permisiva.

## Limitaciones y advertencias

- Sin ajuste instructivo: no sigue instrucciones de forma fiable; está pensado para completado, no para diálogo.
- Riesgo elevado de alucinación y de código sintácticamente plausible pero incorrecto, dado el volumen de entrenamiento relativamente bajo (5.010 millones de tokens) para un modelo de este tamaño.
- Contexto limitado a 4.096 tokens nativos; la extensión a 8.192 no está validada con evaluaciones publicadas.
- Solo inglés y código: no hay soporte declarado de castellano ni de otros idiomas.
- Discrepancia entre el recuento de parámetros de la model card (514M) y el de los safetensors (577M), que conviene verificar antes de dimensionar el despliegue.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar `custom_code` antes de usarlo en producción.
- Los kernels TileLang están orientados a Blackwell (sm_120); el rendimiento en otras arquitecturas no está documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que no se recomienda su uso en producción sin una evaluación propia.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación hace necesario validar las salidas en cualquier flujo automatizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ankushthakurr09/MimansM1_v1
- Repositorio de TileLang: https://github.com/tile-ai/tilelang
- Documentación de Transformers sobre código personalizado: https://huggingface.co/docs/transformers/custom_models
- Paper de Muon (optimizador): https://github.com/KellerJordan/Muon
