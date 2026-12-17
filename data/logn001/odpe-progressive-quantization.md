# Logn001/odpe-progressive-quantization

## Resumen

ODPE (Oscillation-Driven Precision Expansion) es un método de cuantización progresiva ascendente desarrollado por Levon Ginosyan (Logn001) que invierte el enfoque convencional: en lugar de entrenar en FP32/BF16 y comprimir hacia abajo, inicializa los pesos en baja precisión (1-bit en FFN, 1.585–2 bits en atención, 4 bits en la cabeza) y expande la precisión únicamente en las neuronas críticas que oscilan durante el entrenamiento. El repositorio incluye tanto la librería PyTorch (`pip install odpe`) como una serie de experimentos de escalado de 10M a 100M parámetros sobre tareas NLI y generación de chat.

El modelo evaluado en la rama generativa es un `LlamaODPETransformer` de 99.5M parámetros con geometría Llama moderna (RMSNorm, RoPE, SwiGLU), vocabulario BPE de 16.384 tokens para ruso, inglés y código, entrenado sobre `saiga_scored`, `ultrachat_200k` y `CodeAlpaca_20K`. La propuesta demuestra que la compresión y la precisión pueden mejorar simultáneamente al escalar: en el modelo de 100M se alcanzan 1.625 bits efectivos por peso lineal (19.69× de compresión), reduciendo el checkpoint empaquetado 8.71× (43.78 MiB frente a 381.36 MiB del FP32 equivalente) y la VRAM de inferencia 5.45×.

Es relevante porque propone una alternativa práctica a BitNet y a la cuantización post-entrenamiento clásica, con exportación directa a GGUF (F16/Q8_0) y una librería independiente en PyPI, aunque el proyecto se encuentra en una fase experimental temprana con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (RMSNorm + RoPE + SwiGLU), con enrutado dinámico de precisión por neurona (PrecisionRouter, LocalRouterNode, Master Arbiter) |
| Parametros totales | 99.503.443 (rama generativa 100M); 10.85M–10.67M en la rama NLI de 10M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Progresiva ascendente: 1-bit, 1.585-bit ternario (BitNet), 2, 4, 8, 16 y 32 bits; escalas de grupo g64 en FP16; exportación GGUF F16 y Q8_0 |
| Idiomas soportados | Ruso (ru), inglés (en); el tokenizador cubre además código |
| Licencia | Apache 2.0 (con términos comerciales adicionales en `licenses/COMMERCIAL_LICENSE.md`) |
| Formato de pesos | `.safetensors` sub-byte empaquetado (30.87–43.78 MiB), GGUF (F16/Q8_0), PyTorch |

## Arquitectura y entrenamiento

La rama generativa emplea un transformer causal de 99.5M parámetros con `d_model=768`, `n_layers=12`, `n_heads=12` y `d_ff=2240`, con RMSNorm, RoPE, QK-Norm y SwiGLU. El entrenamiento sigue un esquema de cuantización progresiva ascendente: los pesos se inicializan en precisión mínima y un enrutador por neurona decide qué bloques escalan de nivel (de 1 bit hasta 32 bits) según su oscilación durante el entrenamiento. Las innovaciones clave incluyen el `PrecisionRouter` con `Sign-EMA` (estado del router de ~1.92 MiB en el modelo de 100M, sin búfer de historial completo de pesos), penalizaciones de rollback causal, reasignación de bloques de neuronas homogéneos, consolidación con puerta de saliencia (`consolidate_down`), escalas de nivel aprendibles, SAM en la etapa 2 y un árbitro maestro con cuotas de bits por nivel y grupo. En la variante V7 se añaden routers locales jerárquicos (`LocalRouterNode`, +5.23 KiB por bloque, +29.45 KiB por capa) y backoff anti-ping-pong por neurona.

El entrenamiento de la rama generativa se realizó con pesos compartidos (`seed=42`) entre el modelo FP32 clásico y el adaptativo V7, con un tokenizador BPE de 16.384 tokens (RU/EN/código) y 2+2 fases sobre `saiga_scored`, `ultrachat_200k` y `CodeAlpaca_20K`, totalizando 24.32M de tokens únicos y 48.64M de exposiciones. La rama NLI se entrenó sobre `facebook/xnli`, `MoritzLaurer/multilingual-NLI-26lang-2mil7` y `stanfordnlp/snli` (50k en 10M, 200k en 100M). No se especifica si hubo RLHF o DPO.

## Capacidades

- Generación de texto causal en ruso e inglés con un vocabulario BPE de 16.384 tokens que incluye código.
- Razonamiento de inferencia de lenguaje natural (NLI) en la rama dedicada, con precisión de clasificación medida sobre XNLI y SNLI.
- Generación de código (entrenado sobre `CodeAlpaca_20K`).
- Conversación multi-turno tipo chatbot (entrenado sobre `saiga_scored` y `ultrachat_200k`).
- Cuantización progresiva integrada: la librería `odpe` expone `odpe.prepare`, `odpe.ODPE`, `odpe.save_packed` y `odpe.to_cuda` para aplicar el método a otros modelos.
- Exportación a GGUF (F16 y Q8_0) para inferencia con llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en cuantización extrema: el repositorio sirve como banco de pruebas reproducible para comparar cuantización progresiva ascendente frente a cuantización post-entrenamiento clásica en modelos de 10M–100M, con métricas de compresión, ECE y rollbacks registradas por versión.
- Despliegue de chatbots ligeros en ruso e inglés: el modelo de 100M con checkpoint de ~44 MiB y 71 MiB de VRAM residente permite servir un chatbot conversacional en hardware muy limitado (CPU o GPU de gama baja) con velocidad de decodificación de ~118 tok/s.
- Clasificación NLI multilingüe: la rama NLI alcanza 54.79% de precisión en BestVal sobre XNLI/SNLI con 1.19 bits por peso, adecuada para tareas de inferencia textual en entornos con restricciones de memoria.
- Integración en pipelines de CI/CD para validación de cuantización: la librería `odpe` permite aplicar el método a modelos propios y verificar compresión y precisión antes de desplegar.
- Prototipado de modelos de código en entornos educativos: el modelo cubre generación de código básica con un coste de inferencia mínimo, útil para demostraciones y pruebas de concepto.
- Exportación a GGUF para llama.cpp: los checkpoints F16/Q8_0 permiten ejecutar el modelo en dispositivos sin GPU mediante llama.cpp u Ollama, aprovechando el formato sub-byte empaquetado.
- Investigación sobre enrutado dinámico de precisión: los routers jerárquicos (LocalRouterNode + Master Arbiter) son un componente reutilizable para estudiar asignación adaptativa de bits por neurona.

## Benchmarks y rendimiento

Resultados de la rama generativa 100M (LlamaODPETransformer, pesos compartidos seed=42):

| Metrica | Classical FP32 (99.5M) | Adaptive V7 (99.5M) |
|---|---|---|
| Bits efectivos por peso lineal | 16 | 1.625 (1.875 con escalas) |
| Compresion lineal | 1× | 19.69× |
| Tamano checkpoint empaquetado | 381.36 MiB | 43.78 MiB (8.71× menor) |
| VRAM residente en inferencia | 387.34 MiB | 71.15 MiB (5.45× menor) |
| Velocidad decodificacion KV | 129.2 tok/s | 118.6 tok/s |
| Perplejidad chat RU | 29.76 | 33.08 |
| Perplejidad codigo | 8.49 | 9.40 |

Resultados de la rama NLI 100M (Adaptive V7 Layer):

| Metrica | Valor |
|---|---|
| Bits por peso | 1.19 (26.89×; 1.44b / 22.22× con escalas) |
| BestVal accuracy | 54.79% |
| Final Stress 20k accuracy | 54.62% (+4.48 pp sobre Classical FP32) |
| BestVal Test ECE | 0.0099 |
| Stress ECE | 0.0146 |
| Tiempo de entrenamiento | 3.799,2 s (2.36× más rápido que V6) |
| Peak VRAM | 8.212,1 MiB (5.47 GiB menos que V6) |
| Rollbacks | 1.762 (10× menos que V6) |
| Checkpoint sub-byte | 30.87 MiB |

Resultados de la rama NLI 10M (V7): V7 Layer 53.07% BestVal Test a 1.37b (23.42×); V7 Block 1.25b (25.63×) con 418 rollbacks, 355.6 s y 4.311,7 MiB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo generativo 100M: 71.15 MiB residentes en el checkpoint adaptativo V7 frente a 387.34 MiB en FP32.
- VRAM para la rama NLI 100M: Peak VRAM de entrenamiento 8.212,1 MiB (V7 Layer); inferencia no documentada, pero el checkpoint es de 30.87 MiB.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño (menos de 1 GiB de VRAM), cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: sí, con amplio margen, en cualquier GPU con más de 1 GiB de VRAM.
- Opciones de despliegue: PyTorch (librería `odpe`), llama.cpp y Ollama mediante exportación GGUF (F16/Q8_0). No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: decodificación KV a 118.6 tok/s (V7) frente a 129.2 tok/s (FP32) en el modelo generativo 100M; el resto de cifras de latencia no están disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODPE Adaptive V7 (este) | 99.5M | No disponible | 1.625b / 19.69× (lineal) | Apache 2.0 + términos comerciales | Hugging Face, PyPI (`odpe`) |
| ODPE Classical FP32 (baseline interno) | 99.5M | No disponible | 16b / 1× | Apache 2.0 | Incluido en el repo |
| BitNet b1.58 (referencia citada) | No disponible | No disponible | 1.58b ternario | No disponible | No disponible en esta ficha |

No se dispone de datos de benchmarks de BitNet ni de otros modelos comparables en la información proporcionada; la única comparación cuantitativa disponible es la del baseline FP32 interno del propio repositorio.

## Limitaciones y advertencias

- El proyecto tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta: es un trabajo experimental sin validación externa.
- La perplejidad del modelo adaptativo es peor que la del FP32 equivalente (33.08 frente a 29.76 en chat RU; 9.40 frente a 8.49 en código), por lo que la compresión tiene un coste medible en calidad de generación.
- La licencia Apache 2.0 va acompañada de términos comerciales adicionales en `licenses/COMMERCIAL_LICENSE.md`; es necesario revisarlos antes de uso comercial.
- Cobertura lingüística limitada a ruso e inglés (más código); no hay soporte documentado de otros idiomas.
- Longitud de contexto no documentada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Los benchmarks se limitan a NLI (XNLI/SNLI) y perplejidad de chat/código; no hay resultados en MMLU, HumanEval, GSM8K ni otras tareas estándar.
- Riesgo de alucinación no cuantificado; el tamaño de 100M limita la fiabilidad factual.
- El método requiere entrenamiento con el enrutador activo; no es una cuantización post-entrenamiento aplicable a checkpoints ya entrenados sin recalibración.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que restringe su uso en pipelines agénticos.

## Enlaces

- Hugging Face: https://huggingface.co/Logn001/odpe-progressive-quantization
- PyPI: https://pypi.org/project/odpe/
- PyTorch: https://pytorch.org/
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli
- Paper completo: `PAPER.md` (en el repositorio de Hugging Face)
- Licencia comercial: `licenses/COMMERCIAL_LICENSE.md` (en el repositorio de Hugging Face)
