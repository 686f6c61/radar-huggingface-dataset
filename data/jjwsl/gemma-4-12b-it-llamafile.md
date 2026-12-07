# jjwsl/gemma-4-12b-it-llamafile

## Resumen

`jjwsl/gemma-4-12b-it-llamafile` es un empaquetado ejecutable (llamafile) del modelo Gemma 4 12B-it de Google, cuantizado en Q5_K_M por Unsloth y ensamblado por el usuario jjwsl con el motor llamafile 0.10.7 de Mozilla. El objetivo es cubrir un hueco en la distribucion oficial de Mozilla: el repositorio `mozilla-ai/llamafile_0.10` no incluye un bundle para Gemma 4 12B, solo para la variante E4B, de modo que este artefacto reproduce el mismo esquema de empaquetado (motor fino + GGUF del modelo + GGUF del proyector multimodal + fichero `.args`) para ofrecer un binario unico listo para ejecutar.

El artefacto resultante pesa 8.635.964.026 bytes e incluye el modelo cuantizado Q5_K_M (8.413.576.000 bytes), el proyector F16 para entrada de imagen (175.115.840 bytes) y un fichero de argumentos por defecto con `--temp 1.0 --top-p 0.95 --top-k 64 --ctx-size 16384`. Esta pensado para ejecucion local en CPU o GPU (via backends ggml-cuda/ggml-vulkan) sin necesidad de instalar un runtime aparte, en linea con la filosofia de llamafile de distribuir un unico fichero ejecutable multiplataforma.

La relevancia es doble: por un lado, demuestra como construir bundles llamafile reproducibles y verificables (todos los insumos se descargan de URLs fijadas y se validan por SHA-256); por otro, permite probar Gemma 4 12B-it con vision en maquinas sin entorno Python ni dependencias de Hugging Face. El modelo subyacente es de Google y se distribuye bajo licencia Apache-2.0, aunque conviene revisar los terminos especificos de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), con proyector multimodal para vision |
| Parametros totales | 12B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (valor por defecto en `.args`; configurable con `-c`) |
| Tipos de cuantizacion | Q5_K_M (modelo), F16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (motor llamafile y modelo Gemma 4 12B-it) |
| Formato de pesos | llamafile (ejecutable con miembros GGUF embebidos), GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 12B-it, un transformer de 12.000 millones de parametros afinado para instrucciones por Google. La model card del bundle no aporta detalles sobre el entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esa informacion debe consultarse en la documentacion oficial de Gemma 4. Lo que si se documenta es que el modelo incorpora modo de razonamiento: imprime primero un bloque de pensamiento (etiquetas think) antes de la respuesta final, y admite el flag `--nothink` para suprimir esa fase y obtener solo la respuesta.

El empaquetado sigue el esquema de Mozilla: un motor llamafile "fino" (`llamafile-0.10.7-thin`, 47 MB) que no incluye backends de GPU, el GGUF del modelo, el GGUF del proyector y un fichero `.args` con los hiperparametros de muestreo por defecto. Los miembros se añaden con `zipalign -j0` (miembros almacenados y alineados a pagina), lo que permite que el binario se ejecute directamente en Linux/WSL y que el motor localice el modelo y el proyector dentro del propio fichero. El script de construccion `Build-Gemma12bLlamafile.ps1` descarga cada insumo de una URL fijada, verifica su SHA-256 y escribe el bundle final en `out\`.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instrucciones.
- Razonamiento explicito con bloque de pensamiento previo a la respuesta (etiquetas think), desactivable con `--nothink`.
- Entrada de imagen: el bundle incluye el proyector `mmproj-gemma-4-12b-it-F16.gguf`, lo que habilita tareas de descripcion y comprension visual.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible para este bundle.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Ejecucion local sin dependencias de Python: el binario incluye motor y pesos.
- Acepta hiperparametros de muestreo y contexto por linea de comandos (`-c`, `--temp`, `--top-p`, `--top-k`).

## Casos de uso

- Pruebas rapidas de Gemma 4 12B-it sin instalar nada: descargar el `.llamafile` y ejecutarlo con `--cli -p "pregunta"` permite evaluar el modelo en un portatil o servidor sin entorno Python ni CUDA.
- Inferencia en CPU en entornos Windows: el bundle funciona a traves del motor completo (`llamafile.exe -m bundle@model.gguf`) aunque el fichero supere los 4 GB y no sea ejecutable directo en Windows; util para puestos de trabajo sin GPU.
- Prototipado de asistentes conversacionales con contexto largo: los 16.384 tokens por defecto (ampliables con `-c` en funcion de la memoria disponible) permiten mantener conversaciones y documentos extensos en una sola ventana.
- Descripcion y analisis de imagenes en local: usando `--mmproj` con el proyector F16 y `--image`, se pueden procesar capturas, diagramas o fotos sin enviar datos a servicios externos.
- Despliegue en Linux/WSL como binario unico: el bundle se ejecuta directamente (`./gemma-4-12b-it-Q5_K_M.llamafile --cli ...`), lo que simplifica el despliegue en contenedores o maquinas sin gestor de paquetes.
- Reproducibilidad y auditoria de artefactos: el script de construccion y la tabla de hashes SHA-256 permiten reconstruir el bundle y verificar cada insumo, util en pipelines de validacion de modelos.
- Evaluacion comparativa de cuantizaciones: al ser Q5_K_M, sirve como referencia intermedia entre cuantizaciones mas agresivas (Q4) y mas fieles (Q8) en pruebas de calidad frente a coste de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero del modelo Q5_K_M ocupa 8.413.576.000 bytes (unos 8,4 GB), por lo que se necesita al menos esa cantidad de memoria mas margen para el contexto (16.384 tokens por defecto) y el proyector F16 (175 MB).
- GPU recomendadas: no especificadas en la informacion disponible. El motor fino no incluye backends de GPU; para usar GPU hay que colocar `ggml-cuda.so` o `ggml-vulkan.so` junto al binario.
- Compatibilidad con GPU de consumo: no confirmada. Dado el tamaño del modelo (unos 8,4 GB en Q5_K_M), cabria teoricamente en GPUs con 12 GB o mas de VRAM, pero la model card no lo verifica.
- Opciones de despliegue: llamafile 0.10.7 (motor completo `llamafile.exe` en Windows, ejecucion directa en Linux/WSL), con backends opcionales CUDA o Vulkan. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card solo confirma pruebas funcionales en CPU (Windows 11 Pro con WSL Ubuntu) y no reporta metricas de rendimiento.
- Limitacion conocida en Vulkan: con `--mmproj` y offload del proyector, el motor puede fallar al arrancar (issue mozilla-ai/llamafile#1083); se recomienda `--no-mmproj-offload` o `--gpu nvidia` / `--gpu disable`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jjwsl/gemma-4-12b-it-llamafile | 12B | 16.384 (por defecto) | llamafile (GGUF embebido) | Apache-2.0 | Hugging Face, 0 descargas |
| Bundle oficial Gemma 4 E4B de Mozilla | no disponible | no disponible | llamafile | Apache-2.0 | Repositorio mozilla-ai/llamafile_0.10 |
| google/gemma-4-12B-it (modelo base) | 12B | no disponible | safetensors (formato original) | Apache-2.0 | Hugging Face |
| unsloth/gemma-4-12b-it-GGUF | 12B | no disponible | GGUF (varias cuantizaciones) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El bundle supera los 4 GB, por lo que Windows no puede ejecutarlo directamente; es necesario invocar el motor completo (`llamafile.exe -m bundle@model.gguf`) y pasar manualmente los flags de contexto y muestreo, ya que en ese modo no se lee el `.args`.
- En Windows, el motor solo carga el proyector desde un fichero plano, no desde dentro de un bundle ajeno; hay que usar `dl\mmproj-gemma-4-12b-it-F16.gguf` o extraerlo con `tar -xf`.
- El motor fino no incluye backends de GPU; el rendimiento en GPU requiere copiar `ggml-cuda.so` o `ggml-vulkan.so` junto al binario.
- Fallo conocido con Vulkan y offload del proyector (issue mozilla-ai/llamafile#1083); usar `--no-mmproj-offload` o desactivar GPU.
- No probado en GPU, Linux nativo ni macOS segun la model card; solo se verifico en CPU sobre Windows 11 Pro con WSL Ubuntu.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse contra el modelo base Gemma 4 12B-it.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue mas alla de lo que ofrezca el modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-07; es un artefacto reciente y sin validacion comunitaria.
- La licencia Apache-2.0 figura tanto para el motor como para el modelo, pero conviene revisar los terminos especificos de Gemma 4 en `ai.google.dev/gemma/docs/gemma_4_license` antes de uso comercial.
- Los hashes SHA-256 son digests calculados por la plataforma (Hugging Face LFS, GitHub release), no checksums firmados por el publicador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjwsl/gemma-4-12b-it-llamafile
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Repositorio de llamafile de Mozilla: https://github.com/mozilla-ai/llamafile
- Release 0.10.7 de llamafile: https://github.com/mozilla-ai/llamafile/releases/tag/0.10.7
- Issue de Vulkan y proyector: https://github.com/mozilla-ai/llamafile/issues/1083
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
