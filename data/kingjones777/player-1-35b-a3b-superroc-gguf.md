# kingjones777/Player-1-35B-A3B-SuperRoc-GGUF

## Resumen

Player-1-35B-A3B-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo multimodal yyyang/Player-1-35B-A3B, publicada por el usuario kingjones777. El modelo base es un modelo de arquitectura Mixture of Experts (MoE) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones de parametros activos por token (segun la nomenclatura "35B-A3B"), que procesa entradas de texto e imagen y genera texto. Esta version concreta esta optimizada para su ejecucion en GPUs AMD con arquitectura RDNA 3.5, en especial el chip Strix Halo (Ryzen AI Max+ 395, gfx1151), mediante el motor de inferencia Super Roc.

La relevancia de esta publicacion radica en dos factores. Por un lado, demuestra que un modelo MoE multimodal de ~35B puede ejecutarse de forma local en hardware AMD integrado con 128 GB de memoria unificada, alcanzando velocidades de generacion de 71,5 tok/s y de procesamiento de prompt de 1771,2 tok/s en el chip mencionado. Por otro lado, introduce un formato de cuantizacion especifico para ROCm (ROCm-FP4) que busca reducir la huella de memoria manteniendo una perplejidad competitiva (7,99 frente a 8,06 de la variante de control sin proteccion STRIX_LEAN).

El repositorio ocupa 19,7 GB e incluye el archivo de pesos cuantizado Q4_0-ROCmFP4-FAST-imatrix y un archivo mmproj en BF16 para el soporte de vision. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal texto-imagen (no detallada en la informacion disponible) |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado por la plataforma) |
| Parametros activos | 3B (segun nomenclatura "A3B"; no verificado) |
| Longitud de contexto | 131.072 tokens (cargados en la medicion de Super Roc) |
| Tipos de cuantizacion | Q4_0-ROCmFP4-FAST-imatrix (GGUF); mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ROCm-FP4) |

## Arquitectura y entrenamiento

El modelo base yyyang/Player-1-35B-A3B emplea una arquitectura Mixture of Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un coste computacional por token comparable al de un modelo denso mucho menor. La pipeline declarada es image-text-to-text, lo que indica que el modelo acepta imagenes como entrada ademas de texto; el repositorio incluye un archivo mmproj en BF16 que actua como proyector multimodal para el codificador de vision. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el formato de cuantizacion ROCm-FP4, desarrollado por el equipo ROCmFPX y adaptado por Super Roc para GPUs AMD. Segun la model card, la perplejidad medida sobre un documento tecnico en ingles de 11.000 tokens (con contexto de 4096) es de 7,99, ligeramente mejor que la variante de control STRIX_LEAN del mismo modelo (8,06). El archivo de pesos principal es un Q4_0-ROCmFP4-FAST-imatrix de 18.797.590.624 bytes, y el proyector multimodal mmproj-Player-1-35B-A3B-BF16.gguf ocupa 902.821.920 bytes. El modelo soporta un modo de razonamiento ("thinking") que se activa por peticion mediante chat_template_kwargs.enable_thinking y que en el comando de ejemplo aparece desactivado.

## Capacidades

- Generacion de texto y razonamiento, con modo "thinking" activable por peticion.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el proyector mmproj en BF16; la prueba de vision reportada es "pass".
- Generacion de codigo: se midio una velocidad de 71,3 tok/s en una media de dos prompts de codigo.
- Soporte de tool calling / function calling: la medicion reporta 7/8 llamadas correctas en modo requerido y 7/8 en modo automatico.
- Capacidades de agente y razonamiento multi-paso: implicitas en el soporte de tool calling y en la ventana de contexto de 131.072 tokens.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Cache de prompt: en el segundo turno de una conversacion se reutilizaron 6961 de 6986 tokens de prompt.
- Contexto largo: se cargo una ventana de 131.072 tokens en la medicion.

## Casos de uso

- Asistente local multimodal en estacion de trabajo AMD: el modelo puede procesar capturas de pantalla o imagenes junto con texto en un equipo con Ryzen AI Max+ 395 y 128 GB, gracias al soporte image-text-to-text y a la cuantizacion ROCm-FP4 que reduce la huella de memoria.
- Generacion de codigo en entorno local: con 71,3 tok/s en generacion de codigo y soporte de tool calling, es adecuado para asistentes de programacion que ejecutan funciones o consultan herramientas desde el propio equipo sin depender de la nube.
- Agentes multi-paso con contexto largo: la ventana de 131.072 tokens y el cache de prompt (6961 de 6986 tokens reutilizados en el segundo turno) permiten mantener conversaciones o tareas de agente extensas con coste reducido de reprocesamiento.
- Automatizacion de atencion al cliente con entrada de imagenes: el modelo puede gestionar conversaciones multi-turno e interpretar imagenes enviadas por el usuario (por ejemplo, capturas de errores o documentos) gracias a su pipeline multimodal.
- Analisis de documentos tecnicos extensos: la perplejidad medida sobre un documento tecnico de 11.000 tokens (7,99) y el contexto de 131.072 tokens lo hacen apto para resumir o responder preguntas sobre documentacion larga.
- Despliegue en servidor local con Super Roc: el comando `superroc serve` expone el modelo como endpoint compatible con la API de chat en el puerto 8080, integrable en pipelines internos o en herramientas como Lemonade.
- Evaluacion de cuantizaciones en hardware AMD: el repositorio sirve como referencia reproducible (con hashes SHA256 y metricas publicadas) para comparar el rendimiento de ROCm-FP4 frente a otras cuantizaciones en GPUs RDNA 3, 3.5 y 4.

## Benchmarks y rendimiento

Las metricas publicadas en la model card corresponden a mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 (128 GB) con Super Roc 0.20.3, una peticion a la vez, medidas el 2026-11-24. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 2 |
| Prompt tok/s (p1k) | 1771,2 |
| Prompt tok/s (p8k) | 1860,6 |
| Generacion tok/s (p1k) | 71,5 |
| Generacion tok/s (p8k) | 170,33 |
| Generacion de codigo tok/s | 71,3 (media de 2 prompts) |
| Tool calls (requerido / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / total) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |
| Perplejidad (documento tecnico 11K, contexto 4096) | 7,99 (control STRIX_LEAN: 8,06) |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos Q4_0-ROCmFP4 ocupa aproximadamente 18,8 GB y el proyector mmproj BF16 unos 0,9 GB, por lo que se necesita del orden de 20 GB de memoria para cargar ambos; con contexto de 131.072 tokens el consumo de KV cache anade memoria adicional no cuantificada en la informacion disponible.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB, que es el chip para el que Super Roc esta optimizado y donde se midieron las velocidades. Existe una compilacion de vista previa (AMD Preview 1) para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Cabe en GPU consumer: si, en GPUs AMD con memoria suficiente (Strix Halo con memoria unificada de 128 GB). En GPUs con menos memoria que el modelo, Super Roc mantiene algunas capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor principal, con `superroc serve`), Lemonade (integracion mediante `lemonade pull` y `lemonade chat`), y llama.cpp/ggml como base subyacente. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: 71,5 tok/s de generacion a p1k y 170,33 tok/s a p8k; 1771,2 tok/s de prompt a p1k y 1860,6 tok/s a p8k; tiempo de carga de 2 s; 71,3 tok/s en generacion de codigo. No se publican latencias de primera respuesta ni metricas para otras GPUs.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (MoE multimodal de ~35B con cuantizacion GGUF para AMD). La unica comparacion directa disponible es con la variante de control STRIX_LEAN del mismo modelo, que obtiene una perplejidad de 8,06 frente a 7,99 de esta version ROCm-FP4. Para el resto de alternativas, los datos son no disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Player-1-35B-A3B-SuperRoc-GGUF (este) | 35B totales / 3B activos | 131.072 tokens | Perplejidad 7,99; 71,5 tok/s gen. en Strix Halo | Apache 2.0 | Hugging Face (GGUF) |
| Player-1-35B-A3B (control STRIX_LEAN) | 35B totales / 3B activos | no disponible | Perplejidad 8,06 | Apache 2.0 (heredada del base) | no disponible |
| Otras alternativas MoE multimodales de ~35B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo base de terceros, hereda los sesgos de su dataset de entrenamiento, no detallado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; como todo modelo generativo, existe riesgo, especialmente en tareas de vision y razonamiento largo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la unica medicion de perplejidad es sobre un documento en ingles. El contexto maximo cargado es de 131.072 tokens, pero no se detalla el comportamiento mas alla de esa ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base yyyang/Player-1-35B-A3B, no incluidas en la informacion disponible.
- Caveat de hardware: las velocidades publicadas solo aplican a Strix Halo (gfx1151) con Super Roc 0.20.3; para RDNA 3, RDNA 3.5 y RDNA 4 solo hay una compilacion de vista previa sin metricas. En GPUs con menos memoria que el modelo, parte de las capas residen en memoria del sistema con penalizacion de velocidad.
- Caveat de cuantizacion: la cuantizacion Q4_0-ROCmFP4-FAST-imatrix degrada la precision respecto al modelo original; la perplejidad de 7,99 se midio con contexto 4096 sobre un documento de 11K tokens, no en el contexto maximo de 131.072.
- Caveat de tool calling: la tasa de exito reportada es de 7/8 en ambos modos (requerido y automatico), lo que implica un 12,5% de fallos en las pruebas realizadas.
- Caveat de parametros: el recuento de parametros (35B totales, 3B activos) proviene de la nomenclatura del modelo y no ha sido verificado por la plataforma; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Caveat de vision: la prueba de vision se reporta como "pass" sin detalle de la bateria de pruebas ni de la resolucion de imagen soportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Player-1-35B-A3B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/yyyang/Player-1-35B-A3B
- Motor Super Roc (GitHub): https://github.com/kingjones30/superroc
- Compilacion de vista previa para GPUs AMD (RDNA 3, 3.5 y 4): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
