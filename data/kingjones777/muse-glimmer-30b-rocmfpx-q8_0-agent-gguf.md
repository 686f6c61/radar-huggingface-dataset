# kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF es una cuantizacion en 8 bits de Muse-Glimmer-30B, un modelo multimodal de tipo image-text-to-text, distribuida en formato GGUF para su uso con llama.cpp y con el motor de inferencia Super Roc. La publica el usuario kingjones777 y deriva del modelo base meta-models/Muse-Glimmer-30B, cuantizado directamente desde un GGUF BF16 de 55,7 GB (no desde una cuantizacion previa), lo que reduce la perdida de precision.

El punto diferencial de esta ficha es el formato de tensor ROCmFPX (tipo ggml 115, `Q8_0_ROCMFPX_AGENT`), que solo existe en el fork ROCmFPX de llama.cpp y que permite ejecutar el modelo en GPUs AMD, concretamente en el chip Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S, gfx1151). El modelo pesa 27,23 GiB con un BPW efectivo medido de 8,39 y soporta vision mediante un proyector mmproj en BF16, ademas de tool calling y decodificacion especulativa con un drafter DFlash.

Su relevancia ahora es practica: es una de las pocas rutas documentadas para llevar un modelo de ~28.000 millones de parametros con vision y agentes a un portatil o mini-PC AMD con memoria unificada de 128 GB, con un parche completo de arquitectura (`muse-glimmer`) publicado en el repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (arquitectura `muse-glimmer`, no upstream en llama.cpp; multimodal texto-vision) |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones) |
| Tipos de cuantizacion | Q8_0_ROCMFPX_AGENT (ggml ftype 115); proyector de vision en BF16 |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX / Super Roc) |
| Tamano del archivo principal | 27,23 GiB (29.235.965.312 bytes) |
| BPW efectivo medido | 8,39 |
| Fuente de cuantizacion | GGUF BF16, 55.725.514.112 bytes (revision a4e59da52a7bc87ae7251dd5545c0dd437c44b68) |
| Tamano del repositorio | 33,1 GB |
| Pipeline | image-text-to-text |
| Libreria | gguf |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card solo identifica el modelo como `muse-glimmer`, una arquitectura que no existe en llama.cpp upstream y que requiere un parche especifico (20 archivos, 81.968 bytes, `patches/muse-glimmer-complete.patch`) para portar tres piezas independientes: el grafo de texto, el proyector de vision y el parser de chat. El pipeline declarado es image-text-to-text, lo que confirma que el modelo acepta imagenes y texto como entrada.

En cuanto a la cuantizacion, el proceso parte del GGUF BF16 y fija explicitamente la cabeza de salida y los embeddings de tokens en q8_0, en lugar de dejarlos heredar el tipo de bloque. El resultado se valida comparando el tamano real del archivo con la proyeccion de `--dry-run`: la diferencia de unos 12,5 MiB corresponde a la cabecera GGUF, senal de que el archivo esta completo. Para la decodificacion especulativa se emplea un drafter DFlash (no MTP), que en prosa eleva la generacion de 7,22 a 11,31 tok/s.

## Capacidades

- Generacion de texto conversacional en ingles, con parser de chat limpio (sin fuga de tokens de control).
- Capacidad multimodal de vision: procesamiento de imagenes mediante el proyector mmproj en BF16; validado con prueba de colocacion 256x256 (requiere `-fa off`).
- Tool calling / function calling: medido en 4/8 con llamadas obligatorias y 0/8 en modo automatico.
- Modo de razonamiento controlable: desactivado por defecto en el comando de ejemplo y activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Decodificacion especulativa con drafter DFlash.
- Cache de prompt: en el segundo turno se reutilizaron 4864 de 4896 tokens.
- Experimento de contexto largo: 131.072 tokens cargados.
- Capacidad de agentes y razonamiento multi-paso: no documentada mas alla del soporte de tool calling.

## Casos de uso

- Asistente de codigo local en un portatil AMD: con 7,4 tok/s en generacion de codigo y 254,8 tok/s en procesamiento de prompt, el modelo es viable para autocompletado asistido y revision de codigo en un Ryzen AI Max+ 395, sin depender de la nube.
- Agente con tool calling en escritorio: el soporte de llamadas a funciones (4/8 en llamadas obligatorias) permite integrarlo en flujos de automatizacion local que invocan herramientas del sistema, aunque la tasa de exito en modo automatico es baja y requiere validacion.
- Analisis de imagenes y documentos escaneados: el proyector de vision BF16 permite describir o extraer informacion de imagenes; es adecuado para tareas de accesibilidad o clasificacion visual en entornos con datos sensibles que no deben salir de la maquina.
- Servidor de inferencia personal con contexto largo: los 131.072 tokens de contexto cargados permiten resumir repositorios, contratos o registros extensos en una sola pasada, con cache de prompt que evita reprocesar el prefijo en conversaciones multi-turno.
- Evaluacion e investigacion de formatos ROCmFPX: este archivo sirve como referencia para validar el fork ROCmFPX y el parche `muse-glimmer` en gfx1151, y para comparar precision y velocidad frente a cuantizaciones GGUF convencionales.
- Despliegue via Lemonade: el flujo `lemonade pull` y `lemonade chat` permite incorporar el modelo a una interfaz de chat local con configuracion minima, util para demos y pruebas de usuario.
- Generacion de prosa con decodificacion especulativa: con DFlash se alcanzan 11,31 tok/s en prosa, adecuado para borradores y resumenes interactivos donde la latencia percibida importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son de rendimiento de inferencia y correccion, medidas por el autor en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.2 (2026-11-24, una peticion a la vez):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 37 s |
| Prompt tok/s (p1k) | 254,8 |
| Prompt tok/s (p8k) | 271,8 |
| Generacion tok/s (p1k) | 6,76 |
| Generacion tok/s (p8k) | 5,74 |
| Generacion de codigo tok/s | 7,4 (media de 2 prompts) |
| Decode sin draft head | 7,22 tok/s (mediana de 3: 7,22 / 7,21 / 7,26) |
| Decode con DFlash (prosa) | 11,31 tok/s |
| Correccion | 3/3 (391 / Tokyo / 366) |
| Vision (colocacion 256x256) | pasa, requiere `-fa off` |
| Tool calls (obligatorias / automaticas) | 4/8 / 0/8 |
| Cache de prompt turno 2 | 4864 / 4896 tokens |
| Contexto cargado | 131.072 tokens |

## Requisitos de hardware

- VRAM/memoria: el archivo principal ocupa 27,23 GiB; el repositorio completo, 33,1 GB. En memoria unificada se recomienda un minimo de 32 GB, y el autor valida con 128 GB en Ryzen AI Max+ 395.
- GPU recomendada: AMD Radeon 8060S (gfx1151, Strix Halo). Existe una compilacion preliminar para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU consumer: no es compatible con llama.cpp estandar; requiere el fork ROCmFPX con soporte de tipos ROCmFP4 y de la arquitectura `muse-glimmer`. No hay datos de ejecucion en GPUs NVIDIA.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a costa de velocidad.
- Despliegue: llama-server compilado desde el fork ROCmFPX (`-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`), Super Roc (`superroc serve`) y Lemonade (`lemonade pull` / `lemonade chat`). El comando de ejemplo usa `--context 131072 -t 0 --presence-penalty 0 --think off`.
- Latencia y throughput: 254,8 tok/s de prompt a 1k y 6,76 tok/s de generacion en Strix Halo; con DFlash en prosa, 11,31 tok/s. La vision no esta soportada en la compilacion medida de Super Roc, aunque si en el parche completo con `-fa off`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (misma arquitectura `muse-glimmer`, mismo tamano o misma tarea multimodal en GGUF para AMD).

## Limitaciones y advertencias

- Requiere un runtime no estandar: llama.cpp upstream no carga el archivo; hace falta el fork ROCmFPX con el parche `muse-glimmer` aplicado (vision, grafo de texto y parser de chat).
- Idiomas: solo ingles (`en`); no hay soporte multilingue documentado.
- Tool calling: 0/8 en modo automatico y 4/8 en llamadas obligatorias; no es fiable sin supervision.
- Vision: requiere `-fa off`; la compilacion medida de Super Roc no la soporta.
- Licencia `other`: no se detallan los terminos de uso comercial; hay que revisar la licencia del modelo base antes de produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el unico control de correccion son 3/3 respuestas verificadas.
- Rendimiento dependiente del hardware: las cifras son de un Ryzen AI Max+ 395 con 128 GB; en otras GPUs AMD no hay velocidades publicadas y podria haber capas en memoria del sistema.
- Sesgos conocidos: no documentados.
- El modelo base y la cuantizacion tienen fechas de creacion y actualizacion muy recientes (2026), por lo que el ecosistema de herramientas puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF
- Fork ROCmFPX del autor: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Guia de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build preliminar para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
