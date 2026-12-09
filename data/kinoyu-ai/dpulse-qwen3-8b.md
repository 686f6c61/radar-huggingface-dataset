# Kinoyu-ai/DPulse-Qwen3-8B

## Resumen

DPulse-Qwen3-8B (también denominado DPulse-AR o PHOTON-AR) es un adaptador de borrador (*draft model*) para decodificación especulativa diseñado específicamente para Qwen/Qwen3-8B, desarrollado por Kinoyu-ai. No es un modelo independiente, sino un aditivo de pesos compartidos que se acopla a las tres últimas capas del modelo base (L33, L34 y L35, un 8,3% del total) mediante un puente de captura multicapa normalizado por escala más adaptadores LoRA de atención y MLP. Su función es acelerar la generación sin pérdida de calidad, reutilizando la caché KV verificada del modelo objetivo en lugar de mantener una caché duplicada.

La relevancia técnica del modelo reside en su estrategia de cero VRAM adicional para la caché KV y en su enfoque de *rollout* autorregresivo con reutilización de prefijo, que según el autor rompe la meseta de aceptación del slot 1+ que lastraba los esquemas de borrador paralelo en transformadores sin bucle. El adaptador ocupa apenas 150,82 MiB en GGUF Q8_0 (281,49 MiB en F16), lo que lo hace trivial de distribuir junto al modelo base.

El modelo se publica bajo licencia MIT y está orientado a los idiomas inglés, japonés y código. Su integración práctica pasa por `llama.cpp` mediante un parche de referencia que habilita el binario `llama-speculative-simple`, aunque también se distribuyen pesos en SafeTensors para uso con PyTorch y Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de borrador autorregresivo por división de capas (layer-split) con pesos compartidos sobre Qwen3-8B; puente de captura multicapa + LoRA de atención/MLP |
| Parámetros totales | 147.550.208 (solo el adaptador, según safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3-8B) |
| Tipos de cuantización | GGUF Q8_0, GGUF F16, SafeTensors FP16 |
| Idiomas soportados | Inglés, japonés, código |
| Licencia | MIT (adaptador); el modelo base Qwen3-8B es Apache-2.0 |
| Formato de pesos | SafeTensors, GGUF v3 |

## Arquitectura y entrenamiento

DPulse-AR es un adaptador de decodificación especulativa que no replica el modelo completo. Se ancla en el punto de división de la capa 33 del Qwen3-8B (36 capas en total) y comparte las capas congeladas L33, L34, L35, así como `output_norm` y `lm_head`. La captura multicapa utiliza los identificadores `[6, 18, 30, 36]` con `cap_norms`, `fc_ctx` y `ctx_norm`. La entrada de cada paso se normaliza por escala mediante una unidad RMS sobre `[h_prev, tok_emb, ctx_feat]` con SwiGLU (`emb_ff=2048`) y una proyección residual `emb_proj` escalada por `h_rms * delta_scale`.

Los adaptadores LoRA se aplican sobre las tres capas finales: atención Q/K/V/O con rango 32 y alfa 64, y MLP Gate/Up/Down con rango 16 y alfa 32. La innovación principal es que el adaptador reutiliza la caché KV verificada del prefijo del modelo objetivo, de modo que el coste adicional de VRAM para la caché es de 0 bytes. El autor no detalla el volumen de tokens de entrenamiento ni la composición del dataset en la información disponible; tampoco se menciona el uso de RLHF o DPO, lo que es coherente con un adaptador de borrador cuya función es imitar la distribución del modelo base y no alinearse con preferencias humanas.

## Capacidades

- Generación de texto especulativa: actúa como borrador para acelerar la decodificación del Qwen3-8B subyacente, con verificación codiciosa sin pérdida (exact match del 100% según el autor).
- Razonamiento y matemáticas: acelera la generación en dominios de matemáticas con una longitud media de aceptación de 2,341 tokens y un speedup de 1,361×.
- Generación de código: soporta aceleración en tareas de código con longitud media de aceptación de 2,209 y speedup de 1,319×.
- Soporte multilingüe: inglés y japonés, además de código.
- Integración con `llama.cpp`: requiere el parche de referencia y el binario `llama-speculative-simple`.
- Compatibilidad con PyTorch y Hugging Face: pesos en SafeTensors para uso con la librería `pytorch`.
- Sin tool calling ni function calling documentados: no disponible.
- Sin capacidades de visión, audio ni modo de razonamiento extendido: no disponible.

## Casos de uso

- Aceleración de inferencia en producción con `llama.cpp`: se integra como borrador en `llama-speculative-simple` junto al Qwen3-8B cuantizado en Q4_K_M, reduciendo la latencia por token en dominios de matemáticas y código sin alterar la salida verificada.
- Servicio de generación de código en entornos con GPU limitadas: el adaptador de 150 MiB permite acelerar tareas de autocompletado y generación de funciones en pipelines de CI/CD donde el presupuesto de VRAM es ajustado, ya que no añade caché KV adicional.
- Asistentes de documentación técnica en inglés y japonés: el modelo base y el adaptador cubren ambos idiomas, lo que resulta adecuado para herramientas de generación de documentación bilingüe con requisitos de latencia bajos.
- Razonamiento matemático interactivo: en aplicaciones de resolución de problemas paso a paso, el speedup de 1,361× en matemáticas reduce el tiempo de respuesta en conversaciones multi-turno.
- Despliegue en clústeres con GPUs de gama alta ya existentes: al reutilizar la caché KV del objetivo, se puede añadir el adaptador a un servicio de Qwen3-8B ya en producción sin reasignar memoria adicional para la caché.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible para investigadores que comparan borradores independientes frente a adaptadores de pesos compartidos en transformadores sin bucle.
- Prototipado en estaciones de trabajo con una sola GPU consumer: el tamaño reducido del adaptador permite experimentar con decodificación especulativa en GPUs de 16 GB o menos, siempre que el modelo base cuantizado quepa en memoria.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Qwen3-8B con verificación codiciosa sin pérdida, medidos en 2× NVIDIA Tesla V100-SXM2-16GB con K=4:

| Dominio | Baseline | DPulse-AR (n_tail=3, K=4) | Speedup | Longitud media de aceptación | Exact match |
|---|---|---|---|---|---|
| Matemáticas | 14,15 t/s | 19,26 t/s | 1,361× | 2,341 | 100% |
| Código | 14,08 t/s | 18,57 t/s | 1,319× | 2,209 | 100% |
| Inglés | 14,02 t/s | 14,75 t/s | 1,051× | 1,759 | 100% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el adaptador no modifica la distribución del modelo base y la verificación es exacta.

## Requisitos de hardware

- VRAM del adaptador: 150,82 MiB en GGUF Q8_0 y 281,49 MiB en F16 o SafeTensors FP16.
- VRAM adicional de caché KV: 0 bytes, ya que reutiliza la caché del prefijo verificada del modelo objetivo.
- VRAM total: la del Qwen3-8B cuantizado más el adaptador; por ejemplo, Qwen3-8B en Q4_K_M ronda los 5 GB, por lo que el conjunto cabe en GPUs consumer de 8 GB o más.
- GPUs recomendadas: el autor valida en 2× Tesla V100-SXM2-16GB; también es viable en A100, H100, RTX 4090, RTX 3090 y GPUs con al menos 8 GB de VRAM para el modelo base cuantizado.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8-16 GB, siempre que el modelo base se cuantice adecuadamente.
- Opciones de despliegue: `llama.cpp` con el parche `patches/llama.cpp-dpulse.patch` y el binario `llama-speculative-simple`; PyTorch y Hugging Face para los pesos SafeTensors.
- Latencia y throughput: el autor reporta entre 14,75 y 19,26 t/s en V100 según dominio, frente a un baseline de 14,02-14,15 t/s.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DPulse-Qwen3-8B | Adaptador de borrador layer-split | 147,5 M (adaptador) | Depende del base | Pesos compartidos, 0 B KV extra | MIT | Hugging Face, GitHub |
| Borrador independiente estándar para Qwen3-8B | Modelo borrador separado | Típicamente 0,5-1,5 B | Propio | Caché KV duplicada | Según autor | Variable |
| EAGLE-3 (referencia genérica) | Borrador con cabezas de características | Variable | Depende del base | Entrenamiento sobre features ocultas | Según implementación | Repositorios de investigación |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada. El autor afirma que DPulse-AR supera a los esquemas de borrador paralelo de una pasada en transformadores sin bucle, pero no se aportan cifras de otros sistemas en la model card.

## Limitaciones y advertencias

- El adaptador está acoplado exclusivamente a Qwen/Qwen3-8B; no es reutilizable con otros modelos ni con variantes de distinto número de capas.
- Requiere aplicar un parche no oficial a `llama.cpp`, lo que implica mantenimiento manual y riesgo de incompatibilidad con versiones futuras de la herramienta.
- El speedup en inglés es marginal (1,051×), por lo que el beneficio práctico se concentra en matemáticas y código.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad; al heredar el comportamiento del modelo base, estos riesgos son los de Qwen3-8B.
- La licencia MIT cubre únicamente los pesos del adaptador; el uso con Qwen3-8B queda sujeto a la licencia Apache-2.0 del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- No hay información sobre el proceso de entrenamiento, el volumen de datos ni la metodología de evaluación más allá de los tres dominios reportados.
- El rendimiento medido en V100 puede no extrapolarse directamente a otras arquitecturas de GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Kinoyu-ai/DPulse-Qwen3-8B
- Repositorio GitHub (código, trainer y parche de `llama.cpp`): https://github.com/kinoyu-ai/DPulse
- Parche de `llama.cpp`: https://github.com/kinoyu-ai/DPulse/blob/main/patches/llama.cpp-dpulse.patch
- Adaptador hermano para Qwen3.5-9B: https://huggingface.co/Kinoyu-ai/DPulse-Qwen3.5-9B
- Adaptador hermano para Inkling-2-Mini: https://huggingface.co/Kinoyu-ai/DPulse-Inkling-2-Mini
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
