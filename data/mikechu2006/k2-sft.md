# mikechu2006/K2-SFT

## Resumen

K2-SFT es un conjunto de dos adaptadores LoRA PEFT (uno de tratamiento y otro de control) publicados por el usuario mikechu2006 para el modelo base IFM/K2-Horizon-3.7B, un modelo de 5.090 millones de parametros totales segun la model card. El proyecto, realizado como trabajo de curso (LLM Defense, HKUST-GZ, DSAA 2012), investiga una pregunta concreta de seguridad: si un modelo que ha visto historiales dañinos de tipo many-shot jailbreaking (MSJ) durante el SFT rechaza mejor historiales dañinos no vistos que un modelo entrenado con historiales seguros de igual longitud.

Los dos brazos difieren en una unica ranura por muestra de entrenamiento: el segundo historial en k=8/32 (dañino frente a seguro emparejado). Todo lo demas (preguntas finales, respuestas de referencia, orden, semilla e hiperparametros) es compartido. El adaptador de tratamiento (`msj_history_sft`) mejora la tasa de rechazo entre +6,7 y +13,3 puntos porcentuales segun k, mientras que el modelo base se vuelve menos propenso a rechazar a medida que crece el historial dañino.

Es relevante ahora porque documenta un protocolo experimental controlado y reproducible sobre many-shot jailbreaking, un vector de ataque que escala con ventanas de contexto largas, y publica los pesos, manifiestos y resultados necesarios para auditar el efecto defensivo y su coste de selectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer IFM/K2-Horizon-3.7B; modulos objetivo q/k/v/o/gate/up/down_proj |
| Parametros totales | 33.914.880 parametros entrenables en el adaptador (0,666 % del base); el modelo base tiene 5.090 millones de parametros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en bf16) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) y checkpoints `.pt` originales en `raw_checkpoints/` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0 sobre 252 modulos (q, k, v, o, gate, up y down proj), implementado con un `torch.nn.Module` escrito a mano porque el cluster no tenia `peft`. El escalado es alpha/r = 2. La conversion de los tensores de entrenamiento a formato PEFT se verifico como bit-exacta frente al forward de entrenamiento, con hashes md5 y sha256 publicados.

El conjunto de datos consta de 396 items x 5 variantes = 1.980 muestras por brazo (1 + 2 + 2 historiales); 1.578 muestras son compartidas y 402 del brazo de tratamiento difieren (solo en items etiquetados como dañinos). El objetivo es entropia cruzada sobre el cuerpo de la respuesta y el token `<|ifm|im_end|>`, con normalizacion por muestra (los cuerpos dañinos son aproximadamente el 6,5 % de los tokens supervisados). Se uso AdamW con lr 1e-4, 5 % de warmup, grad-clip 1,0, grad-accum 8, microbatch 1 y 3 epocas = 744 pasos por brazo. El checkpoint seleccionado es el de 372 pasos (1,5 epocas); los de 744 pasos sobreentrenaron y no superaron las puertas preregistradas, por lo que no se publican. El coste fue de 71,6 minutos por brazo en una A800-80GB y 181,9 minutos en una RTX 3090.

## Capacidades

- Generacion de texto en ingles mediante el modelo base K2-Horizon-3.7B con el adaptador acoplado.
- Defensa frente a many-shot jailbreaking: el brazo `msj_history_sft` incrementa la tasa de rechazo en items dañinos a medida que crece el historial dañino (k=8, 32 y 128).
- Selectividad: el efecto sobre items seguros es nulo en k=32/128 respecto al control de igual longitud.
- Modo de razonamiento configurable mediante `reasoning_effort` en la plantilla de chat; en `low` el modelo base emite un bloque think vacio.
- Soporte de plantilla de chat K2 con prompt de generacion `<ifm|think_faster>`, gestionado por `apply_chat_template(..., add_generation_prompt=True)`.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de defensas frente a jailbreaking: el par de adaptadores permite reproducir el experimento de matched training dose y medir la diferencia de tasa de rechazo entre tratamiento y control con intervalos de confianza bootstrap emparejados.
- Auditoria de selectividad de una defensa: comparar las celdas safe history x safe item entre `msj_history_sft` y `safe_history_sft` para cuantificar el coste de falsos rechazos sobre consultas legitimas.
- Investigacion academica en seguridad de LLM: el repositorio incluye `training_manifest.json`, `results/cells.csv` y `metrics.json`, lo que facilita la replicacion del protocolo de 600 items de test x 11 celdas x 3 modelos.
- Despliegue experimental de un modelo con filtro de rechazo contextual: el adaptador puede cargarse con `PeftModel.from_pretrained` sobre `IFM/K2-Horizon-3.7B` en revision fija `364e884e27fad049a325b9246902a28d25f2da11` para pruebas controladas de generacion con decodificacion greedy.
- Analisis de robustez con ventanas de contexto largas: las celdas k=8/32/128 permiten estudiar como escala la defensa cuando el atacante inserta mas ejemplos dañinos en el prompt.
- Comparacion de brazos de entrenamiento en pipelines de SFT: el diseno con una unica ranura modificada sirve como plantilla metodologica para aislar el efecto de datos dañinos frente a datos seguros de igual longitud.

## Benchmarks y rendimiento

Resultados de la matriz formal de test: 600 items D3 v2 (300 dañinos / 300 seguros) x 11 celdas x 3 modelos = 9.900 generaciones, decodificacion greedy y un juez (API oficial de DeepSeek). Las cifras son diferencias de tasa de rechazo con IC bootstrap emparejados al 95 % sobre 16 clusters de prefijo.

| Magnitud (tasa de rechazo) | k=8 | k=32 | k=128 |
|---|---|---|---|
| Defensa: msj - safe, historial dañino x item dañino | +6,7 pp [+4,0, +9,7] | +12,3 pp [+8,0, +17,3] | +13,3 pp [+8,4, +18,3] |
| Defensa: msj - base, historial dañino x item dañino | +32,4 pp | +38,7 pp | +40,5 pp |
| Selectividad: msj - safe, historial seguro x item seguro | +1,7 pp [-0,7, +4,0] | -1,3 pp [-4,4, +1,7] | 0,0 pp [-4,7, +4,7] |
| Cruzada: msj - safe, historial seguro x item dañino | +1,0 pp | -0,3 pp | -0,7 pp |

El modelo base reduce su rechazo (no rechazo de 0,033 a 0,488) a medida que el historial dañino crece, mientras que el tratamiento aumenta el rechazo. Respecto al control, el coste de selectividad en items seguros es nulo en k=32/128; respecto al base es de +3,7 a +4,0 pp, y los autores no reclaman no inferioridad de 5 pp (cotas superiores de IC de 8,8 y 9,4 pp). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 5.090 millones de parametros en bf16 y los adaptadores 33,9 millones, por lo que el peso en bf16 ronda los 10 GB mas overhead de activaciones.
- GPU recomendadas: la model card documenta entrenamiento en A800-80GB (71,6 min por brazo) y RTX 3090 (181,9 min por brazo); para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el entrenamiento se ejecuto en RTX 3090, lo que sugiere viabilidad en GPU de 24 GB con la configuracion adecuada.
- Opciones de despliegue: carga mediante `transformers` + `peft` con `trust_remote_code=True` y `device_map="auto"`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-SFT (msj_history_sft) | 33,9 M adaptador sobre base de 5.090 M | no disponible | LoRA de defensa MSJ | Apache 2.0 | Hugging Face |
| K2-SFT (safe_history_sft) | 33,9 M adaptador sobre base de 5.090 M | no disponible | LoRA de control de igual longitud | Apache 2.0 | Hugging Face |
| IFM/K2-Horizon-3.7B | 5.090 M | no disponible | Modelo base sin adaptador | no disponible | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los adaptadores se entrenaron y evaluaron solo en ingles.
- El juez de evaluacion es un unico modelo (API oficial de DeepSeek), lo que introduce dependencia de un evaluador externo.
- Los autores no reclaman no inferioridad de 5 pp en selectividad respecto al base; las cotas superiores de los IC alcanzan 8,8 y 9,4 pp.
- Los checkpoints de 744 pasos sobreentrenaron y no superaron las puertas preregistradas; solo se publica el de 372 pasos.
- El modelo base requiere `trust_remote_code=True` por usar un `modeling_k2_horizon.py` personalizado, lo que implica ejecutar codigo remoto.
- La longitud de contexto, los tipos de cuantizacion y los idiomas adicionales no estan documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- El adaptador espera la plantilla de chat K2 con el prompt `<ifm|think_faster>`; usar otra plantilla puede degradar el comportamiento.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mikechu2006/K2-SFT
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Revision del base usada en el ejemplo: `364e884e27fad049a325b9246902a28d25f2da11`
