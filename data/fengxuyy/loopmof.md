# fengxuyy/LoopMOF

## Resumen

LoopMOF es un modelo generativo de difusion disenado para la generacion de estructuras cristalinas de redes metal-organicas (MOF, metal-organic frameworks) a nivel atomico. Lo desarrollan Fengxu Yang y Jack D. Evans, y se publica bajo licencia MIT junto con un articulo en arXiv (2612.06822). El modelo aborda un problema especifico de la ciencia de materiales computacional: proponer estructuras cristalinas tridimensionales completas (composicion, celda unidad y posiciones atomicas con grafo de enlaces) de forma automatica, en lugar de limitarse a predecir propiedades sobre estructuras ya conocidas.

La generacion se organiza en dos etapas encadenadas. La etapa 1 es un transformer causal de 3,9 millones de parametros que escribe la composicion quimica y la celda unidad. La etapa 2 es un modelo de difusion con mecanismo de bucle (looped diffusion) de 189 millones de parametros que coloca los atomos dentro de esa celda junto con un grafo de enlaces explicito. El modelo se publica en dos variantes: base (entrenada desde cero sobre QMOF) y finetuned (ajustada para mejorar la realizabilidad y la estabilidad quimica).

Es relevante porque demuestra que un modelo de difusion de tamano moderado (189 M de parametros en su componente principal) puede generar MOFs validos en una fraccion alta de los casos, y porque separa explicitamente la generacion de la topologia cristalina de la colocacion atomica, lo que facilita el control y la evaluacion por etapas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida en dos etapas: transformer causal (etapa 1) + modelo de difusion con bucle (etapa 2) |
| Parametros totales | 192,9 M (3,9 M etapa 1 + 189 M etapa 2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio cientifico, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

LoopMOF es un modelo generativo de dominio especifico, no un modelo de lenguaje. La etapa 1 es un transformer causal de 3,9 M de parametros que genera la composicion quimica y los parametros de la celda unidad de forma autorregresiva. La etapa 2 es un modelo de difusion de 189 M de parametros con un mecanismo de "bucle" (looped diffusion) que, condicionado por la salida de la etapa 1, difunde las posiciones atomicas dentro de la celda y produce ademas un grafo de enlaces explicito entre atomos.

El entrenamiento se realiza sobre estructuras del conjunto QMOF (licencia CC BY 4.0). Se publican dos variantes: `loopmof-base`, entrenada desde cero sobre QMOF, y `loopmof-finetuned`, ajustada para mejorar la realizabilidad (realisability) de las estructuras generadas y la estabilidad y quimica de las mismas. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable es la difusion con bucle aplicada a la colocacion atomica condicionada por una celda unidad generada previamente, lo que permite generar estructuras de todos los tamanos, incluidas las de mas de 150 atomos, con tasas de validez superiores a las de la variante base.

## Capacidades

- Generacion de estructuras cristalinas de MOF completas: composicion, celda unidad, posiciones atomicas y grafo de enlaces.
- Generacion condicionada en dos etapas: la etapa 1 produce la celda y la etapa 2 coloca los atomos dentro de ella.
- Generacion de estructuras de gran tamano (mas de 150 atomos) con tasas de validez medidas.
- Produccion de grafo de enlaces explicito entre atomos, util para analisis topologico posterior.
- Exportacion de estructuras a ficheros CIF mediante el script `write_cifs.py`.
- Ejecucion de la etapa 1 en CPU y de la etapa 2 en una unica GPU.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido habitual.

## Casos de uso

- Descubrimiento de nuevos MOFs: el modelo genera candidatos estructurales completos que despues se relajan y se evaluan con criterios de estabilidad y quimica, lo que permite ampliar el espacio de estructuras explorado mas alla de las bases de datos existentes.
- Cribado virtual previo a sintesis: al generar estructuras validas con grafo de enlaces, se pueden filtrar candidatos por topologia, porosidad o composicion antes de costosos calculos DFT o experimentos de laboratorio.
- Generacion de estructuras de gran celda: la variante finetuned mantiene un 65,5% de validez en estructuras de mas de 150 atomos, lo que la hace adecuada para MOFs con celdas grandes donde otros generadores fallan.
- Aumento de datos para entrenamiento: las estructuras generadas y validadas pueden servir como datos sinteticos para entrenar modelos predictivos de propiedades de MOFs.
- Estudio de la relacion composicion-estructura: la separacion en dos etapas permite fijar la composicion o la celda en la etapa 1 y muestrear distintas colocaciones atomicas en la etapa 2, util para analizar variabilidad estructural.
- Integracion en pipelines de materiales: los scripts de muestreo, relajacion, evaluacion y escritura de CIF permiten encadenar el modelo con herramientas de simulacion atomistica existentes.

## Benchmarks y rendimiento

Los resultados publicados en la model card miden la proporcion de estructuras generadas que superan cada prueba, segun la figura de validez del articulo:

| Modelo | Valida tal cual | Valida tras relajacion | Validez estricta | Plausible |
|---|---:|---:|---:|---:|
| **Todos los tamanos** | | | | |
| LoopMOF-base | 61,9% | 61,0% | 41,6% | 31,0% |
| LoopMOF-finetuned | 73,8% | 73,7% | 50,6% | 37,7% |
| **Mas de 150 atomos** | | | | |
| LoopMOF-base | 46,4% | 44,9% | 31,1% | 15,9% |
| LoopMOF-finetuned | 65,5% | 65,0% | 47,9% | 23,1% |

No se han publicado en la informacion disponible resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K, etc.), ya que el modelo no es de lenguaje.

## Requisitos de hardware

- Etapa 1 (3,9 M de parametros): puede ejecutarse en CPU, segun la model card.
- Etapa 2 (189 M de parametros): requiere una unica GPU. No se especifica VRAM concreta; por el tamano del modelo, es previsible que quepa en GPU de consumo, pero no hay dato confirmado en la informacion disponible.
- GPU recomendadas: no disponible. La model card solo indica "one GPU" para la etapa 2.
- Opciones de despliegue: scripts de Python del repositorio de GitHub (`sample_stage1.py`, `sample_stage2.py`, `write_cifs.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. LoopMOF pertenece a la categoria de generadores de estructuras cristalinas de MOF, pero la ficha no incluye resultados de otros modelos de esa categoria para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LoopMOF (etapa 1 + etapa 2) | 3,9 M + 189 M | no disponible | MIT | Hugging Face + GitHub |
| Alternativas de generacion de MOF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni usarse como tal; sus capacidades se limitan a la generacion de estructuras cristalinas.
- Tasa de validez estricta del 50,6% en la variante finetuned (todos los tamanos) y del 47,9% en estructuras de mas de 150 atomos: una fraccion significativa de las estructuras generadas no supera los criterios estrictos de validez.
- La proporcion de estructuras "plausibles" es del 37,7% en la variante finetuned, lo que implica que la mayoria de las generaciones requieren filtrado posterior.
- Sesgos conocidos: no disponible. El modelo se entrena sobre QMOF, por lo que su distribucion de salida estara sesgada hacia la composicion y topologias presentes en ese conjunto.
- Riesgo de alucinacion: en el contexto de generacion estructural, el equivalente es la produccion de estructuras quimicamente invalidas o inestables, cuantificado en las tasas de validez anteriores.
- Restricciones de licencia: el modelo es MIT, pero las estructuras de entrenamiento provienen de QMOF (CC BY 4.0), lo que puede requerir atribucion en usos derivados.
- Caveat para produccion: el modelo genera estructuras candidatas, no estructuras sintetizables garantizadas; se recomienda relajacion y evaluacion antes de cualquier uso experimental.
- No hay informacion sobre cuantizacion, longitud de contexto ni latencia, lo que dificulta planificar despliegues a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/fengxuyy/LoopMOF
- Articulo arXiv: https://arxiv.org/abs/2612.06822
- Codigo: https://github.com/fengxuyy/LoopMOF
- Base de datos: https://loopmof.com
