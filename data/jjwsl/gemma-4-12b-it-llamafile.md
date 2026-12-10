# jjwsl/gemma-4-12b-it-llamafile

## Resumen

`jjwsl/gemma-4-12b-it-llamafile` es un empaquetado ejecutable (llamafile) del modelo Gemma 4 12B-it de Google, cuantizado a Q5_K_M y preparado para su ejecucion local sin instalacion de dependencias. Lo publica el usuario jjwsl en Hugging Face y su proposito es cubrir un hueco: el repositorio oficial de Mozilla (`mozilla-ai/llamafile_0.10`) no distribuye un bundle para Gemma 4 12B, por lo que este autor lo construye con el mismo procedimiento que los bundles oficiales (motor thin + GGUF del modelo + GGUF del proyector + fichero `.args`, empaquetados con `zipalign`).

El modelo base es `google/gemma-4-12B-it`, un modelo instructivo de 12 mil millones de parametros de la familia Gemma 4, con capacidades multimodales (texto e imagen) y un modo de razonamiento que imprime primero etiquetas think antes de la respuesta. La cuantizacion Q5_K_M y el proyector F16 proceden de Unsloth, y el motor es llamafile 0.10.7 de Mozilla.

Es relevante para desarrolladores que quieren probar Gemma 4 12B en local con un unico fichero ejecutable, sin gestionar entornos de Python ni dependencias, y con la posibilidad de usar GPU mediante backends CUDA o Vulkan en Linux. El bundle ocupa 8.635.964.026 bytes (unos 8,6 GB) y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), multimodal texto-imagen; detalles internos no disponibles |
| Parametros totales | 12B (modelo base); el campo safetensors del repo indica 52.379.904, dato no representativo del modelo cuantizado |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16384 tokens por defecto (`.args`), configurable con `-c` |
| Tipos de cuantizacion | Q5_K_M (modelo) y F16 (proyector) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo y proyector), empaquetado como llamafile |

## Arquitectura y entrenamiento

El bundle contiene tres miembros empaquetados con `zipalign -j0` (miembros almacenados y alineados a pagina): el GGUF del modelo `gemma-4-12b-it-Q5_K_M.gguf` (8.413.576.000 bytes), el proyector multimodal `mmproj-gemma-4-12b-it-F16.gguf` (175.115.840 bytes) y un fichero `.args` con los valores por defecto de muestreo (`--temp 1.0 --top-p 0.95 --top-k 64 --ctx-size 16384`), identicos a los del bundle oficial de Gemma 4 E4B de Mozilla. El motor embebido es la version thin de llamafile 0.10.7 (47.128.540 bytes).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para el modelo base Gemma 4 12B-it. La unica innovacion tecnica documentada en esta ficha es el propio empaquetado llamafile: un unico ejecutable que integra motor, pesos y proyector, con soporte de carga automatica del proyector en Linux/WSL y ejecucion directa del bundle. En Windows, al superar los 4 GB, el bundle no se puede ejecutar directamente y debe lanzarse a traves del motor completo (`llamafile.exe`).

## Capacidades

- Generacion de texto conversacional e instructivo (variante `-it`).
- Modo de razonamiento: el modelo imprime primero etiquetas think antes de la respuesta; se puede desactivar con `--nothink` para obtener solo la respuesta.
- Entrada de imagen: soporta descripcion y analisis de imagenes mediante el proyector F16 y el flag `--image`.
- Ejecucion local en CPU y, en Linux, en GPU mediante backends CUDA (NVIDIA, compute capability 7.5 o superior) o Vulkan.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Pruebas locales de Gemma 4 12B sin instalacion: un desarrollador descarga el bundle y lo ejecuta directamente en Linux o WSL con `chmod +x` y `./gemma-4-12b-it-Q5_K_M.llamafile --cli -p "..."`, sin gestionar entornos de Python ni dependencias.
- Asistente de linea de comandos: el modo `--cli` permite integrar el modelo en scripts y flujos de terminal para responder preguntas o procesar texto, con contexto de 16384 tokens configurable.
- Descripcion y analisis de imagenes: con `--image pic.jpg` y el proyector F16, el modelo puede describir el contenido de una imagen; util para prototipos de vision por computador o catalogacion asistida.
- Evaluacion de razonamiento en local: activando o desactivando las etiquetas think con `--nothink`, se puede comparar la respuesta razonada frente a la respuesta directa en tareas de logica o matematicas.
- Despliegue en estaciones de trabajo Windows: mediante `llamafile.exe` y el miembro GGUF indicado tras `@`, se puede usar el modelo en un equipo Windows 11 sin WSL, con soporte de imagen usando `--mmproj` como fichero plano.
- Aceleracion por GPU en Linux: con `-ngl 999` y los backends `ggml-cuda.so` o `ggml-vulkan.so` descargados junto al bundle, se puede mover la inferencia a GPU para reducir latencia en prototipos y demos.
- Entornos aislados o sin red: al ser un unico fichero autocontenido, encaja en maquinas sin acceso a repositorios de paquetes o en pruebas de concepto con requisitos de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del bundle: 8.635.964.026 bytes (unos 8,6 GB); el GGUF del modelo solo ocupa 8.413.576.000 bytes.
- VRAM estimada para inferencia: no disponible de forma explicita; con cuantizacion Q5_K_M y 12B de parametros, el modelo completo ronda los 8,4 GB de pesos, por lo que se necesita una GPU con al menos ese margen mas overhead para carga completa.
- GPU recomendadas: no disponibles en la informacion proporcionada; el backend CUDA requiere NVIDIA con compute capability 7.5 o superior (RTX 20 / GTX 16 en adelante). El backend Vulkan funciona con cualquier GPU con driver Vulkan. ROCm no esta incluido.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12 GB o mas de VRAM para el modelo Q5_K_M, aunque el autor no lo confirma; el uso de GPU en Linux esta sin probar en esta build.
- Opciones de despliegue: llamafile 0.10.7 (motor thin embebido o `llamafile.exe` completo en Windows), con backends CUDA y Vulkan en Linux. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo verifica correccion de respuestas en CPU (Windows 11 con WSL Ubuntu), no rendimiento.
- Nota: el bundle supera los 4 GB, por lo que Windows no puede ejecutarlo directamente; hay que usar `llamafile.exe`. En Vulkan, anadir `--no-mmproj-offload` (o `--gpu nvidia` / `--gpu disable`) por el issue mozilla-ai/llamafile#1083.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| jjwsl/gemma-4-12b-it-llamafile | 12B | 16384 | Q5_K_M + F16 proyector | Apache-2.0 | llamafile (GGUF empaquetado) | Bundle no oficial, construido por el autor |
| google/gemma-4-12B-it | 12B | no disponible | pesos completos | Apache-2.0 | safetensors (presumiblemente) | Modelo base original de Google |
| unsloth/gemma-4-12b-it-GGUF | 12B | no disponible | varias (incluye Q5_K_M) | Apache-2.0 | GGUF | Fuente de los GGUF usados en este bundle |
| mozilla-ai/llamafile_0.10 | no aplica | no aplica | no aplica | Apache-2.0 | motor llamafile | No incluye bundle de Gemma 4 12B |

## Limitaciones y advertencias

- Empaquetado no oficial: el bundle lo construye un tercero (jjwsl) y no esta publicado por Google ni por Mozilla; los checksums son digests calculados por la plataforma, no firmados por el publicador.
- Windows no puede ejecutar el bundle directamente por superar los 4 GB; requiere el motor completo `llamafile.exe`.
- En Windows, el `.args` del bundle no se lee al usar el motor completo, por lo que hay que pasar manualmente `-c` y los flags de muestreo.
- El motor thin del bundle no incluye backends de GPU; en Linux hay que descargar `ggml-cuda.so` o `ggml-vulkan.so` aparte y colocarlos junto al bundle.
- El uso de GPU en Linux esta sin probar en esta build; el autor solo verifico CPU en Windows 11 con WSL Ubuntu.
- Con Vulkan, el offload del proyector provoca un fallo al arrancar (issue mozilla-ai/llamafile#1083); hay que usar `--no-mmproj-offload`.
- ROCm no esta incluido; no hay soporte documentado para macOS ni Linux nativo en esta build.
- La cuantizacion Q5_K_M introduce perdida de precision frente a los pesos completos; no hay benchmarks publicados que cuantifiquen esa perdida.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible para este bundle ni para el modelo base.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Numero de descargas muy bajo (23) y cero likes en el momento de la consulta; no hay validacion comunitaria amplia.
- El campo de parametros safetensors del repo (52.379.904) no corresponde al modelo de 12B y no debe usarse como referencia de tamano.

## Enlaces

- Hugging Face: https://huggingface.co/jjwsl/gemma-4-12b-it-llamafile
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Repositorio de llamafile de Mozilla: https://huggingface.co/mozilla-ai/llamafile_0.10
- Release de llamafile 0.10.7: https://github.com/mozilla-ai/llamafile/releases/tag/0.10.7
- Issue de Vulkan y proyector: https://github.com/mozilla-ai/llamafile/issues/1083
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
