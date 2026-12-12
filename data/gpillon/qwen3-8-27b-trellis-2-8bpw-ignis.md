# gpillon/Qwen3.8-27B-trellis-2.8bpw-ignis

## Resumen

Qwen3.8-27B-trellis-2.8bpw-ignis es un artefacto de cuantizacion del modelo Qwen/Qwen3.8-27B, empaquetado por el desarrollador independiente gpillon para su propio motor de inferencia, ignis. No es un checkpoint de Transformers, safetensors, GGUF ni EXL3, sino un contenedor propietario `.ninfer` v2 que solo el servidor ignis puede leer. Su objetivo es llevar un modelo de 27B de parametros a tarjetas graficas de 12 GB de VRAM (RTX 5070, familia RTX 4070 de 12 GB, RTX 3060 12 GB, RTX 3080 Ti) mediante una receta de cuantizacion mixta denominada `ig28a`.

La receta `ig28a` aplica el optimizador de asignacion de exllamav3 (`sc_optimize.py`) con un valor entero K entre 2 y 5 por matriz, mas una cabeza de salida en 4 bits, apuntando al mayor objetivo que mantenga los pesos de dispositivo del ambito de texto por debajo de 9,2 GB. El resultado son 2,7942 bits por peso sobre el cuerpo, con K=2 en 72 matrices, K=3 en 287, K=4 en 36 (incluida la cabeza) y K=5 en 6, sobre un total de 401 matrices. El artefacto ocupa 12,8 GB en el repositorio y es 0,63 GB mas pequeno (625.213.440 bytes) que el artefacto de 16 GB del mismo autor.

El interes actual del modelo es practico: demuestra que un 27B con decodificacion especulativa mediante cabeza MTP puede servir en hardware de consumo de gama media-baja con 131.072 tokens de contexto y velocidades de decodificacion superiores a 200 tok/s en una RTX 5090 limitada a 12 GiB, y de 62,7 tok/s en una RTX 3060 12 GB real. El resto de componentes (modulo drafter DFlash2, cabeza MTP en 8 bits, torre de vision, embeddings, normas, parametros Gated DeltaNet, tokenizer y plantilla de chat) se heredan del artefacto de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida Gated DeltaNet (heredada del modelo base Qwen3.8-27B); cuantizacion trellis mixta `ig28a` sobre exllamav3 |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (perfil `rtx-12gb`) |
| Tipos de cuantizacion | 2,7942 bits por peso sobre el cuerpo; K=2/3/4/5 por matriz; cabeza de salida en 4 bits; cabeza MTP en 8 bits; torre de vision sin especificar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` v2 (solo ignis; no es safetensors, GGUF ni EXL3) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atencion hibrida que incluye parametros Gated DeltaNet, segun se deduce de los componentes heredados del artefacto de 16 GB (que preserva "the embedding, the norms and Gated DeltaNet parameters"). Sobre esa base, este artefacto no reentrena nada: es una conversion pura de pesos desde `Qwen/Qwen3.8-27B` realizada con ExLlamaV3 1.5.3, usando la traza de calibracion publica del artefacto de 16 GB del mismo autor.

La innovacion tecnica principal es la receta de cuantizacion `ig28a`: un optimizador de asignacion de bits por matriz que elige K entero entre 2 y 5 para cada una de las 401 matrices, sujeto a la restriccion de que los pesos de dispositivo del ambito de texto queden por debajo de 9,2 GB. Ademas, el paquete incorpora decodificacion especulativa mediante una cabeza MTP (multi-token prediction) en 8 bits y un modulo drafter DFlash2, ambos heredados del artefacto de 16 GB. La divergencia KL respecto a BF16 es de 0,0431, apenas un 1,03x la del artefacto de 16 GB (0,0418), lo que indica una degradacion muy contenida pese a bajar a 2,8 bits por peso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO; esos datos corresponden a la model card de Qwen/Qwen3.8-27B, no incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida en el paquete.
- Razonamiento y codigo heredados del modelo base Qwen3.8-27B (no se detallan capacidades especificas en la informacion disponible).
- Vision: incorpora torre de vision con soporte de imagenes de hasta 4.096 tokens de vision cada una; la torre y el pool de embeddings residen en RAM de host, por lo que sin imagen en vuelo la vision no consume contexto. Se puede desactivar con `--vision-enabled false`.
- Decodificacion especulativa mediante cabeza MTP con ventana de 7 y modulo drafter DFlash2.
- Servidor compatible con la API de OpenAI en `/v1`, con Playground en `/ui/` y metricas Prometheus.
- Reutilizacion de prompt entre peticiones y guarda contra bucles de razonamiento, integrados en el binario de ignis.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada (aunque el motor esta "shaped for the load a coding agent makes").
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo con GPU de 12 GB: un desarrollador con RTX 3060 12 GB o RTX 4070 puede ejecutar localmente un 27B con 131.072 tokens de contexto, suficiente para cargar un repositorio mediano y mantener conversaciones largas sobre el codigo sin salir a la nube.
- Agente de codificacion autonomo: el motor ignis esta disenado explicitamente para la carga de un agente de codigo, con decodificacion a 294 tok/s (ventana de 8K en RTX 5090 limitada) y guarda contra bucles de razonamiento, lo que permite iteraciones multi-paso sin bloqueos.
- Procesamiento de documentos con imagenes: la torre de vision admite hasta 4.096 tokens por imagen y, al residir en RAM de host, no penaliza el contexto cuando no hay imagenes en vuelo; util para extraer datos de capturas, diagramas o formularios.
- Servidor local compatible con OpenAI para prototipado: al exponer `/v1`, cualquier cliente compatible con la API de OpenAI (SDKs, LangChain, herramientas internas) puede apuntar a `http://127.0.0.1:8000/v1` sin cambios de codigo.
- Analisis de conversaciones largas: con 131.072 tokens de contexto se pueden resumir hilos de soporte, actas de reunion o transcripciones extensas en una sola pasada, evitando la fragmentacion en trozos.
- Despliegue en portatiles o equipos con GPU de gama media: el perfil `rtx-12gb` ajusta automaticamente el paso de contexto si el escritorio ya ocupa parte de la VRAM, en lugar de rechazar la carga, lo que facilita el uso en equipos no dedicados exclusivamente a inferencia.
- Evaluacion de cuantizaciones agresivas: investigadores pueden comparar la divergencia KL (0,0431) frente a BF16 y frente al artefacto de 16 GB (0,0418) para estudiar el impacto de bajar a 2,8 bits por peso en tareas concretas.

## Benchmarks y rendimiento

| Metrica | Valor (RTX 5090 limitada a 12 GiB) |
|---|---|
| Decodificacion, una lane, MTP ventana 7, greedy, contexto 8K | 294 tok/s |
| Decodificacion a contexto 64K / 130K | 251 / 228 tok/s |
| Primer token, prompt frio de 8K / 64K | 2,5 s / 21,5 s |
| Contexto maximo en una lane dentro de 12 GiB | 131.072 tokens |
| Divergencia KL respecto a BF16 | 0,0431 (1,03x la del artefacto de 16 GB, 0,0418) |
| Decodificacion en RTX 3060 12 GB real (Linux, sin otra carga) | 62,7 tok/s con 131.072 tokens de contexto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son medidas de rendimiento de inferencia, no de calidad de tarea.

## Requisitos de hardware

- VRAM: el artefacto esta disenado para tarjetas con menos de 14 GiB de memoria total; el perfil `rtx-12gb` reserva 512 MiB de headroom y mantiene los pesos de dispositivo del ambito de texto por debajo de 9,2 GB.
- GPU objetivo: RTX 5070, familia RTX 4070 de 12 GB, RTX 3060 12 GB y RTX 3080 Ti. Arquitecturas Ampere, Ada y Blackwell (tags del repositorio).
- Cabe en GPU de consumo: si, en las tarjetas de 12 GB citadas. Verificado en RTX 3060 12 GB real; el resto de generaciones aun no ha reportado mediciones.
- Despliegue: exclusivamente mediante ignis (release posterior a 0.10.0, 0.11.0 en la guia), disponible como `.zip` para Windows, `.tar.gz` para Linux e imagen de contenedor `linux/amd64`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni ExLlamaV2/V3 directamente, porque el formato `.ninfer` v2 es propietario.
- Perfil por defecto: una lane de decodificacion, drafter MTP con ventana 7, hasta 131.072 tokens de contexto, chunk de prefill de 512, headroom de 512 MiB, imagenes de hasta 4.096 tokens de vision, torre de vision y pool de embeddings en RAM de host.
- Latencia y throughput: ver tabla de benchmarks; primer token de 2,5 s con prompt frio de 8K y 21,5 s con 64K en RTX 5090 limitada a 12 GiB.
- Si el escritorio ocupa parte de la VRAM, el servidor reduce el paso de contexto de forma iterativa y expone la adaptacion en `GET /v1/models`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-trellis-2.8bpw-ignis (este) | 27B | 131.072 | 2,7942 bpw, trellis mixta | Apache 2.0 | `.ninfer` v2 / ignis | 0 descargas, 0 likes; requiere release de ignis posterior a 0.10.0 |
| Qwen3.8-27B-trellis-3bpw-ignis | 27B | no disponible | 3 bpw | Apache 2.0 | `.ninfer` v2 / ignis | Artefacto hermano de 16 GB del mismo autor |
| Qwen3.8-27B-nvfp4full-dflash2-NInfer | 27B | no disponible | NVFP4 | Apache 2.0 | `.ninfer` / ignis | Artefacto hermano de 32 GB para Blackwell |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 | Apache 2.0 | safetensors / Transformers | Modelo original en Hugging Face |

No se dispone de datos de rendimiento de tareas (MMLU, HumanEval) para ninguno de los artefactos, por lo que la comparativa se limita a parametros, contexto, cuantizacion, licencia y disponibilidad.

## Limitaciones y advertencias

- Formato propietario: el archivo `.ninfer` v2 solo lo lee ignis. No se puede cargar en Transformers, vLLM, llama.cpp, Ollama, TGI ni ExLlamaV3, lo que limita la portabilidad y crea dependencia de un unico mantenedor y de una release concreta.
- Disponibilidad: 0 descargas y 0 likes en el momento de la consulta; el artefacto es muy reciente y no ha sido validado por la comunidad. Solo una RTX 3060 12 GB real ha reportado mediciones; el resto de tarjetas objetivo no han confirmado comportamiento.
- Requiere una version de ignis posterior a 0.10.0 (0.11.0 en la guia) que incluya la entrada de catalogo `qwen3.8-27b-12g` y el perfil `rtx-12gb`; hasta entonces los comandos documentados no encuentran la entrada.
- Cuantizacion agresiva: 2,7942 bits por peso implican una divergencia KL de 0,0431 frente a BF16, superior a la del artefacto de 16 GB (0,0418). Aunque la diferencia es pequena, conviene validar la calidad en la tarea concreta antes de produccion.
- Rendimiento medido en condiciones ideales: las cifras de 294 tok/s se obtuvieron en una RTX 5090 limitada artificialmente a 12 GiB; en una tarjeta de 12 GB real el rendimiento cae drasticamente (62,7 tok/s en RTX 3060 12 GB).
- Idiomas soportados no documentados en la informacion disponible; no se puede garantizar cobertura multilingue sin consultar la model card del modelo base.
- Sesgos y alucinacion: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3.8-27B, no evaluados aqui.
- Licencia Apache 2.0 permite uso comercial, pero el formato propietario y la dependencia de ignis pueden condicionar el despliegue en produccion.
- El primer token con prompts largos es costoso (21,5 s con 64K en RTX 5090 limitada); la reutilizacion de prompt entre peticiones mitiga este coste solo en cargas con prefijos compartidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpillon/Qwen3.8-27B-trellis-2.8bpw-ignis
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artefacto hermano de 16 GB: https://huggingface.co/gpillon/Qwen3.8-27B-trellis-3bpw-ignis
- Artefacto hermano de 32 GB para Blackwell: https://huggingface.co/gpillon/Qwen3.8-27B-nvfp4full-dflash2-NInfer
- Repositorio de ignis: https://github.com/gpillon/ignis
- Releases de ignis: https://github.com/gpillon/ignis/releases/latest
- Guia para agentes de IA: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Guia completa en Markdown (llms.txt): https://gpillon.github.io/ignis/llms.txt
- Issue de reportes de mediciones en tarjetas reales: https://github.com/gpillon/ignis/issues/639
- Reporte de la RTX 3060 12 GB: https://github.com/gpillon/ignis/issues/639#issuecomment-6934724053
