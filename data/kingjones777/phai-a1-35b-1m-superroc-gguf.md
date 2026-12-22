# kingjones777/Phai-A1-35B-1M-SuperRoc-GGUF

## Resumen

Phai-A1-35B-1M-SuperRoc-GGUF es una cuantizacion en formato GGUF (ROCm-FP4) del modelo multimodal Phai-A1-35B-1M, desarrollado por PhaiModelLab y empaquetada por el usuario kingjones777. El modelo base es un transformer de tipo image-text-to-text que acepta tanto texto como imagenes como entrada y genera texto, con una ventana de contexto que el build de Super Roc carga hasta 131.072 tokens. La cuantizacion esta optimizada especificamente para el chip AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) mediante el motor de inferencia local Super Roc.

La relevancia de esta ficha radica en que ofrece un modelo multimodal de gran contexto ejecutable en hardware consumer de gama alta con memoria unificada (128 GB en el caso de Strix Halo), sin necesidad de GPUs de datacenter. El repositorio ocupa 19,7 GB e incluye dos archivos: el modelo cuantizado Q4_0-ROCmFP4 (18,8 GB) y un proyector multimodal BF16 (0,9 GB). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en el build de Super Roc) |
| Tipos de cuantizacion | Q4_0-ROCmFP4 (imatrix, formato FAST); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp/ggml); proyector multimodal GGUF BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Phai-A1-35B-1M en la informacion proporcionada. El pipeline declarado es image-text-to-text, lo que indica un modelo multimodal con capacidad de procesar imagenes y texto. El build GGUF incluye un proyector multimodal separado (mmproj-Phai-A1-35B-1M-BF16.gguf), lo que confirma la presencia de un codificador visual acoplado al modelo de lenguaje.

La cuantizacion emplea el formato ROCm-FP4 desarrollado por el equipo ROCmFPX, con cuantizacion imatrix y variante FAST, disenada para acelerar la inferencia en GPUs AMD con arquitectura RDNA 3.5 (gfx1151). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo soporta un modo de razonamiento configurable mediante etiquetas think, activable por peticion con `chat_template_kwargs.enable_thinking`.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen + texto como entrada).
- Procesamiento de imagenes: el test de vision del build reporta "pass".
- Modo de razonamiento activable por peticion mediante etiquetas think.
- Soporte de tool calling / function calling: el build reporta 7/8 en llamadas requeridas y 7/8 en modo automatico.
- Capacidad de contexto largo: hasta 131.072 tokens cargados.
- Cache de prompt: en el segundo turno se cachearon 6.961 de 6.986 tokens de prompt.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de documentos tecnicos extensos: con 131.072 tokens de contexto, el modelo puede procesar manuales, papers o codigo fuente completos en una sola pasada, manteniendo coherencia entre secciones sin truncar informacion.
- Asistente de codigo local: el build reporta 72,6 tok/s en generacion de codigo y soporte de tool calling, lo que permite integrarlo en flujos de autocompletado, revision de codigo o generacion de tests en entornos de desarrollo sin conexion a la nube.
- Procesamiento de imagenes y texto combinados: al ser un modelo image-text-to-text, puede extraer informacion de capturas, diagramas o documentacion escaneada y responder preguntas sobre ellas, util en tareas de soporte tecnico o analisis de documentacion visual.
- Agentes multi-paso con herramientas: el soporte de tool calling (7/8 en pruebas) y el contexto largo permiten construir agentes que encadenen llamadas a APIs o funciones en tareas de automatizacion.
- Atencion al cliente automatizada: con contexto de 131.072 tokens y cache de prompt eficiente (6.961/6.986 tokens cacheados en el segundo turno), el modelo puede mantener conversaciones multi-turno largas con historial extenso.
- Inferencia local en hardware AMD: el modelo esta optimizado para Strix Halo (Ryzen AI Max+ 395) con Super Roc, lo que permite despliegues privados en equipos de escritorio o portatiles de gama alta sin GPU de datacenter.
- Razonamiento con modo think: activando las etiquetas think por peticion, el modelo puede emplearse en tareas que requieran cadenas de razonamiento explicitas, como resolucion de problemas tecnicos o analisis de casos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento de inferencia del build en Ryzen AI Max+ 395 (128 GB) con Super Roc 0.20.0, una peticion a la vez, medidas el 2026-11-23. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Perplejidad (documento tecnico en ingles de 11K tokens, contexto 4096) | 7,78 |
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1784,2 |
| Prompt tok/s (p8k) | 1879,7 |
| Generacion tok/s (p1k) | 92,69 |
| Generacion tok/s (p8k) | 167,37 |
| Generacion de codigo tok/s | 72,6 (media de 2 prompts) |
| Tool calls (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / total) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo principal pesa 18,8 GB y el proyector 0,9 GB; el repo completo ocupa 19,7 GB. En Strix Halo con 128 GB de memoria unificada el modelo se carga completo en memoria de GPU.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el chip objetivo con velocidades medidas. Hay un build preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Cabe en GPU consumer: si, en GPUs AMD con memoria suficiente (Strix Halo 128 GB). En GPUs con menos memoria que el modelo, algunas capas pueden mantenerse en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor de inferencia local para Strix Halo), Lemonade (configuracion de llamacpp.rocm_bin apuntando a /opt/superroc/lemonade), y llama.cpp/ggml como base.
- Latencia y throughput estimados: los datos medidos en Strix Halo se recogen en la tabla de benchmarks (92,69 tok/s de generacion a p1k, 167,37 tok/s a p8k, 1784-1879 tok/s de prompt processing). No hay datos de latencia para otras GPUs.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El modelo base Phai-A1-35B-1M no tiene datos de benchmarks publicados en esta ficha, y no se han identificado alternativas de la misma categoria con datos verificables. No disponible.

## Limitaciones y advertencias

- El recuento de parametros (35B) proviene del nombre del modelo y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos del modelo base ni sobre riesgos de alucinacion especificos.
- Los idiomas soportados no estan documentados; la perplejidad reportada se midio solo en un documento tecnico en ingles.
- El rendimiento medido corresponde exclusivamente a Strix Halo (Ryzen AI Max+ 395); para otras GPUs AMD solo existe un build preview sin velocidades publicadas.
- El tool calling reporta 7/8 en pruebas, lo que indica que una de cada ocho llamadas puede fallar; conviene validar en produccion.
- El modo de razonamiento (etiquetas think) esta desactivado por defecto en el comando de ejemplo y debe activarse por peticion.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.
- El proyecto Super Roc y el build ROCm-FP4 dependen de componentes de terceros (ROCmFPX, llama.cpp/ggml) cuyas licencias y estabilidad deben revisarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Phai-A1-35B-1M-SuperRoc-GGUF
- Modelo base: https://huggingface.co/PhaiModelLab/Phai-A1-35B-1M
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build preview para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
