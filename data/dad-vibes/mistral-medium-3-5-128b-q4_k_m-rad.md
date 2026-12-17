# dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad

## Resumen

Mistral-Medium-3.5-128B-Q4_K_M-rad es un contenedor `.rad` del motor de inferencia Radiance (y de su fork para Windows, Brilliance) que empaqueta la cuantizacion Q4_K_M de bartowski del modelo Mistral Medium 3.5 128B de Mistral AI. No es un modelo nuevo ni un reentrenamiento: es una importacion bit-exacta del GGUF original, sin recuantizar ni editar los pesos, pensada para ejecutarse sobre GPUs AMD RDNA4 mediante HIP/ROCm.

El modelo base es un transformer denso de 128.000 millones de parametros con 88 capas y una ventana de contexto de 256K tokens, configurado con RoPE escalado por YaRN (factor 64 sobre 4096) tras el arreglo de configuracion de contexto largo publicado por Mistral el 1 de mayo de 2026. El contenedor ocupa 73,02 GiB repartidos en ocho partes de 10 GiB y esta pensado para despliegues en tensor parallel 4 sobre cuatro tarjetas Radeon AI PRO R9700 de 32 GB.

Su relevancia es practica: permite servir un modelo denso de 128B en cuantizacion de 4 bits sobre hardware AMD con kernels nativos Q4_K, atencion paginada gqa-12 y decodificacion especulativa EAGLE, con velocidades medidas de 22-31 tok/s en un solo stream y hasta 74 tok/s agregados en ocho streams. Es un estado de vista previa (preview) en Brilliance 0.4.1, no una version estable de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (88 capas), sin mezcla de expertos |
| Parametros totales | 128B (modelo base Mistral Medium 3.5 128B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens en el modelo base; perfiles practicos de 32K y 68K verificados en el contenedor |
| Tipos de cuantizacion | Q4_K_M (imatrix): Q4_K en `ffn_gate`/`ffn_up`/`token_embd`; Q6_K en `attn_q`/`attn_v`/`ffn_down` (44 de 88 capas) y en `output`; Q5_K en `attn_k`/`attn_output`; normas en F32 |
| Idiomas soportados | No disponible en la model card; las pruebas incluyen prompts en ingles, frances y chino |
| Licencia | modified-mit (etiqueta `license: other`, `license_name: modified-mit`) |
| Formato de pesos | Contenedor `.rad` (Radiance/Brilliance), importacion bit-exacta de GGUF |
| Tamano del contenedor | 73,02 GiB (78.407.712.768 bytes), en 8 partes `.part-00` a `.part-07` |
| Tokenizer | Tekken de Mistral, con ids 34-37 para etiquetas think y `[MODEL_SETTINGS]` |
| RoPE | YaRN factor 64 sobre 4096, beta_fast 4, beta_slow 1, attention factor 1,4158883 |
| Motor de inferencia | Brilliance 0.4.1 o posterior (plugin `mistral3`, kernel gqa-12, kernels Q4_K nativos) |
| Hardware objetivo | Cuatro GPUs RDNA4 de 32 GB (Radeon AI PRO R9700), tensor parallel 4 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 88 capas con 128.000 millones de parametros, sin componentes MoE. El contenedor conserva la arquitectura exacta del GGUF: proyecciones q, k y v separadas (aunque Brilliance 0.4.1 tambien carga conversiones mas nuevas que fusionan [q | v]), atencion con cabeceras agrupadas (gqa-12 en el kernel de atencion paginada) y RoPE con escalado YaRN de factor 64 sobre 4096, con `mscale_all_dim` a 0 tras el arreglo de configuracion de contexto largo de Mistral del 1 de mayo de 2026. El tokenizer es Tekken, con las etiquetas think y de ajustes del modelo como tokens especiales 34-37, verificado contra Hugging Face transformers en 2.307 ids sin diferencias.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni si hubo fases de RLHF o DPO, porque la model card del contenedor no las documenta. La innovacion tecnica relevante de este artefacto no esta en el entrenamiento sino en la importacion: cada bloque cuantizado se copia sin cambios desde el GGUF de bartowski (Q4_K_M generado con imatrix), con totales de bytes por encoding identicos a los del header del GGUF (Q4_K 48.554.311.680 bytes, Q6_K 19.941.949.440, Q5_K 9.896.460.288, F32 8.699.904). Brilliance suma los pesos de 4 bits con multiplicaciones-suma fusionadas, por lo que las log-probabilidades difieren en los ultimos bits (diferencia maxima de 0,243 en los tokens comprobados) pero las respuestas greedy son identicas a las de llama.cpp b13030 en nueve prompts de prueba. El perfil recomendado activa por defecto un drafter EAGLE de Mistral, que solo propone tokens y no altera la salida byte a byte.

## Capacidades

- Generacion de texto en modo conversacional con plantilla de chat embebida en el GGUF.
- Razonamiento con esfuerzo configurable (la model card menciona pruebas con "high reasoning effort") y uso de etiquetas think en el tokenizer.
- Llamada a herramientas (tool calling / function calling), verificado en el recorrido de primera ejecucion de Brilliance 0.4.1 (51 de 51 comprobaciones, incluidas llamadas a herramientas).
- Capacidades de vision mediante un sidecar separado (`dad-vibes/Mistral-Medium-3.5-128B-vision-rad`, 4,99 GiB) que sirve la torre Pixtral del modelo; el perfil `mistral-medium-35-4card-b32-vision` maneja texto e imagenes.
- Contexto largo: se respondio correctamente a un prompt de 65.276 tokens con un perfil de 68K de contexto.
- Multilinguee: las pruebas incluyen prompts en frances y chino ademas de ingles.
- Decodificacion especulativa con el drafter EAGLE de Mistral (`dad-vibes/Mistral-Medium-3.5-128B-EAGLE-rad`), activada por defecto en el perfil recomendado.
- No se documentan capacidades de audio ni de generacion de codigo especificas mas alla de las pruebas genericas de codigo mencionadas.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 68K tokens verificados, lo que permite arrastrar historiales largos y documentacion de producto sin truncar; el perfil de 32K con dos peticiones concurrentes consume unos 24,8 GiB de VRAM por tarjeta.
- Analisis de documentos extensos: con 256K tokens de ventana en el modelo base y 65.276 tokens probados con exito, es adecuado para resumir contratos, informes tecnicos o expedientes completos en una sola pasada.
- Agentes con tool calling: el soporte de llamadas a herramientas verificado en el recorrido de primera ejecucion permite integrarlo en flujos de agentes que consultan APIs o bases de datos y encadenan varios pasos.
- Asistentes de codigo en pipelines internos: las pruebas de la model card incluyen prompts de codigo y el modelo admite tool calling, por lo que puede usarse como generador de parches o revision de codigo en un entorno con GPUs AMD.
- Despliegue on-premise sobre hardware AMD: al ejecutarse en cuatro Radeon AI PRO R9700 con ROCm/HIP y tensor parallel 4, encaja en organizaciones que no quieren depender de GPUs NVIDIA para servir un modelo de 128B.
- Analisis de imagenes con el sidecar de vision: el perfil `mistral-medium-35-4card-b32-vision` permite tareas de descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados.
- Generacion de texto a gran volumen con concurrencia moderada: los 74 tok/s agregados en ocho streams medidos en una compilacion previa de 0.4.1 lo hacen viable para cargas de batch con latencia no critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad e integridad del contenedor:

| Metrica | Valor |
|---|---|
| Velocidad, un stream, decode (A/B, cuatro R9700 a TP4) | 22,0-22,4 tok/s sin drafter; 29,8-31,2 tok/s con EAGLE y 3 borradores |
| Speed card de Brilliance 0.4.1 (generacion, 256 tokens, greedy, EAGLE activo) | 27,5 tok/s con una peticion; 37 tok/s agregados con dos peticiones |
| Velocidad agregada (compilacion previa de 0.4.1) | 74 tok/s en ocho streams |
| Prefill | 511 / 506 / 461 / 422 tok/s a 2K / 8K / 32K / 64K tokens |
| VRAM por tarjeta | ~24,8 GiB a 32K de contexto con dos peticiones; ~26,05 GiB con drafter EAGLE |
| Equivalencia con llama.cpp b13030 | Respuestas greedy identicas en nueve prompts; diferencia maxima de log-probabilidad 0,243 |
| Integridad | SHA-256 de las 8 partes coincide con `SHA256SUMS`; reconstruccion local byte-identica al GGUF |

## Requisitos de hardware

- VRAM: el contenedor pesa 73,02 GiB, por lo que necesita al menos cuatro GPUs de 32 GB en tensor parallel 4; en la configuracion medida se usan unos 24,8 GiB por tarjeta a 32K de contexto con dos peticiones, y unos 26,05 GiB con el drafter EAGLE.
- GPU recomendadas: cuatro Radeon AI PRO R9700 (RDNA4) a TP4, las tarjetas con las que se valido el contenedor (a -20% de potencia de placa, -50 mV y reloj de VRAM de fabrica).
- No cabe en GPUs de consumo: 73 GiB de pesos cuantizados exceden cualquier tarjeta consumer individual; se requiere un conjunto multi-GPU.
- Opciones de despliegue: Brilliance 0.4.1 o posterior en Windows con HIP/ROCm (plugin `mistral3`, kernel gqa-12 y kernels Q4_K nativos); el perfil `mistral-medium-35-4card-b32` se sirve con `serve.ps1 mistral-medium-35-4card-b32 -Fetch`, que descarga, verifica y une las partes junto con el drafter EAGLE. El GGUF original de bartowski puede ejecutarse con llama.cpp (b13030 probado en CPU como referencia).
- Latencia y throughput: 22,0-22,4 tok/s en un stream sin drafter y 29,8-31,2 tok/s con EAGLE; 27,5 tok/s con una peticion y 37 tok/s agregados con dos segun la speed card; prefill de 511 tok/s a 2K y 422 tok/s a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Medium-3.5-128B-Q4_K_M-rad (este) | 128B densos | 256K (68K verificado) | `.rad` / Brilliance 0.4.1 en RDNA4 | modified-mit | Preview; 0 descargas en el Hub |
| mistralai/Mistral-Medium-3.5-128B (base) | 128B densos | 256K | Pesos originales de Mistral | Licencia de Mistral (no detallada aqui) | Modelo base oficial |
| bartowski/mistralai_Mistral-Medium-3.5-128B-GGUF | 128B densos | 256K | GGUF / llama.cpp | Segun modelo base | GGUF Q4_K_M de referencia usado como origen |
| dad-vibes/Mistral-Medium-3.5-128B-EAGLE-rad | Drafter EAGLE | No aplica | `.rad` | No disponible | Companion para decodificacion especulativa |
| dad-vibes/Mistral-Medium-3.5-128B-vision-rad | Torre Pixtral (sidecar, 4,99 GiB) | No aplica | `.rad` | No disponible | Companion para vision |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en calidad con alternativas de la misma categoria; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Estado preview: el contenedor solo funciona en Brilliance 0.4.1 o posterior con el plugin `mistral3`, el kernel gqa-12 y los kernels Q4_K nativos, que no estan en el Radiance upstream; no se ha completado una ronda completa de descarga y union desde el Hub ni una prueba de soak.
- Requiere hardware muy especifico: cuatro GPUs RDNA4 de 32 GB (Radeon AI PRO R9700) en tensor parallel 4; no hay soporte documentado para NVIDIA ni para configuraciones de menos tarjetas.
- Licencia modified-mit: es una licencia modificada, no MIT estandar; hay que revisar el archivo LICENSE del repositorio antes de uso comercial.
- Riesgo de alucinacion: no se documenta ningun dato al respecto en la model card; como cualquier modelo generativo de 128B, requiere validacion en produccion.
- Idiomas: la model card no lista los idiomas soportados; solo hay pruebas puntuales en ingles, frances y chino.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Diferencias numericas: Brilliance suma los pesos de 4 bits con multiplicaciones-suma fusionadas, por lo que las log-probabilidades difieren en los ultimos bits respecto a llama.cpp (hasta 0,243 en los tokens comprobados), aunque las respuestas greedy son identicas.
- Vision y decodificacion especulativa dependen de sidecars separados (vision y EAGLE) que hay que descargar y configurar aparte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- GGUF de origen (bartowski): https://huggingface.co/bartowski/mistralai_Mistral-Medium-3.5-128B-GGUF
- Brilliance (fork de Radiance para Windows, AMD RDNA4): https://github.com/adamczhang/Brilliance
- Release Brilliance 0.4.1: https://github.com/adamczhang/Brilliance/releases/tag/v0.4.1
- Drafter EAGLE: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-EAGLE-rad
- Sidecar de vision: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-vision-rad
