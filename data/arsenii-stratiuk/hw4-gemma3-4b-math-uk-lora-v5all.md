# arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v5all

## Resumen

`arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v5all` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-3-4b-it`, orientado a la resolucion de problemas matematicos escolares de quinto grado en ucraniano. Lo desarrolla arsenii-stratiuk en el contexto de la competicion Kaggle "UCU AI 2026 HW4", donde la metrica es la exactitud por coincidencia exacta en formato canonico.

El adaptador se entrena exclusivamente con el `train.csv` de la competicion (1526 filas, 1556 ejemplos de entrenamiento) mediante rejection sampling sobre soluciones generadas por el propio modelo base, combinando program-of-thought (codigo Python, 1012 ejemplos) y chain-of-thought (544 ejemplos). La version v5 incorpora racionalizacion estilo STaR para filas sin solucion correcta previa. El repo ocupa 0,2 GB y solo contiene los pesos del adaptador, no el modelo completo.

Su relevancia radica en mostrar una receta reproducible de ajuste fino eficiente (LoRA r=16 con Unsloth) que alcanza 0,98220 en el leaderboard publico de la competicion, con un pipeline de inferencia que ejecuta el codigo Python generado y aplica self-consistency en las habilidades mas debiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 3 4B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=16 sobre modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud maxima de entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (entrenado en fp16; cuantizaciones del base no especificadas) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only de 4B de parametros. El LoRA usa rango 16, alpha 16, dropout 0, y se aplica a las proyecciones de atencion y MLP del modelo de lenguaje. El entrenamiento se realizo con Unsloth, 2 epochs, learning rate 2e-4, batch por dispositivo 4 con acumulacion de gradiente 4, longitud maxima 1024, precision fp16 y semilla 3407. La perdida final de entrenamiento fue 0,129.

Los datos provienen unicamente del `train.csv` de la competicion: 1526 filas, de las cuales 1524 tienen al menos una solucion verificada como correcta, generando 1556 ejemplos. Cada ejemplo es una solucion del propio modelo base que alcanzo la respuesta gold (rejection sampling), en formato de codigo Python (program of thought, 1012 ejemplos) o cadena de pensamiento (544 ejemplos), eligiendo el metodo por habilidad segun las tasas de exito en train. Las habilidades debiles usan ademas soluciones generadas con la columna `hints` del `train.csv` en el prompt de generacion. La novedad de v5 es la racionalizacion estilo STaR: para filas sin solucion correcta se genera con hint y respuesta gold en el prompt (solo en generacion), filtrando por correccion, sin mencionar la respuesta dada y sin literales gold hardcodeados en el codigo, hasta 3 muestras por fila. Esto anade los primeros ejemplos de la formulacion F-REDUCE (mayor numero por el que se puede reducir una fraccion, GCD). Ni los hints ni las respuestas gold aparecen en el prompt de entrenamiento ni en inferencia. No se usan datos externos ni pseudo-etiquetas sobre test.

## Capacidades

- Generacion de texto y razonamiento matematico en ucraniano para problemas de palabras de quinto grado.
- Resolucion mediante program-of-thought (generacion de codigo Python que se ejecuta con un pequeno executor para imprimir la respuesta final).
- Resolucion mediante chain-of-thought en lenguaje natural.
- Self-consistency en 6 habilidades debiles (F-REDUCE, N-DIVREM, N-ROUND, U-MASS, P-PCT, D-MUL10): greedy mas 4 muestras a T=0,7 con voto por pluralidad y desempate hacia greedy.
- Formato de respuesta canonico exigido por la competicion.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Evaluacion academica de tecnicas de ajuste fino eficiente: el adaptador sirve como referencia reproducible de una receta LoRA con rejection sampling y STaR sobre un modelo de 4B, util para investigadores que quieran replicar el pipeline en otros dominios.
- Tutoria matematica en ucraniano para nivel escolar: el modelo puede resolver problemas de palabras de quinto grado y devolver la respuesta en formato canonico, adecuado para un asistente educativo de refuerzo.
- Generacion de codigo Python para calculo aritmetico: al producir programas de thought que se ejecutan, puede integrarse en pipelines donde la verificabilidad del calculo sea critica.
- Competiciones Kaggle y benchmarks de razonamiento matematico: el adaptador y su pipeline de votacion son directamente reutilizables como votante en ensembles (el autor reporta 0,99344 con voto agrupado y 0,99438 con un stacker de gradient boosting sobre v3, v5 y v6).
- Investigacion sobre self-consistency y racionalizacion STaR: los datos de validacion del gemelo de train-part (447/458 con voto, 442/458 greedy) permiten estudiar el impacto de cada tecnica.
- Prototipado de asistentes multilingues de bajo coste: al ser un LoRA de 0,2 GB sobre un base de 4B, puede desplegarse en hardware modesto para tareas acotadas de matematicas en ucraniano.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Validacion (gemelo train-part, voto) | 447/458 = 0,9760 |
| Validacion (gemelo train-part, greedy) | 442/458 = 0,9651 |
| Validacion (receta v3 previa, voto) | 445/458 |
| Leaderboard publico (este adaptador, test) | 0,98220 |
| Leaderboard publico (v3all) | 0,96816 |
| Validacion (gemelo, voto en todas las habilidades) | 450/458 = 0,9825 |
| Leaderboard publico (gemelo, voto en todas) | 0,98314 |
| Ensemble v3+v5+v6 (voto plano) | 0,99344 |
| Ensemble v3+v5+v6 (stacker GBM) | 0,99438 |

Nota: el adaptador se entreno con todas las filas de train, por lo que no tiene score held-out propio; los datos de validacion corresponden a un gemelo entrenado solo con la parte de train, sin usar ids de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador pesa 0,2 GB y se suma al modelo base de 4B (en fp16, aproximadamente 8 GB; en cuantizacion de 4 bits, aproximadamente 3-4 GB, estimacion no confirmada por el autor).
- GPU recomendadas: no especificadas; por tamano del base (4B) es viable en GPUs consumer de gama alta (RTX 4090, RTX 3090) y en A100/H100 para mayor throughput.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 8 GB o mas en fp16 o 4-6 GB en cuantizacion, aunque no hay dato confirmado.
- Opciones de despliegue: el adaptador es PEFT/LoRA y se carga sobre `google/gemma-3-4b-it`; el autor uso Unsloth para entrenamiento. No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw4-gemma3-4b-math-uk-lora-v5all | LoRA r=16 sobre base 4B | 1024 (entrenamiento) | 0,98220 leaderboard publico | gemma | Hugging Face (adaptador) |
| hw4-gemma3-4b-math-uk-lora-v6all | LoRA sobre base 4B | no disponible | usado como votante en ensemble (0,99344-0,99438) | gemma | Hugging Face (adaptador) |
| hw4-gemma3-4b-math-uk-lora-v3all | LoRA sobre base 4B | no disponible | 0,96816 leaderboard publico | gemma | Hugging Face (adaptador) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entreno con todas las filas de train, por lo que no existe una evaluacion held-out propia; los scores de validacion provienen de un gemelo entrenado solo con la parte de train.
- Errores residuales en validacion del gemelo: N-ROUND 3, y uno en cada una de U-MASS, U-LEN, EQ-ADD-SUB, F-REDUCE, MOTION, F-MIXED, EQ-MUL y N-DIVREM.
- Dominio muy acotado: problemas de palabras de quinto grado en ucraniano; no se garantiza generalizacion a otros niveles, dominios o idiomas.
- Dependencia del modelo base `google/gemma-3-4b-it` y de su licencia Gemma; el uso comercial esta sujeto a los terminos de Gemma.
- El pipeline de inferencia requiere ejecutar codigo Python generado por el modelo con un executor; implica riesgos de seguridad si no se aísla adecuadamente.
- El self-consistency solo se aplica a 6 habilidades debiles; en el resto se usa greedy, lo que puede infravalorar el rendimiento potencial.
- Riesgo de alucinacion en problemas fuera de distribucion o con formulaciones no vistas en train; la racionalizacion STaR puede introducir sesgos hacia las respuestas gold vistas durante la generacion.
- Longitud maxima de entrenamiento de 1024 tokens; problemas mas largos pueden truncarse.
- Repo de 0,2 GB: solo contiene el adaptador, no el modelo base; es necesario descargar el base por separado.

## Enlaces

- Hugging Face: https://huggingface.co/arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v5all
- Version siguiente (v6all): https://huggingface.co/arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v6all
- Codigo (pipeline, split ids, ledger, submissions): https://github.com/ArseniiStratiuk/ukrainian-math-slm-hw4
- Informe: https://arseniistratiuk.github.io/ukrainian-math-slm-hw4/
