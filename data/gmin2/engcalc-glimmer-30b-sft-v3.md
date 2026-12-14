# Gmin2/engcalc-glimmer-30b-sft-v3

## Resumen
engcalc-glimmer-30b-sft-v3 es un ajuste fino supervisado (SFT) mediante LoRA del modelo base meta-models/Muse-Glimmer-30B, un modelo multimodal de tipo image-text-to-text. Lo desarrolla el usuario Gmin2 en el contexto de la competicion White Circle Halo (pista ft-meta), utilizando la herramienta de entrenamiento Halo. Su proposito es resolver paquetes de calculo de ingenieria (estructural, civil, electrica y mecanica) contrastando los resultados contra una base de diseno declarada en el propio prompt, con el objetivo de obtener un trabajo mas cuidadoso a bajo esfuerzo de razonamiento.

El modelo no busca ser un asistente general, sino un solucionador especializado de problemas de calculo con respuesta exacta verificable. Para ello se entreno sobre 12.462 filas generadas por generadores sembrados y filtradas por un checker automatico que solo conservaba respuestas con todas las partes correctas. El resultado es un modelo que mejora la precision del base en esfuerzo bajo (0,964 frente a 0,945 en el conjunto principal de 1.000 items), a costa de generar mas tokens.

La relevancia actual radica en su enfoque: demuestra que un SFT selectivo y filtrado por verificador puede acercar el rendimiento en esfuerzo bajo al de esfuerzo alto del modelo base, aunque sin alcanzarlo plenamente (0,964 frente a 0,988). Se distribuye con licencia Apache 2.0 y pesos fusionados en bf16, ademas del adaptador LoRA original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); modelo base Muse-Glimmer-30B |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 33.792 tokens en el servicio recomendado; entrenamiento con max_length 17.408 |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 fusionado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado en la raiz; adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento
El modelo parte de Muse-Glimmer-30B, un transformer multimodal de entrada imagen-texto. Sobre el se aplico un ajuste LoRA con rango 64, alpha 128, aplicado a las capas de atencion y MLP, y posteriormente se fusionaron los pesos en bf16. El entrenamiento uso la herramienta Halo y se realizo en una sola epoca: 382 pasos de 32 filas, learning rate 1e-4 con decaimiento coseno, longitud maxima de 17.408 tokens y 9,8 horas en una unica GPU RTX PRO 6000 de 96 GB.

Los datos de entrenamiento (Gmin2/engcalc-sft-v3, 12.462 filas) se generaron con generadores sembrados que producen problemas con respuesta exacta, y un checker automatico valido cada entregable. Solo se conservaron las respuestas del modelo base con todas las partes correctas. Para los paquetes dificiles y expertos se mantuvo una respuesta de alto esfuerzo cuando era correcta (3.811 filas, de hasta 12.000 tokens, salvo 230 filas de hasta 16.000 cuando no habia respuesta mas corta correcta). Todas las filas de ingenieria se etiquetaron como esfuerzo bajo. Se anadieron 600 filas de oasst2 y 198 de gsm8k para preservar chat general y matematicas.

## Capacidades
- Resolucion de paquetes de calculo de ingenieria estructural, civil, electrica y mecanica contra una base de diseno dada en el prompt.
- Razonamiento con esfuerzo configurable (reasoning effort), optimizado para bajo esfuerzo.
- Generacion de texto y capacidad multimodal de entrada imagen-texto heredada del modelo base.
- Soporte de tool calling y function calling (parsers `muse_glimmer` en vLLM); BFCL no fue evaluado.
- Capacidades de chat general y matematicas basicas preservadas mediante datos auxiliares (oasst2, gsm8k).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modo thinking explicito mas alla del template de esfuerzo de razonamiento, ni audio.

## Casos de uso
- Verificacion de calculos estructurales: el modelo contrasta memorias de calculo (vigas, pilares, cimentaciones) contra las clausulas y tablas de la normativa incluidas en el prompt, senalando discrepancias parte por parte.
- Revision de calculo de instalaciones electricas: comprobacion de dimensionado de conductores, caidas de tension y coordinacion de protecciones a partir de la base de diseno aportada.
- Calculo mecanico de componentes: validacion de solicitaciones, tensiones admisibles y coeficientes de seguridad en paquetes de diseno mecanico.
- Calculo hidraulico y de obra civil: verificacion de vertederos, drenajes y estructuras hidraulicas frente a la base normativa del proyecto.
- Auditoria de entregables de ingenieria: uso como segunda revision automatica en flujos donde se dispone de respuesta exacta y se quiere detectar errores antes de la firma del ingeniero responsable.
- Asistencia en formacion y docencia tecnica: resolucion guiada de problemas de calculo con justificacion del procedimiento, util para practicas donde se evalua el desarrollo y no solo el resultado.
- Integracion en pipelines de validacion: mediante tool calling y despliegue en vLLM, puede insertarse en flujos automatizados que reciben paquetes de calculo y devuelven una comprobacion estructurada.

## Benchmarks y rendimiento

Evaluacion principal, 1.000 items (12 tareas), precision de todas las partes, media ± desviacion estandar sobre semillas 0-2:

| Slice | n | base low | sft-v3 low | base high |
|---|---|---|---|---|
| all | 1000 | 0,945 ± 0,005 (1707 tok) | 0,964 ± 0,009 (2217 tok) | 0,988 (8131 tok) |
| hard+expert | 400 | 0,901 ± 0,008 (2396 tok) | 0,944 ± 0,016 (3633 tok) | 0,980 (11195 tok) |
| expert | 100 | 0,820 ± 0,020 (3155 tok) | 0,913 ± 0,025 (6853 tok) | 0,953 (14675 tok) |
| building hard+expert | 200 | 0,867 ± 0,015 (2799 tok) | 0,937 ± 0,035 (5268 tok) | 0,970 (12684 tok) |

Conjunto estructural, 700 items (7 tareas), semilla 0:

| Slice | n | base low | sft-v3 low | base high |
|---|---|---|---|---|
| all | 700 | 0,839 (2344 tok) | 0,899 (3390 tok) | 0,940 (8425 tok) |
| hard+expert | 350 | 0,734 (3290 tok) | 0,843 (5266 tok) | 0,923 (12681 tok) |

Conjunto de cuatro disciplinas, 1.700 items (17 tareas), semilla 0 (base high sobre 680 items):

| Slice | n | base low | sft-v3 low | base high (680 items) |
|---|---|---|---|---|
| all | 1700 | 0,831 (2207 tok) | 0,869 (3838 tok) | 0,919 (10686 tok) |
| hard+expert | 850 | 0,776 (2818 tok) | 0,832 (5485 tok) | 0,891 (13748 tok) |

Paquetes nunca vistos en entrenamiento, 1.300 items (13 tareas), semilla 0 (base high sobre 520 items):

| Slice | n | base low | sft-v3 low | base high (520 items) |
|---|---|---|---|---|
| all | 1300 | 0,885 (2105 tok) | 0,924 (5234 tok) | 0,965 (10552 tok) |
| hard+expert | 650 | 0,800 (2933 tok) | 0,878 (7989 tok) | 0,946 (14640 tok) |

Comprobaciones externas, esfuerzo bajo, semilla 0:

| Conjunto | n | base | sft-v3 |
|---|---|---|---|
| EngiBench niveles 1-2 (respuesta numerica unica) | 711 | 0,796 | 0,792 |
| GSM8K (primeros 250) | 250 | 0,984 | 0,972 |
| MMLU-Pro (estratificado) | 300 | 0,810 | 0,800 |
| IFEval (primeros 200, prompt estricto) | 200 | 0,860 | 0,875 |

Ninguna de estas cuatro variaciones supera aproximadamente 1,5 errores estandar. Tool use (BFCL) no se evaluo. Todas las ejecuciones: temperatura 0,6, top-p 0,95, maximo 32.768 tokens, vLLM 0.32.0 y template de esfuerzo de razonamiento de Glimmer.

## Requisitos de hardware
- El repo ocupa 60,3 GB, coherente con pesos bf16 fusionados; el tamano exacto de parametros no esta verificado y no debe inferirse de ese dato.
- GPU de referencia del autor: una RTX PRO 6000 de 96 GB para entrenamiento; el servicio recomendado usa `--gpu-memory-utilization 0.92` con `--max-model-len 33792`.
- Despliegue recomendado: imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0` con vLLM 0.32.0 y el fork que aporta el template `muse-glimmer-reasoning-effort.jinja` y el parser `muse_glimmer`.
- Opciones alternativas (llama.cpp, Ollama, TGI): no disponibles en la informacion proporcionada; no se publican pesos GGUF.
- VRAM estimada para cuantizaciones inferiores: no disponible.
- Latencia y throughput: no disponibles; el autor solo reporta volumen de tokens de salida (2217 frente a 1707 en el conjunto principal).
- Ajuste en GPU de consumo: no confirmado; por el tamano del repo y el contexto de servicio, no es viable en GPUs de consumo habituales sin cuantizacion, que no se distribuye.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eval principal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| engcalc-glimmer-30b-sft-v3 (este) | no disponible | hasta 33.792 tok en servicio | 0,964 en esfuerzo bajo | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | no disponible | no disponible | 0,945 en esfuerzo bajo; 0,988 en esfuerzo alto | no disponible | Hugging Face (meta-models) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base, que aparece en todas las tablas de evaluacion. No se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias
- Modelo de proposito unico: comprueba calculos contra la base que se le entrega; no es una herramienta de cumplimiento normativo ni sustituye a un ingeniero titulado.
- El esfuerzo bajo aun queda por debajo del base en esfuerzo alto: 0,964 frente a 0,988 en la evaluacion principal y 0,937 frente a 0,970 en building hard+expert, el umbral fijado por el autor.
- Genera mas tokens que el base en esfuerzo bajo: 2217 frente a 1707 en la evaluacion principal y 3633 frente a 2396 en hard+expert, lo que incrementa el coste.
- Algunas tareas empeoran respecto al base en esfuerzo bajo: shaft (0,991 a 0,969), manning (0,987 a 0,973) y column (0,973 a 0,964) sobre 3 semillas; footing (0,89 a 0,86), spillway (0,90 a 0,86), wind cladding (1,00 a 0,97), refrigeration (0,99 a 0,96) y ground grid (0,91 a 0,89) en una semilla.
- El apuntalamiento con tablestacas no esta resuelto: 0,14 en el base y 0,17 tras el entrenamiento.
- Dos reruns afectan a las cifras: 37 items de sft-v3 (31 de apuntalamiento) alcanzaron el limite de 110 minutos y se repitieron con limite mayor (contados como fallo dan 0,864); 25 items expertos de revestimiento de viento del base se repitieron con redaccion clara y pasaron de 9 a 25 aciertos, moviendo el base de 0,822 a 0,831.
- La columna base high de los conjuntos de 1.700 y 1.300 items no cubre el mismo conjunto de items, por lo que no es estrictamente comparable.
- Tool use (BFCL) no evaluado; el soporte de tool calling existe en el servicio pero carece de validacion publicada.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en clausulas o tablas normativas no incluidas en el prompt: el modelo depende de la base de diseno aportada, por lo que cualquier omision puede producir comprobaciones incorrectas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Gmin2/engcalc-glimmer-30b-sft-v3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/Gmin2/engcalc-sft-v3
- Dataset de evaluacion: https://huggingface.co/datasets/Gmin2/engcalc-eval
- Codigo, generadores, checker y evaluacion: https://github.com/Gmin2/halo/tree/ft-meta/engcalc
- Herramienta Halo: https://github.com/whitecircle/halo
- Writeup: https://huggingface.co/spaces/Gmin2/engcalc-writeup
