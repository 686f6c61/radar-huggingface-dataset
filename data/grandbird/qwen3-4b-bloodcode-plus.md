# GrandBird/Qwen3-4B-BloodCode-plus

## Resumen

Qwen3-4B-BloodCode-plus es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B de 4.000 millones de parametros, desarrollado por el usuario GrandBird, especializado en el lenguaje de programacion de sistemas Blood (version v0.0.28) y en el kit de aceleracion para agentes BloodCode+. El modelo parte de la arquitectura Qwen3-4B y se entrena mediante un pipeline de tres etapas: QLoRA SFT, RLVR con rechazo on-policy y una etapa final de SFT expandido mas RLVR de 24 tareas, todo verificado contra el compilador real de Blood.

Su relevancia radica en que demuestra que un modelo de 4B puede pasar de un 0/20 a un 17/20 en tareas de codigo y reparacion de errores de compilacion de Blood, manteniendo un consumo de VRAM de aproximadamente 3,07 GiB en cuantizacion Q4_K_M y una velocidad de unos 45 tokens por segundo en una GPU de gama de entrada como la GTX 1650 Mobile. Incluye pesos GGUF listos para usar, adaptadores LoRA y gramaticas GBNF para decodificacion restringida, lo que lo hace directamente desplegable en llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-4B) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de ejemplo en llama.cpp con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M incluida; el autor menciona Q5_K_M, Q6_K, Q8_0 y bf16 como opciones de re-cuantizacion desde `lora/` |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`qwen3-4b-bloodcode-plus-Q4_K_M.gguf`, 2,38 GiB) y LoRA PEFT (`lora/`, 137 MB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3-4B, un transformer de 4.000 millones de parametros, y se ajusta mediante LoRA con rango r=16 y alpha=32 sobre las proyecciones de atencion y MLP. El entrenamiento se realizo integramente en local sobre una NVIDIA GTX 1650 Mobile (4 GB de VRAM, sm_75) usando entropia cruzada por chunks de 64 tokens con mascara solo en las respuestas del asistente.

El proceso consta de tres etapas: primero, QLoRA SFT con 452 ejemplos curados de Blood v0.0.28 y BloodCode+ (stdx, reparacion, parches e idiomas), con val_loss de 1,5960 a 0,4452; segundo, RLVR con rechazo on-policy (RFT) usando rollouts Best-of-4 verificados por el harness del compilador `blood check`, `blood test` y `blood lint`, mezclados con anclas de replay; y tercero, SFT expandido con 649 ejemplos verificados mas RLVR de 24 tareas (18/24 resueltas en Best-of-4), alcanzando val_loss de 0,4103 y perplejidad de 1,51. Se emplea decodificacion restringida con gramaticas GBNF (`blood_patch.gbnf` y `blood_fn.gbnf`) para forzar ediciones quirurgicas y declaraciones validas.

## Capacidades

- Generacion de codigo en el lenguaje Blood v0.0.28 con sintaxis idiomatica y cero errores de lint.
- Reparacion quirurgica de errores de compilacion mediante ediciones `SEARCH/REPLACE` minimas.
- Decodificacion restringida con gramaticas GBNF para parches y declaraciones `fn`/`struct`/`test`.
- Razonamiento multi-paso guiado por el compilador (compiler-guided RLVR).
- Soporte de parcheo quirurgico con `blood_patch_fn` y `blood_patch.gbnf`, con aproximadamente un 89% menos de tokens de salida que las reescrituras completas de fichero.
- Capacidad de usar `blood map --sig` para reducir prompts en aproximadamente un 78%.
- Integracion con el ecosistema BloodCode+ (paquetes stdx, reparacion, parches e idioms).
- Generacion de texto conversacional en ingles.
- Compatibilidad con endpoints y con el modo no-thinking de Qwen3 (`enable_thinking: false`).

## Casos de uso

- Reparacion automatica de errores de compilacion en Blood: el modelo genera parches quirurgicos de aproximadamente 30 tokens (unos 0,65 s por correccion a 45 tok/s) usando `blood_patch.gbnf`, lo que permite integrarlo en un bucle de compilacion-reparacion sin reescribir ficheros completos.
- Generacion de codigo de sistemas en pipelines de CI/CD: con 0 errores de lint en 8/8 tareas de reparacion y 9/12 en codigo desde cero (Best-of-4 + BloodCode+), puede validar y corregir automaticamente codigo Blood en integracion continua.
- Asistente de desarrollo en entornos con recursos limitados: al caber en aproximadamente 3,07 GiB de VRAM con `-c 4096 -fa on` en una GTX 1650 Mobile, es adecuado para estaciones de trabajo modestas o portatiles.
- Agentes de programacion con decodificacion restringida: las gramaticas GBNF garantizan que las salidas cumplan la sintaxis de Blood, reduciendo alucinaciones de sintaxis de otros lenguajes (Rust, Go) que el modelo base producia en 12/12 casos.
- Generacion de declaraciones top-level validas (`fn`, `struct`, `test`): con `blood_fn.gbnf` se obtienen declaraciones sintacticamente correctas para scaffolding de modulos Blood.
- Evaluacion y prototipado de BloodCode+: el modelo sirve como referencia para medir mejoras en el kit de aceleracion de agentes, con metricas reproducibles sobre 20 tareas hold-out.
- Despliegue local en Ollama o LM Studio: el repositorio incluye un `Modelfile` con el prompt de sistema exacto de entrenamiento, lo que permite ejecutar el modelo con un solo comando en entornos de escritorio.

## Benchmarks y rendimiento

Resultados sobre 20 tareas hold-out estrictamente no vistas (12 de codigo Blood desde cero y 8 de reparacion de diagnosticos de compilador), verificadas contra el compilador Blood v0.0.28 real:

| Modelo / Configuracion | Runtime | Codigo (12) | Reparacion 0-Lint (8) | Total (20) | Tokens medios (Codigo / Reparacion) | Velocidad |
|---|---|---|---|---|---|---|
| Base Qwen/Qwen3-4B (stock) | PyTorch 4-bit | 0/12 (12/12 errores de sintaxis) | 0/8 | 0/20 (0%) | 97,2 / 64,8 | 6,45 tok/s |
| Stage-1 QLoRA SFT (`best_lora`) | PyTorch 4-bit | 5/12 (7 compilacion) | 8/8 | 13/20 (65%) | 81,0 / 29,4 | 4,29 tok/s |
| Stage-2 On-Policy RFT (`epoch_1`) | PyTorch 4-bit | 7/12 (9 +1-turno) | 7/8 | 14/20 (16/20 +1-turno) | 87,7 / 29,5 | 4,73 tok/s |
| Stage-3 Expanded SFT + 24-task RLVR (`lora/`) | PyTorch 4-bit | 7/12 (8 +1-turno) | 8/8 | 15/20 (75%) (16/20 +1-turno) | 82,5 / 29,4 | 4,38 tok/s |
| Stage-3 `Q4_K_M.gguf` (greedy + GBNF) | llama.cpp CUDA | 5/12 (7 +1-turno) | 7/8 | 12/20 (14/20 +1-turno) | 84,7 / 31,9 | 45,0 tok/s |
| Stage-3 `Q4_K_M.gguf` + Best-of-4 + BloodCode+ | llama.cpp CUDA | 9/12 | 8/8 | 17/20 (85%) | 84,7 / 31,9 | 44,8 tok/s |

Nota de velocidad del autor: el salto de aproximadamente 4,4-6,5 tok/s a unos 45 tok/s se debe a la fusion de LoRA, la cuantizacion a Q4_K_M.gguf y la ejecucion en llama.cpp nativo con CUDA, no al ajuste fino en si. La mejora real de extremo a extremo proviene de reducir 2,0-2,2 veces los tokens de salida en reparaciones (64,8 a 29,4-31,9), reducir aproximadamente 9,1 veces los tokens en parches quirurgicos (un 89% menos) y reducir aproximadamente 7,8 veces el tamano de los prompts (un 87% menos) con `blood map --sig`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,07 GiB con el GGUF Q4_K_M (2,38 GiB) usando `-c 4096 -fa on`.
- GPU recomendadas: el autor lo ejecuta en una NVIDIA GTX 1650 Mobile (4 GB de VRAM, sm_75); cabe en GPUs consumer de 4 GB o mas; para mayor throughput se pueden usar GPUs de gama superior (A100, H100, RTX 4090), aunque no se proporcionan datos especificos de rendimiento en esas tarjetas.
- Cabe en GPU consumer: si, en GTX 1650 Mobile (4 GB) y superiores.
- Opciones de despliegue: llama.cpp (verificado en b13854), Ollama (incluye `Modelfile`), LM Studio; tambien es posible fusionar y re-cuantizar desde `lora/` a Q5_K_M, Q6_K, Q8_0 o bf16.
- Latencia y throughput estimados: aproximadamente 45 tok/s en GTX 1650 Mobile con llama.cpp CUDA y Q4_K_M; aproximadamente 0,65 s por reparacion de unos 30 tokens; en PyTorch 4-bit el modelo base rinde 6,45 tok/s y el ajustado 4,29-4,73 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas Blood | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-BloodCode-plus | 4B | 4096 (configuracion de ejemplo) | 17/20 (Best-of-4 + BloodCode+); 15/20 en PyTorch 4-bit | apache-2.0 | GGUF + LoRA en Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | no disponible en la informacion | 0/20 (12/12 errores de sintaxis en codigo) | apache-2.0 | Hugging Face |
| Stage-1 QLoRA SFT (`best_lora`) | 4B | no disponible | 13/20 (65%) | apache-2.0 | incluido en el repositorio |
| Stage-2 On-Policy RFT (`epoch_1`) | 4B | no disponible | 14/20 (16/20 +1-turno) | apache-2.0 | incluido en el repositorio |

No se dispone de datos de comparacion con otros modelos de codigo de tamano similar (por ejemplo, CodeQwen o DeepSeek-Coder) en tareas de Blood, ya que no se han publicado resultados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente en ingles y en el lenguaje Blood; su conocimiento de otros lenguajes de programacion puede verse degradado respecto al modelo base.
- Riesgo de alucinacion: aunque las gramaticas GBNF reducen las alucinaciones de sintaxis, el modelo puede generar codigo Blood sintacticamente valido pero semanticamente incorrecto; se recomienda verificacion con el compilador en produccion.
- Limitaciones de contexto o idioma: solo soporta ingles; la ventana de contexto de ejemplo es de 4096 tokens, aunque el modelo base Qwen3-4B podria soportar mas sin datos confirmados en la informacion disponible.
- Restricciones de licencia: licencia apache-2.0, permisiva para uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe respetarse.
- Caveats para produccion: el rendimiento de 17/20 se obtiene con Best-of-4 y BloodCode+, no en una sola pasada; en modo greedy + GBNF el resultado baja a 12/20. La velocidad de 45 tok/s depende del hardware y de la cuantizacion Q4_K_M. El modelo fue entrenado en una GPU de 4 GB, lo que puede limitar la calidad frente a ajustes con mayores recursos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el; los datos de VRAM proceden de las mediciones del autor.

## Enlaces

- Hugging Face: https://huggingface.co/GrandBird/Qwen3-4B-BloodCode-plus
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio Blood: https://github.com/anomalyco/blood
- Repositorio BloodCode+: https://github.com/DENX380/BloodCode-plus
