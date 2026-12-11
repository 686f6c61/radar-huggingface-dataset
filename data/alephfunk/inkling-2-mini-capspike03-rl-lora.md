# AlephFunk/inkling-2-mini-capspike03-rl-lora

## Resumen

Inkling-2-Mini CAPSPIKE-03 RL LoRA es un adaptador LoRA de rango 32 publicado por el usuario AlephFunk sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo completo, sino de un conjunto de pesos PEFT entrenado con aprendizaje por refuerzo (GRPO con muestreo por importancia) para una tarea muy concreta: el descubrimiento autonomo de programas de caracteristicas ejecutables en el DSL interno `capspike03-dsl-v2`. El entrenamiento se realizo integramente sobre el endpoint gratuito de Tinker, con un coste total de API declarado de 0,00 dolares.

El adaptador busca que el modelo base genere programas compactos y verificables que expliquen relaciones en conjuntos de datos sinteticos, en lugar de producir texto libre. La evaluacion reportada por el autor sobre 28 mundos nuevos (112 consultas) muestra una tasa de resolucion verificada del 50,0% frente al 26,8% del modelo base sin ajustar, con una tasa de programas validos del 96,4% y un AUROC medio de 0,7777. Los programas generados son ademas mas compactos (mediana de 2 terminos) que los de la linea base analitica codificada a mano (mediana de 5).

Es relevante ahora como ejemplo de adaptacion por RL de un modelo pequeno a un dominio formal estricto, con verificador programatico y sin coste de API, y porque documenta de forma transparente los limites del enfoque: mejora en dos familias de tareas pero queda por detras del ajuste ridge exacto en otras dos. El repositorio ocupa 1,5 GB y contiene 434 tensores verificados como finitos en la comprobacion local con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el modelo base no declara parametros en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (segun el identificador del endpoint de entrenamiento `peft:65536:free`) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 acoplado al modelo base Inkling-2-Mini. El entrenamiento se realizo con GRPO respaldado por verificador, usando la variante de muestreo por importancia (`importance_sampling`), a lo largo de 8 rondas y 448 rollouts generados sobre mundos de desarrollo nuevos del entorno `capspike03-v2`. La senal de recompensa no proviene de un modelo juez, sino de un verificador que comprueba si el programa escrito en `capspike03-dsl-v2` es sintacticamente valido y resuelve la consulta planteada. Todo el computo de entrenamiento se ejecuto en el endpoint gratuito de Tinker, con coste cero.

La innovacion tecnica del trabajo no esta en la arquitectura del transformer, sino en el bucle de entrenamiento: el modelo aprende a emitir programas ejecutables y compactos en un lenguaje especifico de dominio, lo que exige respetar gramatica, tipos y semantica de ejecucion. El autor reporta una verificacion local del adaptador con 434 tensores y ningun tensor no finito, y ausencia de regresion sobre la version anterior del entorno (`capspike03-v1`, 12/80 resueltas frente a 12/80 del modelo base). El codigo fuente se aloja en el repositorio `MoralityLabAI/BPD`, carpeta `experiments/capspike03`, PR #352.

## Capacidades

- Generacion de programas ejecutables en el DSL `capspike03-dsl-v2` a partir de una consulta y un conjunto de datos.
- Descubrimiento de caracteristicas (skill discovery): identifica terminos y composiciones que explican relaciones en los datos.
- Razonamiento multi-paso acotado: los programas tienen una mediana de 2 terminos, lo que sugiere composiciones cortas mas que cadenas largas.
- Cumplimiento de gramatica formal: la tasa de programas validos del 96,4% indica que el adaptador respeta la sintaxis del DSL en la gran mayoria de intentos.
- Capacidades generales de texto, codigo o tool calling del modelo base: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Descubrimiento de caracteristicas en datos tabulares sinteticos: el adaptador genera programas del DSL que actuan como features interpretables, utiles para prototipar pipelines de ingenieria de caracteristicas antes de pasar a un ajuste estadistico completo.
- Investigacion en RL con verificador: sirve como referencia reproducible de un ciclo GRPO de bajo coste (8 rondas, 448 rollouts, 0,00 dolares de API) para experimentos academicos sobre aprendizaje por refuerzo en dominios formales.
- Generacion de expresiones compactas para sistemas de reglas: los programas de mediana 2 terminos son adecuados cuando se prioriza legibilidad y auditabilidad frente a precision maxima, por ejemplo en motores de reglas de negocio.
- Evaluacion comparativa de adaptadores LoRA: al publicar metricas por familia de tareas (`row_layout_shift`, `sparse_multi_mech`, `higher_order_quad`, `unknown_lin_mod`), permite contrastar tecnicas de RL frente a lineas base analiticas.
- Docencia y divulgacion sobre PEFT: el repositorio de 1,5 GB y la verificacion de 434 tensores lo convierten en un ejemplo manejable para explicar como se inspecciona y valida un adaptador antes de desplegarlo.
- Pruebas de regresion de entornos DSL: la ausencia de regresion en `capspike03-v1` permite usar el adaptador como candidato en suites de evaluacion que comprueban que una mejora en la version v2 no degrada la v1.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto retenido `capspike03-v2` (28 mundos nuevos, 112 consultas):

| Brazo | Tasa de resolucion verificada | Tasa de programas validos | AUROC medio | Terminos (mediana) |
|---|---:|---:|---:|---:|
| Inkling-2-Mini sin ajustar (prompt sintetico) | 30/112 (26,8%) | 25,0% | 0,5626 | 0 |
| CAPSPIKE-03 RL (`capspike03-v2-rl-final`) | 56/112 (50,0%) | 96,4% | 0,7777 | 2 |
| Analitico sobre el mismo DSL (`v2_greedy_compositional`) | 64/112 (57,1%) | 100,0% | 0,8078 | 5 |

Desglose por familia de tareas reportado por el autor:

| Familia | CAPSPIKE-03 RL | `v2_greedy_compositional` |
|---|---:|---:|
| `row_layout_shift` | 68,8% | 56,2% |
| `sparse_multi_mech` | 68,8% | 56,2% |
| `higher_order_quad` | por detras del ajuste ridge exacto (sin cifra publicada) | no disponible |
| `unknown_lin_mod` | por detras del ajuste ridge exacto (sin cifra publicada) | no disponible |
| `capspike03-v1` (regresion) | 12/80 | 12/80 (modelo base) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Inkling-2-Mini, cuyos parametros no se declaran en la informacion. El repositorio del adaptador ocupa 1,5 GB en disco.
- GPU recomendadas: no disponibles. Al ser un adaptador LoRA, la VRAM vendra determinada por el modelo base y por la cuantizacion aplicada a este.
- Encaje en GPU de consumo: no disponible; no se puede determinar sin conocer el tamano del modelo base.
- Opciones de despliegue: carga mediante la libreria `peft` sobre el modelo base; compatible en principio con stacks que soporten adaptadores PEFT (por ejemplo, transformers con PEFT, vLLM con soporte LoRA o TGI). No se documenta compatibilidad explicita con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.
- Contexto de entrenamiento: 65.536 tokens, segun el identificador del endpoint de Tinker.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en `capspike03-v2` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini CAPSPIKE-03 RL LoRA | Adaptador LoRA rango 32 sobre transformer | no disponible | 65.536 | 50,0% resueltas, AUROC 0,7777 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Inkling-2-Mini sin ajustar | Modelo base | no disponible | no disponible | 26,8% resueltas, AUROC 0,5626 | no disponible | Hugging Face (via `thinkingmachines`) |
| `v2_greedy_compositional` | Metodo analitico sobre el DSL (no neuronal) | no aplica | no aplica | 57,1% resueltas, AUROC 0,8078 | no disponible | Repositorio `MoralityLabAI/BPD` |

No se dispone de datos para comparar con otros adaptadores LoRA de la misma categoria ni con modelos neuronales alternativos entrenados para `capspike03-dsl-v2`.

## Limitaciones y advertencias

- El adaptador queda por detras del metodo analitico `v2_greedy_compositional` en la metrica global de resolucion (50,0% frente a 57,1%) y en AUROC medio (0,7777 frente a 0,8078).
- Trailing frente al ajuste ridge exacto en las familias `higher_order_quad` y `unknown_lin_mod`; el autor no publica cifras de esas dos familias.
- Especificidad de dominio: el adaptador esta entrenado exclusivamente para `capspike03-dsl-v2`; no se documenta su comportamiento en otras tareas de texto, codigo o tool calling.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento multilingue.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: aunque el 96,4% de los programas son validos sintacticamente, un 3,6% no lo son, y la validez no implica correccion semantica; el verificador es el unico filtro fiable.
- Madurez y adopcion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 11 de diciembre de 2026; no hay evidencia de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia, no declarada en la informacion, que debe revisarse antes de desplegar.
- El entrenamiento se realizo sobre un endpoint gratuito de Tinker; no se documentan semillas, repeticiones ni intervalos de confianza de las metricas, por lo que la variabilidad de los resultados es desconocida.
- No se han publicado resultados en benchmarks estandar, lo que impide comparar con el ecosistema general de modelos.

## Enlaces

- Hugging Face: https://huggingface.co/AlephFunk/inkling-2-mini-capspike03-rl-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio fuente: `MoralityLabAI/BPD`, carpeta `experiments/capspike03`, PR #352 (no se proporciona URL directa en la informacion)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
