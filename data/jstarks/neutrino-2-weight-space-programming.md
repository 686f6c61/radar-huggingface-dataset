# jstarks/Neutrino-2-Weight-Space-Programming

## Resumen

Neutrino-2-Weight-Space-Programming es un repositorio publicado por el usuario `jstarks` que contiene adaptadores LoRA especializados en formato propietario `FADAPT01`, scripts de evaluacion con EvalScope y resultados diagnosticos para el modelo base `FermionResearch/Neutrino-2`, un modelo de 4,80 GB del que no se detallan parametros ni arquitectura en la informacion disponible. No es un modelo completo: es un paquete de adaptadores de espacio de pesos (weight-space programming) y utilidades de evaluacion y despliegue.

El elemento central son tres adaptadores LoRA de 3,198 MB cada uno, rango 16 y 1.671.168 parametros, aplicados sobre las capas 12 a 23 (modulos `o_proj` y `mlp_resid`) del modelo base. El autor documenta que el adaptador `s10` eleva las pruebas de paralelismo en tool calling de turno unico en +25,00 puntos (del 33,33 % al 58,33 %), a cambio de una perdida de 10,00 puntos en un subconjunto de 20 tareas de `ifeval`.

La relevancia del repositorio reside en que combina un diagnostico riguroso de "esfuerzo de razonamiento" en tiempo de ejecucion (efort low/medium/high) con adaptadores de bajo coste (3,2 MB) que se pueden intercambiar en caliente. El autor recomienda usar `s10` como especialista enrutado por tarea y no como adaptador por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base `FermionResearch/Neutrino-2` (arquitectura no disponible); adaptadores LoRA sobre `o_proj` y `mlp_resid` en capas 12..23 |
| Parametros totales | No disponible para el modelo base (peso de 4,80 GB / 4.795.427.584 bytes). Adaptadores: 1.671.168 parametros cada uno |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 16.000 tokens en la configuracion de referencia (`ctx=16k`); hasta 12.288 (`--max-seq 12288`) en el script de servicio con adaptador |
| Tipos de cuantizacion | KV cache cuantizada a 4 bits en modo `compact` (`kv=compact 4-bit`); cuantizaciones de pesos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `FADAPT01` (adaptadores LoRA firmados, verificados en ida y vuelta). Formato de pesos del modelo base no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `FermionResearch/Neutrino-2` (si es transformer denso, MoE o hibrido), ni sobre su dataset de entrenamiento, numero de tokens o uso de RLHF/DPO. La unica informacion arquitectonica concreta es la de los adaptadores: LoRA de rango 16 con alpha 16, 48 tensores, aplicados a las capas 12..23 sobre los modulos de proyeccion de salida de atencion (`o_proj`) y de residual del MLP (`mlp_resid`).

El repositorio documenta tres "fases" de optimizacion. La fase 1 ajusta el esfuerzo de razonamiento (`effort=high` con `max_new=16384`), que mejora `musr object_placements` en +10,00 puntos pero degrada `ifbench` en -10,00 puntos por sobrepensamiento. La fase 2 muestra que `effort=low` sube BFCL weak-6 en +16,67 puntos y es 1,8 veces mas rapido. La fase 3 evalua la curva de escala de los adaptadores `s05`, `s10` y `s20` bajo `effort=medium`. El autor menciona un guardrail adaptativo que descarta `s20` del barrido.

## Capacidades

- Generacion de texto y razonamiento matematico: `gsm8k` 98,00 %, `math_500` 95,88 % y `aime25` 60,00 % en la linea base.
- Generacion de codigo: `humaneval_plus` 96,00 % y `mbpp_plus` 82,00 %.
- Seguimiento de instrucciones: `ifeval` 90,00 % e `ifbench` 75,00 %.
- Tool calling y function calling: `bfcl_v3` 70,59 % en la linea base; el adaptador `s10` mejora el paralelismo en turno unico.
- Razonamiento multi-step: `musr` 68,33 % en linea base, con +10,00 puntos en `object_placements` usando `effort=high`.
- Conocimiento general: `mmlu_redux` 84,21 %.
- Control de esfuerzo de razonamiento en tiempo de ejecucion mediante el parametro `--effort` (`low`, `medium`, `high`).
- Intercambio en caliente de adaptadores LoRA sin recarga de pesos mediante `Neutrino2ForgeModel`.
- Capacidades multimodales, de audio o de vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes con llamadas a herramientas en paralelo: usar el adaptador `s10` bajo `effort=medium` sube la tasa de exito en `bfcl_v3` weak-3 single-turn de 33,33 % a 58,33 %, lo que lo hace adecuado para agentes que necesitan emitir varias llamadas por turno.
- Rutado por tarea en produccion: mantener un servicio principal con `effort=medium` para matematicas, codigo e instrucciones, y enrutar las peticiones de tool calling a una instancia con `effort=low`, que mejora BFCL weak-6 en +16,67 puntos a 1,8x de velocidad.
- Seguimiento de estado secuencial en entornos simulados: `effort=high` con `max_new=16384` mejora `musr object_placements` en 10 puntos, util para tareas que requieren recordar posiciones o estados tras varios pasos.
- Atencion al cliente con instrucciones estrictas: `ifeval` al 90,00 % y `ifbench` al 75,00 % con `effort=medium` permiten aplicar restricciones de formato y contenido en conversaciones multi-turno dentro de la ventana de 16k tokens.
- Generacion de codigo asistida: `humaneval_plus` al 96,00 % y `mbpp_plus` al 82,00 % justifican su uso en autocompletado y generacion de pruebas, con el modelo servido mediante `fermion serve`.
- Evaluacion comparativa reproducible: los scripts `run_phase.py` y `build_optimization_report.py` generan informes estandarizados con EvalScope sobre 728 tareas, utiles para medir regresiones al cambiar de adaptador o de configuracion de KV cache.
- Investigacion en weight-space programming: el formato firmado `FADAPT01` y los tres puntos de la curva (`s05`, `s10`, `s20`) permiten estudiar la relacion entre escala del adaptador y transferencia entre tareas.

## Benchmarks y rendimiento

Linea base estandarizada del modelo `FermionResearch/Neutrino-2` (`728` tareas, `effort=medium`, `kv=compact 4-bit`, `ctx=16k`, `temp=0.0`, `max_new=8192`), con media de 10 benchmarks del 82,00 % (17,08 puntos/GB):

| Benchmark | Split exacto | Puntuacion |
|---|---|---|
| `gsm8k` | 50/1319 | 98,00 % |
| `humaneval_plus` | 50/164 | 96,00 % |
| `math_500` | 243/500 (50/nivel) | 95,88 % |
| `ifeval` | 60/541 | 90,00 % |
| `mmlu_redux` | 57/5700 (1/asignatura) | 84,21 % |
| `mbpp_plus` | 50/378 | 82,00 % |
| `ifbench` | 60/300 | 75,00 % |
| `bfcl_v3` | 68/4441 (4/subconjunto, 17 subconjuntos) | 70,59 % |
| `musr` | 60/756 (20/subconjunto) | 68,33 % |
| `aime25` | 30/30 (completo, 1 pasada) | 60,00 % |

Resultados de optimizacion:

| Fase / configuracion | Benchmark (N exacto) | Baseline (`medium`) | Resultado | Delta |
|---|---|---|---|---|
| `effort=high`, `max_new=16384` | `musr object_placements` (20) | 55,00 % | 65,00 % | +10,00 pts |
| `effort=high`, `max_new=16384` | `aime25` (30/30) | 60,00 % | 60,00 % | 0,00 pts (+59 % tokens) |
| `effort=high`, `max_new=16384` | `math_500 L4-L5` (100) | 93,00 % | 93,00 % | 0,00 pts |
| `effort=high`, `max_new=16384` | `ifbench` (60) | 75,00 % | 65,00 % | -10,00 pts |
| `effort=low`, `temp=0.0` | `bfcl_v3` weak-6 (24) | 33,33 % | 50,00 % | +16,67 pts (1,8x mas rapido) |
| `effort=high`, `temp=0.2`, `top_p=0.95` | `bfcl_v3` weak-6 (24) | 33,33 % | 45,83 % | +12,50 pts |
| `effort=high`, `temp=0.0` | `bfcl_v3` weak-6 (24) | 33,33 % | 37,50 % | +4,17 pts |
| `effort=low` emparejado | `bfcl_v3` ST-13 (52) | 78,85 % | 76,92 % | -1,93 pts |
| `effort=low` emparejado | `bfcl_v3` 16 emparejados (64/68) | 70,31 % | 71,88 % | +1,57 pts |
| `effort=low` emparejado | `ifbench` (60) | 75,00 % | 65,00 % | -10,00 pts |

Curva de los adaptadores `FADAPT01` v1 (`effort=medium`):

| Slice (N exacto) | Base (`medium`) | `s05` | `s10` |
|---|---|---|---|
| `bfcl_v3` weak-3 single-turn (12) | 33,33 % | 41,67 % (+8,33 pts) | 58,33 % (+25,00 pts) |
| `musr object_placements` (20) | 55,00 % | 60,00 % (+5,00 pts) | 50,00 % (-5,00 pts) |
| `ifbench` primeros 30 (30) | 76,67 % | 76,67 % (0,00 pts) | omitido |
| `gsm8k` primeros 20 (20) | 95,00 % | 95,00 % (0,00 pts) | 95,00 % (0,00 pts) |
| `ifeval` primeros 20 (20) | 95,00 % | 85,00 % (-10,00 pts) | 85,00 % (-10,00 pts) |

## Requisitos de hardware

- Los tamaños de evaluacion se midieron sobre el modelo base de 4,80 GB, lo que sugiere que el peso completo en precision nativa cabe en una GPU consumer de 8-12 GB. La VRAM exacta de inferencia no esta publicada.
- Con KV cache cuantizada a 4 bits y contexto de 16k, el overhead de memoria respecto al peso base es reducido, pero no se proporcionan cifras.
- GPU recomendadas: no disponibles. El repositorio no menciona modelos concretos (A100, H100, RTX 4090 u otros).
- Adaptadores: cada archivo `.fadapt` ocupa 3,198 MB, por lo que el coste de memoria y disco de los adaptadores es despreciable frente al modelo base.
- Opciones de despliegue: el autor documenta el servidor `fermion serve neutrino-2` con parametros `--kv compact`, `--ctx 16k`, `--no-spec`, `--effort`, `--max-new`, y el script `scripts/serve_wsp_adapter.py` (host 127.0.0.1, puerto 8098, `--max-seq 12288`) para servir adaptadores con `Neutrino2ForgeModel`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: el autor indica que `effort=low` es 1,8 veces mas rapido que la configuracion de referencia en BFCL weak-6. No hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (adaptadores LoRA sobre un modelo base de 4,80 GB con soporte de razonamiento y tool calling). Los unicos elementos de comparacion internos son los tres adaptadores del propio repositorio:

| Adaptador | Capas / modulos | Rango | Uso recomendado | Mejora destacada | Coste |
|---|---|---|---|---|---|
| `neutrino2_wsp_v1_s05.fadapt` | 12..23 (`o_proj`, `mlp_resid`) | 16 | Sonda equilibrada | `bfcl_weak3_st` +8,33 pts; `musr_obj` +5,00 pts | `ifeval` -10,00 pts |
| `neutrino2_wsp_v1_s10.fadapt` | 12..23 (`o_proj`, `mlp_resid`) | 16 | Especialista en tool calling paralelo | `bfcl_weak3_st` +25,00 pts; `gsm8k` 95 % | `ifeval` -10,00 pts; `musr_obj` -5,00 pts |
| `neutrino2_wsp_v1_s20.fadapt` | 12..23 (`o_proj`, `mlp_resid`) | 16 | Exportado por completitud; omitido en el barrido | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no incluye pesos del modelo base, solo adaptadores LoRA; cualquier uso requiere descargar `FermionResearch/Neutrino-2` por separado.
- Los resultados de benchmarks se calculan sobre subconjuntos reducidos (por ejemplo, 50/1319 en `gsm8k`, 57/5700 en `mmlu_redux`, 68/4441 en `bfcl_v3`). El autor advierte explicitamente de que no se extrapola ninguna ejecucion parcial al split completo, pero los porcentajes no son directamente comparables con evaluaciones de conjunto completo.
- El adaptador `s10` pierde 10,00 puntos en `ifeval` (20 tareas) y 5,00 puntos en `musr object_placements`; el autor recomienda usarlo como especialista enrutado por tarea, no como adaptador por defecto.
- `effort=high` degrada `ifbench` en 10,00 puntos por sobrepensamiento y aumenta el consumo de tokens un 59 % en `aime25` sin ganancia de puntuacion.
- El adaptador `s20` se omite del barrido por un "guardrail adaptativo", por lo que no hay datos publicados sobre su comportamiento.
- El repositorio no declara licencia, lo que impide conocer las condiciones de uso comercial, redistribucion o modificacion tanto de los adaptadores como de los scripts.
- No se indican idiomas soportados; no hay garantia de calidad fuera del ingles en el que se documentan los benchmarks.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El ID de modelo pertenece a un autor individual (`jstarks`) con 0 descargas y 0 likes, y el pipeline y los metadatos de idioma figuran como no disponibles en Hugging Face.
- Los pesos del adaptador estan firmados en formato `FADAPT01`, pero no se documenta el formato de firma ni un esquema de verificacion disponible para terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jstarks/Neutrino-2-Weight-Space-Programming
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Archivos incluidos en el repositorio: `adapters/neutrino2_wsp_v1_s05.fadapt`, `adapters/neutrino2_wsp_v1_s10.fadapt`, `adapters/neutrino2_wsp_v1_s20.fadapt`
- Scripts incluidos: `scripts/synthesize_neutrino2_wsp.py`, `scripts/serve_wsp_adapter.py`, `scripts/run_phase.py`, `scripts/build_optimization_report.py`, `scripts/upload_neutrino2_to_hf.py`
- Resultados incluidos: `results/neutrino2_eval_summary.json`, `results/neutrino2_diagnostic_report.md`, `results/wsp_v1_synthesis_diagnostics.json`, `results/neutrino2_optimization_summary.json`
- Paper, blog o demo: no disponibles en la informacion proporcionada.
