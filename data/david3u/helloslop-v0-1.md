# David3u/helloslop-v0.1

## Resumen

HelloSlop v0.1 es un modelo de clasificación de texto en inglés diseñado para puntuar la probabilidad de que un fragmento haya sido escrito por una IA generativa. Lo desarrolla el usuario David3u partiendo de Qwen/Qwen2.5-1.5B como backbone y añadiendo una cabeza lineal de una única salida sobre el token de pooling. El modelo lee los primeros 512 tokens del texto (unos 380 palabras en inglés) y devuelve una puntuación continua donde valores más altos indican mayor probabilidad de autoría por IA.

Su relevancia actual radica en la calibración: el autor reporta una tasa de falsos positivos del 1 % sobre grupos peores de escritura humana (10.973 textos de 12 poblaciones distintas, como blogs, reseñas, ficción o ensayos de estudiantes) con una detección del 94,7 % sobre texto de Claude Opus 5.6 y Sonnet 5.6 en held-out. Incluye umbrales precalculados que separan tres veredictos (`ai_strict`, `ai`, `human`) y una variante con pesos FP8 para servir a través de vLLM con casi el doble de rendimiento.

El modelo es de tamaño pequeño (1,5B parámetros), con licencia Apache-2.0 y publicación muy reciente (diciembre de 2026), pensado como una señal más dentro de pipelines de moderación, detección de plagio o control de calidad editorial, no como prueba única de fraude académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2 (Qwen2Model) con cabeza lineal de clasificación en bf16 |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens efectivos (solo cuenta los primeros 512 tokens) |
| Tipos de cuantizacion | bf16 (pesos publicados) y FP8 con pesos y activaciones calibrados para vLLM |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `head.safetensors`, `thresholds.json`) |

## Arquitectura y entrenamiento

HelloSlop parte de Qwen2.5-1.5B ya entrenado y lo trata como backbone de representación: pasa el texto por el modelo base, toma la representación del token apropiado (normalización y pooling según `helloslop.py`), y aplica una cabeza lineal de 1.536 entradas a una salida. La salida no es una probabilidad calibrada sin más, sino un score cuya escala se traduce a veredictos mediante umbrales precalculados en `thresholds.json` (por ejemplo, 1,70 para 1 % de falsos positivos y 4,87 para 0,1 % en bf16; y 1,67 / 5,40 en la variante FP8).

En datos de entrenamiento se mezclan textos humanos (ensayos de estudiantes y aprendices, prosa profesional, reseñas, publicaciones sociales, texto de GitHub, contenido web anterior a 2022) con texto generado por más de 30 modelos abiertos y comerciales, con frecuencia condicionado al prompt o a las primeras líneas de un texto humano concreto. Se añade también texto de servicios de "humanización", pares de parafraseo y ruido de erratas y puntuación aplicado a ambos lados. Los conjuntos de benchmark y calibración se eliminan por autor, sitio y solapamiento de 8 palabras. No se describe en la model card un uso explícito de RLHF o DPO; el ajuste es fundamentalmente supervisado sobre la tarea de clasificación.

## Capacidades

- Clasificación binaria/continua de autoría por IA sobre texto en inglés.
- Tres veredictos predefinidos: `ai_strict` (>4,87), `ai` (>1,70) y `human` (≤1,70).
- Puntuación por batch con el wrapper `HelloSlop` (transformers) o `HelloSlopFP8` (vLLM).
- Ejecución dual: bf16 en transformers o FP8 en vLLM con umbrales calibrados independientes.
- No es un modelo generativo: no produce texto ni responde a instrucciones.
- No contempla tool calling, agentes ni razonamiento multistep.
- Soporte multilingüe: no, inglés únicamente.
- Capacidad especial: lectura limitada a los primeros 512 tokens; el resto del documento no influye en el score.

## Casos de uso

- Moderación de contenido en plataformas editoriales: aplicar `HelloSlop` a los primeros 512 tokens de cada artículo o comentario para marcar los que superen el umbral de 1 % de falsos positivos y revisarlos manualmente. Los 92 textos por segundo en una RTX 4090 permiten filtrar lotes grandes sin un coste significativo.
- Verificación de trabajos académicos en pruebas piloto: usarlo como una señal más junto a historial de edición y entrevistas, dado que la tasa de falsos positivos sobre ensayos de estudiantes (PERSUADE, ASAP2, ELLIPSE) reportada es del 0 %, aunque conviene recordar la advertencia del autor sobre grupos específicos.
- Detección de spam generado por LLM en foros y redes: pasar los posts por lotes con la variante FP8 en vLLM (195 textos por segundo en RTX 4090) para etiquetar los que caigan en `ai` o `ai_strict` y alimentar un pipeline de cuarentena.
- Clasificación de correos y comunicados internos en un SOC: integrar el score como característica adicional de un sistema antifraude o antibecario de IA, combinado con reglas de reputación y revisión humana.
- Filtrado de conjuntos de datos sintéticos antes de publicarlos: puntuar muestras generadas para comprobar que no contaminan corpus de investigación con texto que debería eliminarse.
- Control de calidad en redacción con asistencia de IA: detectar entregables en los que el autor haya hecho uso no declarado de un chatbot, con la cautela de que el propio autor reconoce que los textos humanos pulidos por un chatbot suelen marcarse como IA.
- Evaluación rápida en entornos de desarrollo con la utilidad de línea de comandos `helloslop.py` sobre ficheros de texto, útil para prototipos y demos sin montar un servicio completo.

## Benchmarks y rendimiento

Texto humano marcado incorrectamente (held-out):

| Conjunto | Textos | Marcados al 1 % | Marcados al 0,1 % |
|---|---|---|---|
| Ensayos TOEFL (Liang et al.) | 90 | 3,3 % | 2,2 % |
| Ensayos universitarios (Liang et al.) | 70 | 2,9 % | 1,4 % |
| Abstractos científicos | 301 | 2,3 % | 0,0 % |
| Reportajes de Russell | 150 | 2,0 % | 0,7 % |
| MELD | 7.804 | 1,4 % | 0,2 % |
| Grid | 5.121 | 0,7 % | — |
| Ensayos de aprendices PELIC | 2.493 | 0,4 % | — |
| PERSUADE, ASAP2, ELLIPSE | 7.415 | 0,0 % | — |

Texto de IA detectado:

| Conjunto | Textos | Detectados al 1 % | Detectados al 0,1 % |
|---|---|---|---|
| Claude Opus 5.6 y Sonnet 5.6, peticiones reales | 289 | 98,3 % | 93,4 % |
| Claude Opus 5.6 y Sonnet 5.6, imitando artículos | 199 | 89,4 % | 85,9 % |
| DetectionAI standard | 7.962 | 99,1 % | 97,7 % |
| Grid, GPT-3.5 | 1.368 | 99,5 % | 95,8 % |
| Benchmark académico mixto (RAID, MAGE, DAIGT, tuits, ataques de parafraseo) | 25.316 | 81,6 % | 74,1 % |
| Humanizadores comerciales held-out | 1.466 | 63–94 % | 50–88 % |

Rendimiento (RTX 4090, 2.000 textos):

| Configuración | Textos/s | Un texto | IA detectada | Humano marcado |
|---|---|---|---|---|
| HelloSlop, transformers bf16, batch 32 | 92 | 19 ms | 82,8 % | 1,6 % |
| vLLM bf16 | 146 | 8 ms | 83,1 % | 1,6 % |
| HelloSlopFP8, vLLM FP8 | 195 | 9 ms | 83,0 % | 1,8 % |

Comparativa bf16 frente a FP8:

| Configuración | Detectado al 1 % | Humano marcado al 1 % | Detectado al 0,1 % | Humano marcado al 0,1 % |
|---|---|---|---|---|
| HelloSlop bf16 | 80,9 % | 1,4 % | 73,5 % | 0,16 % |
| HelloSlopFP8 | 80,7 % | 1,8 % | 71,7 % | 0,16 % |

## Requisitos de hardware

- Inferencia en bf16: alrededor de 3,1 GB de pesos (tamaño del repo) más activaciones; cabe en cualquier GPU consumer con 8 GB o más (RTX 3070, 4060 Ti, 4070, 4080, 4090).
- Inferencia en FP8: requiere GPU con soporte FP8 (Ada Lovelace como RTX 4090, Hopper como H100, o posteriores). Reduce memoria y mejora throughput; el autor reporta 195 textos/s frente a 146 en bf16 en RTX 4090.
- CPU: no hay cifras publicadas, pero el modelo de 1,5B en bf16 debería ejecutarse en CPU con latencias por encima de las decenas o centenas de milisegundos por texto, apto solo para volúmenes pequeños.
- Despliegue: transformers (con el script `helloslop.py`), vLLM (preferido para FP8), y cualquier runtime que cargue safetensors de Qwen2; no se documentan recetas para llama.cpp, Ollama ni TGI.
- Throughput medido: 92 textos/s en transformers bf16 batch 32, 146 textos/s en vLLM bf16 y 195 textos/s en vLLM FP8 sobre RTX 4090, con textos de hasta 512 tokens.
- Latencia por texto en RTX 4090: 19 ms en transformers bf16 y 8–9 ms en vLLM.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros detectores en la información proporcionada. El autor declara explícitamente que no ha ejecutado GPTZero ni Pangram sobre estos textos, por lo que no formula comparaciones cara a cara. Otras alternativas de la misma categoría (detectores de texto generado por IA basados en clasificadores) no aparecen con datos en la documentación del modelo.

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| HelloSlop v0.1 | 1,5B | 512 tokens | Apache-2.0 | Disponible en HF |
| GPTZero | no disponible | no disponible | propietario | no evaluado por el autor |
| Pangram | no disponible | no disponible | propietario | no evaluado por el autor |

## Limitaciones y advertencias

- Texto corto: solo se detecta el 51 % de textos de IA con menos de 50 palabras.
- Humanizadores comerciales: entre el 6 % y el 37 % de sus salidas pasan el umbral del 1 %.
- Imitación de un artículo humano concreto: la detección baja al 89 % frente al 98,3 % en peticiones habituales.
- Límite de 512 tokens: un documento con introducción humana y cuerpo de IA suele clasificarse como humano; hay que puntuar por secciones.
- Solo inglés. Código, poesía y texto traducido no se han evaluado.
- Texto humano parafraseado o pulido por un chatbot suele marcarse como IA; el autor señala que si eso cuenta como falso positivo depende de la política de uso.
- Algunos conjuntos de prueba humanos son pequeños: 3 de 90 ensayos TOEFL dan un intervalo de confianza al 95 % de aproximadamente 1 %–9 %.
- No se ha ejecutado GPTZero ni Pangram sobre estos textos, por lo que no hay afirmaciones comparativas verificadas.
- Riesgo de alucinación no aplica en sentido generativo, pero el score puede inducir a conclusiones erróneas si se usa como prueba única: el autor recomienda emplearlo como una señal más y nunca como única evidencia de que alguien haya hecho trampa.
- Sesgos: el autor indica que ciertos grupos de escritores superan el 1 % de falsos positivos, en particular ensayos TOEFL (3,3 %) y ensayos universitarios (2,9 %).
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/David3u/helloslop-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Script de inferencia: https://huggingface.co/David3u/helloslop-v0.1/resolve/main/helloslop.py
- Referencias citadas en la model card (sin URL): Liang et al. (ensayos TOEFL y universitarios), MELD, Grid, PELIC, PERSUADE, ASAP2, ELLIPSE, RAID, MAGE, DAIGT, DetectionAI standard.
