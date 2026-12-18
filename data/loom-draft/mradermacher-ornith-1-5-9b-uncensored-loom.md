# loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom

## Resumen

`loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom` es un paquete de ejecucion en formato Loom (`.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `mradermacher/Ornith-1.5-9B-uncensored-GGUF`, en concreto la cuantizacion `Ornith-1.5-9B-uncensored.Q4_K_M.gguf`. Lo publica la organizacion `loom-draft` y se ha producido con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), orientada al ecosistema Loom y a GPUs AMD con arquitectura Strix Halo.

El modelo subyacente es un transformer de aproximadamente 9.000 millones de parametros, afinado para retirar los mecanismos de rechazo del modelo original (variante "uncensored"). Su relevancia actual es de infraestructura mas que de modelado: el paquete demuestra la portabilidad de un GGUF Q4_K_M a un runtime alternativo a llama.cpp sobre ROCm, con mejoras medidas de hasta el 54 % en prefill frente a llama.cpp ROCm en el mismo hardware.

Se trata, no obstante, de un runtime en estado de borrador: los programas se generaron contra una revision concreta de `ROCm/hrx-system` con backports de `loom-port`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; modelo base de ~9B) |
| Parametros totales | ~9.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom se genera a partir de esa cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `model.json` (paquete Loom) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Ornith-1.5-9B-uncensored: no se detallan el tipo de atencion, el numero de capas, la dimension de los estados ocultos ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF o DPO). Lo unico confirmado es que se trata de un modelo de ~9B parametros distribuido en GGUF y que existe una variante "uncensored", lo que implica un ajuste fino orientado a reducir los rechazos del modelo original.

El componente tecnico destacable de este repositorio es el propio paquete Loom: `loom-port` traduce el GGUF a programas `.loom` ejecutables sobre `hrx-system` (ROCm), con un preset que fija el pool de memoria (`--pool_backing=fixed`) y habilita espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica. El repositorio no incluye evidencia de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`): todas figuran como "no evidence".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, segun el preset de Loom.
- Salida limitada a 4.096 tokens por respuesta en la configuracion del preset.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento y modo thinking: no determinado; el campo de esfuerzo de razonamiento figura como no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada y salida de audio: no aplicable.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en un equipo con memoria unificada, usando `lemonade pull` o `loom-serve`, sin depender de CUDA ni de llama.cpp.
- Procesamiento de documentos largos de hasta ~32k tokens: el benchmark muestra 1.258,2 tok/s de prefill a 32k y 32,5 tok/s de decodificacion con ese contexto, lo que lo hace util para resumir o extraer informacion de contratos, informes o articulos extensos en local.
- Generacion de codigo asistida sin censura de contenido: al ser una variante uncensored, puede emplearse en entornos de desarrollo donde se necesita que el modelo no rechace peticiones sobre seguridad ofensiva o analisis de vulnerabilidades; requiere revision humana del resultado.
- Prototipado de agentes conversacionales en un solo hilo: con 40.960 tokens de contexto y API estilo OpenAI, sirve para probar flujos multi-turno antes de escalar a infraestructura de produccion.
- Evaluacion comparativa de runtimes: el propio repositorio documenta el uso de este paquete para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, util para equipos que evaluan motores de inferencia en AMD.
- Experimentacion con modelos sin filtros en investigacion de alineacion: la variante uncensored permite estudiar diferencias de comportamiento frente al modelo original en tareas de red teaming y analisis de sesgos.
- Despliegue en entornos air-gapped: al ser un paquete local con pesos GGUF y licencia MIT, puede instalarse en maquinas sin acceso a internet para tareas de generacion de texto internas.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 39,7 | +1 % |
| Decodificacion, contexto de 2k | 38,9 | +1 % |
| Decodificacion, contexto de 32k | 32,5 | +0 % |
| Prefill, documento de 1k | 1.611,5 | +54 % |
| Prefill, documento de 2k | 1.651,4 | +52 % |
| Prefill, documento de 8k | 1.578,9 | +44 % |
| Prefill, documento de 16k | 1.478,8 | +40 % |
| Prefill, documento de 32k | 1.258,2 | +30 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de rendimiento de inferencia, no de calidad del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de ~9B ocupa aproximadamente 5-6 GB de pesos, pero la model card no publica la cifra.
- GPU objetivo: AMD Strix Halo con ROCm; las mediciones se realizaron en runners AMD DevLab Dispatch (dispositivo X2-LA03-S03-D01) a 85 W.
- Compatibilidad con GPU de consumo NVIDIA: no disponible; el paquete Loom esta orientado a `amdgpu://` y no se documenta soporte CUDA.
- Opciones de despliegue: Lemonade (`lemonade pull`), `loom-serve` con `hrx-loom[hf]==0.3.0` (requiere compilar desde el commit `c78994a957` de `loom-port` para este borrador), y llama.cpp ROCm como alternativa usando el GGUF original.
- Configuracion recomendada por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: ver tabla de benchmarks; la decodificacion ronda los 39 tok/s en contexto corto y el prefill supera los 1.600 tok/s en documentos de 1k-2k.
- Concurrencia limitada a una peticion simultanea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-uncensored (paquete Loom) | ~9B | 40.960 tokens | MIT | `.loom` + `model.json` sobre hrx-loom/ROCm | Borrador, solo AMD, sin evidencia de correccion |
| mradermacher/Ornith-1.5-9B-uncensored-GGUF | ~9B | no disponible | MIT | GGUF | Modelo base del paquete; ejecutable en llama.cpp |
| llama.cpp ROCm b1411 (motor, mismo GGUF) | ~9B | 65.536 tokens configurados (`-c 65536`) | MIT | GGUF | Referencia de rendimiento: hasta 54 % menos en prefill |

No se dispone de datos de benchmarks de calidad ni de comparativas con otros modelos de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia de que la salida coincida con la de llama.cpp.
- Variante uncensored: el ajuste fino elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inexacto; no es adecuada para atencion al cliente ni para produccion sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier LLM de 9B, puede inventar hechos, citas y codigo.
- Capacidades no verificadas: tool calling, razonamiento y muestreo figuran como "not determined".
- Sin soporte de imagen en Loom, aunque el modelo original la admite.
- Idiomas no declarados: no hay garantia de rendimiento en castellano ni en otros idiomas distintos del ingles.
- Concurrencia de una sola peticion: no apta para servir a multiples usuarios simultaneos sin escalar instancias.
- Hardware restringido: solo se ha validado en AMD Strix Halo con ROCm; el comportamiento en otras GPUs no esta documentado.
- Licencia MIT: permisiva para uso comercial, pero el modelo subyacente y sus datos de entrenamiento no se detallan, por lo que la procedencia de los pesos no esta verificada en esta ficha.
- Repositorio de 0,0 GB segun Hugging Face, lo que sugiere que los artefactos pueden no estar completos o se sirven por otra via.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Ornith-1.5-9B-uncensored-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50198836868
