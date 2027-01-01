# JThomas-CoE/coe-qwen4-35b-a3b-coding_python-k128-19b-a3b-q4_k_m

## Resumen

CoE Qwen4 35B-A3B coding_python K128 (19B-A3B) es una version podada del modelo MoE Qwen/Qwen4-35B-A3B publicada por JThomas-CoE dentro de su programa "College of Experts". El autor aplica una poda guiada por dominio sobre los expertos enrutados de las 41 capas MoE del modelo padre (40 capas de tronco mas la capa MTP), reduciendo el numero de expertos de 256 a 128 por capa y conservando el 91,83 % de la masa de pesos del router. El resultado pasa de 39,86 mil millones de parametros totales a unos 19 mil millones, con 3 mil millones activos por token, y se distribuye en formato GGUF cuantizado Q4_K_M.

Este checkpoint es la base sin entrenamiento posterior del programa CoE: unicamente se ha realizado la poda y la cuantizacion a partir del build UD-Q4_K_M de Unsloth. El autor lo publica como artefacto de investigacion en fase beta, no como sistema listo para produccion, y remite a la variante entrenada (`ppret`) para usos reales. Es relevante porque muestra una tecnica de reduccion de huella (de 35,17 GB a 24,78 GB, un -29,6 %) que permite ejecutar un MoE de 35B en hardware mas modesto manteniendo un rendimiento cercano al del modelo padre en tareas de codigo Python.

La licencia es Apache 2.0, el idioma declarado es ingles y el contexto operativo documentado en los ejemplos de despliegue es de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (41 capas MoE: 40 de tronco + 1 MTP), con expertos compartidos, atencion y tabla Engram |
| Parametros totales | 39.857.162.112 segun metadatos del Hub para el modelo base; el autor indica un footprint de checkpoint de 19B-A3B tras la poda (256 a 128 expertos por capa) |
| Parametros activos | 3B (denominacion A3B del autor) |
| Longitud de contexto | 32.768 tokens (valor usado en el arnes de evaluacion y en el ejemplo de llama-server); no se documenta la maxima nativa del modelo padre |
| Tipos de cuantizacion | Q4_K_M (build UD-Q4_K_M de Unsloth, con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en 2 shards (el shard 2 contiene la tabla Engram, mapeada en memoria desde disco) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 41 capas MoE (40 capas de tronco mas la capa MTP en `blk.40`), expertos compartidos, atencion, tensores de cabeza `nextn.*` y una tabla Engram. La poda se realizo mediante perfilado de activaciones en cinco dominios de codigo sobre el padre `UD-Q4_K_M`, con 1.067.453 tokens y 661 muestras. La seleccion K128 mantiene los 128 expertos de mayor masa de computo por capa y sustituye los 8 peor rankeados de tipo inclusive-only por los 8 mejores de tipo rank-0-only (sustitucion n=8). Se conserva el 91,83 % de la masa de pesos del router (media por capa 91,90 %; minimo 83,60 % en L14 y maximo 97,42 % en L19).

La poda es unicamente de recorte: `qwen4exp.expert_count` pasa de 256 a 128, los tensores de experto se recortan en la dimension de experto, las filas del router se permutan al orden de la mascara y el resto se copia literalmente. Los expertos compartidos, la atencion, las normas, los tensores `nextn.*` y la tabla Engram se conservan a anchura completa. Este checkpoint no recibe entrenamiento posterior; la variante `ppret` anade 3 epocas de LoRA de rango 16 sobre atencion y expertos compartidos, con fusion exact-grid y sin crecimiento de tamano. No se documenta en la informacion disponible el dataset de preentrenamiento del modelo padre ni si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo en Python, con evaluaciones especificas en HumanEval-164, DS-1000, LiveCodeBench-75 y BigCodeBench clean354.
- Razonamiento en modo think-on (`reasoning_effort=high` en el arnes de evaluacion), con etiquetas think.
- Capacidad conversacional (tag `conversational`) y compatibilidad con endpoints.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de tecnicas de poda de MoE: este checkpoint sirve como referencia sin entrenamiento para medir cuanto pierde un MoE de 35B al recortar el 50 % de los expertos enrutados, comparando directamente con el padre y con la variante `ppret` bajo el mismo arnes.
- Autocompletado y generacion de funciones Python en entornos de desarrollo local: el modelo se sirve con `llama-server` en GGUF Q4_K_M con 32k de contexto y un footprint de 24,78 GB, adecuado para estaciones de trabajo con GPU consumer de gran VRAM.
- Generacion de scripts y utilidades Python de un solo fichero: el protocolo de evaluacion en HumanEval-164 muestra una tasa pass@3 del 98,2 %, lo que lo hace util como asistente de codigo para tareas acotadas.
- Prototipado de pipelines de ciencia de datos: en DS-1000 obtiene un pass@3 del 72,4 % en tareas de bibliotecas de datos, por lo que es util como punto de partida experimental, siempre con revision humana.
- Servicio de inferencia en local con llama.cpp: la publicacion incluye un Modelfile para Ollama (no verificado) y comandos de llama-server, lo que permite desplegar el modelo tras firewall sin dependencia de la nube.
- Investigacion sobre especializacion por dominio en MoE: las mascaras K128 por capa derivadas de perfiles de activacion de cinco dominios de codigo permiten estudiar que expertos son responsables de que capacidades y como se degradan al eliminarlos.
- Banco de pruebas de seguridad en modelados reducidos: al haberse eliminado expertos sin criterio de alineacion, permite estudiar como la poda afecta a los mecanismos de seguridad y a la propension a bucles de generacion.

## Benchmarks y rendimiento

Todos los resultados se obtuvieron en modo think-on (`reasoning_effort=high`, `temperature=0.6`, 4 slots) con el mismo arnes de `llama-server`.

| Benchmark | Padre (sin podar) | Base (K128, este modelo) | Entrenado (e3, ppret) |
|---|---:|---:|---:|
| BCB clean354 pass@1 (% de 354) | 73,7 % | 68,1 % | 70,3 % |
| BCB clean354 tokens medianos (acierto: fallo) | 1.189 : 1.707 | 1.213 : 1.497 | 1.034 : 1.463 |
| DS-1000 pass@3 (% de 98) | 70,7 % | 72,4 % | 84,0 % |
| DS-1000 tokens medianos (acierto: fallo) | 819 : 1.136 | 821 : 1.099 | 605 : 1.046 |
| LCB-75 pass@3 (% de 75) | 84,0 % | 78,7 % | 76,0 % |
| LCB-75 tokens medianos (acierto: fallo) | 326 : 29.301 | 237 : 9.383 | 213 : 7.403 |
| HumanEval-164 pass@3 (% de 164) | 99,4 % | 98,2 % | 99,4 % |
| HumanEval-164 bucles detectados | 0 | 15 | 0 |
| HumanEval-164 tokens medianos (acierto: fallo) | 269 : 400 | 371 : 541 | 267 : 538 |

Notas de protocolo del autor: BCB clean354 es una unica ejecucion con semilla 42 (pass@1); DS-1000 es cum@3 por semilla promediado sobre las semillas 42, 43 y 44 (98 de 100 referencias holdout superadas; se excluyen los qids 372 y 908); LCB-75 a 32k es la union de las semillas 42, 43 y 44; HumanEval usa reintentos solo sobre fallos (semilla 42 completa, 142 sobre el conjunto sin resolver y 242 sobre lo restante; HumanEval/145 quedo sin resolver). El detector de bucles marca un intento cuando un sufijo de 200 caracteres se repite dentro de los 2.000 anteriores en salidas de al menos 2.400 caracteres; el intento marcado se registra como PASS si el codigo aprueba, pero cuenta como fallo en el protocolo direct-run publicado.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 24,8 GB en Q4_K_M, por lo que se necesita aproximadamente esa cifra mas margen para el contexto de 32.768 tokens y la cache KV; el autor indica que el shard 2 (tabla Engram) se mapea en memoria desde disco.
- GPU recomendadas: GPU consumer con 24 GB de VRAM o mas (RTX 3090, RTX 4090) de forma ajustada y con offload parcial a CPU; para carga completa con contexto amplio convienen A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en tarjetas de 24 GB (RTX 3090, 4090) con cuantizacion Q4_K_M y posible descarga de capas a CPU; en tarjetas de 16 GB con offload.
- Opciones de despliegue: `llama.cpp` / `llama-server` (probado en build b12995, commit `e86f02bcd`; las versiones anteriores fallan con `unknown pre-tokenizer type: 'qwen4'`), Ollama mediante Modelfile proporcionado pero no verificado, y compatibilidad con endpoints. No se documenta vLLM ni TGI para este GGUF.
- Latencia y throughput: no disponibles de forma directa; si se conocen los tokens generados medianos por tarea en los benchmarks (por ejemplo, 237 medianos en aciertos de LCB-75 y 1.213 en aciertos de BCB clean354).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CoE Qwen4 K128, sin entrenar) | 19B-A3B tras poda (39,86B totales en metadatos del padre) | 32.768 (operativo) | BCB 68,1 %; DS-1000 72,4 %; LCB-75 78,7 %; HumanEval 98,2 % pass@3 | Apache 2.0 | GGUF, 2 shards, 24,8 GB |
| CoE Qwen4 35B-A3B coding_python ppret (e3) | Mismo footprint 19B-A3B | Igual | BCB 70,3 %; DS-1000 84,0 %; LCB-75 76,0 %; HumanEval 99,4 % pass@3, 0 bucles | Apache 2.0 | GGUF, misma estructura |
| Qwen4-35B-A3B UD-Q4_K_M (padre, sin podar) | 39,86B totales, 3B activos | No disponible | BCB 73,7 %; DS-1000 70,7 %; LCB-75 84,0 %; HumanEval 99,4 % pass@3 | Apache 2.0 | GGUF, 35,17 GB |

Otros modelos comparables de la misma categoria no se documentan en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de investigacion en fase beta: el propio autor advierte que no es un sistema listo para produccion.
- La poda de expertos no tiene mecanismo para identificar ni preservar los expertos responsables de alineacion, razonamiento etico o salvaguardas; la responsabilidad de uso recae en el usuario final.
- Este checkpoint no ha recibido entrenamiento posterior a la poda; la variante `ppret` corrige la brecha de rendimiento y los bucles de generacion.
- Bucles de generacion: se detectaron banderas de bucle en 15 de 164 intentos de HumanEval en modo think-on, frente a 0 en el padre y 0 en la variante entrenada.
- Brecha en Python amplio: el autor senala una carencia en BigCodeBench respecto al modelo padre (68,1 % frente a 73,7 % en BCB clean354).
- Caida frente al padre en LiveCodeBench-75 (78,7 % frente a 84,0 %), aunque con menos tokens medianos por intento.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se han publicado mediciones especificas en la informacion disponible; el modo think-on activado con `reasoning_effort=high` requiere gestion de presupuesto de tokens.
- El Modelfile para Ollama se incluye pero no ha sido verificado.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de controles de alineacion desaconsejan su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/JThomas-CoE/coe-qwen4-35b-a3b-coding_python-k128-19b-a3b-q4_k_m
- Variante entrenada ppret: https://huggingface.co/JThomas-CoE/coe-qwen4-35b-a3b-coding_python-ppret-19b-a3b-q4_k_m
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo GGUF del padre: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp (build b12995, commit e86f02bcd): no se enlaza una URL especifica en la informacion disponible
