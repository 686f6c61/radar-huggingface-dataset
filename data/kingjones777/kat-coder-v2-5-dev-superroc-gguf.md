# kingjones777/KAT-Coder-V2.5-Dev-SuperRoc-GGUF

## Resumen

KAT-Coder-V2.5-Dev-SuperRoc-GGUF es una cuantizacion de 4 bits en formato GGUF del modelo Kwaipilot/KAT-Coder-V2.5-Dev, orientada especificamente a GPUs AMD y optimizada para el chip Strix Halo (Ryzen AI Max+ 395, gfx1151). La publica el usuario kingjones777 bajo licencia Apache 2.0 y se distribuye como un unico archivo de 19,56 GB con pesos en formato ROCmFP4, un formato de 4 bits disenado para GPUs AMD.

El valor diferencial de esta publicacion no esta en el modelo base, sino en el proceso de cuantizacion y en el ecosistema de inferencia asociado: el archivo conserva el bloque MTP (multi-token prediction) del modelo original para permitir decodificacion especulativa, e incluye capas criticas (routers, capas recurrentes y cabecera de borrador) en FP32 para preservar la fidelidad funcional. Esta pensado para ejecutarse con Super Roc, un motor de inferencia local para Strix Halo.

Es relevante ahora porque demuestra que es viable ejecutar un modelo coder de gran tamano en hardware de consumo AMD con 128 GB de memoria unificada, alcanzando mas de 100 tokens por segundo en generacion y mas de 1700 tokens por segundo en procesamiento de prompt. La publicacion registra 504 descargas y fue actualizada el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes y bloque MTP (derivada del modelo base KAT-Coder-V2.5-Dev) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 131 072 tokens (contexto cargado segun las mediciones del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits por peso), Q8_0 (cabecera draft), Q6_K (embedding de entrada), FP32 (routers, capas recurrentes y draft head); 4,41 bits por peso de media |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico: KAT-Coder-V2.5-Dev-Q4_0_ROCMFP4_STRIX-MTP.gguf, 19,56 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Kwaipilot/KAT-Coder-V2.5-Dev, del que esta publicacion es una cuantizacion. Segun la model card, el modelo emplea una mezcla de expertos (MoE) con capas recurrentes y un bloque MTP (multi-token prediction) que se conserva intacto para habilitar decodificacion especulativa con el drafter `mtp`.

El reparto de precision del archivo cuantizado es el siguiente: los expertos, la atencion, la cabeza de salida, las capas recurrentes y los expertos compartidos se almacenan en ROCmFP4 (18,15 GB); la cabecera de borrador integrada en Q8_0 (0,90 GB); el embedding de entrada en Q6_K (0,42 GB); y los routers, las capas recurrentes y la cabecera de borrador en FP32 (91 MB). ROCmFP4 es un formato de 4 bits para GPUs AMD que usa una escala por cada 32 pesos (4,25 bits/peso) o dos escalas por cada 32 pesos (4,5 bits/peso).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Tampoco se documentan innovaciones adicionales mas alla de la decodificacion especulativa via MTP y la cuantizacion ROCmFP4.

## Capacidades

- Generacion de texto y codigo: el modelo esta orientado a tareas de programacion (se presenta como "Coder").
- Razonamiento con modo thinking: la model card indica que el modo thinking se controla por peticion mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva (`--think off`).
- Tool calling / function calling: las mediciones del autor reportan 7/8 en tool calls en modo requerido y 7/8 en modo automatico.
- Decodificacion especulativa con drafter MTP integrado.
- Cache de prompt: se reporta reutilizacion de cache con 6961 de 6986 tokens reutilizados en el segundo turno.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Asistente de programacion local en estaciones de trabajo AMD Strix Halo: el modelo se ejecuta integramente en la GPU integrada del Ryzen AI Max+ 395 con 128 GB de memoria unificada, permitiendo autocompletado y generacion de codigo sin depender de la nube a 109,95–198,26 tok/s de generacion.
- Integracion en pipelines de CI/CD con tool calling: el soporte de function calling (7/8 en las pruebas del autor) permite conectar el modelo a herramientas de build, linters y gestores de incidencias dentro de flujos automatizados.
- Refactorizacion y revision de codigo con contexto largo: los 131 072 tokens de ventana permiten cargar repositorios o modulos extensos y mantener coherencia entre archivos en una misma conversacion.
- Agentes de codigo multi-paso: la combinacion de modo thinking por peticion y tool calling habilita bucles de razonamiento y accion para resolver tareas de programacion complejas.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local, es apto para organizaciones que no pueden enviar codigo propietario a APIs externas.
- Prototipado con Lemonade: la model card documenta la integracion via `lemonade config` y `lemonade pull`, lo que facilita el uso en entornos de escritorio con interfaz de chat.
- Evaluacion de cuantizaciones ROCmFP4: el archivo sirve como referencia practica para medir el impacto de la cuantizacion a 4 bits en un modelo MoE con capas recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las mediciones de inferencia del autor en Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0 (una peticion a la vez, medidas el 23 de noviembre de 2026):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 21 s |
| Prompt tok/s (p1k) | 1736,2 |
| Prompt tok/s (p8k) | 1819,0 |
| Generacion tok/s (p1k) | 109,95 |
| Generacion tok/s (p8k) | 198,26 |
| Generacion de codigo tok/s | 127,0 (media de 2 prompts) |
| Tool calls (requerido / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cached / prompt) | 6961 / 6986 tokens |
| Contexto cargado | 131 072 tokens |
| Drafter | mtp |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el archivo pesa 19,56 GB, por lo que se necesita al menos esa cantidad de memoria disponible para cargar los pesos completos, mas el espacio para la cache KV del contexto (no cuantificada en la model card; con 131 072 tokens el consumo adicional depende de la implementacion).
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB es el objetivo principal y el unico con velocidades medidas. Existen builds de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).
- En GPUs con menos memoria que el modelo se pueden mantener capas en memoria del sistema, con menor velocidad.
- Opciones de despliegue: Super Roc (motor propio de la publicacion), Lemonade como interfaz (con la configuracion de binario ROCm indicada en la model card), y llama.cpp/ggml como base sobre la que se construye Super Roc. No se documenta soporte con vLLM ni TGI.
- Latencia y throughput: los valores medidos se recogen en la seccion de benchmarks; no hay datos para GPUs distintas de Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KAT-Coder-V2.5-Dev-SuperRoc-GGUF (esta publicacion) | No disponible | 131 072 tokens | 109,95–198,26 tok/s en Strix Halo (generacion) | Apache 2.0 | Hugging Face, 504 descargas |
| Kwaipilot/KAT-Coder-V2.5-Dev (modelo base) | No disponible | No disponible | No disponible | Apache 2.0 (segun la publicacion derivada; no verificado en la fuente) | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de otros modelos coder comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 4 bits: aunque ROCmFP4 preserva routers y capas recurrentes en FP32, la precision reducida de expertos y atencion puede degradar tareas de razonamiento o generacion de codigo sensible a precision; no se han publicado evaluaciones comparativas frente al modelo base.
- Rendimiento especifico de plataforma: las cifras publicadas solo aplican a Strix Halo con Super Roc 0.20.0; en otras GPUs AMD las velocidades no estan publicadas y los resultados son de vista previa.
- La cuantizacion depende de un formato (ROCmFP4) que Hugging Face aun no reconoce: las etiquetas y el recuento de bits del repositorio pueden no coincidir con el contenido real del archivo.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad ni tasas de alucinacion.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue fuera del ingles sin evaluacion.
- Tool calling no perfecto: las pruebas del autor reportan 7/8 en ambos modos, lo que implica un 12,5% de fallos en la muestra, relevante para automatizaciones criticas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de las herramientas asociadas (Super Roc, llama.cpp/ggml, ROCmFPX) por separado.
- No se documenta el tamano real de parametros del modelo base, lo que impide estimar requisitos de memoria en escenarios que requieran precision completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/KAT-Coder-V2.5-Dev-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Motor Super Roc (GitHub): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue #4 (reportes de compatibilidad): https://github.com/kingjones30/superroc/issues/4
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
