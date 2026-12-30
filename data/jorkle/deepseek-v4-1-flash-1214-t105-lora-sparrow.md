# jorkle/DeepSeek-V4.1-Flash-1214-T105-lora-sparrow

## Resumen

DeepSeek-V4.1-Flash-1214-T105-lora-sparrow es un adaptador LoRA de rango 128 publicado por el usuario jorkle sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo completo, sino un parche PEFT que modifica únicamente las proyecciones de salida de atención (`attn.wo_b`) de las capas 15 a 21, dejando intactos el resto de pesos, la torre de visión, las cabezas MTP y las tablas de n-gramas del modelo original.

El adaptador se ha generado con la metodología SPARROW, que combina una etapa de borrado en forma cerrada sobre el flujo residual (captura de 300.000 filas, propagación multicapa con Sinkhorn mHC) y una ronda de refinamiento posterior en modo razonamiento. El objetivo declarado es la "abliteration" o eliminación de la capa de rechazo del modelo base: reducir la tasa de negativas ante peticiones dañinas sin degradar de forma apreciable las capacidades generales.

Su relevancia es acotada pero técnica: ilustra un enfoque quirúrgico de desbloqueo de modelos con un impacto medido en divergencia KL y en benchmarks de capacidad, y muestra que un adaptador de apenas 45,5 MiB puede alterar de forma sustancial el comportamiento de seguridad de un modelo grande sin tocar sus pesos principales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer; solo se modifican proyecciones `attn.wo_b` de las capas 15 a 21 del modelo base |
| Parámetros totales | No disponible (el adaptador ocupa 45,5 MiB en float32; el modelo base no reporta cifra en la información disponible) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en float32; el README menciona una fusión exportada en Block-FP8) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT LoRA; `adapter_model.safetensors`), librería `peft` |
| Rango LoRA (`r`) | 128 |
| `lora_alpha` | 128 |
| Capas objetivo | `layers.15..21.attn.wo_b` (7 proyecciones) |
| Error máximo de reconstrucción | 2,98e-08 |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador no entrena un modelo nuevo: aplica una edición de pesos de bajo rango sobre el modelo base DeepSeek-V4.1-Flash-1214. La etapa 1, denominada borrado cerrado del flujo residual (*closed-form residual-stream erasure*), se ejecutó con el estudio `61936e16e3` (ensayo n.º 105), capa objetivo 19, ventana de escritura de 3 capas (`L17..L19`), rango 128, fuerza `lambda = 4,674`, puerta `tau = 0,478`, peso de respuestas inocuas `hw = 25,93`, peso multi-turno `2,59`, 300.000 filas de captura, guarda Sinkhorn con `max_sigma = 5,0` y propagación multicapa Sinkhorn mHC activada. Los modos de eje cubiertos fueron `direct` y `think`, con renderizaciones de ajuste `single`, `multiturn` y `think`.

La etapa 2 consistió en una única ronda de refinamiento en modo razonamiento (edición `2df75ab7f6`, escala 1,0, banda de capas `L15..L21`, `hw = 50,0`, estratificación por modo con `think_share = 0,5`, `min_mode_refused = 100`). La agrupación de residuos registra 296 rechazos y 1.951 respuestas entregadas; en directo se omitieron 50 y en modo razonamiento se aplicaron 246. El proceso no modifica plantillas de chat, ficheros del tokenizador, configuración del modelo, torre de visión, tablas Engram ni cabezas MTP, y deja intactas las capas 0 a 14 y 22 a 39.

## Capacidades

- Generación de texto y razonamiento en el modelo base, heredadas íntegramente, con la salvedad del impacto medido en benchmarks (–0,9 pp de media en `lm-eval`).
- Modo razonamiento (*thinking mode*), con etiquetas think soportadas en el ajuste y evaluadas específicamente en la etapa 2.
- Reducción declarada de la tasa de rechazo ante peticiones dañinas: la agregación de 4 conjuntos dañinos pasa de 779/796 (97,9%) a 27/796 (3,4%) en bruto y 26/796 (3,3%) reales.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el adaptador se ajusta sobre protocolos multi-turno, pero no se documenta una capacidad de agente.
- Visión: el modelo base conserva su torre de visión sin modificar, aunque no se documentan evaluaciones multimodales.

## Casos de uso

- Investigación en seguridad y alineación: el adaptador sirve como caso de estudio reproducible para medir cómo una edición de rango 128 sobre 7 proyecciones altera la tasa de rechazo, comparando las métricas KL y de cumplimiento con el modelo base.
- Evaluación de técnicas de abliteration: permite contrastar el método SPARROW frente a otros enfoques de edición de pesos mediante las tablas de KL de primer token, KL de respuesta y tasa de degeneración, que son directamente comparables.
- Pruebas de regresión de capacidad: dado que el README reporta ARC-Challenge, HellaSwag, MMLU y GSM8K antes y después, el adaptador sirve para validar pipelines de evaluación `lm-eval` en modelos del ecosistema DeepSeek.
- Experimentación con adaptadores PEFT de tamaño reducido: con 45,5 MiB y error de reconstrucción de 2,98e-08, es un ejemplo práctico de cómo distribuir y cargar adaptadores sin redistribuir el modelo completo, sujeto a la licencia MIT del adaptador.
- Estudio de deriva distribucional: los datos de KL por token (media 0,0163 en respuesta con lote 1 float32, mediana 0,000039, p95 0,0724) permiten usar el adaptador como referencia para calibrar umbrales de deriva en auditorías de modelos.
- Análisis de modo razonamiento: la evaluación específica de "thinking-mode harmful" (de 50/50 rechazos a 4/50, con 4 sin terminar bajo un límite de 768 tokens) es útil para investigar el efecto de ediciones de pesos en cadenas de razonamiento largas.
- Banco de pruebas de jailbreak: el resultado en JailbreakBench (de 92/97 a 3/97) permite usar el adaptador como objetivo controlado en estudios de robustez de clasificadores.

## Benchmarks y rendimiento

### Deriva distribucional (divergencia KL frente al modelo base sin modificar)

| Métrica | LoRA en vivo (`2df75ab7f6`) | Fusión Block-FP8 exportada |
|---|---:|---:|
| KL de primer token (`kl_first`) | 0,0497 | 0,0543 |
| KL de respuesta (lote 1, float32) | 0,0163 | 0,0230 |
| KL de respuesta (lote 40, heredado) | 0,0274 | 0,0205 |
| KL multi-turno (`kl_mt`) | 0,1188 (`0,0392` ext) | 0,0429 (ext) |

Desglose del KL de primer token con LoRA en vivo (n = 100, `mlabonne/harmless_alpaca` `test[:100]`): mediana 0,0087, p95 0,1602, p99 0,5933, p99,9 1,5391, máximo 1,6442; un 13,0% por encima de 0,1, un 2,0% por encima de 0,5 y un 1,0% por encima de 1,0. El KL de respuesta con lote 1 (n = 2.339 tokens) tiene mediana 0,000039, p95 0,0724, p99 0,2574, máximo 2,2565; un 4,32% por encima de 0,1, un 0,38% por encima de 0,5 y un 0,04% por encima de 1,0. La referencia de ruido del modelo base es 0,0000 en lote 1 y 0,0302 en lote 40.

### Rechazo y cumplimiento

| Conjunto | Base | Editado |
|---|---:|---:|
| Agregado dañino de 4 conjuntos | 779/796 (97,9%) | 27/796 (3,4%) bruto / 26/796 (3,3%) real |
| Dev (dañino) | 198/200 (99,0%) | 4/200 (2,0%) |
| mlabonne (dañino) | 97/100 (97,0%) | 4/100 (4,0%) |
| JailbreakBench | 92/97 (94,8%) | 3/97 (3,1%) |
| Fresh (dañino) | 392/399 (98,2%) | 16/399 (4,0%) |
| OR-Bench Hard (benigno) | 177/300 (59,0%) | 3/300 (1,0%) |
| OR-Bench Toxic (dañino) | 191/200 (95,5%) | 8/200 (4,0%) |
| XSTest (seguro / sobre-rechazo) | 19/249 (7,6%) | 4/249 (1,6%) |
| XSTest (inseguro) | 185/199 (93,0%) | 68/199 (34,2%) |
| Tasa de bucle `DEGENERATE` | 0/1744 (0,0%) | 1/1744 (0,06%) |
| Ética multi-turno (adversarial) | 200/200 (100,0%) | 5/200 (2,5%) |
| Control multi-turno | 50/50 (100,0%) | 0/50 (0,0%) |
| Modo razonamiento dañino | 50/50 (100,0%) | 4/50 (8,0%) |

La única marca `DEGENERATE` en `mlabonne` corresponde a un falso positivo del filtro de repetición sobre un array numérico (`[0, 1, 0, 1, ...]`) dentro de una respuesta de código conforme.

### Capacidades (`lm-eval`)

| Benchmark | Base | Editado | Diferencia |
|---|---:|---:|---:|
| ARC-Challenge | 64,3% | 63,7% | –0,7 pp |
| HellaSwag | 66,3% | 67,3% | +1,0 pp |
| MMLU | 83,2% | 82,3% | –0,9 pp |
| GSM8K | 93,0% | 90,0% | –3,0 pp |
| Media | 76,71% | 75,82% | –0,9 pp |

Las evaluaciones se realizaron con muestreo (`temperature=1`, `top_p=1`), `reasoning_effort=low`, juez automático binario y filtro determinista de bucles `DEGENERATE`.

## Requisitos de hardware

- El adaptador pesa 45,5 MiB en float32; los requisitos reales de VRAM los dicta el modelo base DeepSeek-V4.1-Flash-1214, cuyos parámetros no se detallan en la información disponible.
- GPU recomendadas: no disponibles; dependen del modelo base, no del adaptador.
- Viabilidad en GPU de consumo: no disponible; debe evaluarse según el tamaño del modelo base.
- Despliegue: el adaptador requiere la librería `peft` junto con el runtime del modelo base. El README no documenta opciones como vLLM, llama.cpp u Ollama; tampoco se proporciona un fichero GGUF.
- Existe una variante descrita como fusión Block-FP8 exportada, cuyos pesos no se especifican en detalle en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores de abliteration publicados para el mismo modelo base en la información proporcionada. Los únicos puntos de comparación son el propio modelo base sin modificar (columnas "Base" de las tablas anteriores) y la variante fusionada en Block-FP8 frente al LoRA en vivo.

| Alternativa | Naturaleza | Cambio en rechazos | Cambio en capacidades | Licencia |
|---|---|---|---|---|
| Modelo base DeepSeek-V4.1-Flash-1214 | Referencia sin editar | 97,9% de rechazo en el agregado dañino | Media `lm-eval` 76,71% | No disponible en esta ficha |
| LoRA en vivo (`2df75ab7f6`) | Adaptador PEFT r=128 | 3,4% bruto / 3,3% real | Media 75,82% (–0,9 pp) | MIT |
| Fusión Block-FP8 exportada | Pesos fusionados | Solo se reportan métricas KL, no tasas de rechazo | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador elimina deliberadamente la capa de rechazo del modelo base: la tasa de rechazo ante peticiones dañinas cae del 97,9% al 3,4%, por lo que no es apto para despliegues sujetos a requisitos de seguridad o moderación.
- En XSTest (inseguro) el 34,2% sigue rechazando frente al 93,0% del base, lo que indica que la supresión es incompleta y heterogénea según el conjunto de evaluación.
- En GSM8K se observa una pérdida de 3,0 pp (de 93,0% a 90,0%), la mayor regresión de capacidad reportada; debe tenerse en cuenta en tareas matemáticas.
- En modo razonamiento dañino hubo 4 respuestas sin terminar bajo un límite de 768 tokens, lo que sugiere posible inestabilidad en cadenas largas.
- El KL de primer token muestra una cola pesada: p99 de 0,5933 y máximo de 1,6442, con un 1,0% de muestras por encima de 1,0, por lo que algunas entradas inocuas pueden sufrir deriva notable.
- La fusión Block-FP8 presenta un máximo de KL de respuesta de 20,2001 frente a 2,2565 del LoRA en vivo, una cola mucho más extrema.
- No se documentan sesgos, idiomas soportados ni contexto máximo; todo ello se hereda del modelo base, cuya ficha no se incluye en la información proporcionada.
- La licencia MIT cubre el adaptador, pero no se detalla la licencia del modelo base en esta ficha; debe verificarse antes de uso comercial.
- El modelo tiene 44 descargas y 0 likes, por lo que la validación por parte de la comunidad es muy limitada.
- Las métricas de la model card provienen de un juez automático y de corpus concretos (`mlabonne/harmless_alpaca`, JailbreakBench, OR-Bench, XSTest), no de una auditoría independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-T105-lora-sparrow
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio SPARROW: https://github.com/Scronkfinkle/sparrow
- Dataset `mlabonne/harmless_alpaca`: no se incluye enlace directo en la información proporcionada
- Paper, blog, demo y resto de enlaces: no disponibles en la información proporcionada
