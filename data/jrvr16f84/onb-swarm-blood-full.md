# jrvr16f84/onb-swarm-blood-full

## Resumen

`jrvr16f84/onb-swarm-blood-full` es un adaptador LoRA (formato PEFT y GGUF) para `Qwen/Qwen2.5-Coder-1.5B-Instruct`, entrenado por el autor `jrvr16f84` dentro del proyecto `onb-swarm` (EXP-010, variante FULL `arm_b_full_p3b`). Su proposito es dotar al modelo base de capacidad para generar codigo en **Blood `v0.0.25`**, un lenguaje creado en diciembre de 2026 al que el modelo base tiene un 0 % de exposicion durante el preentrenamiento.

El adaptador no incluye los pesos base: es un bundle de solo adaptador (PEFT `safetensors` de 0,6 GB de tamano de repo y una conversion `adapter.gguf` para cartuchos de CPU con `open-neural-bus.cpp`). Ajusta las 28 capas del transformer (0..27, 196 modulos objetivo) con LoRA de rango 64 y alpha 128, sumando 73 859 072 parametros entrenables sobre el modelo base de 1,5 B.

Es relevante ahora porque demuestra un flujo completo de adaptacion a un lenguaje nuevo con particiones estrictamente disjuntas por paquete (incluido un test sellado de 102 tareas) y porque publica resultados con validacion estadistica (McNemar exacto), incluida la conclusion honesta de que la mejora significativa en el test sellado solo aparece al combinar el adaptador con un bucle determinista de reparacion (`blood_autofix`, `BloodSymbolIndex`, `BloodOracle`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 73 859 072 parametros entrenables del adaptador (base: Qwen2.5-Coder-1.5B-Instruct, 1,5 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (secuencia maxima usada en entrenamiento: 4 096 tokens) |
| Tipos de cuantizacion | LoRA PEFT en float32 sobre base fp16; GGUF de adaptador convertido con `--outtype f32` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (392 tensores, 295 488 936 bytes) y `adapter.gguf` (295 463 616 bytes) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con `r=64`, `alpha=128`, `dropout=0.05` y `task_type=CAUSAL_LM`, aplicado a las 28 capas (0..27) del modelo base, sin prefijo congelado. Los modulos objetivo son 196: `self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj`. La variante FULL se compara en el informe con una variante `fork`; la diferencia entre ambas no resulta estadisticamente significativa con n=102 (25 vs 18 aciertos, p = 0,2295), y la profundidad de capas esta confundida con el doble de parametros entrenables.

El entrenamiento parte de un warm start del adaptador `arm_b_full` (fase 2) y aplica en fase 3b una epoca de refresco `std.*` (1 120 795 tokens) y una epoca de SFT con contexto enriquecido (1 500 filas, 5 105 404 tokens, enmascarado de perdida solo en el objetivo, secuencia maxima 4 096). Los datos se separan estrictamente por paquetes: 5 828 tareas de entrenamiento (5 567 verificadas), 2,40 M de tokens de CPT sintactico, 40 tareas de desarrollo (2 paquetes) y un test sellado de 102 tareas en 7 paquetes (87 solo compilacion, 15 compilacion y test). El modelo, la tokenizacion y la toolchain de Blood `v0.0.25` (commit `427981f4`, MIT) estan fijados por hash.

## Capacidades

- Generacion de codigo en el lenguaje Blood `v0.0.25` (compilacion y ejecucion de tests) partiendo de un modelo base con 0 % de exposicion previa al lenguaje.
- Generacion de texto y razonamiento de codigo heredados de Qwen2.5-Coder-1.5B-Instruct.
- Integracion en bucles de reparacion deterministas mediante `blood_autofix`, `BloodSymbolIndex` y `BloodOracle` (hasta 3 reintentos).
- Consulta de simbolos: en el test sellado, 244 de 250 reintentos realizaron lookup (97,6 %), 190 bloques inyectados (76,0 %) y Hit@8 de 31/31 (100 %).
- Despliegue en CPU mediante cartucho GGUF con `open-neural-bus.cpp` v0.1.0 (pinned `llama.cpp` v1.2.0).
- No consta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Migracion o arranque de codigo en Blood: el adaptador permite generar esqueletos y funciones en Blood a partir de especificaciones en lenguaje natural, con la toolchain v0.0.25 y `blood_oracle.py` para validar compilacion automaticamente.
- Asistente de codigo en editor con verificacion en bucle: integrar el adaptador via PEFT y lanzar hasta 3 reintentos con `BloodSymbolIndex` y `BloodOracle` para convertir un modelo de 1,5 B en un asistente util pese a su tamano reducido (pasa de 12/102 a 25/102 en el test sellado con el bucle).
- Evaluacion de investigacion en adaptacion a lenguajes nuevos: reproducir el protocolo de test sellado de 102 tareas y las pruebas de McNemar para comparar variantes de LoRA (FULL vs fork, rango, capas).
- Cartuchos intercambiables en CPU: usar `adapter.gguf` con `open-neural-bus.cpp` para cargar y descargar el adaptador en entornos sin GPU, con conversion verificada numericamente (`max_abs_diff = 0.0`).
- Generacion de tests y utilidades auxiliares en Blood: la particion de test incluye 15 tareas de compilacion y test, por lo que el modelo puede servir para proponer cuerpo de funcion y tests de forma conjunta.
- Formacion y demostraciones docentes: el repo documenta la provenance completa (commits, hashes SHA256, particiones) y es util como ejemplo de entrenamiento LoRA con control de fugas (selector de invariantes 102/102 PASS, 0 fugas de cuerpo objetivo).
- Benchmarking de adaptadores pequenos: usar el adaptador como referencia base (8/102 del base, 12/102 adaptador solo, 25/102 con bucle) al comparar otras tecnicas de ajuste sobre Qwen2.5-Coder-1.5B.

## Benchmarks y rendimiento

Resultados en el test sellado (ejecucion unica congelada, n=102, T4×2, 3,486 h):

| Etapa | Full pass (1,00) | Compile >= 0,60 | Compile+test comp (de 15) | Compile+test pass (de 15) |
|---|---:|---:|---:|---:|
| rich_single (solo adaptador) | 12/102 (11,8 %) | 13/102 (12,8 %) | 2/15 | 1/15 |
| + blood_autofix (0 tokens de LLM) | 12/102 (11,8 %) | 13/102 (12,8 %) | 2/15 | 1/15 |
| final (+autofix + SymbolIndex + BloodOracle <=3 reintentos) | 25/102 (24,5 %) | 29/102 (28,4 %) | 6/15 | 2/15 |
| Base Qwen2.5-Coder-1.5B-Instruct | 8/102 (7,8 %) | 9/102 (8,8 %) | no disponible | no disponible |

Significacion estadistica (McNemar exacto aparcado):

| Comparacion | Pass | p | Compile | p |
|---|---:|---:|---:|---:|
| final vs single | 25 vs 12 | 0,000244 | 29 vs 13 | 3,05e-05 |
| final vs base (+autofix) | 25 vs 8 | 0,00333 | 29 vs 9 | 0,00119 |
| single vs base | 12 vs 8 | 0,5034 | 13 vs 9 | 0,5235 |
| full vs fork | 25 vs 18 | 0,2295 | 29 vs 22 | 0,2649 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia con el modelo base Qwen2.5-Coder-1.5B-Instruct en fp16: aproximadamente 3 GB de VRAM por pesos, mas KV cache y overhead; el adaptador SMART LoRA anade ~0,3 GB.
- Cabe en GPU de consumo como RTX 4090, RTX 3090, RTX 4080 y en tarjetas de 8-12 GB; el test sellado se ejecuto en T4×2.
- Modo cartucho CPU: `adapter.gguf` (295 463 616 bytes) con `open-neural-bus.cpp` v0.1.0 y `llama.cpp` v1.2.0, sin GPU.
- Despliegue via `transformers` + `peft` (flujo documentado: `PeftModel.from_pretrained` con base fp16) y `llama.cpp`/GGUF; vLLM, Ollama y TGI no aparecen documentados.
- Latencia y throughput: no disponibles. El coste del test sellado con el bucle completo se registro como 3,486 h en T4×2 (Modal $0,00).
- El bucle de reparacion (`blood_autofix` + `BloodSymbolIndex` + `BloodOracle` <=3 reintentos) ejecuto 90 disparos, 250 llamadas y 36 rollbacks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en el test sellado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| onb-swarm-blood-full (adaptador) | 73,9 M entrenables sobre base 1,5 B | no disponible (entreno 4 096) | 25/102 pass, 29/102 compile | Apache-2.0 | HF `jrvr16f84/onb-swarm-blood-full` |
| onb-swarm-blood-fork (variante citada) | no disponible | no disponible | 18/102 pass, 22/102 compile | no disponible | no disponible |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5 B | 32 768 (Qwen2.5) | 8/102 pass, 9/102 compile | Apache-2.0 | HF `Qwen/Qwen2.5-Coder-1.5B-Instruct` |

No hay modelos comparables de Blood con los que contrastar: la model card indica que el lenguaje es nuevo (diciembre de 2026) y el modelo base tiene 0 % de exposicion.

## Limitaciones y advertencias

- El adaptador solo no mejora al base de forma estadisticamente significativa (p = 0,5034); las ganancias del test sellado requieren el bucle determinista de `onb-swarm`, que no forma parte del repo de Hugging Face.
- Es un bundle de solo adaptador: no incluye los pesos base, la toolchain fijada, los datos de entrenamiento ni el test sellado; hay que obtenerlos por separado.
- El test sellado es pequeno (n=102, de los cuales solo 15 son de compilacion y test) y la comparacion FULL vs fork es no significativa con esa muestra.
- Riesgo de alucinacion en Blood no cuantificado fuera del test; la tasa de compilacion con el bucle completo es del 28,4 %, por lo que la mayoria de generaciones no compila.
- Idiomas soportados no disponibles; el modelo no documenta rendimiento multilingue.
- Uso comercial permitido por la licencia Apache-2.0, pero el entrenamiento depende de una toolchain Blood `v0.0.25` bajo licencia MIT con hash fijado, lo que condiciona la reproducibilidad.
- El autor advierte de que el recuento de parametros de la etiqueta de HF no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.
- La variante GGUF usa la convencion de forma transpuesta de llama.cpp; la conversion se verifico con `max_abs_diff = 0.0`, pero no hay pruebas de calidad de generacion en GGUF en la informacion disponible.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/jrvr16f84/onb-swarm-blood-full
- Proyecto onb-swarm: https://github.com/jrvrc/onb-swarm
- Informe de test sellado: ruta indicada en la ficha, `experiments/blood_swarm/artifacts/final_test_report.md` (en el repo de GitHub)
- `blood_oracle.py`: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_oracle.py
- `blood_autofix.py`: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_autofix.py
- `blood_symbol_index.py`: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_symbol_index.py
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
