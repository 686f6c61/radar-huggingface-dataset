# drillable/Kimi-K2.7-Code-REAP-160E-INT4

## Resumen

Kimi-K2.7-Code-REAP-160E-INT4 es una versión podada y cuantizada del modelo de código Kimi-K2.7-Code de Moonshot AI, publicada por Drillable bajo la técnica que denominan Drillable-3D Streaming REAP-Sum. El modelo original es un Mixture-of-Experts de 384 expertos enrutados por capa y 61 capas, con un peso en disco de 554,3 GiB; esta variante reduce el número de expertos enrutados de 384 a 160 en cada una de las 60 capas MoE, conservando intactas la atención MLA, los expertos compartidos, el `top_k = 8` y los pesos nativos cuantizados a INT4 con grupo de 32.

El resultado es un modelo de 244,02 GiB (un 56,0 % menos) que se ejecuta en 2× H200 (123,12 GiB por GPU) o en 4× H100 con vLLM estándar, sin kernels personalizados. La poda se calibró con datos de código Python real (87,5 % código de repositorio, 12,5 % casos límite), reteniendo el 91,93 % de la masa de activación enrutada media.

Es relevante porque acerca un modelo de calidad frontier en resolución de incidencias de software (SWE-bench_Verified) a hardware mucho más asequible que el clúster de 8× H200 que exige el modelo padre, con una degradación estadísticamente no significativa según la prueba de McNemar reportada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA (linaje DeepSeek-V3 / Kimi-K2.5), 61 capas |
| Parámetros totales | no disponible (el autor no publica el recuento; el repo pesa 262,0 GB) |
| Parámetros activos | no disponible (top_k = 8 expertos enrutados por token, más expertos compartidos) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo (`--max-model-len 32768`); el padre soporta más, valor exacto no disponible |
| Tipos de cuantización | INT4 simétrico con grupo de 32 (compressed-tensors, nativo del modelo base) |
| Idiomas soportados | no disponible (el autor advierte posible degradación en idiomas distintos del código) |
| Licencia | modified-mit (heredada de moonshotai/Kimi-K2.7-Code) |
| Formato de pesos | safetensors con compressed-tensors (INT4 g=32) |
| Expertos enrutados | 160 por capa MoE (podado desde 384) |
| Tamaño en disco | 244,02 GiB (repo 262,0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con atención de latencia lineal multi-cabeza (MLA) y expertos compartidos, arquitectura heredada del linaje Kimi-K2.5 / DeepSeek-V3. No se ha reentrenado: la intervención consiste en una poda estructurada de expertos enrutados. Para cada una de las 60 capas MoE se calculó la saliencia REAP-Sum (`Σ w_tok · ‖out_e‖₂`) de cada experto y se conservaron los 160 mejores, recortando de forma idéntica `mlp.gate.weight` y `mlp.gate.e_score_correction_bias`. Las 61 capas, el `top_k = 8`, los expertos compartidos y los pesos INT4 empaquetados se mantienen sin modificar.

La calibración se hizo con streaming capa a capa sobre una sola H200 (un shard de ~8,8 GiB cada vez), evitando la necesidad de un clúster de 8× H200 para procesar los 554,3 GiB del padre. El conjunto de calibración está sesgado a código: 87,5 % código Python de repositorios reales y 12,5 % casos límite de programación. No se documentan en la información disponible detalles sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) ni sobre decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generación de código y resolución de incidencias reales sobre repositorios (parcheo multi-archivo verificado en SWE-bench_Verified).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), con trazas que requieren `max_tokens` de 8.192 a 12.000 o más para completarse.
- Tool calling / function calling: el ejemplo de despliegue usa `--tool-call-parser kimi_k2`.
- Parseo de razonamiento integrado en vLLM mediante `--reasoning-parser kimi_k2`.
- Depuración de código en producción con contexto largo (evaluado a 24K tokens).
- Capacidades multimodales del padre desactivadas en la configuración recomendada (`--limit-mm-per-prompt '{"image": 0, "video": 0}'`).
- Capacidades multilingües y de chat general: presentes pero potencialmente degradadas por el sesgo de calibración hacia código.

## Casos de uso

- Resolución automática de incidencias en repositorios Python: el modelo aplica parches a problemas reales de Django y SymPy con una tasa de resolución del 83,3 % cuando el parche llega a aplicarse (25/30), adecuado para pipelines de triaje de issues con verificación por tests.
- Agente de depuración multi-archivo: con 32K tokens de contexto y modo de pensamiento, puede recorrer trazas, ficheros y tests de un repositorio para localizar la causa raíz de un fallo.
- Integración en CI/CD como revisor de parches: el soporte de tool calling permite conectarlo a herramientas de ejecución de tests y análisis estático dentro de un flujo automatizado.
- Asistente de código en entornos con hardware limitado: al caber en 2× H200 o 4× H100, permite ofrecer un modelo de calidad frontier en infraestructura de un solo nodo, sin el clúster de 8× H200 del padre.
- Generación de tests y casos límite: la calibración incluye un 12,5 % de casos límite de programación, lo que favorece la generación de pruebas de borde sobre APIs y funciones.
- Migración y refactorización de código con contexto largo: la ventana de 32K y el rendimiento sostenido de 50,9 tok/s a 24K permiten procesar módulos completos en una sola pasada.
- Servicio de completado de código interactivo: 97,8 tok/s a 4K con lote 1 es suficiente para autocompletado y chat de código con latencia aceptable.

## Benchmarks y rendimiento

Evaluación sobre las mismas 40 incidencias verificadas de SWE-bench_Verified (24 de django/django y 16 de sympy/sympy), con `max_tokens=12000` y muestreo oficial `temperature=1.0, top_p=0.95` para los modelos Kimi:

| Modelo | Tamaño | Hardware | tok/s a 4K | tok/s a 24K | Parches aplicados | SWE-bench_Verified (40) | Django / SymPy |
|---|---|---:|---:|---:|---:|---:|---|
| Kimi-K2.7-Code (padre, 384E × 61L) | 554,30 GiB | 8× H200 | — | — | 37/40 (92,5 %) | 28/40 (70,0 %) | 18/24 / 10/16 |
| Kimi-K2.7-Code-REAP-160E-INT4 (este) | 244,02 GiB | 2× H200 | 97,8 | 50,9 | 30/40 (75,0 %) | 25/40 (62,5 %) | 17/24 / 8/16 |
| DeepSeek-V3.2 (671B) | ~671 GiB | 8× H200 | — | — | 35/40 (87,5 %) | 24/40 (60,0 %) | — |
| Qwen3.8-Flash-Next-FP8 (512E × 48L) | 172,80 GiB | 2× H200 | 167,9 | 120,9 | 36/40 (90,0 %) | 22/40 (55,0 %) | — |
| Qwen3.8-27B-FP8 (denso) | 28,75 GiB | 1× H100 | 84,4 | 35,2 | 40/40 (100 %) | 21/40 (52,5 %) | — |
| GLM-5.3 | — | API | — | — | — | 12/40 (30,0 %) | — |

El autor reporta que la diferencia frente al padre no es estadísticamente significativa (McNemar exacto bilateral, p = 0,375; 24 resueltas en común, 1 solo en la variante podada, 4 solo en el padre).

## Requisitos de hardware

- VRAM estimada: 244,02 GiB de pesos; el autor indica 123,12 GiB por GPU en 2× H200 con 56.384 tokens de KV en MLA bajo vLLM 0.35.0.
- GPU recomendadas: 2× H200 (mínimo documentado) o 4× H100 de 80 GB (`--tensor-parallel-size 4`).
- El grado de paralelismo divide de forma exacta con TP = 1, 2, 4 y 8, ya que 160 expertos es divisible entre esas potencias de dos.
- No cabe en GPU de consumo: el tamaño de pesos supera con holgura los 80 GB de una RTX 4090 o los 48 GB de una RTX 6000 Ada.
- Alternativa para Apple Silicon: build nativo MLX de ~195 GiB para Mac Studio de 256–512 GB (`drillable/Kimi-K2.7-Code-REAP-160E-3D-MLX`).
- Despliegue: vLLM estándar (versión de referencia 0.35.0) con `--trust-remote-code`; se carga en `KimiK25ForConditionalGeneration`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Rendimiento: 97,8 tok/s a 4K y 50,9 tok/s a 24K con lote 1 en 2× H200.

## Comparativa con modelos similares

| Modelo | Expertos / tipo | Tamaño | Contexto | SWE-bench_Verified (40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kimi-K2.7-Code-REAP-160E-INT4 | MoE 160E, INT4 | 244,02 GiB | 32K (config. ejemplo) | 25/40 (62,5 %) | modified-mit | Pesos abiertos en HF |
| Kimi-K2.7-Code (padre) | MoE 384E, INT4 | 554,30 GiB | no disponible | 28/40 (70,0 %) | modified-mit | Pesos abiertos en HF |
| DeepSeek-V3.2 | MoE 671B | ~671 GiB | no disponible | 24/40 (60,0 %) | no disponible | Pesos abiertos |
| Qwen3.8-Flash-Next-FP8 | MoE 512E × 48L, FP8 | 172,80 GiB | no disponible | 22/40 (55,0 %) | no disponible | Pesos abiertos |
| Qwen3.8-27B-FP8 | Denso, FP8 | 28,75 GiB | no disponible | 21/40 (52,5 %) | no disponible | Pesos abiertos |

Frente al padre, la variante podada sacrifica 3 puntos porcentuales de resolución a cambio de un 56 % menos de tamaño y la mitad de GPUs. Frente a DeepSeek-V3.2, ofrece mejor precisión con menos de la mitad de peso en disco. Frente a Qwen3.8-27B-FP8, gana 10 puntos de precisión pero exige hardware muy superior y es más lento en contexto corto (97,8 frente a 84,4 tok/s a 4K, aunque 1,45× más rápido a 24K).

## Limitaciones y advertencias

- La poda está calibrada sobre código Python; el propio autor advierte que el chat general, la escritura creativa y el conocimiento multilingüe pueden degradarse más que la capacidad de programación.
- Riesgo de bucles de repetición en las etiquetas think con decodificación greedy: con `temperature=0.0` se truncan 13/40 casos a 12K tokens y la puntuación cae a 18/40. Es obligatorio usar `temperature=1.0, top_p=0.95` y `max_tokens` de 12.000 o más.
- Solo aplica parche en 30/40 casos (75,0 %); en 10 de las 40 incidencias la cadena de razonamiento no llega a producir un parche válido.
- La ventana de contexto de la configuración de ejemplo es de 32K tokens; no se documenta el máximo real del modelo base.
- Licencia modified-mit heredada del modelo de Moonshot AI: conviene revisar el fichero LICENSE antes de uso comercial, ya que no es MIT estándar.
- Requiere `--trust-remote-code` y código personalizado (`custom_code`), lo que implica ejecutar código del repositorio en el servidor de inferencia.
- Las capacidades multimodales del padre están desactivadas en la configuración recomendada; no deben asumirse.
- El recuento de parámetros no está verificado por el autor y no debe inferirse de los tags ni del tamaño del repo para estimar VRAM.
- El modelo tiene 88 descargas y 0 likes en el momento de la ficha: es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drillable/Kimi-K2.7-Code-REAP-160E-INT4
- Modelo base: https://huggingface.co/moonshotai/Kimi-K2.7-Code
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K2.7-Code/blob/main/LICENSE
- Build MLX para Apple Silicon: https://huggingface.co/drillable/Kimi-K2.7-Code-REAP-160E-3D-MLX
- Sitio del autor: https://drillable.com
