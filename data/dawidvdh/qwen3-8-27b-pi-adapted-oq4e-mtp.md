# dawidvdh/Qwen3.8-27B-pi-adapted-oQ4e-mtp

## Resumen

Qwen3.8-27B-pi-adapted-oQ4e-mtp es una cuantizacion de 4 bits del modelo Qwen3.8-27B de Alibaba, adaptada mediante un LoRA entrenado con aprendizaje por refuerzo dentro del agente de programacion pi (Earendil Works) y fusionada en los pesos base. La publica el usuario dawidvdh sobre el repositorio intermedio harness-hub/Qwen3.8-27B-pi-adapted, y esta empaquetada en formato oQ4e de oMLX con la cabeza MTP (multi-token prediction) preservada, pensada para ejecutarse en Apple Silicon. Ocupa 16,3 GiB en disco y el repositorio completo pesa 17,5 GB.

El modelo resuelve un problema muy concreto: obtener un agente de codificacion competente que quepa en un Mac con memoria unificada moderada (36 GB) sin renunciar a la decodificacion especulativa. El adaptador se entreno y se evalua con el modo de razonamiento desactivado, y los resultados publicados muestran una mejora sustancial frente a la cuantizacion del modelo base sin adaptar: 33 de 34 ejercicios del Aider polyglot en Python en 41 minutos, frente a 27 de 34 en 74 minutos de la variante Jundot/Qwen3.8-27B-oQ4e-mtp.

Es relevante ahora porque demuestra que un ajuste fino con RL orientado a una tarea agentica concreta sobrevive a la cuantizacion agresiva si la fusion del LoRA se hace en float16 en lugar de BF16, un detalle tecnico que el autor documenta con mediciones. Incluye torre de vision, aunque no fue probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag qwen3_5) con cabeza MTP; torre de vision incluida |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens en la configuracion de pi documentada; Splash reserva KV para ~86.000-94.000 tokens en el hardware de prueba |
| Tipos de cuantizacion | oQ4e (base 4 bits afino, group size 64; 236 tensores sensibles a 5 bits, 4 a 6 bits y 6 a 8 bits), enhanced=True, preserve_mtp=True |
| Idiomas soportados | No disponible (la model card no los enumera; el set de calibracion se llama oqe_code_multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados para MLX (libreria mlx, formato oQ4e de oMLX); no compatible con oQh |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de unos 27,8 mil millones de parametros de la familia Qwen3.8 (tag qwen3_5), con 64 capas, de las cuales 16 son de atencion completa segun la descripcion del adaptador. Incorpora una cabeza de prediccion multi-token (MTP) que se conserva en la cuantizacion para permitir decodificacion especulativa nativa, y una torre de vision que se incluye en los pesos pero que el autor no valido.

El proceso de construccion tiene tres pasos documentados. Primero, la fusion del LoRA: 256 pares (r=32, alpha=64, escala 2.0) aplicados sobre q/k/v/o de las 16 capas de atencion completa y sobre el MLP de las 64 capas, calculados como W + 2·B@A en float32 y escritos en float16. El autor justifica la eleccion: escribir en BF16 hacia que solo sobreviviera entre el 65 % y el 82 % del delta del adaptador (error relativo 0,61-0,73), mientras que en float16 sobrevive el 99,9-100 % (error relativo 0,10-0,16). Segundo, la cuantizacion con oMLX 0.8.0 mediante `quantize_oq_streaming(oq_level=4, enhanced=True, preserve_mtp=True)`, usando una imatrix del conjunto de calibracion oqe_code_multilingual, en unos 35 minutos en un M3 Max. Tercero, verificaciones: los tensores que el adaptador no toca son identicos byte a byte al modelo base, y el tokenizador, la plantilla de chat y las configuraciones provienen del modelo base. El LoRA original se entreno con RL dentro del agente pi.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento conmutable mediante `enable_thinking` en la plantilla de chat; el adaptador se entreno y evaluo con el pensamiento desactivado.
- Codificacion agentica: resolucion de ejercicios de programacion con ejecucion de tests, edicion de ficheros y uso de herramientas en el bucle del agente pi.
- Soporte de tool calling y function calling a traves del arnes del agente.
- Razonamiento multi-paso y uso de herramientas en entornos aislados (Docker sin red, sistema de ficheros de solo lectura en la evaluacion).
- Entrada de imagen y texto (pipeline image-text-to-text), aunque la torre de vision no fue probada por el autor.
- Decodificacion especulativa mediante cabeza MTP propia o mediante el motor externo Splash con un modelo borrador DFlash2.
- Capacidades multilingues: no documentadas en la model card.

## Casos de uso

- Agente de codificacion local en Mac: ejecutar pi u otro arnes contra el modelo servido por oMLX para tareas de programacion con tests, aprovechando los 65.536 tokens de contexto y la decodificacion especulativa MTP. Es el escenario para el que se entreno el adaptador.
- Resolucion de ejercicios y reparacion de codigo con verificacion: el modelo edita un fichero stub y ejecuta pytest, como en la evaluacion Aider polyglot; encaja en flujos de correccion automatica de errores con validacion por tests.
- Asistente de refactorizacion en proyectos pequenos y medianos: el contexto de 64K permite cargar varios ficheros y el historial del agente sin truncar, util para tareas de reescritura acotadas.
- Automatizacion de CI en hardware Apple: integrado en un runner macOS con oMLX, el modelo puede generar parches y ejecutar la suite de pruebas en local sin depender de APIs externas, con licencia Apache 2.0.
- Prototipado de agentes con entrada de imagen: aunque la vision no esta validada, el pipeline image-text-to-text permite experimentar con tareas que combinan capturas de pantalla y codigo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia reproducible para medir el impacto de oQ4e frente a otras recetas sobre un mismo modelo base, dado que el autor publica los scripts de fusion y cuantizacion.
- Despliegue de bajo coste en estaciones de trabajo Apple Silicon: 16,3 GiB en disco y ejecucion en 36 GB de memoria unificada lo hacen viable en un portatil de gama alta sin GPU dedicada.

## Benchmarks y rendimiento

Hardware de referencia: MacBook Pro 14" con M3 Max (GPU de 30 nucleos, ~280 GB/s de ancho de banda), 36 GB, corriente alterna. Software: oMLX 0.8.0 con kernels personalizados, Splash 1.7.0, pi 1.5.2, contexto de 32K salvo indicacion contraria. Aider polyglot Python, 34 ejercicios, una ejecucion por build.

| Build (oQ4e-mtp, pensamiento desactivado salvo indicacion) | Resueltos | Tiempo | Llamadas a herramientas | Tokens de salida |
|---|---|---|---|---|
| Este modelo | 33/34 | 41 min | 200 | 54k |
| Jundot/Qwen3.8-27B-oQ4e-mtp | 27/34 | 74 min | 570 | 99k |
| Qwen3.8-27B sin adaptador, misma cuantizacion | 26/34 (1 timeout) | 110 min | 663 | 121k |
| Jundot/Qwen3.6-35B-A3B-oQ4e-mtp (MoE, antes del re-upload del 2026-11-19) | 30/34 | 38 min | 267 | 112k |
| Jundot/Qwen3.6-35B-A3B-oQ4e-mtp, re-cuantizado el 2026-11-19 | 31/34 | 42 min (aproximado) | 298 | 107k |
| LiquidAI/LFM2.5-24B-A2B-MLX-4bit (siempre piensa) | 10/34 | 164 min | 303 | 505k |

Frente a la build de Jundot, este modelo resolvio 6 ejercicios que aquella fallo (bottle-song, forth, pov, sgf-parsing, transpose, zipper) y no perdio ninguno (test de signos bilateral, p ≈ 0,03). En los 27 ejercicios que ambos resolvieron uso 143 llamadas a herramientas frente a 222. La cuantizacion del base sin adaptador con la misma receta no mejoro a Jundot, lo que indica que la ganancia procede del adaptador. El Qwen3.6-35B-A3B original decodifica unas 4 veces mas rapido (~145 frente a ~33 tok/s) pero da mas pasos, por lo que termino solo 3 minutos antes. La model card menciona una fila con pensamiento medio que no aparece completa en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 16,3 GiB de pesos en disco; el autor lo ejecuta en 36 GB de memoria unificada con contexto de 32K-64K. Con Splash, la reserva de KV para ~86.000-94.000 tokens no consume memoria adicional en ese equipo.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el hardware validado es un M3 Max de 30 nucleos de GPU y 36 GB. No hay datos de ejecucion en A100, H100 ni RTX 4090, y el formato oQ4e esta atado al ecosistema MLX/oMLX.
- GPU de consumo: cabe en Mac con 36 GB o mas; no se documenta soporte para GPUs NVIDIA de consumo.
- Despliegue: oMLX 0.8.0 compilado con `--with-custom-kernel`, con el motor Splash 1.7.0 (`brew install incoai/tap/splash`) y el borrador incoai/Qwen3.8-27B-DFlash2, o bien la decodificacion especulativa MTP propia de oMLX. No es compatible con oQh porque el motor Splash no lee esos pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~33 tok/s de decodificacion en el M3 Max segun la comparacion con el modelo MoE; 41 minutos y 200 llamadas a herramientas para 34 ejercicios de Aider polyglot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aider polyglot (34) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | ~27,8B denso | 65.536 en pi | 33/34 en 41 min | Apache 2.0 | Hugging Face, formato MLX oQ4e |
| Jundot/Qwen3.8-27B-oQ4e-mtp | ~27,8B denso | No disponible | 27/34 en 74 min | No disponible | Hugging Face, MLX |
| Qwen3.8-27B base sin adaptador (misma cuantizacion) | ~27,8B denso | No disponible | 26/34 en 110 min | Apache 2.0 (base) | Hugging Face |
| Jundot/Qwen3.6-35B-A3B-oQ4e-mtp | 35B MoE (A3B) | No disponible | 31/34 en 42 min (re-cuantizado) | No disponible | Hugging Face, MLX |
| LiquidAI/LFM2.5-24B-A2B-MLX-4bit | 24B MoE (A2B) | No disponible | 10/34 en 164 min | No disponible | Hugging Face, MLX 4-bit |

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con el pensamiento desactivado; activar thinking cambia el comportamiento y no esta caracterizado en la informacion disponible.
- La torre de vision se incluye pero no fue probada; no hay garantia de calidad en tareas de imagen.
- Una sola ejecucion por build en los benchmarks, con 34 ejercicios; la significacion estadistica es limitada (p ≈ 0,03 en la comparacion pareada) y el ruido entre ejecuciones no se midio.
- Los benchmarks se hicieron en un unico equipo (M3 Max, 36 GB) y con un arnes concreto (pi 1.5.2); el rendimiento en otros Mac, otros arneses o con otros parametros de muestreo puede diferir.
- El formato oQ4e solo lo lee oMLX; no es portable a vLLM, llama.cpp ni otras pilas, y el motor Splash no puede leer pesos oQh.
- El contexto de 65.536 tokens exige subir `sampling.max_context_window` en oMLX; sin ese ajuste el contexto efectivo es menor.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un ajuste con RL sobre tareas de codigo, el comportamiento fuera de ese dominio no esta evaluado.
- Licencia Apache 2.0 en este repositorio, pero conviene verificar la licencia y los terminos del modelo base Qwen3.8-27B y del adaptador de harness-hub antes de uso comercial.
- El autor advierte que las cifras de la build re-cuantizada de Qwen3.6-35B-A3B son aproximadas porque otros procesos cargaban la CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dawidvdh/Qwen3.8-27B-pi-adapted-oQ4e-mtp
- Modelo base intermedio: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Repositorio de oMLX: https://github.com/jundot/omlx
- Motor Splash: https://github.com/incoai/tap (instalacion via `brew install incoai/tap/splash`)
- Modelo borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Benchmark Aider polyglot: https://github.com/Aider-AI/polyglot-benchmark
- Cuantizacion de referencia de Jundot: https://huggingface.co/Jundot/Qwen3.8-27B-oQ4e-mtp
