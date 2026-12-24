# BlackwellBoy/Qwen4-35B-A3B-Optimus-Crime

## Resumen

Optimus Crime es un empaquetado optimizado y "uncensored" del modelo MoE Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos), publicado por el usuario BlackwellBoy el 13 de diciembre de 2026. No es un modelo entrenado desde cero: combina los pesos de atencion del post-entrenamiento Swift (UkisAI) con la edicion "Spellbreaker" de benthecarman aplicada como vector de tarea, y cuantiza los expertos enrutados a NVFP4 (W4A4) mediante NVIDIA Model Optimizer 0.48.0. El resultado se sirve con el motor qwengine sobre una unica RTX 5090 (32 GB), con decodificacion especulativa mediante la cabeza MTP publicada por Qwen el 7 de diciembre de 2026.

El objetivo del autor es ofrecer un despliegue de 35B activos de 3B con 524.000 tokens de contexto en 32 GB de VRAM y velocidad declarada de 753 tokens/s en codigo y 505 tokens/s en prosa en una RTX 5090. Frente a su build anterior (BE, mismo motor y misma ejecucion), el autor reporta un 7 % mas de velocidad de escritura, un 16 % menos de tokens de razonamiento y puntuaciones similares en GSM8K y MMLU.

Su relevancia practica reside en el empaquetado completo: repositorio de 51,2 GB con pesos en safetensors, overlay de atencion BF16 y drafter MTP separados, scripts de instalacion para Linux y Windows/WSL, servidor compatible con OpenAI en `127.0.0.1:8004` y perfiles de ejecucion (estandar y de codigo con entrada de imagen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe); atencion con 30 tensores GDN (`in_proj_qkv`, `in_proj_z`, `out_proj`) y 10 por proyeccion `q/k/v/o_proj` segun el post-entrenamiento Swift |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 524K tokens (segun ficha del autor) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 (W4A4); tabla n-gram en FP8; atencion y drafter MTP en BF16; etiquetado general "8-bit" con ModelOpt |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (la edicion Spellbreaker del vector de tarea se distribuye bajo MIT) |
| Formato de pesos | safetensors, con `model.safetensors.index.json` y ficheros auxiliares `swiftsb-attn.safetensors` y `mtp-1207.safetensors` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B (revision `e45bb952`, 7 de diciembre de 2026), un Mixture-of-Experts con 35B de parametros totales y 3B activos por token, licenciado Apache-2.0. Sobre esa base el autor aplica dos modificaciones de pesos: primero el post-entrenamiento Swift de UkisAI (`b4be5d49`), que ajusta 30 tensores GDN de atencion (10 `in_proj_qkv`, 10 `in_proj_z`, 10 `out_proj`) y 10 tensores de cada una de las proyecciones `q/k/v/o_proj`, orientado a reducir la longitud del razonamiento; despues la edicion "uncensored" de benthecarman (`93b43903`), incorporada como vector de tarea en fp32 (`Swift + (Spellbreaker − original)`) y redondeada a BF16.

La cuantizacion se aplica solo a los expertos enrutados: NVFP4 W4A4 desde el BF16 original, generada con NVIDIA Model Optimizer 0.48.0 (`56e8d564`), calibracion `local_hessian` y un conjunto de calibracion de 512 x 2.048 tokens; la tabla n-gram queda en FP8 y el resto de tensores conserva los bytes BF16 del original. Como innovacion operativa, el paquete incluye el drafter MTP de la actualizacion de Qwen del 7 de diciembre (31 tensores `mtp.*` en BF16) para decodificacion especulativa, y una superposicion de los 130 tensores de atencion Swift + Spellbreaker en BF16 (`swiftsb-attn.safetensors`, 2,56 GB) que el indice de safetensors redirige. No se documenta en la ficha un entrenamiento adicional con RLHF o DPO; los cambios de comportamiento provienen del post-entrenamiento Swift y del vector de tarea.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento ("thinking") acortado respecto al base por el post-entrenamiento Swift (el autor reporta un 16 % menos de tokens de razonamiento).
- Respuesta sin filtros de rechazo derivados de la edicion Spellbreaker (etiqueta `uncensored`), orientada a contenido que el modelo base declinaria.
- Razonamiento de multiples pasos y resolucion de problemas matematicos (puntuaciones reportadas similares a su build anterior en GSM8K y MMLU).
- Generacion y edicion de codigo y ficheros, con un perfil de ejecucion especifico ("coding profile") que habilita entrada de imagen y varias peticiones concurrentes.
- Decodificacion especulativa mediante la cabeza MTP de Qwen del 7 de diciembre, que acelera la generacion.
- Ventana de contexto de 524K tokens, lo que permite tareas de recuperacion dentro de documentos muy largos.
- Servidor compatible con OpenAI expuesto en `127.0.0.1:8004` para integracion con clientes existentes.
- No se documenta soporte explicito de tool calling, function calling, agentes ni vision en la informacion disponible (la entrada de imagen solo se menciona en el perfil de codigo).

## Casos de uso

- Sustitucion local de una API OpenAI: el instalador levanta un servidor compatible en `127.0.0.1:8004`, de modo que cualquier cliente ya escrito para la API de OpenAI puede apuntar a el sin cambios, con la ventaja de que los pesos residen en una unica RTX 5090.
- Procesamiento extenso de documentos y bases de codigo en una sola pasada: los 524K tokens de contexto permiten analizar repositorios y expedientes largos sin trocear, reduciendo errores de concatenacion de contexto.
- Generacion de codigo y edicion de ficheros asistidas: el perfil de codigo del instalador prioriza velocidad y concurrencia, y el modelo soporta mas de 700 tokens/s de generacion en codigo segun la medicion del autor, apto para autocompletado y refactorizacion interactiva.
- Analisis de contenido no censurado: para tareas de investigacion o moderacion sobre textos sensibles donde la negativa del modelo base impediria el trabajo, la edicion Spellbreaker elimina esos rechazos.
- Despliegue air-gapped y reproducible: el instalador verifica el digest SHA256 de cada shard y fija la revision a `42ff13d2`, lo que permite desplegar y reinstalar el mismo estado de pesos en entornos sin salida a internet.
- Evaluacion comparativa de cuantizacion: al mezclar NVFP4 en expertos con FP8 y BF16, sirve como caso de estudio de como la cuantizacion selectiva afecta a GSM8K/MMLU y a la velocidad en GPU Blackwell sin sacrificar la atencion en BF16.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Velocidad, codigo | 753 tokens/s | RTX 5090, Motor qwengine, misma ejecucion que el build BE |
| Velocidad, prosa | 505 tokens/s | RTX 5090, Motor qwengine |
| Ganancia en escritura | +7 % | Frente al build BE (mismo motor, misma ejecucion) |
| Reduccion de razonamiento | -16 % | Frente al build BE; tokens de razonamiento consumidos |
| GSM8K | Puntuacion similar a BE | No se publica el numero en la informacion disponible |
| MMLU | Puntuacion similar a BE | No se publica el numero en la informacion disponible |

No se han publicado resultados de benchmarks con cifras absolutas en la informacion disponible; los datos anteriores son las medidas de rendimiento y las comparaciones porcentuales incluidas en el fichero `evidence/5090.json` referenciado por el autor.

## Requisitos de hardware

- VRAM: el paquete esta disenado para caber en los 32 GB de una RTX 5090 con el contexto maximo de 524K tokens y los expertos en NVFP4; el repositorio ocupa 51,2 GB en disco (pesos BF16 de atencion y drafter incluidos).
- GPU recomendada: una RTX 5090 (Blackwell) de 32 GB, unica configuracion verificada por el autor. Existen builds hermanos para DGX Spark (Grand Theft Autoregressive, Swift Getaway) pero su estado en la ficha es privado o "coming soon".
- GPU de consumo: si, la RTX 5090; el requisito de NVFP4 (W4A4) depende de la arquitectura Blackwell, por lo que generaciones anteriores (RTX 4090, etc.) no son compatibles con este paquete sin recuantizar.
- Motor: qwengine en la revision `c1a62a3` (perfil estandar) o `9ebc60f` con el parche de perfil de codigo; se compila dentro del instalador con CUDA 13.4.92.
- Despliegue: scripts `install.sh` (Linux/WSL) e `install.ps1` (Windows/WSL que invoca el script hermano), servidor compatible con OpenAI en `127.0.0.1:8004`, opcion de servicio de usuario systemd y chequeo previo de tarjeta y driver.
- Latencia y throughput: tokens por segundo reportados en la seccion de benchmarks; no se detalla el tamano de lote ni la longitud de contexto en que se midieron.
- Entorno WinPS: `OC_DRY_RUN=1` para simular, `OC_HF_REVISION` para fijar la revision y `OC_GPU` para elegir indice de GPU fisica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Optimus Crime (Qwen4-35B-A3B) | 35B totales / 3B activos | 524K | 753 tok/s codigo, 505 tok/s prosa en RTX 5090 (medida del autor) | Apache-2.0 (vector Spellbreaker MIT) | publico en HF, 152 descargas, 3 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | publico en HF (revision `e45bb952`) |
| ukisai/Swift-Qwen4-35B-A3B | igual al base | no disponible | no disponible | Apache-2.0 | publico en HF |
| benthecarman/Qwen4-35B-A3B-uncensored (Spellbreaker) | igual al base | no disponible | no disponible | MIT (según la tabla del autor) | publico en HF |
| qwen4-be-5090 (build previo del autor) | igual al base | no disponible | 7 % mas lento en escritura y 16 % mas de razonamiento que Optimus Crime | Apache-2.0 | publico en GitHub y HF |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues en la informacion disponible.
- La edicion "uncensored" reduce las negativas del modelo; evaluada fuera de un marco controlado puede generar contenido ofensivo o incorrecto sin advertencias, y no es adecuada como asistente para usuarios finales sin moderacion previa.
- Riesgo de alucinacion propio de un modelo de 35B con 3B activos; las puntuaciones GSM8K y MMLU solo se describen como "similares" al build anterior, sin cifras absolutas, por lo que no hay evidencia publicada de robustez frente a benchmarks estandar.
- Requisito de hardware muy especifico: el formato NVFP4 W4A4 depende de Blackwell (RTX 5090), por lo que no es portable a GPUs Ampere o Ada sin recuantizar.
- Validacion limitada en contexto real: las pruebas del repositorio simulan herramientas y datos; la velocidad afirmada procede de un registro de medicion (`evidence/5090.json`), no de un harness independiente.
- La instalacion ejecuta scripts remotos (`curl | bash` o `irm | iex`) y compila codigo con una version concreta de CUDA 13.4.92; conviene auditar el script y fijar la revision antes de instalarlo en entornos compartidos.
- El servidor expone una API compatible con OpenAI en `127.0.0.1:8004` sin autenticacion descrita en la ficha; no debe exponerse a redes abiertas.
- La licencia Apache-2.0 del paquete no clarifica completamente la mezcla con las contribuciones MIT de Spellbreaker; en uso comercial conviene revisar las condiciones de ese componente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-Optimus-Crime
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Post-entrenamiento Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Edicion Spellbreaker: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Motor qwengine: https://github.com/satellitedown/qwengine
- Repositorio del instalador: https://github.com/Blackwellboy/qwen4-optimus-crime
- Builds hermanos: https://github.com/Blackwellboy/qwen4-swift-getaway, https://github.com/Blackwellboy/qwen4-grand-theft-autoregressive, https://github.com/Blackwellboy/qwen4-spellbreaking-bad, https://github.com/Blackwellboy/qwen4-basalt-and-battery
- Build anterior: https://github.com/Blackwellboy/qwen4-be-5090
- Revision pineada: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-Optimus-Crime/tree/42ff13d20aff2ae1c0686f725fdc63edbe1c7ad2
