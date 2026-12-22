# Modcall/NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3

## Resumen

NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3 es una cuantización FITQ 1.0 (configuración t3, 3,0 bits por peso) del checkpoint abliterado mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated, que a su vez deriva de mistralai/NemoChonk-Flash-422B-A24B-Preview. La publica Modcall y está diseñada para ejecutar el modelo completo de 422B parámetros totales y 24B activos (arquitectura MoE) en dos GPU NVIDIA Ampere de 80 GiB (sm_80, TP=2) con decodificación especulativa MTP de 3 tokens, alcanzando más de 100 tok/s.

El modelo combina bloques híbridos GDP (Mamba) con Sparse-MQA, 37 capas MoE enrutadas con 512 expertos (10 activos), vocabulario de 262.144 tokens (Tekken v15) y ventana máxima de 1.048.576 posiciones. La cuantización reduce el peso en disco a 156,96 GiB e incorpora poda sin pérdidas de neuronas muertas (w2==0), eliminando hasta un 74,7% en capas dispersas tempranas y un 15,9% de media. Es relevante porque permite desplegar un modelo de razonamiento y agentes de escala 422B en hardware Ampere asequible, con un runtime vLLM específico publicado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 52 bloques GDP + Sparse-MQA, dim=5632, vocab=262.144 (Tekken v15) |
| Parametros totales | 422B |
| Parametros activos | 24B (MoE, 512 expertos, 10 activos por token) |
| Longitud de contexto | 1.048.576 posiciones (max_pos) |
| Tipos de cuantizacion | FITQ 1.0 t3 (3,0 bpw) en MoE; Marlin W8A16 MXFP8 en densas; BF16 en capas sensibles |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, pl, ro, sv, tr, uk, vi, hi, nl, cs, th (24 idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (consolidated-00001..00008.safetensors) + bins FITQ en fitq_t3/ con manifest.json |

## Arquitectura y entrenamiento

El backbone consta de 52 bloques híbridos GDP (Mamba) y Sparse-MQA con dimensión 5632 y vocabulario Tekken v15 de 262.144 tokens. El tronco MoE tiene 36 capas enrutadas más 1 capa MTP, con 512 expertos por capa, 10 activos, dimensión latente 1536 y activación Clamped-ReLU² con escala 16,0. La cuantización FITQ 1.0 t3(1x) usa tp_div=2, align=128, rot=(128, 64, 128) y se calibró sobre 131.072 tokens (64×2048) con activaciones del overlay abliterado. La poda de neuronas muertas (w2==0) es estrictamente sin pérdida (delta de reconstrucción 0,000000) y reduce la dimensión intermedia I de 7168 a 6028,5 de media.

El checkpoint base es un derivado abliterado de 64 tensores mediante ablación direccional sobre el modelo original de Mistral. El runtime asociado (ToyBox456/vllm-ml5-fitq) aplica kernels fusionados FITQ-t3 W3A8 para MoE, Marlin W8A16 MXFP8 para lineales densas y BF16 para capas sensibles (embeddings, lm_head, router gate, DSA indexer, conv1d, normas y torre de visión Pixtral). La caché KV usa fp8_ds_mla en E4M3FN con offload nativo a CPU (+825K tokens con 16 GiB de RAM). Se advierte de que la caché SSM de Mamba/GDP debe mantenerse en float32: con bfloat16 se observa deriva severa a partir de 12K tokens (cos=0,8709, KLD=0,4453).

## Capacidades

- Generación de texto en 24 idiomas, con soporte declarado de razonamiento (modo thinking con etiquetas think) y esfuerzo de razonamiento configurable.
- Generación y edición de código, incluyendo código front-end complejo de una sola pasada (el autor muestra un ejemplo de escena Three.js en HTML único).
- Razonamiento matemático y STEM con trazas de razonamiento reales.
- Tool calling y function calling, incluyendo llamadas únicas y en paralelo.
- Flujos agénticos multi-paso con MTP de 3 tokens para decodificación especulativa.
- Capacidades multimodales: torre de visión Pixtral presente en el checkpoint (se omite con --language-model-only en 2× 80 GiB).
- Variante abliterada: sin las capas de rechazo del modelo original (contenido sin censura).

## Casos de uso

- Agentes de código en producción: el modelo soporta tool calling y razonamiento multi-paso, y su cuantización permite integrarlo en pipelines CI/CD con latencia de 100+ tok/s en 2× A100/H100 de 80 GiB.
- Asistencia de programación interactiva: la ventana de 1M tokens permite cargar repositorios completos y mantener contexto de conversación prolongado sin truncar.
- Atención al cliente multilingüe automatizada: cubre 24 idiomas con conversaciones multi-turno de contexto largo y modo de razonamiento bajo para respuestas rápidas.
- Generación de front-end de una sola pasada: el autor demuestra la generación de aplicaciones HTML/JS completas (Three.js) sin edición posterior.
- Automatización de tareas con herramientas externas: llamadas paralelas a funciones y APIs para orquestación de agentes en entornos empresariales.
- Análisis de documentos extensos y código: el contexto de 1M tokens con offload de KV a CPU permite procesar libros, contratos o bases de código grandes.
- Investigación sobre modelos abliterados: referencia para estudiar el efecto de la ablación direccional y la cuantización extrema sobre el rendimiento.

## Benchmarks y rendimiento

Evaluación de calidad frente a la referencia BF16+MXFP4 abliterada sin cuantizar, con KL FP32 sobre el vocabulario completo (262.144) en 120 conversaciones retenidas (78.478 tokens de asistente, reasoning_effort="low"):

| Dominio | Filas | Tokens asst | Mean KL | Top-1 Match | Ref Top-1 en Top-5 | PPL ref → cand | ΔPPL |
|---|---:|---:|---:|---:|---:|---|---:|
| Code Edit | 20 | 13.076 | 0,00356 | 99,42% | 99,99% | 1,1840 → 1,1865 | +0,20% |
| Code Gen & Reasoning | 20 | 12.210 | 0,00512 | 98,39% | 100,00% | 1,3773 → 1,3790 | +0,12% |
| Tools (Single/Parallel) | 20 | 8.573 | (dato truncado en la información disponible) | no disponible | no disponible | no disponible | no disponible |

Los dominios restantes (Math & STEM y otros) no están disponibles en la información proporcionada. El rendimiento de decodificación reportado es de 109,3 tok/s en 2× 80 GiB SM80 con TP=2 y MTP k=3.

## Requisitos de hardware

- VRAM: 73,45 GiB por GPU en configuración TP=2 (156,96 GiB en disco); requiere 2× 80 GiB para el modelo completo.
- GPU recomendadas: NVIDIA Ampere sm_80 de 80 GiB (A100 80GB) o superiores (H100 80GB); el runtime está parcheado específicamente para sm_80.
- No cabe en GPU de consumo (RTX 4090 de 24 GiB) ni en configuraciones de una sola GPU de 80 GiB sin offload masivo.
- Despliegue: vLLM con el runtime ToyBox456/vllm-ml5-fitq (Apache-2.0), receta Docker incluida; soporte de offload de KV a CPU (+825K tokens con 16 GiB de RAM).
- Latencia y throughput: 109,3 tok/s en 2× 80 GiB SM80 con MTP k=3; caché KV de 204K–231K tokens en GPU más 825K en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3 | 422B totales / 24B activos | 1.048.576 | FITQ t3 (3,0 bpw) + MXFP8 | mistral-5-ecosystem-open-weight-license | Hugging Face (Modcall) |
| NemoChonk-Flash-422B-A24B-Preview-FITQ-t3 | 422B / 24B activos | 1.048.576 | FITQ t3 + MXFP8 | mistral-5-ecosystem-open-weight-license | Hugging Face (Modcall), versión sin abliterar |
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated | 422B / 24B activos | 1.048.576 | BF16 + MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face, referencia sin cuantizar |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | 1.048.576 | BF16 | mistral-5-ecosystem-open-weight-license | Hugging Face, modelo original |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la ablación direccional elimina mecanismos de rechazo, por lo que puede generar contenido inapropiado o no seguro sin filtros adicionales; requiere moderación externa en producción.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no hay datos específicos de tasas de alucinación en la información disponible.
- La cuantización FITQ t3 introduce pequeñas degradaciones (ΔPPL de +0,12% a +0,20% en los dominios medidos); dominios no evaluados podrían sufrir mayor deriva.
- La caché SSM de Mamba/GDP debe permanecer en float32; usar bfloat16 provoca deriva severa a partir de 12K tokens.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar.
- El runtime requiere parches específicos para sm_80 (vllm-ml5-fitq); no es un despliegue estándar de vLLM.
- La torre de visión Pixtral se omite en la configuración de 2× 80 GiB con --language-model-only, por lo que las capacidades multimodales no están disponibles en ese despliegue.
- El repo tiene 1 descarga y 0 likes en el momento de la consulta; es un checkpoint recién publicado sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Modcall/NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3
- Modelo base abliterado: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Hermano sin abliterar: https://huggingface.co/Modcall/NemoChonk-Flash-422B-A24B-Preview-FITQ-t3
- Runtime vLLM SM80: https://github.com/ToyBox456/vllm-ml5-fitq
