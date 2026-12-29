# mundasuto/qwen3.5-4b-chart-grounding-rl

## Resumen

Qwen3.5-4B-TwSG-GRPO es un adaptador LoRA en bf16 sobre el modelo multimodales `unsloth/Qwen3.5-4B` (licencia Apache-2.0), desarrollado por el usuario `mundasuto` y publicado el 29 de diciembre de 2026. Su objetivo es el chart QA con fundamentacion visual: responde preguntas sobre graficos financieros y de multiples ejes devolviendo, junto a la respuesta, las cajas delimitadoras exactas de los elementos visuales que sustentan la conclusion. El adaptador anade 38,76 millones de parametros entrenables (un 0,85 % del total del modelo base).

La relevancia tecnica radica en el esquema de entrenamiento en dos etapas: un SFT estructurado seguido de un GRPO perceptual con un 15 % de reinyeccion de tablas visuales, orientado a mitigar la alucinacion numerica en graficos densos y a producir evidencia espacial verificable. El formato de salida obliga al modelo a emitir etiquetas de grounding con coordenadas enteras en el rango [0, 1000]^4, seguidas de etiquetas think con el razonamiento y una etiqueta answer final.

Segun la model card, el adaptador alcanza un 63,4 % / 65,2 % (estricto/relajado) en FinChart-Bench con un N total de 1.200 imagenes bloqueadas, y un IoU medio de 0,396 en el conjunto de stress con grounding. No se han detallado la longitud de contexto, los idiomas soportados ni los tipos de cuantizacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (peft) sobre Qwen3.5-4B multimodal; el modelo base incluye capas hibridas Gated DeltaNet |
| Parametros totales | Modelo base no disponible; adaptador con 38,76 M parametros entrenables (0,85 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la model card indica cargar en bf16 (`load_in_4bit=False`, `load_in_16bit=True`, `fast_inference=False`) para las capas hibridas Gated DeltaNet |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA en bf16) |

Detalles adicionales del adaptador: LoRA con rango `r=16`, `lora_alpha=32`, `lora_dropout=0.0`, aplicado a capas de atencion y MLP tanto de vision como de lenguaje. El repositorio ocupa 0,2 GB y el archivo se encuentra en `checkpoints/v2_stage2_twsg_grpo/adapter_model.safetensors`.

## Arquitectura y entrenamiento

El adaptador se entrena sobre `unsloth/Qwen3.5-4B`, un modelo multimodal vision-lenguaje con atencion hibrida que incluye capas Gated DeltaNet. El adaptador LoRA se aplica a las capas de atencion y MLP de las torres de vision y lenguaje, con rango 16 y `lora_alpha=32`. La carga recomendada es en bf16 y sin cuantizacion de 4 bits para preservar el comportamiento de las capas Gated DeltaNet.

El entrenamiento se divide en dos fases. La Fase 1 es un SFT sobre `sft_400.parquet` (400 filas, 3 epocas) que combina 220 filas de `RefChartQA` train con cajas ground-truth (189 de ellas ampliadas con trazas de razonamiento think paso a paso), 120 graficos contrafactuales generados programaticamente con Matplotlib (ejes duales, graficos waterfall y graficos twin con notas al pie de 6,5 pt) y 60 filas de reinyeccion equilibrada de tablas (30 DocVQA y 30 tablas financieras sinteticas). La Fase 2 es un GRPO sobre `grpo_2000.parquet` (2.000 filas, 150 pasos, `G=4`, `beta=0.04`, pesos de recompensa `w_spatial=0.40`, `w_acc=1.00`, `w_fmt_len=0.25`), con 55 % `RefChartQA` train, 30 % twins contrafactuales y 15 % de reinyeccion de tablas/documentos. Se realizo un control de fuga mediante hash perceptual de 256 bits y SHA-256 entre las 2.400 imagenes de entrenamiento y 1.200 de evaluacion, con 0 colisiones y una distancia de Hamming minima observada de 18.

El formato de salida exigido es `[grounding][{"label": "...", "box": [x0, y0, x1, y1]}][/grounding]` seguido de etiquetas think y answer, con coordenadas enteras en [0, 1000]^4. Se propone ademas una tecnica de post-procesado llamada Label-Aware Pixel-Mask Deferral: se enmascara el pixel de la barra citada y se ejecuta una segunda pasada para detectar si la respuesta cambia; si cambia, se marca como diferida a revision humana.

## Capacidades

- Chart QA con grounding visual: responde preguntas sobre graficos financieros y de multiples ejes devolviendo cajas delimitadoras de los elementos citados.
- Formato estructurado: emite grounding con coordenadas normalizadas [0, 1000]^4, razonamiento en etiquetas think y respuesta en etiqueta answer.
- Razonamiento guiado paso a paso: 189 de los 220 ejemplos de RefChartQA se enriquecieron con trazas think verificadas.
- Respuestas sobre tablas visuales y documentos: se entrena con reinyeccion de tablas para mantener retencion en tareas de tabla tras el RL.
- Tolerancia a graficos contrafactuales: incluye graficos twin, waterfall y notas al pie en cuerpo 6,5 pt para forzar lectura fina.
- No se documenta tool calling, function calling, soporte de agentes ni capacidades de audio en la model card.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Revision asistida de informes trimestrales: el modelo localiza la barra o linea exacta que sustenta una cifra en un grafico financiero, permitiendo a un analista verificar la respuesta contra la caja devuelta antes de aprobarla.
- Auditoria de KPIs en dashboards: dado un panel con multiples ejes y notas al pie, el modelo identifica que serie corresponde a cada magnitud y devuelve las cajas de las series relevantes para trazabilidad.
- Extraccion de series en graficos waterfall: los ejemplos contrafactuales de waterfall entrenados permiten responder preguntas sobre contribuciones incrementales entre categorias.
- Generacion de evidencias citables: el formato `[grounding]` con etiquetas y cajas permite incrustar en un informe las regiones exactas de la imagen que confirman una cifra.
- Control de calidad con deferral: usando la segunda pasada con mascara de pixel de la barra citada, el sistema puede derivar automaticamente a revision humana las respuestas que dependen de la region enmascarada, reduciendo falsos positivos en entornos regulados.
- Lectura de tablas financieras embebidas en PDF: la reinyeccion de tablas (DocVQA y tablas financieras sinteticas) mantiene la capacidad de responder sobre tablas visuales, util en pipelines de extraccion documental.
- Analisis de graficos contrafactuales para pruebas de robustez: los twins de Matplotlib permiten contrastar las respuestas del modelo entre dos imagenes casi identicas en las que cambia un dato, util como test de regresion en produccion.

## Benchmarks y rendimiento

Resultados sobre la suite bloqueada completa de N = 1.200 imagenes (500 FinChart-Bench, 500 Grounded Stress con 200 RefChartQA test, 100 ChartX y 100 twin pairs, 200 Table Retention):

| Modelo / metodo | FinChart estricto / relajado | Paired-Twin Acc+ | Grounded G+A+ | Grounded G-A+ | IoU medio | Table retention | Overall raw acc | Accepted acc | ConfErr |
|---|---|---|---|---|---|---|---|---|---|
| `qwen/qwen4-35b-a3b` (zero-shot) | 78,8 % / 79,8 % | 87,0 % | 28,75 % | 63,75 % | 0,359 | 85,5 % | 80,42 % | 80,4 % | 76,2 % |
| `qwen/qwen3.5-9b` (zero-shot) | 66,0 % / 68,2 % | 91,0 % | 1,25 % | 85,50 % | 0,052 | 75,5 % | 70,83 % | 70,8 % | 80,3 % |
| `google/gemma-4-26b-a4b-it` (zero-shot) | 64,2 % / 64,8 % | 81,0 % | 0,25 % | 89,25 % | 0,042 | 89,0 % | 73,58 % | 73,6 % | 31,5 % |
| `unsloth/Qwen3.5-4B` (zero-shot) | 53,2 % / 54,6 % | 48,0 % | 0,75 % | 71,75 % | 0,050 | 84,5 % | 62,17 % | 62,2 % | 80,2 % |
| `Qwen3.5-4B` + Stage-1 SFT | 62,0 % / 64,0 % | 80,0 % | 39,25 % | 52,25 % | 0,382 | 89,5 % | 73,25 % | 73,2 % | 97,5 % |
| `Qwen3.5-4B` + Answer-Only GRPO (150 pasos) | 65,8 % / 68,0 % | 80,0 % | 33,50 % | 58,50 % | 0,368 | 89,0 % | 74,75 % | 74,8 % | 97,7 % |
| `Qwen3.5-4B-TwSG-GRPO` (150 pasos) | 63,4 % / 65,2 % | 80,0 % | 41,00 % | 50,75 % | 0,396 | 89,5 % | 74,00 % | 74,0 % | 97,1 % |
| `Qwen3.5-4B-TwSG-GRPO` + Label-Aware Pixel-Mask Deferral (43,8 % diferido) | 63,6 % / 65,6 % | 80,0 % | 41,25 % | 50,75 % | 0,393 | 89,0 % | 74,00 % | 76,3 % | 45,8 % |

Nota sobre el deferral: segun la model card, en graficos numericos abiertos obtiene AUROC 0,646 con 87,6 % de precision aceptada al 50 % de deferral; en tablas visuales, AUROC 0,638 con 98,0 % al 50 %; en items de opcion multiple y verdadero/falso de FinChart-Bench el AUROC cae a 0,460.

## Requisitos de hardware

- El adaptador es un LoRA de 38,76 M parametros (0,2 GB en el repositorio) que se carga sobre el modelo base `unsloth/Qwen3.5-4B` en bf16; la VRAM total depende del peso completo del base, no solo del adaptador.
- El modelo base tiene 4B parametros; en bf16 se estima un consumo de inferencia en torno a 8-10 GB de VRAM (cifra estimada, no publicada en la model card).
- La model card recomienda cargar en bf16 (`load_in_4bit=False`, `load_in_16bit=True`, `fast_inference=False`) para preservar el comportamiento de las capas hibridas Gated DeltaNet; no se documentan anchos de cuantizacion.
- GPU consumer: no se especifican modelos; con la recomendacion de bf16 cabria esperar uso en GPU con al menos 12-16 GB de VRAM, pero no hay dato oficial.
- GPUs de centro de datos: no disponible en la informacion proporcionada.
- Opciones de despliegue: no se indican vLLM, llama.cpp, Ollama ni TGI; la model card solo especifica la carga en bf16.
- Latencia y throughput: no disponibles; se menciona que la tecnica de pixel-mask deferral anade una segunda pasada (~2x latencia).

## Comparativa con modelos similares

| Modelo | Tipo | FinChart estricto/relajado | Grounded G+A+ | IoU medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Qwen3.5-4B-TwSG-GRPO` | LoRA sobre Qwen3.5-4B | 63,4 % / 65,2 % | 41,00 % | 0,396 | Apache-2.0 | Hugging Face (repo `mundasuto/qwen3.5-4b-chart-grounding-rl`) |
| `unsloth/Qwen3.5-4B` (zero-shot) | Base vision-lenguaje 4B | 53,2 % / 54,6 % | 0,75 % | 0,050 | Apache-2.0 | Hugging Face |
| `qwen/qwen3.5-9b` (zero-shot) | Vision-lenguaje 9B | 66,0 % / 68,2 % | 1,25 % | 0,052 | No disponible | Hugging Face |
| `qwen/qwen4-35b-a3b` (zero-shot) | MoE ~35B vision-lenguaje | 78,8 % / 79,8 % | 28,75 % | 0,359 | No disponible | Hugging Face |
| `google/gemma-4-26b-a4b-it` (zero-shot) | MoE ~26B activando ~4B | 64,2 % / 64,8 % | 0,25 % | 0,042 | No disponible | Hugging Face |

El adaptador mejora la exactitud estricta de su base zero-shot en 10,2 puntos porcentuales y multiplica por ~55 el G+A+ del base (0,75 % -> 41,00 %), situandose en IoU medio por encima del MoE de 35B (0,396 frente a 0,359). Frente a `qwen3.5-9b` y `gemma-4-26b-a4b-it`, el adaptador empata o supera en exactitud FinChart y supera claramente en grounding. El MoE de 35B mantiene una ventaja de 15,4 puntos en exactitud FinChart estricta.

## Limitaciones y advertencias

- Disenado para revision humana en el bucle con cajas delimitadoras como evidencia, no para ejecucion desatendida. Su ConfErr es alto (97,1 % sin deferral, 45,8 % con deferral).
- En graficos densos reales (por ejemplo, slides de resultados trimestrales) un modelo de 4B rinde por debajo de un MoE de 35B: 63,4 % frente a 78,8 % en FinChart-Bench.
- La tecnica de pixel-mask deferral anade una segunda pasada (~2x latencia) y su AUROC cae a 0,460 en items de opcion multiple y verdadero/falso, donde el modelo puede acertar la misma letra por azar tras borrar la barra citada.
- Sesgos conocidos, idiomas soportados y cobertura multilingue: no disponibles en la informacion.
- Riesgo de alucinacion numerica en graficos muy densos, tal como se refleja en el ConfErr de la model card.
- No se documentan herramientas de tool calling ni soporte de agentes; no debe asumirse su disponibilidad.
- Licencia Apache-2.0 tanto en el adaptador como en el modelo base, por lo que el uso comercial esta permitido siempre que se respeten las condiciones de la licencia; no obstante, no hay garantias de exactitud para decisiones financieras criticas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de soporte y la madurez del pipeline de despliegue no estan contrastados.
- La fecha de publicacion (29 de diciembre de 2026) y los benchmarks proceden unicamente del autor del adaptador; no se ha encontrado replicacion independiente.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/mundasuto/qwen3.5-4b-chart-grounding-rl
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Model card (README) y pesos: dentro del propio repositorio del adaptador (`checkpoints/v2_stage2_twsg_grpo/adapter_model.safetensors`)
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
