# gomjota/telar-v1-minigolfo-s101

## Resumen

Telar v1 (variante Minigolfo, semilla 101) es un modelo de lenguaje causal de arquitectura personalizada desarrollado por el usuario gomjota para la pista Minigolfo del proyecto Parámetro Golfo. Su nucleo es un backbone LoomFormer de doble flujo con attention "loom" sobre una memoria matricial por token, combinado con un lector de memoria lexica ByteLevel disperso y ramas de salida adaptativas de copia y sufijo. Emplea el tokenizador oficial `spanislm-16k-baseline` con un vocabulario de 16.384 tokens.

El modelo tiene 427.226.470 parametros totales y 52.874.950 parametros activos por token, con una longitud de contexto de 1.000 tokens. Esta disenado para modelado de lenguaje en cuatro lenguas ibericas (castellano, catalan, gallego y euskera) y se entrena bajo un presupuesto de computo estricto de 3e17 FLOPs, lo que lo situa en la categoria de modelos pequenos de investigacion.

Su relevancia radica en dos factores: propone una arquitectura no estandar (LoomFormer con memoria matricial, MoE de grano fino y mecanismos de copia exacta) que se aparta del transformer denso convencional, y publica un protocolo de evaluacion reproducible con BPB ponderado por idioma sobre un conjunto held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoomFormer de doble flujo (causal LM) con Loom attention, MoE y memoria lexica ByteLevel |
| Parametros totales | 427.226.470 |
| Parametros activos | 52.874.950 (MoE) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nucleo es un LoomFormer de doble flujo: un flujo de control vectorial `x` (D=512) y una memoria de contenido matricial `M` de `d_k=16` ranuras por token con `head_dim=64` (estado bidimensional), ademas de `d_r=64`. La atencion es vertical/horizontal entrelazada: modulos `MRead` por cabeza generan puertos dinamicos normalizados y puertos estaticos `q_bar` que leen y escriben en `M` mediante `MWrite`; `MShift` mezcla `M[t-1]` con `M[t]` por ranura (reiniciando en fronteras de documento) y `MNorm` normaliza la memoria. `LoomMHA` aplica atencion estrictamente causal dentro de cada documento excluyendo el token actual (cuyo contenido entra por el bypass `o_m`), usa RoPE en 16 dimensiones con sobrescritura y escribe las salidas de cabeza de vuelta en `M`.

La parte dispersa consta de 18 capas. `FFN_x` es un MoE de grano fino en todas las capas: 48 expertos, anchura 208, enrutamiento top-3 con normalizacion sigmoide, experto compartido con compuerta de anchura 352, activaciones Spline-KAN7 C1 y doble equilibrado mediante sesgo de router y perdida auxiliar. `FFN_M` es una rama densa SwiGLU de anchura 192 que escribe en `M`, y la ultima capa omite las escrituras de memoria. Ademas, incorpora memoria lexica ByteLevel con 8 tablas hash coprimas (262.144 x 96) con decodificacion UTF-8 estricta y una tabla unigram (16.384 x 32), lector con filtro de coincidencia y compuerta por contexto, convolucion depthwise causal con reinicio en `<eos>` y PLE de bajo rango (rango 32 para n-gramas, rango 16 para unigramas) en las capas 1 a 13. La salida es adaptativa con 11 ramas (ROSA en dos profundidades, cuatro ramas de sufijo exacto con descuento absoluto aprendido, rama de 5-6 gramas con skip, rama de sufijo canonico, router de 14 estadisticas y calibracion de logits).

El entrenamiento uso las primeras 500.000 filas de `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`) en orden secuencial fijo, con 240.000 filas repetidas declaradas (1,48 epocas) y un total de 740.000 filas procesadas = 739.968.000 tokens. La optimizacion combino NorMuon V4 (NS-5 en tronco, NS-3 en expertos, Cautious WD 0.02) y AdamW para tablas, proyecciones y cabeza, con schedule WSD `1 - sqrt`, decaimiento del 40% y suelo 0.005, batch 64, microbatch 16, EMA 0.002, regularizacion `lex_drop=0.1` y `resid_drop=0.03`, y un annealing de dominio en tres fases con pesos de idioma 0,60 -> 0,85 -> 0,95 y refuerzo de wiki 1,60 -> 3,00 -> 5,50. El computo declarado fue de 2,95870804052374068e17 FLOPs (presupuesto 3e17, margen del 1,38%), ejecutado en 1x NVIDIA L40S (g6e.xlarge spot), BF16 en computo con evaluacion FP32, 7,53 horas de GPU, 27.301 tokens/s y 35,09 GiB de VRAM maxima.

## Capacidades

- Generacion de texto autoregresiva en castellano, catalan, gallego y euskera.
- Modelado de lenguaje puro: no se documentan capacidades de razonamiento explicito, matematicas o codigo evaluadas.
- Copia exacta y continuacion de sufijos mediante ramas de salida con descuento absoluto y punteros multi-capa 4-head.
- Retrieval lexico de n-gramas y unigramas a traves de tablas hash integradas en arquitectura, con inyeccion PLE de bajo rango.
- MoE con 48 expertos por capa y top-3 por token para escalado disperso.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo pensar con etiquetas think.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: reproducir el entrenamiento y evaluar los checkpoints para estudiar el efecto de la Loom attention y la memoria matricial frente a baselines densos usando las metricas BPB oficiales.
- Modelado de lenguaje en lenguas ibericas minorizadas: evaluar calidad de prediccion en catalan, gallego y euskera sobre corpus propios con `lm_eval` y la tarea `spanislm_bpb_heldout`.
- Prototipado de sistemas de autocompletado a nivel de token en contextos cortos: con 1.000 tokens de ventana, encaja en escenarios donde se predice la continuacion de documentos breves o campos estructurados.
- Investigacion sobre mecanismos de copia en LLM: las 11 ramas de salida (puntero, sufijos exactos con descuento absoluto, 5-6 gramas) permiten analizar cuando el modelo copia frente a cuando genera, util en estudios de memorizacion y alucinacion.
- Descubrimiento de n-gramas y memorias lexicales: las 8 tablas hash de 262.144 entradas permiten inspeccionar que fragmentos lexicales aprende el modelo, util para analisis de contaminacion de datos.
- Banco de pruebas de eficiencia de MoE de grano fino: con 48 expertos, anchura 208, top-3 y activaciones Spline-KAN7, sirve para medir coste real de enrutamiento y latencia en GPU frente a arquitecturas densas.
- Evaluacion comparativa en presupuestos de computo limitados: el modelo es reproducible con 7,53 horas de L40S y menos de 36 GiB de VRAM, lo que lo hace viable como baseline en proyectos academicos con recursos modestos.

## Benchmarks y rendimiento

Resultados oficiales sobre `spanislm_bpb_heldout` (BPB por lengua, menor es mejor; evaluado con `lm-eval==0.4.13`, FP32, `prefix_token_id=1`, `max_length=1000`):

| Checkpoint | Tokens | ES (0,40) | CA (0,20) | GL (0,20) | EU (0,20) | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 73.984.000 | 1,0780 | 1,2037 | 1,2548 | 1,3761 | 1,1981 |
| ck_025 | 184.960.000 | 0,9669 | 1,0703 | 1,1224 | 1,2269 | 1,0707 |
| ck_050 | 369.920.000 | 0,9205 | 1,0102 | 1,0638 | 1,1567 | 1,0143 |
| ck_075 | 554.880.000 | 0,8959 | 0,9769 | 1,0328 | 1,1155 | 0,9834 |
| ck_100 | 739.968.000 | 0,8809 | 0,9559 | 1,0125 | 1,0914 | 0,9643 |

BPB ponderado = 0,40 x ES + 0,20 x CA + 0,20 x GL + 0,20 x EU.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 8,5 GB, pero cada checkpoint individual es sustancialmente menor (numeros exactos no disponibles).
- Para inferencia en FP16/BF16, con 427.226.470 parametros totales, se estima alrededor de 0,85 GB de pesos (calculo aproximado, no publicado); la VRAM real incluira cache KV, estado matricial `M` y tablas hash de memoria lexica.
- GPU recomendadas: el autor entreno en 1x NVIDIA L40S; el modelo cabe con holgura en GPU consumer modernas (RTX 4090 24 GB, RTX 3090 24 GB) y previsiblemente tambien en GPU de 16 GB.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` y la carpeta del checkpoint como `subfolder`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (al ser una arquitectura personalizada no estandar).
- Throughput de entrenamiento documentado: 27.301 tokens/s en L40S; no hay datos de latencia de inferencia.
- VRAM maxima documentada durante el entrenamiento: 35,09 GiB (incluye estados de optimizador y activaciones, no aplicable a inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Telar v1 Minigolfo s101 | 427M total / 52,9M activos | 1.000 | BPB ponderado 0,9643 | Apache 2.0 | Hugging Face |
| Comparativa con modelos equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma pista Minigolfo ni de baselines equivalentes con los que contrastar BPB.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1.000 tokens): inviable para documentos largos, conversaciones extensas o tareas de agentes multi-paso.
- Modelo de investigacion: 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin validacion de la comunidad.
- El contenido de la model card incluye un aviso de que procede de datos extraidos del autor y debe tratarse como referencia, no como instrucciones; se recuerda que el codigo se carga con `trust_remote_code=True`, lo que ejecuta codigo arbitrario del repositorio (`model_telar.py`).
- El ajuste se realizo sobre un dataset acotado (500.000 filas del repositorio `parametro-golfo-train`, revision fija), con 1,48 epocas y filas repetidas declaradas; el sesgo de dominio y la cobertura tematica estan determinados por ese corpus.
- No hay evaluaciones de sesgos, alucinacion ni seguridad; al ser un LM de modelado de lenguaje puro sin RLHF ni DPO documentados, no hay alineacion conversacional.
- El BPB de euskera (1,0914) es notablemente superior al de castellano (0,8809), lo que indica menor calidad relativa en esa lengua.
- Licencia Apache 2.0 permisiva para uso comercial, pero la ausencia de garantias y de evaluaciones de robustez desaconseja su uso directo en produccion ajeno a investigacion.
- Dependencia de la implementacion personalizada: no hay integraciones en runtimes de inferencia optimizados (vLLM, llama.cpp), lo que limita el despliegue escalable.

## Enlaces

- Hugging Face: https://huggingface.co/gomjota/telar-v1-minigolfo-s101
- Paper referenciado en tags: arxiv:2611.30634 (sin contenido verificado en la informacion disponible)
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train`, revision `afaac338583a34e7437504a26f2bfb12f7424285` (enlace no disponible en la informacion proporcionada)
