# kingjones777/Qwen3.5-2B-ROCmFP4-GGUF

## Resumen
Qwen3.5-2B-ROCmFP4-GGUF es una coleccion de cuantizaciones GGUF en formatos ROCmFP4 y ROCmFPX del modelo base Qwen/Qwen3.5-2B, un modelo multimodal de tipo image-text-to-text desarrollado por el equipo Qwen de Alibaba. La publicacion corre a cargo de kingjones777 y esta orientada a GPUs AMD, en particular el chip Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151) con memoria unificada de 128 GB. El modelo puede procesar texto e imagenes y generar respuestas conversacionales con soporte declarado de contextos de hasta 131.072 tokens en el motor de inferencia Super Roc.

El modelo tiene 1.881.825.088 parametros segun los metadatos del Hub y se ofrece en cuatro variantes cuantizadas de entre 1,12 GiB y 1,85 GiB, mas un proyector multimodal BF16 de 0,67 GB. La relevancia principal es que se trata de la primera cuantizacion en formato ROCmFP4/ROCmFPX para este modelo, pensada para exprimir los aceleradores de IA integrados de AMD. El almacenamiento de pesos emplea un formato propietario de 4,5 bits por peso con dos escalas por cada 32 pesos, y las capas recurrentes y de atencion se almacenan en distintos niveles de precision segun la variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo multimodal image-text-to-text derivado de Qwen/Qwen3.5-2B); los archivos presentan capas feed-forward, atencion y recurrentes |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131.072 tokens segun la configuracion medida en Super Roc |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso), ROCmFPX 6-bit (6,5 bits), ROCmFPX 8-bit (8,25 bits), Q6_K (6,56 bits), Q8_0 (8,5 bits) y BF16 para el proyector multimodal |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multimodal: archivo principal + mmproj-BF16.gguf) |

## Arquitectura y entrenamiento
Los archivos GGUF almacenan el modelo con distintas combinaciones de precision por tipo de capa. La variante Q4_0_ROCMFP4_COHERENT usa ROCmFP4 (4,5 bits) en capas feed-forward, atencion y recurrentes, con el embedding de entrada en Q6_K (6,56 bits), alcanzando una media de 5,07 bits por peso. Las variantes Q6 y Q8 emplean ROCmFPX y Q8_0 segun el tensor, con medias que van de 7,64 a 8,42 bits por peso. Los cuatro archivos suman un tamano de repositorio de 7,6 GB junto al proyector multimodal BF16.

No hay datos detallados sobre datos de entrenamiento, uso de RLHF/DPO ni innovaciones internas de la arquitectura base Qwen3.5-2B en la informacion disponible. La model card indica que las cuantizaciones se construyeron a partir del GGUF BF16 del Hub sin reconversion, y que cada variante se verifico individualmente en hardware real (Ryzen AI Max+ 395, gfx1151, 128 GB unificados). El formato ROCmFP4/ROCmFPX procede del trabajo del proyecto ROCmFPX sobre llama.cpp.

## Capacidades
- Generacion de texto conversacional y multimodal de entrada: procesa texto e imagenes combinadas (pipeline image-text-to-text).
- Razonamiento con modo thinking: la model card menciona etiquetas think y un parametro enable_thinking activable por peticion; el comando de ejemplo lo desactiva por defecto.
- Tool calling / function calling: 7 de 8 pruebas superadas en las modalidades required y auto durante la medicion.
- Capacidades multilingues: no disponibles en los metadatos.
- Contexto largo: carga efectiva de 131.072 tokens y cache de prompt (6962/6986 tokens reutilizados en el segundo turno).
- Soporte de agentes: las variantes con sufijo AGENT ajustan la receta de precision para aceptar mejor borradores especulativos, si bien Qwen3.5-2B no incluye drafter (EAGLE/MTP).

## Casos de uso
- Atencion al cliente local con privacidad: el modelo puede gestionar conversaciones multi-turno con el contexto de 131.072 tokens y el cache de prompt, desplegado en hardware AMD Strix Halo para evitar datos fuera del equipo; el soporte de tool calling permite consultar sistemas internos.
- Analisis de imagenes con texto asociado: al tener mmproj-BF16 y pipeline image-text-to-text, puede usarse para descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados dentro de un flujo local en AMD.
- Asistente de codigo en un portatil o miniPC AMD: con la variante Q4_0_ROCMFP4_COHERENT, 127 tok/s de generacion y 129,2 tok/s en prompts de codigo, es adecuado para autocompletado y revision rapida sin enviar codigo a la nube.
- Agentes de razonamiento multi-paso en local: el soporte de function calling (7/8 pruebas) y el modo thinking permiten encadenar herramientas en un entorno controlado.
- Despliegue de pruebas rapidas para validar aplicaciones multimodales antes de invertir en GPU mayores: la variante de 1,19 GB se carga en 1 segundo y conserva la misma correccion (3/3 en pruebas) que los cuantis de 8 bits.
- Investigacion con hardware AMD gfx1151: sirve como banco de pruebas reproducible para medir formatos ROCmFP4/ROCmFPX y comparar cuantizaciones 4-bit frente a 8-bit en llama.cpp modificado.
- Asistente conversacional con contexto muy largo en un entorno sin internet: la ventana de 131.072 tokens permite incorporar manuales o corpus extensos sin fragmentacion agresiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks del tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Metrica medida en Super Roc 0.20.0 (Ryzen AI Max+ 395, 128 GB) | Valor |
|---|---|
| Prompt tok/s (p1k) | 3865,5 |
| Prompt tok/s (p8k) | 515,8 |
| Generacion tok/s (p1k) | 127,0 |
| Generacion tok/s (p8k) | 110,15 |
| Generacion de codigo tok/s | 129,2 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (reutilizado / prompt) | 6962 / 6986 tokens |
| Tiempo de carga | 1 s |
| Vision | no soportada en esa build |
| Drafter | off |

| Variante | ftype | Tamano | token_embd | Decodificacion | Correccion |
|---|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 102 | 1,12 GiB | Q6_K | 106,44 tok/s | 3/3 |
| Q6_0_ROCMFPX_AGENT | 114 | 1,68 GiB | Q8_0 | 75,05 tok/s | 3/3 |
| Q8_0_ROCMFPX | 111 | 1,83 GiB | Q8_0 | 77,38 tok/s | 3/3 |
| Q8_0_ROCMFPX_AGENT | 115 | 1,85 GiB | Q8_0 | 76,77 tok/s | 3/3 |

## Requisitos de hardware
- GPU principal soportada: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.
- Otras AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante Super Roc AMD Preview 1, sin velocidades medidas.
- Si la GPU tiene menos memoria que el tamano del modelo, se pueden mantener algunas capas en memoria de sistema con la consiguiente perdida de velocidad.
- No cargan en versiones estandar de llama.cpp, Ollama ni LM Studio; requieren una build compatible con ROCmFPX.
- Motores de despliegue compatibles: Super Roc (fork de llama.cpp orientado a Strix Halo) y Lemonade mediante configuracion de llama.cpp con binarios ROCm.
- VRAM aproximada: 1,19 GB (variante Q4) a 1,98 GB (variante Q8) mas 0,67 GB para mmproj si se usa vision; en real, el consumo dependera del contexto y de la implementacion.
- Throughput medido en Q4: 3865,5 tok/s de prompt a 1K y 127 tok/s de generacion; a 8K, 515,8 tok/s de prompt y 110,15 tok/s de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-ROCmFP4-GGUF (este) | 1,88 B | Hasta 131.072 tokens | 127 tok/s generacion en Strix Halo (medido) | Apache-2.0 | Requiere build ROCmFPX; orientado a AMD gfx1151 |
| Qwen/Qwen3.5-2B (BF16) | 1,88 B | No disponible | No disponible | Apache-2.0 | Modelo base original, mayor uso de memoria |
| Otros cuantis GGUF del mismo modelo en formatos estandar (Q4_K_M, Q8_0) | 1,88 B | Depende del motor | No disponible | Apache-2.0 | Funcionan en llama.cpp, Ollama y LM Studio estandar |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias
- Restriccion de motor: los archivos no se cargan en llama.cpp estandar, Ollama ni LM Studio; necesitan Super Roc o una build de llama.cpp con soporte ROCmFPX.
- Soporte de vision incompleto: aunque se incluye mmproj-BF16, la build medida indica vision no soportada; la model card advierte que es necesaria la opcion `-fa off` para usar imagen.
- Sin drafter especulativo: Qwen3.5-2B no incluye EAGLE/MTP, por lo que la variante AGENT no aprovecha el beneficio para el que se disenaron esas recetas; la Q6_0_ROCMFPX_AGENT es mas grande y lenta que la Q8_0 sin AGENT.
- Soporte de GPU fuera de Strix Halo en estado de vista previa, sin velocidades publicadas.
- Idiomas no declarados en los metadatos; conviene verificar el comportamiento multilingue antes de usar en produccion.
- Los formatos ROCmFP4/ROCmFPX son recientes y no reconocidos por el etiquetado del Hub, lo que puede generar discrepancias en las cifras mostradas.
- Riesgo de alucinacion y sesgos propio de los modelos de 2B; no se documentan evaluaciones especificas.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-2B-ROCmFP4-GGUF
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencia de reportes en GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
