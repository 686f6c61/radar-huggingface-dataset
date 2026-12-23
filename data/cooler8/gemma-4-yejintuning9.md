# cooler8/Gemma-4-yejintuning9

## Resumen
`cooler8/Gemma-4-yejintuning9` es un checkpoint de solo texto derivado de la familia Gemma 4, publicado por el usuario cooler8 y construido sobre `google/gemma-4-31B-it` junto con los modelos intermedios `VIDraft/JGOS-31B-Think`, `FINAL-Bench/JGOS-31B-Citizen-R` y `ActionPower/ActionPower-ELLI-v3`. El modelo se distribuye como `Gemma4ForCausalLM` (`model_type = "gemma4_text"`), con la torre de visión eliminada por completo, y suma 29.954.167.100 parámetros lógicos (29,9542 B), deliberadamente por debajo del umbral de 30 B.

Su rasgo diferencial es la restauración de un modo de razonamiento nativo (etiquetas think) mediante un LoRA de destilación sobre 2.463 trazas verificadas del profesor `ActionPower/ActionPower-ELLI-v3`, combinado con un injerto quirúrgico de capas MLP y una fusión selectiva por capas con rampa coseno. Está orientado a evaluación en coreano e inglés (K-AI Leaderboard, KMMLU-Pro, KoBALT, IFEval-Ko, Ko-MuSR, Hard-STEM y Com2-Ko) y se publica en FP8 dinámico con `compressed-tensors`, ocupando 31,38 GB en 7 shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `Gemma4ForCausalLM` (`model_type = "gemma4_text"`), 60 capas, `intermediate_size = 20736` |
| Parametros totales | 29.954.167.100 (29,9542 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso de vLLM configura `max_model_len = 16384`) |
| Tipos de cuantizacion | FP8 dinamico (`compressed-tensors`, `FP8_DYNAMIC`, 410 lineales FP8); no se documentan otras variantes |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 31,38 GB; 1.242 entradas, 832 tensores base, 410 escalas `weight_scale`) |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura Gemma 4 de 31 B y la recorta a solo texto: se elimina íntegramente la torre de visión y el presupuesto de parámetros liberado se reinvierte en ensanchar la capa intermedia MLP hasta `20736` (81 × 256, +128 neuronas por capa respecto a `20608`). El ajuste de ese ensanchamiento se realiza con un método de compresión Cholesky-Wanda en float64 con calibración de 256 muestras equilibradas en coreano, que reduce el error relativo de validación de 1,2433 % a 1,1214 % (-10 %) y aporta +3,85 puntos porcentuales en KoBALT frente a la calibración de 512 muestras.

El entrenamiento combina tres intervenciones. Primero, un injerto quirúrgico (`mlp_a40`) que conserva el 100 % de la atención (`self_attn`) de las 60 capas proveniente de `VIDraft/JGOS-31B-Think` y trasplanta un 40 % de `FINAL-Bench/JGOS-31B-Citizen-R` únicamente en los tensores MLP de las capas superiores (L34–59, 78 tensores, con rampa coseno en L34–41); una ablación de 6 bases a 0 pasos mostró +2,28 puntos porcentuales sobre injertos completos de bloque `Attn+MLP` en KoBALT. Segundo, un LoRA de restauración del modo think (`r=32`, `alpha=64`) destilado a partir de 2.463 trazas de razonamiento concisas y verificadas del profesor `ActionPower-ELLI-v3`, con pérdida de entropía cruzada solo sobre el turno del asistente (2 épocas, 308 pasos, `peak_lr = 5e-5`, pérdida de 0,3914 a 0,0521). Tercero, una fusión selectiva por capas con rampa coseno que aplica el LoRA de la época 2 a 0,50× en L0–24 y escala hasta 1,00× en L36–59, lo que según la model card aporta +3,57 puntos en KoBALT, +1,80 en Hard-STEM y +0,88 en IFEval-Ko respecto a la aplicación uniforme a 1,00×.

Se declara verificación de contaminación con 0 coincidencias frente a un índice de 13-gramas de 1.170.030 entradas que cubre 14 benchmarks de evaluación en coreano e inglés. La plantilla de chat es la canónica oficial de Google Gemma 4 (fecha 2026-07-09) con `enable_thinking` activado por defecto y desactivación limpia (0 de 2.495 fugas) cuando se pone a `False`.

## Capacidades
- Generación de texto en coreano e inglés con plantilla de chat oficial de Gemma 4.
- Razonamiento con modo think nativo (etiquetas think) activable o desactivable por petición mediante `enable_thinking`.
- Razonamiento matemático y de múltiples pasos, con mejora declarada en Ko-MuSR (0,8613) y Hard-STEM (0,8240).
- Seguimiento estricto de instrucciones en coreano (IFEval-Ko: 0,9006 estricto / 0,9177 media4).
- Conocimiento y razonamiento en coreano evaluado en KMMLU-Pro (0,7644) y KoBALT (0,6486 en la ejecución principal, 0,6786 en la sonda 1).
- Comprensión de sentido común y cultura coreana (Com2-Ko: 0,7440; Multi-Marker-600: 0,8467).
- Capacidades multimodales: no disponibles; la torre de visión está eliminada al 100 %.
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes: no documentado explícitamente; el modo think y la ventana ampliada lo permiten, pero no hay evidencia declarada.

## Casos de uso
- Evaluación comparativa en coreano: el modelo está diseñado para ejecutar baterías tipo K-AI Leaderboard (KMMLU-Pro, KoBALT, IFEval-Ko, Ko-MuSR, Hard-STEM, Com2-Ko) con `enable_thinking=True` y `max_tokens=8192`, y su rendimiento escala de forma monótona con el presupuesto de tokens (mean4 de 0,7876 a 2048 tokens, 0,8140 a 4096 y 0,8269 a 8192).
- Asistencia técnica y soporte en coreano: con 60 capas y una ventana configurable en vLLM de hasta 16.384 tokens, puede gestionar conversaciones multi-turno con contexto largo y razonamiento previo antes de responder.
- Generación de respuestas con razonamiento auditable: al usar etiquetas think separadas del texto final, permite registrar la traza de razonamiento para revisión humana en dominios sensibles (defensa, licitaciones, cultura regulatoria coreana).
- Procesamiento de instrucciones estructuradas en coreano: el buen resultado en IFEval-Ko (0,9006 estricto) lo hace apto para tareas de formato controlado, listas, restricciones de longitud y plantillas de salida.
- Investigación en destilación y compresión: la receta publicada (injerto MLP selectivo, Cholesky-Wanda, rampa coseno de LoRA) sirve como referencia reproducible para quienes estudian ajuste fino eficiente de modelos de ~30 B.
- Despliegue en infraestructura con un solo nodo de GPU de 40–80 GB: en FP8 el checkpoint ocupa 31,38 GB, por lo que cabe en una A100 40 GB o H100 80 GB y puede servirse con vLLM con `gpu_memory_utilization=0.90`.
- Evaluación de razonamiento matemático y STEM en coreano: Hard-STEM-500 (0,8240) y Ko-MuSR (0,8613) lo hacen útil como base para prototipos de tutoría o resolución de problemas en ese idioma.

## Benchmarks y rendimiento

Evaluación `eval8` (8.209 ítems, `enable_thinking=True`, `max_tokens=8192`, `temp=0.0`) frente a la versión anterior `v8` (sin think, `intermediate_size=20608`):

| Benchmark | `v8` | `v9` (este modelo) | Delta |
|---|---:|---:|---:|
| KMMLU-Pro (2.822) | 0,7066 | 0,7644 | +0,0578 |
| CLIcK (1.995) | 0,9830 | 0,9378 (0,9774 sin think) | -0,0452 |
| Ko-MuSR (750) | 0,7653 | 0,8613 | +0,0960 |
| Com2-Ko (500) | 0,7800 | 0,7440 | -0,0360 |
| KoBALT-700 | 0,6571 | 0,6486 (sonda 1: 0,6786) | -0,0085 |
| IFEval-Ko (342, estricto / media4) | 0,8392 / 0,8657 | 0,9006 / 0,9177 | +0,0614 / +0,0520 |
| Hard-STEM-500 | 0,7920 | 0,8240 | +0,0320 |
| Multi-Marker-600 | 0,8200 | 0,8467 | +0,0267 |
| mean4 (media de 4 benchmarks) | 0,8087 | 0,8269 | +0,0182 |
| kai5 (estimación Common-5) | 0,6590 | 0,6735 | +0,0145 |
| kai7_strict / kai7_mean4 | 0,6844 / 0,6882 | 0,7035 / 0,7059 | +0,0191 / +0,0177 |

Escalado con el presupuesto de tokens (4 benchmarks: KP, CL, MU, CO):

| Límite de tokens | KP | CL | MU | CO | mean4 |
|---|---:|---:|---:|---:|---:|
| 2048 | 0,7179 | 0,9133 | 0,8053 | 0,7140 | 0,7876 |
| 4096 | 0,7445 | 0,9288 | 0,8467 | 0,7360 | 0,8140 |
| 8192 | 0,7644 | 0,9378 | 0,8613 | 0,7440 | 0,8269 |

No se han publicado resultados de benchmarks adicionales (MMLU estándar, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Peso del checkpoint en FP8: 31,38 GB en 7 shards; el repositorio completo ocupa 31,4 GB.
- VRAM estimada para inferencia: ~34–40 GB en FP8 con margen para caché KV; el ejemplo oficial usa `gpu_memory_utilization=0.90` con `max_model_len=16384`.
- GPU recomendadas: A100 40 GB (ajustado), A100 80 GB, H100 80 GB, H200; en consumer GPU de 24 GB no cabe el checkpoint completo en FP8 y requeriría cuantización adicional no publicada.
- Cabe en consumer GPU: no con los formatos disponibles (solo FP8 en safetensors); no hay GGUF ni cuantizaciones de 4–8 bits publicadas.
- Opciones de despliegue: vLLM (comando de ejemplo en la model card); llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `cooler8/Gemma-4-yejintuning9` | 29,9542 B | No disponible (ejemplo vLLM a 16.384) | Apache 2.0 | Solo texto, FP8, modo think nativo, `kai7_strict = 0,7035` |
| `google/gemma-4-31B-it` | ~31 B (modelo base) | No disponible | Gemma (no confirmada en la informacion) | Modelo base multimodal original; sin las modificaciones de este checkpoint |
| `ActionPower/ActionPower-ELLI-v3` | No disponible | No disponible | Apache 2.0 (citada como profesor) | Profesor de destilación; la model card afirma que este modelo lo supera en KoBALT, IFEval-Ko y Ko-MuSR |
| `VIDraft/JGOS-31B-Think` | ~31 B (por nombre) | No disponible | No disponible | Fuente de las capas de atención; no hay datos comparativos publicados aquí |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información proporcionada; el entrenamiento se centra en coreano e inglés, por lo que el comportamiento en otros idiomas no está evaluado.
- Riesgo de alucinación: no cuantificado; se trata de un modelo de 30 B con decodificación autoregresiva y modo think, sin datos de tasa de alucinación publicados.
- Limitaciones de contexto: no se especifica la longitud máxima nativa; el ejemplo de vLLM fija 16.384 tokens y los benchmarks se ejecutan con `max_tokens=8192`, con tasas de truncamiento del 83,3–85,0 % en KoBALT según la model card.
- Regresiones frente a la versión anterior: CLIcK cae 4,52 puntos y Com2-Ko 3,60 puntos con el modo think activado; KoBALT baja 0,85 puntos en la ejecución principal.
- Restricciones de licencia: Apache 2.0, permite uso comercial; conviene verificar las condiciones de los modelos base (Gemma 4) que pudieran aplicar en la cadena de derivación.
- Caveats de producción: solo se publican pesos FP8, lo que limita el despliegue en GPUs de 24 GB; el modelo es solo texto (sin visión) y no se documenta soporte de tool calling ni de agentes.
- Riesgo de sobreajuste a benchmarks: la receta está optimizada explícitamente para las métricas de K-AI Leaderboard y la model card reporta 0 coincidencias frente a un índice de contaminación, pero la evaluación está sesgada hacia coreano.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning9
- Modelo base principal: https://huggingface.co/google/gemma-4-31B-it
- Modelo base de atención: https://huggingface.co/VIDraft/JGOS-31B-Think
- Modelo base de injerto MLP: https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
- Profesor de destilación: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
