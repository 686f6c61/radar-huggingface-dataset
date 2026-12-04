# na0x2c6/Inkling-2-Mini-DFlash2-GGUF

## Resumen

Inkling-2-Mini-DFlash2-GGUF es la conversion a formato GGUF del modelo borrador (draft model) DFlash 2 de incoai, disenado para decodificacion especulativa sobre el modelo objetivo thinkingmachines/Inkling-2-Mini. No es un modelo autonomo: funciona exclusivamente emparejado con un GGUF del modelo objetivo dentro de llama.cpp, acelerando la generacion al proponer tokens que el modelo grande verifica en paralelo. El repositorio lo publica el usuario na0x2c6 y unicamente contiene los pesos convertidos, sin reentrenamiento alguno.

El modelo cuenta con 494.491.136 parametros (aproximadamente 494 millones), lo que lo situa en la categoria de modelos pequenos pensados para ejecutarse junto al modelo principal sin un coste de memoria significativo. Su relevancia es practica: permite reducir la latencia de inferencia de Inkling-2-Mini en configuraciones de llama.cpp, especialmente en tareas de edicion de texto donde la tasa de aceptacion del borrador es alta.

La conversion se realizo con el conversor que llama.cpp incorporo en el PR #33073, fusionado el 26 de noviembre de 2026, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 (modelo borrador para decodificacion especulativa, segun llama.cpp) |
| Parametros totales | 494.491.136 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (normas en F32), Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo borrador mas alla de su funcion: es un draft model de tipo DFlash 2, un esquema de decodificacion especulativa soportado por llama.cpp a traves del PR #33073. El modelo aplica una normalizacion de embeddings (`model.llm.embed_norm.weight`) sobre las representaciones del modelo objetivo, tensor que el conversor extrae del checkpoint de thinkingmachines/Inkling-2-Mini. Esto implica un acoplamiento estructural con el modelo objetivo: el borrador no puede operar de forma independiente.

No se ha reentrenado nada; los pesos son los originales de incoai/Inkling-2-Mini-DFlash2 en la revision 4f9088ea66c21f2b99ed657d1941c306b03e84d2. No hay informacion disponible sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La conversion a GGUF se realizo con `convert_hf_to_gguf.py --outtype bf16` desde llama.cpp en el commit 9fa7a33c, seguida de `llama-quantize` para Q8_0 y Q4_K_M; el proceso es reproducible byte a byte mediante `scripts/convert.sh`.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: propone secuencias que el modelo objetivo verifica, acelerando la inferencia cuando la tasa de aceptacion es alta.
- Edicion de texto y ficheros: en la prueba del autor, una peticion de editar un fichero y devolverlo alcanzo una tasa de aceptacion del borrador de 0.86-0.98 y una mejora de velocidad de aproximadamente 1,4x con n-max 7.
- Generacion fresca: la tasa de aceptacion se situo en 0.35-0.76, sin ganancia de velocidad frente a decodificacion sin borrador en el hardware probado.
- Integracion con llama.cpp mediante `llama-server` y las opciones `--model-draft`, `--spec-type draft-dflash2` y `--spec-draft-n-max`.
- No soporta tool calling, agentes, vision, audio ni modo thinking de forma autonoma; su unica funcion es asistir al modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion con llama.cpp: desplegar Inkling-2-Mini con este borrador para reducir la latencia en tareas de generacion donde la tasa de aceptacion sea alta, como edicion de codigo o transformacion de ficheros.
- Edicion de codigo asistida: en escenarios donde el modelo reescribe o modifica ficheros completos, la alta aceptacion observada (0.86-0.98) permite ganancias de velocidad de hasta 1,4x, adecuado para pipelines de refactorizacion automatizada.
- Servidores de bajo coste: al ocupar apenas 300 MB en Q4_K_M o 538 MB en Q8_0, el borrador cabe junto al modelo objetivo en equipos con memoria limitada, incluidos sistemas con GPU integrada.
- Despliegue en hardware de consumo: el autor lo probo en una GPU AMD integrada con Vulkan, lo que demuestra viabilidad en entornos sin GPU dedicada de gama alta.
- Experimentacion con decodificacion especulativa: util para investigadores que quieran medir tasas de aceptacion y ajustar n-max segun el tipo de peticion.
- Evaluacion de pipelines de llama.cpp: sirve como caso de referencia para validar builds que incluyan el PR #33073 antes de adoptar el esquema DFlash 2 en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las mediciones del autor en una GPU AMD integrada con Vulkan:

| Escenario | Tasa de aceptacion | Mejor n-max | Ganancia de velocidad |
|---|---|---|---|
| Generacion fresca | 0.35-0.76 | 1 (empate) o sin borrador | ninguna o negativa |
| Peticion de edicion de fichero | 0.86-0.98 | 7 | aproximadamente 1,4x |
| Smoke test (greedy) | 33 de 42 tokens aceptados | 3 | no medida |

## Requisitos de hardware

- VRAM adicional para el borrador: aproximadamente 300 MB en Q4_K_M, 538 MB en Q8_0 y 1 GB en BF16, sumados a la memoria del modelo objetivo.
- GPU recomendadas: no hay recomendaciones oficiales; el autor lo valido en una GPU AMD integrada con Vulkan. Cualquier GPU compatible con llama.cpp (NVIDIA, AMD, Apple Silicon) deberia funcionar.
- Cabe en GPU de consumo sin problema por su tamano, aunque el requisito real lo marca el modelo objetivo Inkling-2-Mini.
- Opciones de despliegue: llama.cpp (obligatorio, build con PR #33073; el autor uso master 9fa7a33c) mediante `llama-server`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: dependen del modelo objetivo y del tipo de peticion; la ganancia observada fue nula en generacion fresca y de aproximadamente 1,4x en edicion de ficheros con n-max 7.

## Comparativa con modelos similares

No se dispone de informacion sobre otros modelos borrador DFlash 2 comparables en la documentacion proporcionada. Como referencia de categoria, se compara con esquemas de decodificacion especulativa habituales en llama.cpp:

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-DFlash2 (este) | 494 M | no disponible | Borrador DFlash 2 para Inkling-2-Mini | Apache-2.0 |
| Borradores EAGLE/Medusa genericos | no disponible | no disponible | Decodificacion especulativa | variable |
| Decodificacion sin borrador | no aplica | no aplica | Inferencia estandar | no aplica |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con un GGUF de Inkling-2-Mini; no genera respuestas por si mismo.
- Requiere una build de llama.cpp que incluya el PR #33073; versiones anteriores no lo cargaran.
- El rendimiento depende fuertemente del tipo de peticion: en generacion fresca puede no aportar ninguna mejora e incluso ralentizar con n-max altos.
- El fichero BF16 no fue probado por el autor; solo Q8_0 y Q4_K_M se validaron con un smoke test.
- Las mediciones proceden de un unico equipo (GPU AMD integrada con Vulkan) y no son extrapolables a otros hardware sin validacion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del borrador; al heredar los pesos de incoai, cualquier sesgo del modelo base podria propagarse.
- Licencia Apache-2.0 permite uso comercial, pero el modelo objetivo Inkling-2-Mini tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/na0x2c6/Inkling-2-Mini-DFlash2-GGUF
- Modelo base (draft): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del modelo objetivo (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33073
