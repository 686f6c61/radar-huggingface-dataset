# loopai-hq/Qwen3.8-27B-Pulsar

## Resumen

Qwen3.8-27B-Pulsar es un paquete de inferencia local para Apple Silicon que empaqueta el modelo Qwen3.8-27B en cuantizacion de 4 bits junto con el motor Pulsar, un fork del motor Splash de Inco AI optimizado con kernels de GPU para Metal. El modelo base es Qwen3.8-27B, desarrollado por el equipo Qwen y publicado bajo licencia Apache-2.0; la conversion a 4 bits corre a cargo de mlx-community y el modelo borrador DFlash2 de Inco AI. El repositorio lo mantiene el usuario loopai-hq y esta pensado para ejecutar el modelo en un Mac con Apple Silicon sin depender de la nube.

La propuesta de valor es el rendimiento: segun la model card, Pulsar alcanza 129,5 tok/s en un MacBook Pro con M5 Max, lo que supone 4,12 veces la velocidad de MLX-LM y 4,45 veces la de llama.cpp en las mismas pruebas. Esto se consigue mediante decodificacion especulativa: un modelo borrador pequeno propone los siguientes tokens y el modelo completo valida cada propuesta, de modo que la salida es la del modelo original pero generada mas rapido.

El modelo resuelve el problema de la inferencia local de un LLM de 27B en hardware de consumo Apple, con un peso de descarga de 17,4 GB y un requisito minimo de 24 GB de memoria unificada. Es relevante para desarrolladores que quieren un asistente de codigo o un chatbot privado en local con una API compatible con OpenAI y Anthropic, sin enviar datos a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B), inferencia con decodificacion especulativa (DFlash2) sobre Metal |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (mlx-community/Qwen3.8-27B-4bit) |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (4 bits), empaquetado para el motor Pulsar; repo de 17,4 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso de 27.000 millones de parametros del equipo Qwen. Sobre el se aplica una cuantizacion a 4 bits realizada por mlx-community, optimizada para el framework MLX de Apple. La innovacion principal del paquete no esta en el entrenamiento del modelo, sino en el sistema de inferencia: Pulsar, fork de Splash de Inco AI, incorpora kernels de GPU propios para Metal y utiliza el modelo borrador DFlash2 de Inco AI para la decodificacion especulativa.

En la decodificacion especulativa, el borrador propone varios tokens candidatos y el modelo de 27B los verifica en paralelo, aceptando solo los que coinciden con su propia distribucion. El resultado es identico al de la generacion normal, pero con mayor throughput. La model card no proporciona detalles sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden a la documentacion del modelo base Qwen3.8-27B, que no se incluye en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante el modelo Qwen3.8-27B.
- Generacion de codigo: la model card menciona explicitamente el uso con agentes de programacion (opencode, claude, codex, hermes) y compara velocidades de escritura de codigo.
- Integracion con agentes de codigo: el comando `./pulsar opencode` (y variantes) lanza un agente ya conectado al servidor local.
- Servidor compatible con las APIs de OpenAI (`http://127.0.0.1:8000/v1`) y Anthropic (`http://127.0.0.1:8000`), lo que permite usarlo con aplicaciones existentes.
- Interfaz de chat web en `http://127.0.0.1:8000`.
- Modo solo texto: la opcion `--language-only` permite ejecucion en Macs de 24 GB, lo que sugiere que el modelo base podria tener capacidades adicionales (vision u otras) que se desactivan en ese modo; la model card no lo confirma.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el servidor expone una API compatible con OpenAI y Anthropic, de modo que herramientas como opencode, claude o codex pueden conectarse directamente y trabajar sobre el repositorio del desarrollador sin enviar codigo a la nube.
- Chat privado con datos sensibles: al ejecutarse integramente en el Mac, el modelo permite conversaciones sobre documentos confidenciales sin salida de datos a terceros, con 17,4 GB de descarga y 24 GB de memoria como requisitos.
- Automatizacion de tareas de desarrollo en CI local: scripts que llamen a `http://127.0.0.1:8000/v1` pueden generar tests, resumir diffs o redactar mensajes de commit usando el modelo como backend.
- Prototipado de aplicaciones LLM: desarrolladores que quieran probar una integracion con la API de OpenAI pueden apuntar su SDK a la URL local y validar el flujo sin coste de tokens.
- Generacion de codigo asistida en portatiles Apple: con 129,5 tok/s en un M5 Max, el modelo es viable para autocompletado y generacion de fragmentos en editores que consuman la API local.
- Evaluacion de modelos en hardware de consumo: investigadores pueden comparar el comportamiento de Qwen3.8-27B en 4 bits frente a otras cuantizaciones o motores usando el mismo Mac y los mismos prompts, como hace la propia model card en su tabla de velocidades.
- Despliegue de un asistente interno en una oficina con Macs: al ser un binario macOS arm64 con servidor HTTP, se puede distribuir a un equipo pequeno que ya use Apple Silicon.

## Benchmarks y rendimiento

La model card incluye comparativas de velocidad (tok/s) medidas en un MacBook Pro con M5 Max (GPU de 40 nucleos, 128 GB). No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Motor comparado | Prueba | tok/s del motor | tok/s de Pulsar | Factor |
|---|---|---:|---:|---:|
| lithos-metal 0.1.2 | 10 prompts, greedy, Pulsar 1.1.7 (2026-10-14) | 81,6 | 115,2 | 1,42x |
| Splash 1.3.0 | 12 prompts, muestreado, Pulsar 1.1.5 (2026-10-10) | 86,5 | 98,6 | 1,13x |
| MTPLX 2.12.0 | 6 prompts, muestreado, Pulsar 1.1.5 (2026-10-10) | 64,9 | 125,0 | 1,93x |
| AX Engine 7.5.7 | 5 prompts, greedy, Pulsar 1.1.7 (2026-10-14) | 38,3 | 123,2 | 3,22x |
| MLX-LM 0.31.3 | 6 prompts, muestreado, Pulsar 1.1.7 (2026-10-14) | 31,4 | 129,5 | 4,12x |
| llama.cpp 0.5.0 | 6 prompts, muestreado, Pulsar 1.1.7 (2026-10-14) | 27,5 | 122,3 | 4,45x |

Ademas, la model card indica que Splash 1.7.6, el motor sobre el que se construye Pulsar 1.3, escribe codigo 1,39 veces mas rapido que Pulsar 1.2.2, con el borrador DFlash2, decodificacion greedy y mediana de 6 ejecuciones (2026-12-04). Las filas no son directamente comparables entre si porque difieren en prompts y version de Pulsar; la comparacion valida es dentro de cada fila.

## Requisitos de hardware

- Mac con Apple Silicon M3 o posterior (probado en M5 Max y M5 Pro).
- macOS 26.4 o superior.
- Memoria unificada: 24 GB o mas. En un Mac de 24 GB hay que ejecutar una vez `sudo sysctl iogpu.wired_limit_mb=20480` (persiste hasta el reinicio) y anadir `--language-only`.
- Python 3.12 a 3.14.
- Descarga: 17,4 GB (modelo de 4 bits mas borrador DFlash2).
- Despliegue: binario `pulsar-1.3.1-macos-arm64.tar.gz` desde GitHub Releases; el servidor habla las APIs de OpenAI y Anthropic.
- No es compatible con GPU NVIDIA ni con vLLM, llama.cpp, Ollama o TGI: el paquete esta atado al motor Pulsar sobre Metal.
- Rendimiento medido: 129,5 tok/s en M5 Max (40 nucleos de GPU, 128 GB) con MLX-LM como referencia a 31,4 tok/s.
- El primer arranque descarga el modelo y compila los kernels de GPU para el Mac; los arranques posteriores tardan segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Pulsar | 27B | 4 bits MLX | no disponible | Apache-2.0 | macOS Apple Silicon, motor Pulsar |
| mlx-community/Qwen3.8-27B-4bit | 27B | 4 bits MLX | no disponible | Apache-2.0 | MLX, cualquier hardware Apple Silicon |
| incoai/Qwen3.8-27B-Splash | 27B | no disponible | no disponible | Apache-2.0 | Motor Splash, macOS |
| incoai/Qwen3.8-27B-DFlash2 | borrador (tamano no disponible) | no disponible | no disponible | Apache-2.0 | Modelo borrador para decodificacion especulativa |

Las alternativas de la misma categoria (LLM de ~27B para inferencia local en Apple Silicon) serian las cuantizaciones de mlx-community y los paquetes de Inco AI, que comparten modelo base. No hay datos de calidad comparada entre ellas en la informacion disponible; la unica comparacion publicada es de velocidad, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El paquete solo funciona en macOS 26.4 o superior con Apple Silicon M3 o posterior; no hay soporte para GPU NVIDIA, Linux ni Windows.
- Requiere 24 GB de memoria unificada como minimo; en equipos de 24 GB hay que ajustar el limite de memoria cableada de la GPU y usar `--language-only`.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo en precision completa; la model card no cuantifica esa perdida.
- No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinacion; no hay datos para valorar el riesgo de alucinacion mas alla de lo esperable en un LLM.
- La model card no detalla los idiomas soportados ni la longitud de contexto; conviene consultar la documentacion del modelo base Qwen3.8-27B antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor (loopai-hq) no es el desarrollador original del modelo; la trazabilidad depende de los repositorios de Qwen, mlx-community e Inco AI citados.
- El servidor local no implementa autenticacion por defecto segun la informacion disponible; exponerlo en red requeriria controles adicionales.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y los archivos NOTICE y THIRD_PARTY_NOTICES incluidos en la descarga.
- Los binarios descargados con navegador o AirDrop llevan cuarentena de macOS y requieren `xattr -dr com.apple.quarantine` antes de ejecutarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loopai-hq/Qwen3.8-27B-Pulsar
- Motor Pulsar (GitHub): https://github.com/loopai-hq/pulsar
- Documentacion de benchmarks de Pulsar: https://github.com/loopai-hq/pulsar/blob/main/docs/BENCHMARKS.md
- Releases de Pulsar: https://github.com/loopai-hq/pulsar/releases/latest
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Paquete Splash de Inco AI: https://huggingface.co/incoai/Qwen3.8-27B-Splash
- Borrador DFlash2 de Inco AI: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Motor Splash de Inco AI: https://github.com/incoai/splash
