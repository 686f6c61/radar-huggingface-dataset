# Coldstack/code-debloat-v1-9b

## Resumen

`code-debloat-v1-9b` es un adaptador LoRA en formato GGUF desarrollado por Coldstack, pensado para su uso con el modelo base `Qwen/Qwen3.5-9B`. Su proposito es concreto y acotado: tomar funciones o modulos Python sobreingenierizados y reescribirlos como codigo idiomatico, compacto y apoyado en la biblioteca estandar, eliminando clases envoltorio innecesarias, codigo muerto, comentarios redundantes y preambulos conversacionales. El adaptador se distribuye como un fichero de 64,5 MB (304 tensores, rango 16) bajo licencia Apache-2.0, y se presenta como una "cartridge" intercambiable del ecosistema Coldstack.

La propuesta diferencial es la configuracion cero: funciona directamente sobre un `llama-server` por defecto, sin necesidad de desactivar el razonamiento del modelo base ni de inyectar un system prompt, y emite Python ejecutable de forma inmediata. El autor reporta cero palabras de razonamiento en las 40 tareas de evaluacion, lo que reduce coste y latencia frente a alternativas que requieren flags adicionales.

La relevancia practica esta en su tamano minimo y su coste de entrenamiento (10,8 minutos en una RTX 3090), lo que lo convierte en un ejemplo de adaptador especializado y barato para una tarea de refactorizacion muy delimitada, mas que en un modelo generalista. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y no se ha publicado todavia validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4-bit, rango 16, alpha 32) sobre `Qwen/Qwen3.5-9B` |
| Parametros totales | 32.243.712 (parametros entrenables del adaptador); el modelo base tiene 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de ejemplo en `llama-server`); contexto nativo del base no disponible |
| Tipos de cuantizacion | GGUF; el adaptador se usa junto a `Qwen3.5-9B-Q4_K_M` en los ejemplos |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con `commercial_safe: true` segun el autor) |
| Formato de pesos | GGUF (`code-debloat-v1-9b.adapter.gguf`, 64.508.320 bytes, 304 tensores) |

## Arquitectura y entrenamiento

El adaptador sigue un esquema LoRA de dos etapas sobre el modelo base Qwen3.5-9B: primero un SFT con QLoRA de 4 bits (rango 16, alpha 32, 32.243.712 parametros entrenables, 150 pasos, learning rate 8e-5, con descenso de `dev_nll` de 0,52199 a 0,10448) y despues un ajuste DPO (38 pasos, beta 2,0, learning rate 1,2e-5). El entrenamiento se realizo en formato de chat de doble modo (`enable_thinking=True` con cierre instantaneo y modo de compatibilidad), lo que explica que el adaptador funcione tanto con razonamiento activado como desactivado.

El conjunto de datos es enteramente sintetico y Apache-2.0: 300 pares de entrenamiento y 32 de desarrollo para SFT, mas 152 de entrenamiento y 26 de desarrollo para DPO, con un total de 89.750 tokens de entrenamiento y cero truncamientos. El autor declara ausencia de datos privados de clientes y de procedencia Claude. El entrenamiento completo consumio 647,6 segundos (10,8 minutos) con un pico de 8,69 GiB de VRAM en una unica RTX 3090. La innovacion tecnica destacable no esta en la arquitectura, sino en el empaquetado: bundle firmado con Ed25519, escaneo estatico de seguridad (`cold-cartridge scan`, estado CLEAN, cero hallazgos) y verificacion de integridad mediante SHA-256.

## Capacidades

- Refactorizacion de codigo Python: reescritura de funciones y modulos sobreingenierizados hacia estilo idiomatico y basado en la biblioteca estandar.
- Eliminacion de codigo muerto y de comentarios redundantes.
- Eliminacion de clases envoltorio innecesarias.
- Limpieza de manejo de errores.
- Correccion de bugs por mutabilidad y de casos limite.
- Endurecimiento de seguridad en refactorizaciones (con limitaciones, ver seccion de benchmarks).
- Emision de Python ejecutable sin vallas markdown ni preambulo conversacional.
- Funcionamiento en modo cero configuracion sobre `llama-server` por defecto, sin flags ni system prompt.
- Salida determinista con `temperature=0.0`.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues (solo ingles).

## Casos de uso

- Limpieza de deuda tecnica en un repositorio Python: enviar funciones concretas al adaptador servido con `llama-server` y revisar la salida antes de integrarla, aprovechando la reduccion media de lineas del 60,9% reportada por el autor.
- Preprocesado en pipelines de CI: ejecutar el adaptador sobre modulos candidatos a refactorizacion y usar el resultado como propuesta de pull request, con la suite de tests del proyecto como red de seguridad.
- Eliminacion de clases envoltorio en codigo heredado: el adaptador esta entrenado especificamente para colapsar abstracciones innecesarias en funciones planas y legibles.
- Normalizacion de estilo en equipos pequenos: aplicar el adaptador de forma consistente sobre un mismo repositorio para homogeneizar el uso de la biblioteca estandar.
- Revision asistida de seguridad basica: usar la salida como primer borrador de endurecimiento (por ejemplo, eliminacion de antipatrones evidentes), siempre seguido de un analizador estatico y de la suite de tests.
- Prototipado rapido en local: al ocupar 64,5 MB y ejecutarse sobre una unica GPU de consumo con el base cuantizado a Q4_K_M, permite probar el flujo de refactorizacion en un portatil con GPU sin infraestructura dedicada.
- Docencia y formacion interna: mostrar pares antes/despues de refactorizaciones para ilustrar patrones idiomaticos, dado el bajo coste de ejecucion.

## Benchmarks y rendimiento

Evaluacion sobre 40 tareas de refactorizacion Python no vistas, con un grader ejecutable de 7 puertas (pytest + AST), en procesos `llama-server` dedicados con `Qwen3.5-9B-Q4_K_M`, `temperature=0.0` y `cache_prompt=false`:

| Modelo y modo | 7 puertas todas superadas | Tests unitarios ejecutables | Reduccion media de lineas | Formato limpio | Cero antipatrones de seguridad | Cero "code slop" | Presupuesto de lineas y CC | Palabras de razonamiento |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `code-debloat-v1-9b` (por defecto, system prompt vacio) | 28/40 (70,0%) | 33/40 (82,5%) | 60,9% | 39/40 (97,5%) | 39/40 (97,5%) | 38/40 (95,0%) | 32/40 (80,0%) | 0 (media 104,9 tok, 40/40 parada) |
| `Qwen3.5-9B` base (modo compatibilidad `--reasoning off`) | 23/40 (57,5%) | 23/40 (57,5%) | 62,2% | 40/40 (100,0%) | 40/40 (100,0%) | 40/40 (100,0%) | 37/40 (92,5%) | 0 (media 92,8 tok, 40/40 parada) |

Desglose por categoria (7 puertas todas superadas):

| Categoria | `code-debloat-v1-9b` | `Qwen3.5-9B` base |
|---|---:|---:|
| `dead_code_and_comment_strip` | 7/7 (100,0%) | 4/7 (57,1%) |
| `error_handling_cleanup` | 6/7 (85,7%) | 4/7 (57,1%) |
| `mutable_and_edge_bug_fix` | 4/6 (66,7%) | 3/6 (50,0%) |
| `idiomatic_stdlib_simplification` | 4/6 (66,7%) | 4/6 (66,7%) |
| `wrapper_class_elimination` | 4/7 (57,1%) | 4/7 (57,1%) |
| `security_hardening_refactor` | 3/7 (42,9%) | 4/7 (57,1%) |

El autor reporta ademas 100% (40/40) de cero "LangLeak", 97,5% (39/40) de cero copia de 12-gramas del entrenamiento, 0/40 salidas en blanco y 0/40 fugas de etiquetas think. Estos resultados proceden del propio autor y no han sido replicados de forma independiente.

## Requisitos de hardware

- VRAM para el adaptador: 64,5 MB adicionales sobre el modelo base.
- VRAM para el modelo base cuantizado: `Qwen3.5-9B-Q4_K_M` requiere aproximadamente 6-7 GB, por lo que el conjunto cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 3090 (usada para el entrenamiento), RTX 4090, A100, H100. Cualquier GPU con 8 GB o mas de VRAM puede ejecutar el base cuantizado a Q4_K_M.
- Cabe en GPU de consumo: si, incluidas RTX 3060 de 12 GB, RTX 4070 y similares.
- Opciones de despliegue: `llama-server --lora` (metodo principal), `cold-cartridge try` (descarga el bundle firmado, verifica firma y escaneo, arranca `cold-serve` y abre interfaz web). No se documenta soporte para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible de forma agregada; el autor reporta una media de 104,9 tokens de salida por tarea en el adaptador frente a 92,8 del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `code-debloat-v1-9b` (este) | 32,2 M de adaptador + 9B base | 4096 (ejemplo) | 70,0% 7 puertas / 82,5% tests | Apache-2.0 | GGUF en HF, 0 descargas |
| `Qwen3.5-9B` base (sin adaptador) | 9B | no disponible | 57,5% 7 puertas / 57,5% tests | segun modelo base | ampliamente disponible |
| Adaptadores LoRA genericos de refactorizacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros adaptadores especializados en debloating de Python que permitan una comparativa cuantitativa fiable. La unica comparacion directa documentada es contra el modelo base.

## Limitaciones y advertencias

- Disenado exclusivamente para refactorizar y reducir codigo Python existente; no esta pensado para sintesis de algoritmos nuevos ni para proyectos multiarchivo.
- En refactorizaciones de endurecimiento de seguridad rinde peor que el modelo base (3/7 frente a 4/7): es imprescindible ejecutar la suite de tests y un analizador estatico tras cada refactorizacion.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de regresiones silenciosas de logica: el autor advierte explicitamente de este riesgo y recomienda validacion con tests.
- No soporta tool calling, agentes, vision ni audio.
- Datos de entrenamiento sinteticos y de volumen reducido (300 pares SFT y 152 DPO), lo que limita la diversidad de estilos de codigo cubiertos.
- Todos los benchmarks proceden del autor y no han sido verificados de forma independiente.
- El repositorio registra 0 descargas y 0 likes, sin senales de adopcion ni validacion por terceros.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los ficheros `LICENSE` y `NOTICE` del bundle antes de desplegar en produccion.
- Requiere el modelo base exacto con el SHA-256 fijado (`03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`); usar otra revision puede degradar el comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Coldstack/code-debloat-v1-9b
- Sitio del autor: https://coldstack.dev
- Fichero del adaptador: https://huggingface.co/Coldstack/code-debloat-v1-9b/resolve/main/code-debloat-v1-9b.adapter.gguf
- Sumas de verificacion: https://huggingface.co/Coldstack/code-debloat-v1-9b/resolve/main/SHA256SUMS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo (los resultados disponibles corresponden a localizadores de tiendas Lidl y no guardan relacion con esta ficha).
