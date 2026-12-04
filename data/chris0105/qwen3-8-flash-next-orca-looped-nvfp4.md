# Chris0105/Qwen3.8-Flash-Next-Orca-Looped-NVFP4

## Resumen

Qwen3.8-Flash-Next-Orca-Looped-NVFP4 es un adaptador de pesos publicado por el usuario Chris0105 que implementa una variante de transformer con profundidad recurrente (looped transformer) sobre el modelo base OrcaRouter-Qwen3.8-Flash-Next-Uncensored-ModelOpt-NVFP4. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador de 268 MB en formato alesha-v3 que debe cargarse sobre los pesos base, que no se redistribuyen en este repositorio. El autor lo denomina Surgical Orca Loop v2 y lo presenta como una mejora del adaptador público previo sliderforthewin/Looped-Qwen3.8-Flash-Next (v3.1).

El problema que aborda es el compromiso entre ganancia de razonamiento y degradación en flujos agénticos de múltiples turnos. Según la model card, el adaptador v3.1 mejoraba el razonamiento (+8,46 % de media macro) pero degradaba el uso de herramientas en tareas largas, mientras que un ajuste simétrico ingenuo recuperaba el comportamiento agéntico a costa de perder parte de la ganancia de razonamiento. Esta versión propone una formulación asimétrica con dos profesores congelados para conservar la variedad de razonamiento del adaptador v3.1 y, a la vez, corregir la disciplina en el uso de herramientas.

El modelo se distribuye con licencia MIT, soporta inglés y chino, y está orientado a cargas de trabajo agénticas y de razonamiento con eficiencia de tokens. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se especifican parámetros totales ni longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer, T=2), adaptador sobre modelo base NVFP4 |
| Parametros totales | no disponible (adaptador de 268 MB; los pesos base no se redistribuyen) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato del modelo base); no se detallan otras variantes |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | alesha-v3 (adaptador); pesos base en NVFP4 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con profundidad recurrente: el adaptador aplica dos pasadas (T=2) sobre el modelo base, de modo que el bloque recurrente se ejecuta dos veces y comparte parámetros entre pasadas. El adaptador se inicializa a partir de sliderforthewin/Looped-Qwen3.8-Flash-Next (v3.1) y se refina mediante lo que el autor denomina Surgical Dual-Teacher Post-Training, con tres componentes: un bloqueo de estados ocultos congelados del profesor v3.1 (reason_lock, con lam_ce=0, lam_kl=1,20 y consistencia de estados ocultos normalizada lam_hcons=0,10) para preservar la variedad de razonamiento de la pasada T=2 sin arrastrar hacia T=1; una bisagra monotónica unilateral (agentic_heal, MonoHinge = softplus(β·(NLL_T2 − NLL_T1))/β con β=4,0 y λ=0,60) que corrige el uso de herramientas en múltiples turnos solo donde T=2 rinde peor que T=1; y una regularización de retención con T=3 para mantener respuestas directas sin modo de razonamiento y estabilidad entre pasadas.

El entrenamiento usa micro-lotes deterministas estratificados (50 % agentic_heal, 37,5 % reason_lock, 12,5 % ret) y tasas de aprendizaje separadas por grupo de parámetros (gate_lr = 1,2e-4, lora_lr = 1,5e-5, mixer_lr = 1,0e-5). La model card cita como inspiración los trabajos Retrofitting Qwen Retention, LoopFormer y Closing the Loop. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto y razonamiento de cadena larga, con trazas de razonamiento de 3K a 8K tokens según la model card.
- Razonamiento matemático y científico: evaluado en AIME 24+25, GPQA Diamond y MMLU-Pro STEM.
- Generación de código: evaluado en HumanEval+ con 95,1 % de acierto en la suite de 542 ítems.
- Uso de herramientas (tool calling) en flujos agénticos de múltiples turnos, con una puntuación de 96,0/100 en la evaluación agéntica reportada y 0 % de preámbulos ruidosos en llamadas a herramientas.
- Razonamiento multi-paso y agentes de codificación de horizonte largo con verificación visual y de navegador.
- Modo de razonamiento con pasadas recurrentes (T=2) y modo directo sin razonamiento (retención entrenada con T=3).
- Eficiencia de tokens: reducción del 19,7 % en tokens de salida totales frente a la línea base sin bucle.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Agentes de codificación multi-turno: el adaptador está entrenado específicamente para corregir errores de geometría y de llamadas a herramientas en flujos largos, por lo que encaja en pipelines de agentes que editan código, ejecutan pruebas y verifican resultados a lo largo de decenas de turnos.
- Razonamiento matemático y científico de alta dificultad: los resultados en AIME 24+25 (80,0 %) y GPQA Diamond (72,2 %) lo hacen adecuado para asistentes de investigación que resuelven problemas de varios pasos con trazas de razonamiento largas.
- Generación de código en producción: con 95,1 % en HumanEval+ y una reducción del 35,3 % en tokens de salida en esa tarea, resulta apropiado para integrarse en pipelines de CI/CD donde el coste por generación importa.
- Verificación visual y de navegador dentro de agentes: la evaluación agéntica incluye verificación visual adversaria, de modo que puede emplearse en tareas que requieren comprobar el estado de una interfaz o de una página web antes de continuar.
- Asistentes técnicos con presupuesto de tokens ajustado: la reducción del 26,6 % en tokens por ítem en ejecuciones terminadas permite desplegarlo en entornos con límites estrictos de coste o latencia.
- Evaluación comparativa de técnicas de bucle recurrente: al publicarse como adaptador independiente con metadatos y plantilla de chat v5.1, sirve para reproducir experimentos de profundidad recurrente sobre el mismo modelo base.
- Atención al cliente técnica en inglés o chino: el soporte de ambos idiomas y el modo directo sin razonamiento permiten respuestas rápidas en conversaciones multi-turno, reservando el modo de razonamiento para consultas complejas.

## Benchmarks y rendimiento

Suite de 542 ítems sin contaminación, mismas condiciones de servicio (DFlash2 con k=7, temperature=0,6, top_p=0,95, seed=42).

| Modelo | Media macro | Precisión micro | AIME 24+25 (n=60) | GPQA Diamond (n=198) | HumanEval+ (n=164) | MMLU-Pro STEM (n=120) | Truncados | Tokens de salida |
|---|---|---|---|---|---|---|---|---|
| Non-Loop Baseline (T=1) | 74,56 % | 402/542 (74,2 %) | 41/60 (68,3 %) | 116/198 (58,6 %) | 147/164 (89,6 %) | 98/120 (81,7 %) | 129 | 2,53 M |
| Naive Symmetric-KL Loop v1 (T=2) | 77,13 % | 416/542 (76,8 %) | 44/60 (73,3 %) | 125/198 (63,1 %) | 151/164 (92,1 %) | 96/120 (80,0 %) | 115 | 2,40 M |
| Stock Public Loop v2 (v3.1, T=2) | 83,02 % | 446/542 (82,3 %) | 50/60 (83,3 %) | 142/198 (71,7 %) | 155/164 (94,5 %) | 99/120 (82,5 %) | 81 | 2,00 M |
| Surgical Orca Loop v2 (T=2, este adaptador) | 83,29 % | 450/542 (83,0 %) | 48/60 (80,0 %) | 143/198 (72,2 %) | 156/164 (95,1 %) | 103/120 (85,8 %) | 78 | 2,04 M |

Pruebas de McNemar pareadas reportadas por el autor: frente a Non-Loop, 54:6 (p = 9,72×10⁻¹¹); frente a Naive Loop v1, 43:9 (p = 2,04×10⁻⁶); frente a Stock Public Loop v2, 20:16 (p = 0,62), sin significación estadística.

Eficiencia de tokens frente a Non-Loop (T=1):

| Corte | Non-Loop (T=1) | Surgical Orca Loop v2 | Ahorro de tokens | Ganancia de precisión |
|---|---|---|---|---|
| 542 ítems (total) | 2.534.238 tok | 2.035.980 tok | -19,7 % | +8,73 % |
| Terminados comunes (n=384) | 2.098,7 tok/ítem | 1.539,4 tok/ítem | -26,6 % | +1,04 % |
| HumanEval+ | 1.225,0 tok/ítem | 792,0 tok/ítem | -35,3 % | +5,49 % |
| GPQA Diamond | 7.406,8 tok/ítem | 5.887,4 tok/ítem | -20,5 % | +13,63 % |
| MMLU-Pro STEM | 2.537,6 tok/ítem | 2.131,2 tok/ítem | -16,0 % | +4,16 % |
| AIME 24+25 | 9.371,5 tok/ítem | 8.077,2 tok/ítem | -13,8 % | +11,67 % |

Evaluación agéntica de horizonte largo (tarea de física de heptágono rotatorio con 20 bolas y verificación visual adversaria, agente de codificación multi-turno qodercli): puntuación objetiva 96,0/100, 0 EOS tempranos y 0,0 % de tasa de preámbulos en llamadas a herramientas. La tabla de la model card está truncada en la información disponible y no incluye el resto de brazos comparados.

## Requisitos de hardware

- El adaptador ocupa 268 MB, pero requiere cargar los pesos base OrcaRouter-Qwen3.8-Flash-Next-Uncensored-ModelOpt-NVFP4, cuyo tamaño no se especifica en la información disponible.
- El formato NVFP4 implica soporte de coma flotante de 4 bits a nivel de hardware; no se detalla en la información disponible qué GPU lo soportan de forma nativa.
- No se especifica VRAM estimada para inferencia en la información disponible.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) en la información disponible.
- No se confirma si cabe en GPU de consumo; depende de los pesos base, no detallados.
- Opciones de despliegue: no se detallan en la información disponible; el adaptador se sirve con la plantilla de chat v5.1 y decodificación especulativa DFlash2 (k=7) según la model card.
- Latencia y throughput: no disponibles. La model card solo reporta eficiencia de tokens (-19,7 % en total).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media macro (suite 542) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surgical Orca Loop v2 (este adaptador) | no disponible (adaptador de 268 MB) | no disponible | 83,29 % | MIT | Hugging Face, requiere pesos base |
| Stock Public Loop v2 (sliderforthewin/Looped-Qwen3.8-Flash-Next v3.1) | no disponible | no disponible | 83,02 % | no disponible | Hugging Face |
| Naive Symmetric-KL Loop v1 | no disponible | no disponible | 77,13 % | no disponible | no disponible |
| Non-Loop Baseline (T=1) | no disponible | no disponible | 74,56 % | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere los pesos base jpezzulli/OrcaRouter-Qwen3.8-Flash-Next-Uncensored-ModelOpt-NVFP4, que no se redistribuyen en este repositorio.
- El modelo base se describe como "uncensored"; conviene revisar políticas de contenido antes de usarlo en producción.
- Solo soporta inglés y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La ventaja frente al adaptador público v3.1 no es estadísticamente significativa (p = 0,62; 20:16 en McNemar), por lo que la mejora es marginal en la suite estándar.
- La evaluación agéntica se basa en una única tarea descrita en la model card; no hay evidencia de generalización a otros dominios agénticos.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados en la información disponible.
- El formato NVFP4 puede limitar el despliegue a hardware con soporte nativo de 4 bits.
- Repositorio con 0 descargas y 0 likes; no hay validación independiente de los resultados reportados.
- La licencia MIT se aplica al adaptador; deben verificarse las condiciones de los pesos base y del modelo del que derivan.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Chris0105/Qwen3.8-Flash-Next-Orca-Looped-NVFP4
- Modelo base: https://huggingface.co/jpezzulli/OrcaRouter-Qwen3.8-Flash-Next-Uncensored-ModelOpt-NVFP4
- Adaptador previo del que se inicializa: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
