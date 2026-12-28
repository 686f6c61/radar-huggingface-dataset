# fpaissan/avtg-two-round-warm-start-grpo

## Resumen

`fpaissan/avtg-two-round-warm-start-grpo` es un adaptador LoRA publicado por el usuario fpaissan sobre el modelo multimodal TLive-Omni-9B (TaoLiveAIGC/TLive-Omni-9B), orientado a la localizacion temporal de evidencia audiovisual (audio-visual time grounding, avtg). El adaptador se entrena con Dr. GRPO en dos rondas: en la primera el modelo observa el video completo y cita un intervalo temporal; en la segunda responde utilizando solo el clip citado, de modo que la recompensa penaliza las citas demasiado largas y premia las respuestas correctas. El problema que aborda es la atribucion fiable de respuestas a fragmentos concretos de video y audio, algo critico en tareas de verificacion y analisis de medios.

La particularidad del experimento es que el RL parte de un checkpoint SFT intermedio (`d2_var`, del proyecto NearAndDear98/avtg-pretext-sft) en lugar del modelo publicado, para medir si un preentrenamiento en localizacion temporal ayuda antes del ajuste por refuerzo. El adaptador tiene rango 16 y alpha 32, se aplica sobre todas las capas lineales del modelo de lenguaje y ocupa 0,2 GB en el repositorio. Se trata de un checkpoint de investigacion con una sola semilla (paso 500), no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre TLive-Omni-9B; adaptador rango 16, alpha 32 en todas las capas lineales del modelo de lenguaje |
| Parametros totales | No disponible (adaptador LoRA; el modelo base se denomina 9B) |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento en bfloat16, adaptador en float32 segun las notas de carga) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales del modelo de lenguaje del backbone TLive-Omni-9B, sin entrenar otros componentes del modelo base. El procedimiento es Dr. GRPO en dos rondas con 500 pasos, 4 preguntas y 8 rollouts por paso, tasa de aprendizaje 1e-5 y coeficiente KL de 0,01 respecto al modelo de warm start. En la ronda 1 el modelo ve el video completo, responde y cita marcas temporales; en la ronda 2 responde unicamente con el clip citado. La recompensa combina la correccion de la respuesta de la ronda 2 con un factor exponencial que penaliza la proporcion del video citada: `1[respuesta ronda 2 correcta] · exp(−0.3 · fraccion citada)`.

El entrenamiento usa 2.000 preguntas de entrenamiento de PunctumOmni, con la clave de respuesta como unica supervision. El procesamiento de video utilizo 1 fotograma por segundo, un maximo de 160 fotogramas y 96 tokens visuales por fotograma. El punto de partida es el checkpoint SFT `d2_var`, no el modelo publicado, y la carga requiere aplicar primero el adaptador y los aligners de `d2_var` antes de superponer este adaptador RL; el autor advierte explicitamente de que fusionar `d2_var` en los pesos bfloat16 redondea entre el 41 % y el 70 % de su cambio en las 8 capas comprobadas, por lo que debe mantenerse como termino separado en float32.

## Capacidades

- Razonamiento multimodal sobre video y audio, con atribucion temporal de la evidencia.
- Localizacion temporal de eventos audiovisuales: cita de intervalos de tiempo que respaldan una respuesta.
- Generacion de respuestas a preguntas sobre contenido audiovisual (benchmark propio PunctumOmni y subconjunto EvaOmni).
- Modo de dos rondas: respuesta con video completo y respuesta posterior restringida al clip citado.
- Soporte de tool calling, function calling y uso agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Verificacion de afirmaciones sobre material audiovisual: el modelo cita el intervalo exacto que respalda su respuesta, lo que permite a un revisor humano comprobar la evidencia en lugar de confiar en la salida completa.
- Analisis de archivos de video largos con coste controlado: la penalizacion por fraccion citada empuja al modelo a localizar clips cortos, util para indexar material de vigilancia o archivo con presupuesto de revision limitado.
- Investigacion sobre grounding audiovisual: el adaptador sirve como punto de partida reproducible (una semilla, 500 pasos) para estudiar el efecto del warm start SFT frente a RL directo.
- Extraccion de evidencia en pipelines de moderacion de contenido: el clip citado puede enviarse a un segundo modelo o a un operador para revision humana con la ventana ya acotada.
- Preguntas y respuestas sobre grabaciones con pista de audio y video sincronizados: el modelo cita un unico intervalo compartido para imagen y sonido, adecuado cuando la evidencia es un evento audiovisual unico.
- Evaluacion comparativa interna: el checkpoint permite medir la contribucion del preentrenamiento temporal (d2_var) frente al RL puro en las mismas condiciones de datos y recompensa.

## Benchmarks y rendimiento

Resultados de exactitud (%), respuestas greedy, `d2_var` → este modelo. Entre corchetes, el cambio frente al modelo publicado en puntos, con intervalo bootstrap del 95 % sobre preguntas.

| Entrada | EvaOmni (n = 198) | PunctumOmni, held out (n = 96) |
|---|---|---|
| Clip citado propia | 37,4 → 36,4 (+6,6 [+0,5, +12,6]) | 59,4 → 62,5 (−1,0 [−10,4, +7,3]) |
| Video completo | 28,8 → 30,3 (+4,5 [−1,0, +10,1]) | 64,6 → 71,9 (+4,2 [−4,2, +12,5]) |

El autor indica que son comprobaciones propias del proyecto con sus propios ajustes de entrada, no puntuaciones oficiales de EvaOmni, y que EvaOmni es un subconjunto de 198 preguntas. No hay otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo base se denomina 9B; en bfloat16 requeriria del orden de 18-20 GB de VRAM para pesos, pero no se proporciona medicion.
- Ademas del modelo base hay que cargar el adaptador SFT `d2_var` y un termino float32 separado; el autor desaconseja fusionar `d2_var` en bfloat16.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: el codigo de carga usa `transformers` con `trust_remote_code=True`, `huggingface_hub` y `peft`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Resultados propios | Licencia | Notas |
|---|---|---|---|---|---|---|
| fpaissan/avtg-two-round-warm-start-grpo | LoRA RL sobre TLive-Omni-9B | adaptador rango 16 | no disponible | EvaOmni clip 36,4; PunctumOmni video 71,9 | Apache 2.0 | Requiere d2_var SFT; una semilla |
| TLive-Omni-9B (publicado) | Modelo base multimodal | 9B (segun nombre) | no disponible | -1,0 a +6,6 puntos frente a este adaptador | no disponible | Referencia usada en los cambios reportados |
| TLive-Omni-9B + dos rondas sin warm start | LoRA RL alternativo | no disponible | no disponible | no disponible (citado: 57 % de respuestas con intervalo unico frente al 95 % de este modelo) | no disponible | Mencionado en la model card sin tabla de resultados |

No se dispone de datos suficientes para comparar con otros modelos de grounding temporal externos al proyecto.

## Limitaciones y advertencias

- Checkpoint de investigacion con una sola semilla (paso 500); los intervalos bootstrap incluyen valores negativos y positivos en varias celdas, por lo que la superioridad estadistica no esta establecida.
- El adaptador solo es valido superpuesto a `d2_var` (adaptador y aligners); cargado sobre el modelo publicado aislado, no reproduce este checkpoint.
- No fusionar `d2_var` en los pesos bfloat16: se pierde entre el 41 % y el 70 % de su efecto.
- Limitacion conocida de citas: el SFT fijo una unica forma de citacion (un solo intervalo identico para imagen y sonido); el RL no lo cambio (95 % de respuestas de EvaOmni citan un unico intervalo) y en preguntas con varias ventanas de evidencia su solapamiento es inferior al del modelo de dos rondas sin warm start.
- Evaluacion realizada con ajustes propios y subconjunto EvaOmni de 198 preguntas; no son puntuaciones oficiales.
- Riesgo de alucinacion en la localizacion temporal: no se reportan tasas de falsos positivos fuera de los benchmarks propios.
- Sesgos e idiomas: no se proporciona informacion.
- Licencia Apache 2.0 en ambos artefactos; no se han indicado restricciones adicionales de uso comercial.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/fpaissan/avtg-two-round-warm-start-grpo
- Modelo base: https://huggingface.co/TaoLiveAIGC/TLive-Omni-9B
- Checkpoint SFT warm start: https://huggingface.co/NearAndDear98/avtg-pretext-sft
