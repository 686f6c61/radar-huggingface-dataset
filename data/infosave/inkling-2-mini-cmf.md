# infosave/Inkling-2-Mini-cmf

## Resumen

Inkling-2-Mini-cmf es la version cuantizada en formato CMF del modelo Inkling-2-Mini de Thinking Machines, un transformer MoE con capas en bucle (looped transformer) de 26,4B parametros totales y 3,4B activos por token (5,4B efectivos, ya que sus 12 capas centrales se ejecutan tres veces). El empaquetado lo firma el usuario infosave y usa el formato CMF propietario junto con el motor de inferencia cortiq, escrito en Rust sin Python ni framework de ML.

El modelo esta disenado para generacion de texto con capacidades de razonamiento y tool calling, soporta ingles, ruso y chino, y se distribuye bajo licencia Apache 2.0. Su relevancia practica esta en que comprime el modelo a 15,12 GB en cuantizacion q4tp (4 bits en expertos enrutados y matrices densas, 8 bits en la cabeza y el drafter), permitiendo ejecutarlo integramente en una GPU de 24 GB o incluso en tarjetas de 12 GB con desbordamiento de expertos a memoria host, con decodificacion especulativa DSpark que eleva el throughput hasta 70,8 tok/s en codigo sobre una NVIDIA L4.

La ficha describe tanto el modelo base (arquitectura, capacidades) como los detalles especificos de esta cuantizacion CMF, incluidos los resultados de perplejidad medidos frente a los pesos de referencia en f32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped transformer); 12 capas centrales ejecutadas 3 veces |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token (5,4B efectivos por el bucle) |
| Longitud de contexto | No disponible en la model card (se mencionan ventanas de evaluacion de 4 096 tokens y prompts de 32 768 tokens en las mediciones) |
| Tipos de cuantizacion | q4tp (4 bits en expertos enrutados y matrices densas; 8 bits en cabeza y drafter; f16 en embeddings; f32 en routers, convoluciones y gates) |
| Idiomas soportados | Ingles, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivo unico `Inkling-2-Mini-q4tp.cmf`, 15,12 GB); el modelo base usa NVFP4/MXFP8 en safetensors |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo de mezcla de expertos (MoE) con una innovacion estructural: sus 12 capas centrales se ejecutan tres veces por token, lo que eleva los parametros activos efectivos de 3,4B a 5,4B. El modelo base se distribuye con expertos enrutados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), y la release incluye un drafter DSpark (`mtp.safetensors`) de tres capas densas mas una cabeza recurrente que predice hasta siete tokens por adelantado para decodificacion especulativa.

La cuantizacion CMF decodifica los expertos NVFP4/MXFP8 y los recodifica en q4tp. Las proyecciones de atencion, su compuerta de salida y las proyecciones de posicion relativa se redondean con GPTQ sobre 3 072 tokens de prosa, Rust y Python ajenos a los textos de evaluacion. La cabeza queda en 8 bits, los embeddings en f16 y los routers, convoluciones, consultas de mezcla de bloques y compuertas de mensaje en f32. El drafter mantiene matrices en 8 bits y normas y recurrencia en f32. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en ingles, ruso y chino.
- Razonamiento (etiquetado como `reasoning` en los tags del modelo).
- Tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso: la model card menciona continuacion de chats y agentes leyendo solo lo nuevo, con 0,33 s para leer el paso posterior a una llamada a herramienta con 18 690 tokens retenidos en L4 (CUDA).
- Decodificacion especulativa DSpark en CUDA con decodificacion greedy (temperatura 0 o `--greedy`), con hasta siete tokens propuestos por ronda y retroceso automatico de los no aceptados.
- Ejecucion en multiples backends: CUDA y Vulkan en NVIDIA, Vulkan/DX12 en AMD e Intel, Metal en Apple silicon y CPU.
- Gestion de memoria para tarjetas menores que el archivo: los expertos enrutados se colocan en memoria host mapeada y los kernels los leen por el bus.
- Vision: el modelo base parece incluir torre de vision, pero la model card indica explicitamente que la torre de vision no esta incluida en este archivo CMF.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo, ya que en cada turno solo lee lo nuevo y la model card reporta 0,33 s de lectura tras una llamada a herramienta con 18 690 tokens retenidos en L4. El soporte de tool calling permite integrar consultas a sistemas internos.
- Generacion de codigo en produccion: con tool calling y razonamiento, puede integrarse en pipelines de CI/CD para revision, generacion de tests o explicacion de errores; la decodificacion especulativa DSpark alcanza 70,8 tok/s en codigo sobre una L4, lo que reduce la latencia percibida.
- Asistentes de agentes en local: al ejecutarse con cortiq en Rust sin Python ni framework de ML, es adecuado para despliegues en entornos con restricciones de dependencias, incluidas estaciones de trabajo con GPU consumer o Apple silicon (25,0 tok/s en MacBook Air M4 por Metal).
- Despliegue en hardware modesto: en una RTX 3060 de 12 GB con 64 GB de RAM y `CMF_MAX_SEQ=16384`, el modelo mantiene 63,3 tok/s de decodificacion y 1 175 tok/s de lectura de prompt de 4 096 tokens, lo que permite servir un MoE de 26,4B en una GPU de gama media.
- Procesamiento de documentos largos en ruso o chino: el soporte trilingue y las ventanas de evaluacion de 4 096 tokens lo hacen util para resumen o extraccion sobre textos en esos idiomas, aunque el contexto maximo no esta documentado en la ficha.
- Servicio de inferencia de alto throughput: en una NVIDIA RTX PRO 6000 Blackwell alcanza 220,1 tok/s (279,9 tok/s con DSpark en codigo) y 0,15 s para un prompt de 2 048 tokens, adecuado para cargas batch o servidores de generacion.
- Evaluacion de cuantizaciones y motores alternativos: la model card publica perplejidades comparables entre CUDA, Vulkan y Metal (diferencias inferiores al 0,1 %), lo que lo convierte en un caso de referencia para validar precision de motores de inferencia.

## Benchmarks y rendimiento

| Metrica | Inkling-2-Mini q4tp (CMF) | Referencia f32 (Transformers) |
|---|---|---|
| WikiText-2 perplexity (12 ventanas de 512 tokens) | 9,058 | 8,944 |
| WikiText-2 perplexity en Rust | 3,150 | 3,124 |
| WikiText-2 perplexity en Python | 2,864 | 2,851 |
| WikiText-2 perplexity (ventanas de 4 096 tokens) | 7,379 | 7,310 |

| Backend | WikiText-2 ppl | Ventanas de 4 096 tokens |
|---|---|---|
| CUDA (NVIDIA L4) | 9,058 | 7,379 |
| Vulkan (NVIDIA L4) | 9,058 | 7,376 |
| Metal (Apple M4) | 9,052 | 7,377 |

| Escenario | Throughput / latencia |
|---|---|
| NVIDIA L4, CUDA, 15,12 GB en tarjeta de 24 GB | 50,9 tok/s; prompt de 2 048 tokens en 1,30 s; 32 768 tokens en 31,5 s; escritura posterior a 39,1 tok/s con 15,9 GB ocupados |
| NVIDIA L4, DSpark en CUDA | 70,8 tok/s en codigo y 63,8 en JSON (frente a 49,5 sin DSpark) |
| NVIDIA RTX PRO 6000 Blackwell | 220,1 tok/s; prompt de 2 048 tokens en 0,15 s; 279,9 tok/s con DSpark en codigo |
| NVIDIA L4, Vulkan | 35,4 tok/s |
| MacBook Air M4 (24 GB), Metal | 25,0 tok/s; 10,3 tok/s en CPU |
| RTX 3060 12 GB (expertos en host), `CMF_MAX_SEQ=16384` | 1 175 tok/s de lectura de prompt de 4 096 tokens; 63,3 tok/s de decodificacion; 11,2 GiB de 12 usados; 4,9 GB de expertos en host |
| Mismo host RTX 3060, CPU | 7,2 tok/s |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para inferencia completa: 15,12 GB de pesos, con 15,9 GB de ocupacion medida en una L4 de 24 GB durante generacion.
- GPU recomendadas: NVIDIA L4 (24 GB), NVIDIA RTX PRO 6000 Blackwell, RTX 3060 de 12 GB con desbordamiento a RAM host (64 GB recomendados), Apple silicon (MacBook Air M4 de 24 GB).
- Cabe en GPU consumer: si, en tarjetas de 12 GB como la RTX 3060 mediante colocacion hibrida de expertos en memoria host; en tarjetas de 24 GB entra integro.
- Opciones de despliegue: motor cortiq (Rust) con backends CUDA, Vulkan, Metal y CPU; instalacion via `cargo install cortiq-cli --features cuda` o binarios precompilados para Linux, macOS y Windows; requiere cortiq 0.9.24 o superior.
- Variables de entorno relevantes: `CMF_GPU` (cuda/vulkan/metal/cpu), `CMF_MAX_SEQ`, `CMF_GPU_VRAM_MB`, `CMF_HYB_HOST_EXPERTS`.
- Latencia y throughput: ver tabla de benchmarks (desde 10,3 tok/s en CPU de M4 hasta 279,9 tok/s con DSpark en RTX PRO 6000 Blackwell).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-cmf (q4tp) | 26,4B totales / 3,4B activos (5,4B efectivos) | No disponible | Apache 2.0 | Hugging Face, formato CMF, motor cortiq |
| Inkling-2-Mini (base, f32/NVFP4/MXFP8) | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | Hugging Face, Transformers (PR #51050) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de otros modelos comparables de tamano o tarea similares; la unica comparacion disponible es frente al propio modelo base en f32.

## Limitaciones y advertencias

- La torre de vision del modelo base no esta incluida en este archivo CMF; no hay capacidades de vision en esta distribucion.
- Solo se soportan ingles, ruso y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion q4tp introduce una perdida medible de calidad: perplejidad WikiText-2 de 9,058 frente a 8,944 del modelo en f32 (un 1,3 % peor), y 7,379 frente a 7,310 en ventanas de 4 096 tokens.
- La decodificacion especulativa DSpark solo se activa en CUDA y con decodificacion greedy (temperatura 0 o `--greedy`); con muestreo aleatorio no aplica.
- El formato CMF y el motor cortiq son propietarios del empaquetador (infosave), no del autor original del modelo; la portabilidad a otros motores (vLLM, llama.cpp, Ollama, TGI) no esta documentada y en la practica requiere convertir los pesos.
- En tarjetas de 12 GB, parte de los expertos residen en memoria host y se leen por el bus PCIe; el rendimiento depende de la velocidad del bus y de la RAM disponible, y se rechaza un desbordamiento superior a tres cuartos de la memoria libre del host.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de lenguaje, requiere validacion en produccion.
- Sesgos conocidos no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Thinking Machines y del formato CMF antes de redistribuir.
- La longitud maxima de contexto no esta especificada en la ficha; las mediciones usan prompts de hasta 32 768 tokens, pero no se confirma que ese sea el limite soportado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/infosave/Inkling-2-Mini-cmf
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio CMF: https://github.com/infosave2007/cmf
- Pagina de releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
