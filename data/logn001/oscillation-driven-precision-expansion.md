# Logn001/oscillation-driven-precision-expansion

## Resumen
Oscillation-Driven Precision Expansion (ODPE) es un método de cuantización progresiva desarrollado por Levon Ginosyan (`Logn001`) que invierte el flujo habitual: en lugar de entrenar en alta precisión y comprimir después, inicializa los pesos en precisión ultrabaja (1 bit en FFN, entre 1,585 y 2 bits en atención, 4 bits en la cabeza de salida) y expande la precisión únicamente en las neuronas críticas que oscilan durante el entrenamiento.

El repositorio de Hugging Face (`Logn001/oscillation-driven-precision-expansion`) agrupa la implementación, la librería PyPI `odpe` y una serie de experimentos que van de 10,85 M a 100 M de parámetros sobre tareas NLI multilingüe y modelos de chat generativo. La propuesta se sitúa en la línea de BitNet 1,58 bits y la cuantización mixta dinámica, con resultados publicados de hasta 26,89× de compresión de pesos (1,19 bits de media) a 100 M de parámetros manteniendo o mejorando la precisión del modelo FP32 de referencia.

Es relevante ahora porque aborda el cuello de botella de memoria de la inferencia y el entrenamiento de modelos sub-bit en GPU de consumo, y porque demuestra escalado limpio de 10 M a 100 M, incluyendo exportación directa a GGUF para despliegue local.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (`RMSNorm + RoPE + QK-Norm + SwiGLU`) con cuantización progresiva de precisión dinámica (ODPE); el modelo de 100 M usa `d_model=768`, `n_layers=12`, `n_heads=12`, `d_ff=2240` |
| Parametros totales | 10,85 M (serie V1–V5.9, 10,67 M en V5.1–V5.8) y 99,17 M / 99,50 M (serie V6–V7 en NLI y chat) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sub-byte/rung dinámico `1,0 → 1,585 → 2 → 4 → 8 → 16 → 32` bits. Precisión efectiva medida: 1,19–1,94 bits de peso. Escalas de grupo `group_size=64` en FP16. Sin pesos en 16b/FP32. Exportación a GGUF `F16` y `Q8_0` |
| Idiomas soportados | Ruso (`ru`) e inglés (`en`); el tokenizador BPE de 16.384 tokens cubre RU/EN/código |
| Licencia | Apache 2.0 (con términos comerciales adicionales citados en `COMMERCIAL_LICENSE.md`) |
| Formato de pesos | PyTorch, `.safetensors` sub-byte empaquetado (checkpoints de 30,87–32,61 MiB a 100 M) y `.gguf` |

## Arquitectura y entrenamiento
La arquitectura base es un transformer causal de estilo Llama con normalización RMS, RoPE, QK-Norm y SwiGLU. Sobre esa base se aplica ODPE: un enrutador de precisión (`PrecisionRouter` en V1–V5, `LocalRouterNode` jerárquicos bajo un `Master Arbiter` en V7) decide qué neuronas requieren subir de escalón de bits cuando detecta oscilación de signo en sus pesos. V5.9 introduce `Sign-EMA` como estado del enrutador (unos 1,92 MiB en 100 M, frente al historial completo de pesos previos) y mecanismos de anti ping-pong con enfriamiento por neurona. El entrenamiento usa calibración en dos etapas (restauración del mejor checkpoint de Stage 1 y EMA en Stage 2), penalizaciones de rollback causal, SAM en Stage 2, consolidación salience-gated hacia abajo y cuotas de bits por grupo y por nivel. V7 añade AMP en BF16 y routers locales por bloque/capa (`+5,23 KiB` por bloque, `+29,45 KiB` por capa en 100 M) sin duplicar buffers de peso.

Los datos de entrenamiento incluyen `facebook/xnli`, `MoritzLaurer/multilingual-NLI-26lang-2mil7` y `stanfordnlp/snli` para NLI; para la rama generativa, `IlyaGusev/saiga_scored`, `HuggingFaceH4/ultrachat_200k` y `HuggingFaceH4/CodeAlpaca_20K` con dos fases de 24,32 M tokens únicos (48,64 M exposiciones totales). No se documenta RLHF ni DPO; los objetivos son entrenamiento supervisado con métricas de Accuracy, ECE y Perplexity.

## Capacidades
- Clasificación de inferencia de lenguaje natural multilingüe (RU/EN) con calibración de probabilidades documentada (ECE de 0,0080 a 0,0146 en 100 M).
- Generación de texto causal en ruso e inglés mediante `LlamaODPETransformer`.
- Generación de código: el fine-tuning incluye `CodeAlpaca_20K` y el tokenizador cubre código (Code PPL de 9,40 en el modelo cuantizado frente a 8,49 en FP32).
- Entrenamiento con precisión dinámica sub-bit y rollback automático ante degradación de métricas.
- Exportación a GGUF `F16` y `Q8_0` para inferencia con llama.cpp.
- Cuantización progresiva de cualquier transformer sin necesidad de recalibrar desde FP32 completo.
- No se documenta tool calling, function calling, capacidades de visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Despliegue de modelos NLI en GPU de consumo: con 30,87 MiB de checkpoint sub-byte y 71,15 MiB de VRAM residente en GPU en el modelo de chat de 100 M, encaja en tarjetas RTX de gama baja para filtrado semántico y clasificación de pares de frases en producción.
- Chat local en ruso e inglés: el modelo de 99,5 M genera a 118,6 tok/s en decodificación KV con 71,15 MiB residentes, apto para asistentes en portátil o Raspberry Pi vía llama.cpp con el `.gguf` exportado.
- Evaluación rápida de estrategias de cuantización: la librería `odpe` permite comparar rutas de precisión (`1,0 → 1,585 → 2 → 4 → 8 → 16 → 32` bits) sobre modelos pequeños antes de escalar a arquitecturas mayores.
- Prototipado de investigación sobre entrenamiento sub-bit: el código reproducible con `seed=42` y las métricas por fase (BestVal, Stress 20k, ECE, rollbacks) sirven de base para experimentos de precisión dinámica.
- Clasificación de toxicidad o moderación en foros bilingües ruso/inglés: la calibración ECE (<0,015 en 100 M) facilita umbrales fiables en clasificación binaria.
- Generación de código auxiliar en IDE: el modelo cubre CodeAlpaca y alcanza Code PPL 9,40, útil para autocompletado de baja latencia en entornos con poca VRAM.
- Inferencia en entornos edge con presupuesto de memoria <100 MiB: los checkpoints empaquetados (<33 MiB en disco) y la VRAM reducida permiten desplegar en Jetson, relojes o dispositivos embebidos con llama.cpp.

## Benchmarks y rendimiento

| Configuracion | Parametros | Bits de peso | Compresion | BestVal Test | Stress 20k | ECE Stress | Rollbacks | Tiempo entreno | VRAM pico |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive V5.8 (10M) | 10,67 M | 1,94 | 16,48× | 51,93% | 52,04% (Ep. 8) | No disponible | 30.798 | 1.078,9 s | No disponible |
| Adaptive V5.9.1 (10M) | 10M | 1,56 | 20,56× | 52,23% | No disponible | No disponible | 10.682 | 442,6 s | No disponible |
| Adaptive V7 Block (10M) | 10M | 1,25 | 25,63× | 53,07% (Layer) | No disponible | No disponible | 418 | 355,6 s | 4.311,7 MiB |
| Classical FP32 clon (100M) | 99,50 M | 32 (FP32) | 1× | No disponible | 50,40% (Stress 20k ref.) | No disponible | No disponible | 8.963,4 s (ref. V6) | 13.815,9 MiB |
| Adaptive V6 (100M) | 99,17 M | 1,23 | 26,07× | No disponible | 54,51% (Ep. 4) | No disponible | 17.535 | 8.963,4 s | 13.815,9 MiB |
| Adaptive V5.9.1 (100M) | 100M | 1,35 | 23,74× | 54,48% (BestVal Stress) | No disponible | 0,0080 (Test) | No disponible | 5.283,0 s | 10.241,4 MiB |
| Adaptive V7 Layer (100M, NLI) | 100M | 1,19 | 26,89× | 54,79% (BestVal) | 54,62% | 0,0146 | 1.762 | 3.799,2 s | 8.212,1 MiB |

Rama de chat generativo (`LlamaODPETransformer`, 99,50 M, `seed=42`, mismos datos): `Adaptive V7` alcanza 1,625 bits lineales (19,69×), checkpoint empaquetado de 43,78 MiB frente a 381,36 MiB en FP32 (8,71× menor), 71,15 MiB de VRAM de inferencia frente a 387,34 MiB (5,45×), velocidad de decodificación KV de 118,6 tok/s frente a 129,2 tok/s, perplexity en chat RU de 33,08 frente a 29,76 y perplexity en código de 9,40 frente a 8,49.

## Requisitos de hardware
- VRAM de inferencia en el modelo de chat de 100 M: 71,15 MiB residentes en GPU para el modelo cuantizado frente a 387,34 MiB en FP32.
- En modelos NLI de 100 M: checkpoints de 30,87–32,61 MiB en disco, aptos para GB de VRAM o menos.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 3090, RTX 3060, incluso GTX 1660 (6 GB), ya que el pico de entrenamiento medido en 100 M es 8,2–13,8 GiB según variante.
- Para entrenamiento a 100 M con la variante V7, se requiere aproximadamente 8,2 GiB de VRAM, compatible con RTX 3080 10 GB o superior; V6 requiere unos 13,8 GiB (RTX 4080 16 GB o A4000).
- Opciones de despliegue: `llama.cpp` para los `.gguf` `F16`/`Q8_0`, PyTorch directo con `odpe.to_cuda`, y la librería `odpe` de PyPI (`odpe.prepare`, `odpe.ODPE`, `odpe.save_packed`). No se documenta soporte para vLLM, Ollama o TGI.
- Throughput: 118,6 tok/s en decodificación KV en GPU para el modelo de chat de 100 M cuantizado. Para NLI no se reporta latencia de inferencia, solo tiempos de entrenamiento (355,6 s en V7 Block a 10 M; 3.799,2 s en V7 Layer a 100 M).

## Comparativa con modelos similares

| Modelo | Parametros | Bits de peso | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODPE Adaptive V7 (este modelo) | ~100 M | 1,19–1,88 | No disponible | Apache 2.0 + términos comerciales | Hugging Face + PyPI `odpe` |
| BitNet b1.58 (referencia de la línea) | Escala variable (no disponible) | 1,585 ternary | No disponible | MIT (según repositorio público) | Repositorios de referencia |
| Llama 3.2 1B | 1,24 B | 16 (BF16) | 128k | Llama Community License | Hugging Face / Ollama |
| Qwen2.5 0.5B | 0,49 B | 16 (BF16) | 32k | Apache 2.0 | Hugging Face / Ollama |

La ventaja de ODPE frente a los modelos de ~0,5–1 B es el tamaño (100 M) a cambio de menor contexto y menor capacidad generalista; frente a BitNet b1.58, ODPE opera en escala sustancialmente menor (100 M) y documenta el escalado 10 M → 100 M, pero BitNet se centra en pesos ternarios fijos y no en precisión dinámica por neurona.

## Limitaciones y advertencias
- El tamaño (99,5–100 M) limita la capacidad de razonamiento y conocimiento del mundo frente a modelos de miles de millones; es un modelo de investigación, no un asistente generalista.
- Solo se documentan ruso e inglés; el rendimiento en otros idiomas no está medido.
- En la rama de chat la cuantización degrada la perplexity: 33,08 frente a 29,76 en chat RU y 9,40 frente a 8,49 en código, lo que implica mayor riesgo de alucinación y texto menos fiel.
- No se documenta RLHF, DPO ni filtrado de seguridad, por lo que pueden aparecer sesgos en los datos (SNLI, XNLI, ultrachat, CodeAlpaca) y contenido inapropiado en generación abierta.
- La licencia es Apache 2.0 pero el README referencia `COMMERCIAL_LICENSE.md` con "términos comerciales"; conviene revisar ese documento antes de uso comercial en producto.
- La longitud de contexto y el detalle de la atención no están documentados en la información disponible.
- La cuantización sub-byte depende de kernels y utilidades de la librería `odpe` (PyPI), lo que puede limitar el soporte fuera del ecosistema PyTorch/llama.cpp.
- La verificación de rollback introduce coste de entrenamiento extra; en inferencia no hay rollback, pero el modelo depende de las escalas FP16 por grupo y de los buffers de enrutador.
- Los experimentos de chat usan `seed=42` y el mismo dataset para FP32 y cuantizado; la reproducibilidad fuera de esa configuración no está garantizada.

## Enlaces
- Hugging Face: https://huggingface.co/Logn001/oscillation-driven-precision-expansion
- PyPI: https://pypi.org/project/odpe/
- Paper (referenciado en la model card): `PAPER.md` dentro del repositorio
- Licencia comercial: `licenses/COMMERCIAL_LICENSE.md` dentro del repositorio
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli
- Dataset SinLI: https://huggingface.co/datasets/stanfordnlp/snli
- Repositorio PyTorch: https://pytorch.org/
