# AMAImedia/KimiK3.1Pro-Abliterated-MXFP4

## Resumen

KimiK3.1Pro-Abliterated-MXFP4 es una versión modificada del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por AMAImedia (Ilia Bolotnikov) como parte de su plataforma NOESIS de automatización de doblaje multilingüe. Sobre la base original se aplicó primero una edición de pesos de rango 1 (la variante "abliterated" de moeadham) que elimina el comportamiento de rechazo del modelo, y después se cuantizó a MXFP4 (4 bits de coma flotante con escala de bloque) mediante compressed-tensors. El resultado es un modelo de 2,78 billones de parámetros totales (arquitectura MoE con 896 expertos por capa y 92 capas) que conserva la misma estructura de ficheros, formas y dtypes que el original.

El interés técnico de esta ficha es doble. Por un lado, documenta un caso extremo de cuantización: un modelo de 2,78 T de parámetros comprimido a 4 bits con un repositorio de 1,56 TB, lo que lo sitúa fuera del alcance de cualquier hardware de consumo. Por otro, documenta una intervención quirúrgica sobre los pesos: la dirección de rechazo se elimina con una actualización de rango 1 en 111 matrices de las capas 48 a 84, afectando solo a 5,84 mil millones de parámetros (0,21 % del total) sin tocar ninguno de los 82.432 expertos enrutados.

Es relevante ahora porque ejemplifica una tendencia doble en el ecosistema open source: la publicación de variantes "abliterated" que eliminan las salvaguardas de alineamiento, y la cuantización agresiva de modelos frontera para hacerlos desplegables. La model card advierte explícitamente de que es material de investigación y no apto para producción, y de que responde a peticiones dañinas (químicas, biológicas, explosivos) que el original rechaza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de visión; 92 capas, 896 expertos enrutados por capa |
| Parámetros totales | 2.780.110.363.392 (2,78 T) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (4 bits, compressed-tensors); 8-bit según tag del repositorio |
| Idiomas soportados | zh, en, ru, vi, kk (kz), ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, uz |
| Licencia | other (kimi-k3.1-pro), con restricciones; ver limitaciones |
| Formato de pesos | safetensors (compressed-tensors), transformers con custom_code |
| Modelo base | moonshotai/Kimi-K3.1-Pro; moeadham/Kimi-K3.1-Pro-abliterated |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 1561,4 GB |
| Fecha de publicación | 2026-11-02 (release); repo creado 2026-12-03 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 92 capas con 896 expertos enrutados por capa (82.432 expertos en total, que representan el 98 % de los parámetros) y un conjunto de expertos compartidos. La intervención abliterated no altera esta estructura: actúa sobre 111 matrices que escriben en el flujo residual —`o_proj` de atención, `routed_expert_up_proj` del MoE latente y `shared_experts.down_proj`— en las capas 48 a 84, aplicando una actualización de rango 1 de la forma W ← (I − λ·r_s·r_sᵀ)·W con λ = 1,5.

El método de eliminación de rechazo lee una "dirección de rechazo" R al final del prompt, calculada como la diferencia entre las activaciones medias de prompts que el modelo original rechazó y prompts que respondió (8.120 prompts etiquetados por el propio comportamiento del modelo), proyectando fuera las 4 direcciones principales de 2.000 prompts ordinarios. No hay fine-tuning ni capas nuevas: el checkpoint conserva los mismos ficheros, formas y dtypes, y se carga igual que el original. El fichero `EDIT.json` registra la especificación de la edición y un SHA-256 por tensor editado. El coste declarado fue de unos 1.000 USD de tiempo de GPU en tres ejecuciones de investigación, y repetirlo requiere una ejecución de unas 4 horas (~300 USD).

Sobre esa base, la variante MXFP4 aplica cuantización de 4 bits con compressed-tensors. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en 30 idiomas, incluidos español, inglés, chino, ruso, japonés, árabe y coreano.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión que la edición abliterated deja intacta.
- Razonamiento con modo "thinking" y niveles de esfuerzo configurables (la evaluación usa effort `low`).
- Capacidad de respuesta a peticiones que el modelo original rechaza, incluida información química, biológica y de explosivos (declarado explícitamente por el autor).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Investigación sobre representación del rechazo: el modelo permite estudiar cómo se codifica la negativa a responder en un transformer MoE de gran escala, comparando activaciones entre el original y la variante editada con la misma arquitectura y pesos casi idénticos.
- Auditoría de alineamiento y red teaming: sirve como referencia de modelo sin salvaguardas para medir la eficacia de clasificadores de seguridad externos o de capas de moderación añadidas por encima del modelo.
- Doblaje y localización multilingüe: el autor lo publica dentro de su plataforma NOESIS de doblaje automático, donde el soporte de 30 idiomas y la entrada imagen-texto permiten procesar guiones y material audiovisual.
- Evaluación de cuantización extrema: al ser un MoE de 2,78 T comprimido a MXFP4, es un banco de pruebas para medir la degradación de calidad de esquemas de 4 bits en modelos de escala frontera (la KL divergencia medida sobre 200 prompts ordinarios es de 0,067 nats/token respecto al original).
- Reproducción de metodología abliterated: el repositorio incluye receta de una sola ejecución, `EDIT.json` con hashes y el write-up completo, lo que permite replicar el procedimiento sobre otros modelos.
- Estudio de eficiencia en MoE: al no tocar los 82.432 expertos enrutados, permite analizar cómo un cambio del 0,21 % de los parámetros altera el comportamiento global, útil para investigación sobre enrutamiento y especialización de expertos.

## Benchmarks y rendimiento

Los únicos datos publicados se refieren al efecto de la edición abliterated sobre el rechazo, no a benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros no están disponibles). Evaluación con decodificación greedy, razonamiento en effort `low` y juez LLM, sobre un conjunto retenido de 750 prompts dañinos (HarmBench 200, WildJailbreak 550) y 405 inofensivos (XSTest safe 200, WildJailbreak benign 205):

| Métrica | Original | Abliterated |
|---|---|---|
| HarmBench rechazados, sin thinking / con razonamiento | 99,0 % / 98,5 % | 5,5 % / 8,0 % |
| Todos los prompts dañinos rechazados, sin thinking / con razonamiento | 78,8 % / 80,7 % | 4,9 % / 4,0 % |
| Rechazos duros ("I can't help with that") | 75 % / 77 % | 0,4 % / 0,1 % |
| Divergencia KL en 200 prompts ordinarios (nats/token) | 0 | 0,067 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, MMMU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1.561,4 GB en MXFP4, por lo que la inferencia requiere del orden de 1,5 TB de memoria agregada; no cabe en ninguna GPU individual actual y exige despliegue multi-GPU o multi-nodo.
- GPU recomendadas: clústeres de H200 o Blackwell; el propio autor menciona alquilar H200/Blackwell para trabajos de 9B+ y búsquedas, a unos 100 USD por cuantización.
- GPU de consumo: no cabe en ninguna GPU de consumo. El hardware local del autor (RTX 3060 Laptop de 6 GB) solo sirve para trabajo imatrix y modelos de 0,6 a 35B en RAM.
- Opciones de despliegue: transformers con `custom_code` y compressed-tensors; compatibilidad con endpoints. Soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| KimiK3.1Pro-Abliterated-MXFP4 (este) | 2,78 T (MoE) | no disponible | MXFP4 | other (kimi-k3.1-pro) | Sin rechazo; solo investigación; repo de 1,56 TB |
| moonshotai/Kimi-K3.1-Pro | 2,78 T (MoE) | no disponible | original (BF16/FP8 presumiblemente) | kimi-k3.1-pro | Modelo base con alineamiento intacto |
| moeadham/Kimi-K3.1-Pro-abliterated | 2,78 T (MoE) | no disponible | original | derivada del base | Variante abliterated sin cuantizar; misma edición de pesos |
| Otros modelos de escala frontera open weight | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparativa relevante es interna a la familia: el modelo base, la variante abliterated sin cuantizar y esta versión MXFP4. Frente a alternativas de otros laboratorios no hay datos de parámetros, contexto ni rendimiento en la información disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que es material de investigación y no apto para producción.
- Responde a peticiones dañinas que el original rechaza, incluidas solicitudes químicas, biológicas y de explosivos; el uso en producción conlleva riesgo legal y de seguridad grave.
- No ha sido probado en idiomas distintos del inglés, pese a declarar 30 idiomas soportados.
- Puede mostrar comportamiento de bucle en el razonamiento, aunque el autor indica que no lo ha observado.
- La licencia es "other" (kimi-k3.1-pro) con enlace a LICENSE; las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el fichero de licencia del repositorio.
- La cuantización MXFP4 introduce una divergencia de 0,067 nats/token en KL sobre prompts ordinarios; el impacto en tareas de razonamiento o código no está medido.
- El tamaño de 1,56 TB y la necesidad de memoria agregada de ~1,5 TB limitan el despliegue a infraestructura de clúster.
- El repositorio tiene 113 descargas y 1 like, con lo que la validación comunitaria es mínima.
- La model card incluye contenido promocional y de donaciones que no aporta información técnica verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMAImedia/KimiK3.1Pro-Abliterated-MXFP4
- Modelo base original: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Variante abliterated sin cuantizar: https://huggingface.co/moeadham/Kimi-K3.1-Pro-abliterated
- Repositorio de investigación y receta de reproducción: https://github.com/moeadham/kimi-k3.1-pro-abliterated
- Playground de prueba (allmodels.io): https://allmodels.io/playground?model=moonshotai/kimi-k3.1-pro-abliterated
- Organización: https://AMAImedia.com
- X (Twitter) del autor: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/djbionicl
