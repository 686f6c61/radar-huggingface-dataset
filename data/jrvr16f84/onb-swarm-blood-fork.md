# jrvr16f84/onb-swarm-blood-fork

## Resumen
`jrvr16f84/onb-swarm-blood-fork` es un adaptador LoRA (formato PEFT, con copia adicional en GGUF) para el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`, desarrollado por el usuario de Hugging Face `jrvr16f84` en el contexto del proyecto `onb-swarm`. No es un modelo completo, sino un conjunto de pesos de adaptación entrenados para que el modelo base genere código en **Blood v0.0.25**, un lenguaje de programación publicado en diciembre de 2026 que no aparece en los datos de preentrenamiento de Qwen.

La variante publicada es la etiquetada como **FORK** (`arm_a_fork_p3b`), que aplica LoRA únicamente a las capas 14 a 27 (las capas 0 a 13 permanecen congeladas) con rango `r=64` y `alpha=128`. El adaptador añade 36.929.536 parámetros entrenables sobre el modelo base de 1.5B, con un total de 196 tensores y 147.744.416 bytes en `adapter_model.safetensors`. El repositorio ocupa 0,3 GB e incluye también `adapter.gguf` para su uso como cartucho de intercambio en caliente sobre CPU con `open-neural-bus.cpp`.

Su relevancia es acotada pero concreta: demuestra un caso de adaptación de bajo coste a un lenguaje nuevo con exposición nula en el modelo base, e incluye una evaluación "sealed" de 102 tareas con resultados reproducibles y análisis estadístico (McNemar). La licencia Apache-2.0 del adaptador y del modelo base facilita su reutilización y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | No disponible para el adaptador (36.929.536 entrenables); modelo base de 1.5B según su nombre comercial |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador (la SFT rica se entrenó con `max seq 4,096`; el contexto del modelo base no se detalla) |
| Tipos de cuantizacion | GGUF en `f32` (`--outtype f32`); los pesos LoRA en safetensors son `float32` con base `fp16` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT) y `adapter.gguf` (cartucho ONB / llama.cpp) |

## Arquitectura y entrenamiento
El adaptador es un LoRA estándar de tipo `CAUSAL_LM` con `r=64`, `alpha=128` y `dropout=0.05`. Se aplica sobre 98 módulos objetivo (`self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj`) en las capas 14 a 27, dejando congeladas las capas 0 a 13. El arranque en caliente proviene del adaptador EXP-010 Phase 2 Stage-B (`arm_a_fork`), seguido de una fase 3b de refresco con `stage_rich_sft`.

El entrenamiento utilizó el lenguaje Blood v0.0.25 (commit upstream `427981f4…`, MIT, del 26-12-2026) con particiones disjuntas por paquetes: `train_tasks_v2` con 5.828 tareas y 5.567 verificadas, `train_syntax_cpt` con 2,40M tokens, `dev` con 40 tareas/2 paquetes y un `test` sellado de 102 tareas/7 paquetes (87 solo compilación, 15 compilación y tests). La fase 2 consistió en 2 épocas de CPT y 1 época de SFT sobre tareas verificadas. La fase 3b añadió 1 época de refresco `std.*` (1.120.795 tokens) y 1 época de SFT con contexto enriquecido (1.500 filas / 5.105.404 tokens, enmascarado de pérdida solo sobre el objetivo, secuencia máxima de 4.096). No hubo entrenamiento ni ajuste sobre el test sellado, y la invariancia del selector sin fugas fue 102/102 PASS con 0 fugas del cuerpo objetivo.

## Capacidades
- Generación de código en Blood v0.0.25, un lenguaje publicado en diciembre de 2026 sin exposición previa en el modelo base.
- Edición y reparación de código asistida por herramientas deterministas del proyecto: `blood_autofix`, `BloodSymbolIndex` y `BloodOracle` (hasta 3 reintentos).
- Compilación asistida: el adaptador puede producir programas que compilan contra el binario binado de Blood v0.0.25 en determinados casos (hasta 22/102 en halo de compilación ≥0,60).
- Integración como adaptador PEFT en `transformers` y como cartucho GGUF de intercambio en caliente con `open-neural-bus.cpp` (v0.1.0, llama.cpp v1.2.0).
- No se documentan capacidades de tool calling, agentes autónomos, razonamiento multietapa genérico, visión, audio ni modo de pensamiento extendido.

## Casos de uso
- **Generación de programas en Blood dentro de flujos de investigación**: el adaptador permite pedir código Blood al modelo base en un pipeline de soporte (por ejemplo, en Jupyter o un script) y enlazarlo con el compilador binado de Blood v0.0.25 para obtener una señal de compilación inmediata; es útil para validar hipótesis sobre lenguajes emergentes sin coste de preentrenamiento.
- **Evaluación reproducible de adaptación a lenguajes nuevos**: el repositorio incluye particiones disjuntas y métricas de McNemar; sirve como plantilla para medir cuánto aprende un LoRA con exposición cero del lenguaje en el base.
- **Reparación automática de compilación en un pipeline de CI/CD**: integrar `blood_autofix`, `BloodSymbolIndex` y `BloodOracle` con un máximo de 3 reintentos permite subir a cerca del 21,6% de compilación exitosa en el split sellado; encaja como paso de evaluación en un job de CI dedicado a Blood.
- **Estudio de la profundidad del adaptador en LoRA**: al publicarse la variante FORK (solo capas 14-27) y existir una variante `full` (25/102 pass frente a 18/102), el repo permite comparar estrategias de congelación de capas a igualdad de datos de entrenamiento.
- **Despliegue en CPU con vecinos de peso variable**: `adapter.gguf` permite cargar y descargar el adaptador en caliente sobre `open-neural-bus.cpp` sobre CPU sin recargar el modelo base, útil en entornos con poca memoria o sin GPU.
- **Enseñanza y formación sobre PEFT**: el README documenta los hashes SHA256, los byte counts, la conversión con `convert_lora_to_gguf.py` y la verificación `max_abs_diff = 0.0` entre PEFT y GGUF, lo que sirve como ejemplo práctico de auditoría de adaptadores.

## Benchmarks y rendimiento

Los resultados publicados corresponden al split sellado (n=102, T4×2, 3,486 h, Modal $0,00) y se refieren al adaptador en combinación con las herramientas deterministas de `onb-swarm`:

| Etapa | Pass completo (1,00) | Compilación ≥0,60 | Compilación + test (de 15) | Compilación + test pass (de 15) |
| :--- | ---: | ---: | ---: | ---: |
| rich_single (solo adaptador) | 10/102 (9,8%) | 11/102 (10,8%) | 1/15 | 0/15 |
| + blood_autofix (0 tokens LLM) | 10/102 (9,8%) | 11/102 (10,8%) | 1/15 | 0/15 |
| final (+autofix + SymbolIndex + BloodOracle ≤3 reintentos) | 18/102 (17,6%) | 22/102 (21,6%) | 4/15 | 0/15 |

Comparativas estadísticas indicadas por el autor (McNemar exacto pareado):
- final frente a single: pass 18 frente a 10 (p = 0,0078125); compilación 22 frente a 11 (p = 0,000976562).
- final frente a Base best (+autofix, sin reintentos LLM): pass 18 frente a 8 (p = 0,0524788); compilación 22 frente a 9 (p = 0,0146333).
- adaptador single-pass frente a Base: pass (p = 0,814529) y compilación (p = 0,814529), sin diferencia significativa.
- full frente a fork final: pass 25 frente a 18 (p = 0,229523); compilación 29 frente a 22 (p = 0,264931), no significativo con n=102.

Referencia Base publicada: 8/102 (7,8%) pass y 9/102 compilación. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita para el adaptador; el modelo base Qwen2.5-Coder-1.5B-Instruct en `float16` ronda los 3 GB de pesos, y el adaptador añade 147.744.416 bytes (~0,14 GB) si se cargan todos sus tensores.
- GPU recomendadas: el entrenamiento y evaluación se realizaron en T4×2; el adaptador no añade requisitos específicos de GPU más allá del modelo base.
- Cabe en GPU de consumo: sí, siempre que el modelo base en `fp16` quepa (por ejemplo, RTX 3090/4090 o tarjetas de 8 GB en adelante); el adaptador no cambia de forma apreciable ese requisito.
- Opciones de despliegue: PEFT + `transformers` (carga del adaptador sobre Qwen2.5-Coder-1.5B-Instruct en `float16` con `device_map="auto"`), y `open-neural-bus.cpp` v0.1.0 sobre llama.cpp v1.2.0 en CPU usando `adapter.gguf` como cartucho.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `jrvr16f84/onb-swarm-blood-fork` | 36.929.536 entrenables (LoRA) sobre base 1.5B | No disponible | 18/102 pass, 22/102 compilación en split sellado Blood | Apache-2.0 | HF (98 descargas, 1 like) |
| Variante `full` del mismo proyecto (referencia del autor) | No disponible (2× parámetros entrenables frente a FORK, según el README) | No disponible | 25/102 pass, 29/102 compilación | Apache-2.0 (asumida del proyecto) | No disponible en este repositorio |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1.5B según nombre comercial | No disponible en la ficha | 8/102 pass, 9/102 compilación (referencia publicada en este entorno) | Apache-2.0 | HF |
| Otras alternativas LoRA para lenguajes nuevos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El adaptador, por sí solo, **no** mejora de forma significativa al modelo base en el split sellado (p = 0,814529 en pass y compilación); las ganancias reportadas (18/102) dependen del bucle determinista `blood_autofix` + `BloodSymbolIndex` + `BloodOracle` del proyecto `onb-swarm`.
- El adaptador no incluye el modelo base, la cadena de herramientas Blood binada, los datos de entrenamiento ni la partición de test sellada; sin ellos, los resultados reportados no son reproducibles en ese repo.
- En la variante del test, `blood_autofix` aceptó 0 correcciones (11/11 ediciones no mejoradas revertidas) y el bucle de reparación disparó 92 de 266 llamadas, con 42 rollbacks y 0 regresiones.
- La comparación `full` frente a `fork` está confundida por profundidad de capas y 2× parámetros entrenables, por lo que no puede atribuirse a una sola variable.
- Riesgo de alucinación de tokens o construcciones de Blood fuera del conjunto de entrenamiento (idioma de 2026, 0% de exposición en el base); la compilación y las pruebas son la verificación primaria.
- Idiomas soportados no disponibles; no hay evidencia de cobertura multilingüe en el cuerpo de esta ficha.
- Restricciones de licencia: Apache-2.0 en el adaptador y en el base; el compilador Blood es MIT; revisar compatibilidad en producción combinando ambas licencias.
- Condiciones de entrenamiento reportadas con 0 fugas del test sellado y selector invariance 102/102 PASS; cualquier uso en producción fuera del split documentado queda sin validar.
- Sesgos y datos de entrenamiento restringidos al dominio Blood; no se ha evaluado su comportamiento general fuera de ese lenguaje.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jrvr16f84/onb-swarm-blood-fork
- Repositorio del proyecto en GitHub: https://github.com/jrvrc/onb-swarm
- Herramienta `blood_oracle.py`: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_oracle.py
- Herramienta `blood_autofix.py`: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_autofix.py
- Herramienta `blood_symbol_index.py`: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_symbol_index.py
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- `open-neural-bus.cpp` (mencionado en el README; sin URL directa): no disponible
- Compilador Blood v0.0.25 (commit upstream `427981f4d5a53da52eaa1f70b75170bd23c2de46`): no disponible como URL
- Artículo o informe final de evaluación (`artifacts/final_test_report.md`): mencionado en el README sin enlace directo
