# darkmaniac7/Kimi-K3.1-Pro-DSpark-EXL3-K6

## Resumen

Kimi-K3.1-Pro-DSpark-EXL3-K6 es una cuantización de 6 bits en formato EXL3 del modelo borrador (draft model) Kimi-K3.1-Pro-DSpark, publicado por el usuario darkmaniac7. No se trata de un modelo generativo generalista, sino de un componente especializado para decodificación especulativa que se empareja con un modelo objetivo de la familia Kimi K3.1 Pro (Moonshot AI) para acelerar la inferencia. El borrador original lo desarrolla Inferact junto al equipo Red Hat AI Speculators dentro del proyecto vllm-project/speculators.

El checkpoint contiene 983.223.937 parámetros según los safetensors (el autor describe el borrador base como un modelo de 2,5B con 5 capas GQA), y ocupa 1,97 GB frente a los 4,96 GB de la versión en BF16. La cuantización emplea un codebook lattice `mul1` con una SQNR media de 35,18 dB y mínima de 34,81 dB sobre 37 matrices lineales, manteniendo en BF16 las layer norms, Q/K norms, la cabeza de confianza y `markov_head.markov_w1`.

Su relevancia es práctica: permite ejecutar decodificación especulativa con el pipeline `k31q` de vLLM sobre hardware limitado, con un ahorro de 1,59 GiB por rango en configuraciones TP2. Está pensado para despliegues multi-nodo con GPUs de gama profesional y consumer, no para uso directo como modelo de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo draft model con 5 capas GQA (96 query heads, 16 KV heads, head dim 64), ventana deslizante de 2.048 tokens por capa, cabeza de confianza y markov_head |
| Parametros totales | 983.223.937 (safetensors); el autor describe el borrador base como 2,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2.048 tokens por capa de borrador |
| Tipos de cuantizacion | EXL3 de 6 bits (codebook `mul1`, esquema `k31q_dspark_exl3` v1); tensores sensibles en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other, bajo Kimi K3.1-Pro License |
| Formato de pesos | safetensors (model.safetensors, 1.966.464.806 bytes) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa construido sobre una arquitectura transformer con 5 capas de atención GQA (96 cabezas de consulta, 16 de clave/valor, dimensión de cabeza 64) y una ventana de contexto deslizante de 2.048 tokens en cada capa. Incorpora una cabeza de confianza que estima la probabilidad de aceptación de cada token propuesto y un `markov_head` con un shortlist de 32+64 candidatos, mecanismo que restringe y ordena las propuestas del borrador. El checkpoint se distribuye con código personalizado (`custom_code`) y un manifiesto `k31q_dspark_manifest.json` que documenta los metadatos EXL3 por matriz y el informe de SQNR.

El entrenamiento del borrador original corresponde a Inferact y al equipo Red Hat AI Speculators; esta ficha no dispone de datos sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación de esta publicación es la cuantización EXL3 a 6 bits con codebook lattice `mul1`, que reduce el peso de 4,96 GB en BF16 a 1,97 GB manteniendo una SQNR media de 35,18 dB y mínima de 34,81 dB en las 37 matrices lineales cuantizadas.

## Capacidades

- Decodificación especulativa: propone tokens candidatos que el modelo objetivo Kimi K3.1 Pro valida, acelerando la generación.
- Profundidad de borrador adaptativa mediante tiers configurables `[1,2,3,4,5,7,9]`.
- Shortlist Markov de 32+64 candidatos para acotar el espacio de propuestas.
- Cabeza de confianza para estimar la tasa de aceptación por token.
- Integración con el pipeline `k31q` de vLLM mediante la variable `VLLM_DSPARK_EXL3_K6=1`.
- Soporte de despliegue multi-nodo con ajustes dinámicos de PipeSpec y paralelismo tensor/por pipeline (TP2 x PP4).
- No es un modelo de chat, razonamiento, código ni visión por sí mismo: su función es exclusivamente acelerar al modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción: emparejado con `darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q` como modelo objetivo, reduce la latencia de generación al validar varios tokens por paso del modelo grande.
- Despliegue en hardware con VRAM ajustada: con 1,11 GiB por rango en TP2 permite reservar más memoria al modelo objetivo en GPUs de 8 GB o profesionales.
- Servicio de chat de alto throughput: la profundidad de borrador adaptativa ajusta el número de tokens especulados según la carga, útil en endpoints con tráfico variable.
- Pipelines de generación de código asistida: al acelerar el modelo objetivo, mejora el tiempo hasta el primer token en completados largos dentro de IDE o CI/CD.
- Investigación en decodificación especulativa: sirve como banco de pruebas reproducible para medir tasas de aceptación y SQNR con el manifiesto incluido.
- Experimentación multi-nodo: la receta con vLLM TP2 x PP4 sobre 6x 8 GB más 2x RTX PRO 6000 permite validar configuraciones de clúster de bajo coste.
- Evaluación de cuantización EXL3: útil para comparar la pérdida de calidad frente a BF16 en tareas de borrador, no de generación final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a resultados de benchmark en el repositorio `darkmaniac7/kimi-k31-cmp170hx-recipe`, pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: 1,11 GiB por rango en configuración TP2 (frente a 2,70 GiB en BF16, con un ahorro de 1,59 GiB por rango).
- Tamaño del checkpoint: 1,97 GB en disco (1,83 GiB).
- GPUs recomendadas: RTX PRO 6000 y GPUs profesionales tipo CMP 170HX según la receta del autor; el pipeline está probado en configuraciones de 6x 8 GB más 2x RTX PRO 6000.
- Cabe en GPUs consumer de 8 GB o superiores como parte de un despliegue multi-GPU; por sí solo no constituye un servicio completo.
- Opciones de despliegue: vLLM con el pipeline `k31q` y la variable `VLLM_DSPARK_EXL3_K6=1`; requiere parche de motor y extensiones CUDA del repositorio del autor. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-DSpark-EXL3-K6 (este) | 983 M (safetensors) | 2.048 tokens por capa | EXL3 6 bits | Kimi K3.1-Pro License | Hugging Face, 93 descargas |
| Inferact/Kimi-K3.1-Pro-DSpark (base) | 2,5B según autor | 2.048 tokens por capa | BF16 | Kimi K3.1-Pro License | Hugging Face |
| darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q | no disponible | no disponible | k31q | Kimi K3.1-Pro License | Hugging Face (modelo objetivo) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo y el pipeline `k31q` de vLLM no genera respuestas utilizables.
- Requiere código personalizado (`custom_code`), parche del motor vLLM y extensiones CUDA; la instalación no es estándar.
- La ventana de contexto efectiva está limitada a 2.048 tokens por capa de borrador.
- La licencia Kimi K3.1-Pro License impone restricciones de uso comercial que deben revisarse antes de producción.
- La cuantización EXL3 introduce pérdida de precisión (SQNR mínima de 34,81 dB), lo que puede reducir la tasa de aceptación frente al borrador en BF16.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo y del borrador base; no evaluados en esta publicación.
- Idiomas soportados no documentados.
- El repositorio tiene 93 descargas y 0 likes, por lo que la validación comunitaria es escasa.
- El nombre del checkpoint y la etiqueta de parámetros (983 M) difieren de la descripción del autor (2,5B); conviene verificar la configuración antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/darkmaniac7/Kimi-K3.1-Pro-DSpark-EXL3-K6
- Modelo base (borrador): https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Modelo objetivo original: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo objetivo abliterado: https://huggingface.co/darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q
- Repositorio de receta y motor: https://github.com/darkmaniac7/kimi-k31-cmp170hx-recipe
- Wiki de receta CMP 170HX: https://cmp.wiki/wiki/Kimi_K3.1_Pro_on_6x_8_GB_plus_2x_RTX_PRO_6000_(vLLM_TP2_x_PP4)
- Proyecto Speculators: https://github.com/vllm-project/speculators
