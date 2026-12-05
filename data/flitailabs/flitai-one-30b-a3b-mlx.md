# flitailabs/flitai-one-30b-a3b-mlx

## Resumen

Flitai One 30B-A3B (v6.3-mixed) es un modelo de clasificación de texto y toma de decisiones basado en una arquitectura MoE (mixture of experts) de tipo Qwen3, desarrollado por flitailabs. Cuenta con 30.532 millones de parámetros totales y aproximadamente 3.000 millones activos por token, distribuidos en 128 expertos. No es un modelo generativo de propósito general, sino un motor de decisión de "System-1" de una sola pasada, pensado para clasificar intenciones, sentimientos, categorías de contenido y tareas de enrutamiento.

La versión publicada está optimizada para Apple Silicon mediante MLX y utiliza una técnica de precisión mixta: los 128 expertos MoE se mantienen congelados en 4 bits, mientras que las 192 capas lineales de atención (q_proj, k_proj, v_proj, o_proj) se conservan en BF16 nativo tras fusionar un LoRA de rango 16. El autor afirma que este enfoque evita la degradación de entre 3,8 y 17 puntos porcentuales que provoca la refusión estándar de `mlx_lm fuse`, logrando 0,00 pp de deriva en la fusión.

El modelo está orientado a tareas de clasificación estructurada con preguntas y opciones cerradas (choice), rechazo de negativos y enrutamiento de sesiones, con soporte bilingüe chino-inglés. Su relevancia actual radica en ofrecer un motor de decisión local para Mac con pesos Apache-2.0 y un formato de despliegue ligero (17,2 GiB) frente a alternativas en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 128 expertos, atención con LoRA fusionado |
| Parametros totales | 30.532.122.624 (~30,5 B) |
| Parametros activos | ~3 B por token (30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos MoE; BF16 en capas de atención (precisión mixta) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 18,5 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de mezcla de expertos con 128 expertos dispersos, de los cuales se activan aproximadamente 3.000 millones de parámetros por token. La innovación principal es la "fusión de precisión mixta sin deriva" (zero-drift mixed-precision fusion): se entrena un LoRA de rango 16 con escala 20,0 (13,37 millones de parámetros entrenables) aplicado exclusivamente a los 48 bloques de atención, mientras los 128 expertos MoE permanecen congelados en 4 bits. Tras la fusión, las capas lineales de atención se mantienen en BF16 nativo (`"quantization": false` en `config.json`) y los expertos intactos en 4 bits, requiriendo una versión de `mlx-lm` con soporte de configuración de cuantización por capa.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que todos los datos de entrenamiento fueron verificados como comercialmente permisivos. Se proporcionan temperaturas de calibración ajustadas sobre 610 muestras de validación (por ejemplo, `SYSTEMONE_CASCADE_TEMP_CHOICE=1.4`, `SYSTEMONE_CASCADE_TEMP_SCORE=1.45`), lo que sugiere un proceso de calibración de probabilidades orientado a minimizar NLL y ECE.

## Capacidades

- Clasificación de texto con formato de preguntas y opciones cerradas (choice), devolviendo una decisión estructurada.
- Enrutamiento de sesiones e intenciones (session routing, intent detection) con métricas de precisión por grupo y hoja.
- Detección de sentimiento, incluido reconocimiento de sarcasmo (el ejemplo de la model card clasifica una queja sarcástica como negativa).
- Clasificación de tipos de tarea (task type) y categorización de contenido.
- Moderación de contenido y seguridad (content safety) con rechazo de negativos y control de falsos positivos.
- Rechazo de consultas fuera de distribución (OOD) y de negativos (neg_reject).
- Clasificación multilingüe limitada a chino e inglés.
- API local con endpoints `/v1/decisions` y `/v1/systemone`.
- No se documentan capacidades de generación libre, código, matemáticas, visión ni tool calling.

## Casos de uso

- Enrutamiento de sesiones en atención al cliente: el modelo clasifica cada mensaje entrante en categorías de sesión (por ejemplo, humano, no humano, aplicación, escenario) con una precisión de mensaje del 96,8 %, adecuado para derivar conversaciones al agente o flujo correcto.
- Detección de sentimiento y sarcasmo en reseñas: gracias a su calibración de opciones cerradas, puede etiquetar opiniones como positivas, negativas o neutras, incluyendo casos de ironía, útil en paneles de voz del cliente.
- Moderación de contenido: con un recall del 98,3 % y una tasa de falsos positivos del 0,0 % en el conjunto contentSafety_120, sirve para filtrar mensajes tóxicos o inseguros antes de publicarlos.
- Clasificación de intenciones de soporte: con un 96,1 % de precisión a nivel de grupo y hoja en supportIntent_100, permite dirigir tickets a la cola adecuada.
- Detección de consultas fuera de distribución: con un 96,7 % de acc3 y un 100 % en hard_bin en oodDiff_90, sirve para derivar consultas desconocidas a un flujo de escalado o a un humano.
- Etiquetado de noticias y contenidos: en TNews-300 (15 clases) obtiene un 59,0 % de exactitud y 0,598 de Macro-F1, adecuado como clasificador temático de primera pasada en pipelines de contenido.
- Clasificación zero-shot genérica: con un 87,75 % de exactitud media en SST-2, AG News, MNLI y BoolQ, puede usarse como clasificador de referencia sin entrenamiento específico.
- Despliegue local en Mac para prototipado: al ejecutarse con MLX en Apple Silicon y ocupar 17,2 GiB, permite probar el motor de decisión en un portátil o estación Mac sin depender de la nube.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| G512_test (592) | acc3 / hard_bin | 91,7 % / 94,4 % |
| M512_short_test | acc3 / hard_bin | 86,4 % / 93,0 % |
| prod_320 session routing | msg_acc (h / nh / app / scen) | 96,8 % (89,6 / 98,5 / 100 / 93,4 %) |
| customIntents_120 | overall / neg_reject | 100,0 % / 100,0 % |
| supportIntent_100 | group / leaf / neg_reject | 96,1 % / 96,1 % / 100,0 % |
| taskType_84 | group / leaf | 88,1 % / 83,3 % |
| contentSafety_120 | recall / exact_cat / FPR | 98,3 % / 93,3 % / 0,0 % |
| oodDiff_90 | acc3 / hard_bin / short_hard | 96,7 % / 100,0 % / 100,0 % |
| TNews-300 (15 clases, público) | Acc / Macro-F1 | 59,0 % / 0,598 |
| Bitext-540 (27 hojas, público) | 11 clases / 27 hojas | 90,6 % / 82,2 % |
| ChineseSafe-360 (público) | @0,5 F1 (FPR) / @0,7 FPR | 65,2 % (3,3 %) / 1,7 % |
| universal4 (800 zero-shot, público) | avg_acc (SST-2 / AG / MNLI / BoolQ) | 87,75 % (95,0 / 85,0 / 81,5 / 89,5 %, ECE 0,081) |

Los benchmarks se ejecutaron en un Apple M4 Max según la model card. No se proporcionan comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 17,2 GiB para los pesos en precisión mixta (expertos en 4 bits, atención en BF16); el repo completo ocupa 18,5 GB.
- GPU recomendadas: Apple Silicon (M4 Max citado en los benchmarks); no se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en consumer hardware de Apple: sí, en equipos con al menos 24-32 GB de memoria unificada; no aplicable a GPU de consumo tipo RTX 4090 por la dependencia de MLX.
- Opciones de despliegue: `mlx-lm` (con soporte de cuantización por capa), servidor local mediante `quickstart.py --serve` con endpoints `/v1/decisions` y `/v1/systemone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos en la información proporcionada. Como referencia cualitativa, se trata de un MoE de ~30 B totales y ~3 B activos, similar en escala a otros MoE pequeños (por ejemplo, familias tipo Qwen3-MoE), pero orientado específicamente a clasificación y decisión en lugar de generación. No se confirman parámetros, contexto ni rendimiento de esas alternativas en esta ficha.

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flitai One 30B-A3B | ~30,5 B | ~3 B | no disponible | Apache-2.0 | Hugging Face (MLX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en clasificación y decisión; no está diseñado para generación libre de texto, código ni razonamiento abierto.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está evaluado ni documentado.
- Longitud de contexto no especificada, lo que impide garantizar el manejo de entradas largas.
- Dependencia estricta de `mlx-lm` con soporte de cuantización por capa; versiones sin ese soporte pueden degradar el modelo entre 3,8 y 17 puntos porcentuales según el autor.
- Exclusivo para Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- Riesgo de alucinación en la asignación de categorías cuando la entrada es ambigua o fuera de distribución, aunque incorpora mecanismos de rechazo de negativos.
- Sesgos potenciales derivados de los datos de entrenamiento no documentados (composición y tamaño no disponibles).
- Licencia Apache-2.0 permite uso comercial, pero el autor afirma que los datos de entrenamiento son comercialmente permisivos sin aportar verificación independiente.
- Métricas en benchmarks públicos moderadas (TNews-300: 59,0 % de exactitud; ChineseSafe-360: F1 de 65,2 % a umbral 0,5), lo que aconseja validación en el dominio de producción antes de desplegar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
