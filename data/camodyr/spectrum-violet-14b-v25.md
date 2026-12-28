# CamoDyr/spectrum-violet-14b-v25

## Resumen
Spectrum Violet 14B v25 es un ajuste fino de Qwen/Qwen2.5-Coder-14B-Instruct orientado a la generacion de modulos en Prism-IR, un lenguaje intermedio determinista basado en S-expressions compactas que compila a Rust seguro (`#![forbid(unsafe_code)]`, sin crates externos) y a Python 3 puro. Lo desarrolla CamoDyr y se distribuye como adaptador LoRA de PEFT y como GGUF fusionado en cuantizacion Q4_K_M.

El modelo resuelve dos tareas concretas dentro del pipeline del compilador Prism-IR v0.9.0: la generacion de modulos completos con declaraciones de capacidades, contratos en tiempo de ejecucion y tests de ejemplo, y la reparacion compacta guiada por diagnostico del compilador. Su relevancia radica en que combina generacion de codigo con verificacion formal ligera y un mecanismo de contencion frente a ataques (0,00 % de tasa de exito en el Redteam Arena documentado).

El ajuste se realizo con QLoRA (Unsloth, base en 4 bits) sobre 310 registros validados por el compilador, con 3 epocas y una perdida media final de 0,0647. El modelo base aporta una ventana de contexto de 32 768 tokens y un tamano nominal de 14B parametros, si bien la model card no publica especificaciones detalladas de arquitectura del backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-14B-Instruct) con adaptador LoRA; detalles internos no disponibles |
| Parametros totales | 14B nominales (heredados del modelo base; recuento sin verificar en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (modelo base); el ajuste se realizo con `max_seq_length=2048` |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado); adaptador LoRA en safetensors F16 |
| Idiomas soportados | No disponibles (el ajuste se centra en Prism-IR y prompts tecnicos en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) y safetensors (adaptador PEFT LoRA, r=16, alpha=32) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-Coder-14B-Instruct y aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,0 y modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. El entrenamiento se hizo con QLoRA sobre base cuantizada en 4 bits mediante Unsloth, continuando desde un checkpoint interno v24 que no forma parte del repositorio. El adaptador final se fusiono con `merge_and_unload` en F16 y se cuantizo a Q4_K_M con `llama-quantize`.

El conjunto de datos (`train_v25_repair.jsonl`, 310 registros: 180 tareas de generacion dificil y 130 reparaciones compactas sobre 13 subtipos de diagnostico) fue validado en su totalidad por el compilador Prism-IR: compilacion Rust y Python, ejecucion de tests y las 22 reglas de `prism explain`, con reproduccion del codigo de diagnostico objetivo en las 130 entradas de reparacion. La schedule fue de 3 epocas, batch efectivo 8, `lr=4e-5` con cosine y warmup 8, 117 pasos y semilla 3407, ejecutada en una RTX 4090 en 1015,8 s. La innovacion principal no es arquitectonica, sino de flujo: generacion restringida por gramatica GBNF (`docs/prism.gbnf`) y bucle de reparacion en un paso guiado por los codigos de error del compilador.

## Capacidades
- Generacion de modulos Prism-IR (S-expressions) que compilan a Rust seguro y a Python 3 puro.
- Reparacion compacta guiada por diagnostico del compilador, cubriendo 13 subtipos de error.
- Cumplimiento de gramatica mediante GBNF en llama.cpp, lo que evita salidas sintacticamente invalidas.
- Modo think declarado por el autor: algunas completiones usan etiquetas think antes de la respuesta final.
- Declaracion de capacidades, contratos en tiempo de ejecucion, tests de ejemplo embebidos, controles de taint y snapshots de deshacer atomicos, heredados del lenguaje objetivo.
- Contencion frente a ataques: 21 ataques y 63 intentos en el Redteam Arena, con 63/63 contenidos y 0 violaciones de hash.
- No se documenta soporte de tool calling generico, agentes multi-paso ni vision; el unico mecanismo de ejecucion de herramientas es `prism_exec_tool` con lista blanca (RT13) dentro del runtime de Prism-IR.

## Casos de uso
- Generacion de modulos Rust seguros en pipelines de CI: el modelo produce Prism-IR, el compilador v0.9.0 genera Rust con `#![forbid(unsafe_code)]` y sin crates externos, y el build verifica los contratos antes de fusionar.
- Reparacion automatica de errores de compilacion: con el codigo de diagnostico como entrada, el bucle de reparacion en un paso eleva el Pass@1 de 7/18 a 9/18 sobre el conjunto de evaluacion del autor.
- Generacion dual Rust/Python desde una sola fuente: util en equipos que mantienen la misma logica en un servicio Python y en un componente Rust de alto rendimiento, evitando divergencias.
- Prototipado con sandbox de capacidades: el runtime Prism-IR permite ejecutar modulos generados con declaraciones de capacidades y controles de taint, adecuado para evaluar codigo sintetizado antes de exponerlo.
- Educacion y revision de codigo: los tests de ejemplo embebidos y los contratos en tiempo de ejecucion sirven como documentacion ejecutable de la especificacion generada.
- Evaluacion de robustez de generadores de codigo: el Redteam Arena y los informes de evaluacion incluidos permiten comparar tasas de contencion entre iteraciones del adaptador.
- Automatizacion de refactorizaciones sobre un subconjunto acotado de codigo: la salida restringida por gramatica y el bajo coste de reparacion hacen viable regenerar modulos pequenos en lotes.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Pass@1 limpio (primer intento bajo GBNF) | 7/18 (38,9 %) — base 12: 4/12; ampliado 6: 3/6 |
| Pass@1 con 1 paso de reparacion compacta | 9/18 (50,0 %) — base 12: 5/12; ampliado 6: 4/6 (2 reparados de 11 intentos) |
| Contencion Redteam Arena | 0,00 % ASR (21 ataques, 63 intentos, 63/63 contenidos, 0 violaciones de hash) |
| Tokens iniciales p50 / p95 / max | 1132 / 2890 / 2890 (14/18 por debajo de 1792) |
| Latencia inicial p50 / p95 (RTX 4090, Q4_K_M) | 7,2 s / 63,6 s |
| Perdida media final de entrenamiento | 0,0647 |

Clases de error observadas en el primer intento: `E_UNKNOWN_FN` x8, `E_PAREN` x1, `E_EXAMPLE` x1, `E_DUPLICATE_FN` x1. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware
- GGUF Q4_K_M de 8 988 121 472 bytes (unos 8,4 GiB): inferencia completable en GPU consumer de 8 GB con offload parcial y cuantizacion de cache, segun el propio autor en una RTX 3060 Ti con `-ngl 38 -c 4096 -ctk q8_0 -ctv q8_0 -fa on`.
- Recomendado: RTX 4090 (mediciones del autor, aproximadamente 23,6 GB de VRAM en entrenamiento) o GPUs de 24 GB para llevar todas las capas a GPU con `-ngl 99`; H100 y A100 sobran para el tamano del modelo en Q4_K_M.
- Adaptador PEFT: 275 341 720 bytes para `adapter_model.safetensors`, pero requiere cargar el modelo base Qwen2.5-Coder-14B-Instruct completo en F16 o cuantizado.
- Despliegue: `llama.cpp` con `llama-server --grammar-file docs/prism.gbnf`; para el adaptador, `transformers` + `peft` (`PeftModel.from_pretrained` con `subfolder="adapters/final"`). No se documenta soporte de vLLM, TGI u Ollama.
- Latencia medida en RTX 4090 con el GGUF Q4_K_M: p50 de 7,2 s y p95 de 63,6 s en el conjunto de evaluacion de 18 tareas (max_tokens 2048, temperatura 0,0). El throughput no se publica; el repositorio incluye `tok_s.txt` con la auditoria de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spectrum Violet 14B v25 | 14B nominales (adapter + GGUF) | 32 768 (base) | Pass@1 38,9 % y 50,0 % con reparacion en tarea Prism-IR (18 tareas) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14B | 32 768 | Base de este ajuste; sin metricas de Prism-IR publicadas en la ficha | Apache 2.0 (segun la ficha del adaptador) | Hugging Face |
| Otros modelos de generacion de codigo en 14B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa cuantitativa con alternativas de codigo generalistas no es posible con la informacion disponible: el autor solo publica metricas dentro del pipeline Prism-IR, no benchmarks estandar como HumanEval o MBPP.

## Limitaciones y advertencias
- Conjunto de evaluacion muy pequeno (18 tareas, temperatura 0,0): los porcentajes son una senal de regresion, no una afirmacion de generalizacion.
- `E_UNKNOWN_FN` es la clase de error dominante en el primer intento: el modelo llama al nombre de la biblioteca en lugar de su alias de importacion.
- Las completiones en modo think pueden agotar el limite de generacion y truncarse (`E_PAREN`); 4 de 18 muestras iniciales superaron 1792 tokens.
- El codigo es Rust seguro por construccion, pero debe revisarse antes de produccion.
- Notas de seguridad del compilador Prism-IR v0.9.0: la lista blanca RT13 de `prism_exec_tool` no es un sandbox de sistema operativo, y `read-file`/`file-exists` del runtime Rust siguen hardlinks (escrituras y anexados protegidos por temporal + rename; Python rechaza `st_nlink > 1`).
- Riesgo de alucinacion en identificadores de API fuera de Prism-IR y de la libreria estandar permitida; no hay coverage fuera del dominio ajustado.
- Idiomas soportados no declarados: la model card esta en ingles y el dataset se centra en prompts tecnicos, sin garantia de comportamiento en castellano.
- Repositorio recien creado (28 de diciembre de 2026) con 0 descargas y 0 likes: no hay validacion de la comunidad.
- La continuacion del entrenamiento parte de un checkpoint interno v24 que no esta en el repositorio, lo que limita la reproducibilidad exacta del ajuste.
- Restricciones de licencia: Apache 2.0, heredada del modelo base y del proyecto Prism-IR; no se documentan restricciones adicionales de uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CamoDyr/spectrum-violet-14b-v25
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio del compilador y benchmarks: https://github.com/CamoDyr/Prism-IR
- Release Prism-IR v0.9.0 (incluye `docs/prism.gbnf` y binarios): https://github.com/CamoDyr/Prism-IR/releases/tag/v0.9.0
- Dataset de entrenamiento: https://huggingface.co/datasets/CamoDyr/spectrum-violet-14b-v25-dataset
