# BlackRiverAI/DeepRiver-Flash-Server

## Resumen

DeepRiver Flash Server no es un modelo fundacional nuevo, sino un motor de inferencia local desarrollado por BlackRiver AI para ejecutar el checkpoint completo DeepSeek V4.1 Flash 1214 (un MoE de DeepSeek con 384 expertos por capa y 40 capas) sobre una unica maquina AMD Strix Halo con 128 GB de memoria unificada. El repositorio de Hugging Face actua como punto de distribucion del motor y su documentacion, no como alojamiento de pesos: los pesos, tokenizer, plantilla de chat y el drafter DSpark pertenecen a DeepSeek.

La propuesta tecnica es relevante porque el checkpoint ocupa 232 GiB (249 GB) en siete shards GGUF, con un backbone de 128,89 GiB (123,00 GiB en tensores de expertos enrutados) y una tabla Engram de 103,00 GiB, cifras que exceden la memoria de la maquina objetivo. DeepRiver resuelve el problema tratando el checkpoint como una jerarquia de almacenamiento y computo: pesos densos residentes en dispositivo, embeddings mapeados en host de solo lectura, expertos enrutados en streaming desde NVMe con cache acotada, tabla Engram respaldada en SSD y cache de prompt en RAM y disco.

El motor declara soporte para ROCm 7.15 sobre gfx1151, rutas nativas MXFP4/MXFP8, decodificacion especulativa DSpark con profundidad adaptativa y API HTTP compatible con OpenAI y Anthropic en el puerto 8091. La version documentada es v0.4.1 y la licencia del repositorio es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia para un transformer MoE (DeepSeek V4.1 Flash 1214); 40 capas, 384 expertos por capa |
| Parametros totales | No disponible (no se publica el recuento de parametros; se indica que el backbone pesa 128,89 GiB y los expertos enrutados 123,00 GiB) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF con IQ4_NL (tabla Engram de 103 GiB) e IQ2_XS (drafter DSpark); ruta nativa MXFP4 (expertos enrutados, 268,95 GiB) y MXFP8 (proyecciones densas, tabla Engram externa de 202,8 GB); embeddings y head en BF16; routers en F32 |
| Idiomas soportados | Ingles (segun la model card y los metadatos del repositorio) |
| Licencia | MIT (repositorio del motor; los pesos subyacentes son de DeepSeek) |
| Formato de pesos | GGUF en siete shards (232 GiB / 249 GB en disco); el repositorio no aloja pesos |

## Arquitectura y entrenamiento

DeepRiver es una capa de integracion de produccion alrededor del proyecto upstream Gufo: un motor fijado y parcheado con rutas de kernel nativas MXFP4/MXFP8, politica de streaming y cache, herramientas de cuantizacion y validacion operativa. El modelo subyacente es un transformer de mezcla de expertos con 40 capas y 384 expertos por capa, todos preservados sin poda, fusion ni aproximacion. La capa de servicio expone una API HTTP compatible con OpenAI y Anthropic en el puerto 8091, e incluye planificador, cache de prompt, streaming SSE, soporte de herramientas, vision, tokenizer y muestreo.

El mecanismo central es el streaming de expertos desde SSD con cache acotada en GPU (aproximadamente 88-98 GiB segun perfil), con expulsion LRU por clase de frecuencia, reloj y proteccion por capa, lecturas directas alineadas a 1 MiB con rafagas de 512 KiB en workers paralelos, prefetch de la siguiente capa predicho por el router y streaming por olas de sub-expertos (las filas gate/up se lanzan segun llegan y las filas down cuando llega la segunda pieza). La tabla Engram de 103,00 GiB nunca es residente: cada token hashea sus n-gramas en 48 filas de 256 valores, que se leen con lecturas posicionadas y se descomprimen en host.

La decodificacion especulativa DSpark usa un drafter de tres etapas que propone hasta cinco tokens a partir del flujo residual del objetivo, verificados en una sola pasada; DeepRiver anade profundidad de borrador adaptativa basada en confianza aprendida, margen de logits top-1/top-2 y residencia en cache de expertos, con la salida greedy inalterada por la politica de ancho de borrador. La cache de prompt almacena checkpoints de estado del decodificador (KV, historial Engram, anillo de replay) en 4 GiB de RAM y hasta 32 GiB en disco. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto con contexto largo de hasta 1.048.576 tokens.
- Razonamiento y conversacion multi-turno con re-prefill solo del sufijo nuevo gracias a la cache de prompt en RAM y disco.
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI y Anthropic.
- Capacidades de vision mediante el proyector de vision incluido en la clase de almacenamiento residente en dispositivo.
- Decodificacion especulativa DSpark con verificacion en una pasada y profundidad de borrador adaptativa.
- Ejecucion local en hardware AMD Strix Halo (gfx1151) con ROCm 7.15.
- Streaming SSE para respuestas incrementales.
- Soporte de LoRA (segun las etiquetas del repositorio).
- Capacidad multilingue limitada al ingles segun los metadatos declarados.

## Casos de uso

- Asistentes de codigo con repositorios completos: el contexto de 1.048.576 tokens permite cargar arboles de proyecto extensos y mantener conversaciones largas sin truncar, con la cache de prompt evitando re-prefill completo en cada turno.
- Agentes autonomos multi-paso: el soporte de tool calling y la API compatible con OpenAI y Anthropic facilitan integrar el motor en frameworks de agentes existentes sin adaptadores personalizados.
- Analisis de documentos extensos en local: informes, contratos o expedientes de cientos de miles de tokens pueden procesarse en una maquina de escritorio con 128 GB de memoria unificada, sin enviar datos a la nube.
- Investigacion sobre inferencia de MoE en hardware consumer: el motor sirve como banco de pruebas para tecnicas de streaming de expertos, prefetch predicho por router y decodificacion especulativa sobre gfx1151.
- Despliegue de un asistente con vision en entorno de escritorio: el proyector de vision residente permite tareas de descripcion de imagenes y extraccion de informacion de capturas o documentos escaneados.
- Servicio de generacion de texto compatible con clientes existentes: al exponer endpoints OpenAI y Anthropic en el puerto 8091, herramientas ya integradas pueden apuntar al motor local cambiando solo la URL base.
- Evaluacion de cuantizaciones GGUF frente a rutas nativas MXFP4/MXFP8: el repositorio incluye herramientas de cuantizacion y presupuesto de memoria para comparar perfiles de calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta cifras de velocidad de generacion en una maquina Strix Halo de 128 GB: 30,8 tok/s en perfil Flash, 23,3 tok/s en perfil Turbo (experimental) y 10,4 tok/s en perfil Native.

## Requisitos de hardware

- Memoria: maquina AMD Strix Halo con 128 GB de memoria unificada; el checkpoint completo ocupa 232 GiB (249 GB) en disco y requiere almacenamiento NVMe para el streaming de expertos.
- GPU: gfx1151 con ROCm 7.15. No se documentan requisitos para A100, H100 ni RTX 4090, y el motor esta orientado especificamente a Strix Halo.
- Cache de expertos en GPU: aproximadamente 88-98 GiB segun perfil, con presupuesto calculado por `tools/preflight.py` y `tools/memory_budget.py`.
- Almacenamiento: siete shards GGUF de 232 GiB mas la tabla Engram en SSD (103 GiB en IQ4_NL o 202,8 GB en MXFP8 externa); cache de prompt de hasta 32 GiB en disco.
- Despliegue: motor propio DeepRiver Flash Server v0.4.1 con API HTTP en el puerto 8091; no se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de despliegue de este motor.
- Rendimiento: 30,8 tok/s (Flash), 23,3 tok/s (Turbo, experimental) y 10,4 tok/s (Native) en la configuracion de referencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El repositorio no aloja pesos ni adaptadores: es necesario obtener el checkpoint DeepSeek V4.1 Flash 1214 por separado.
- Los pesos subyacentes, tokenizer, plantilla de chat y drafter DSpark son obra de DeepSeek; la licencia MIT del repositorio cubre el motor, no necesariamente el modelo base, cuyos terminos deben verificarse antes de uso comercial.
- El soporte de idiomas declarado se limita al ingles.
- El motor esta orientado a hardware AMD Strix Halo (gfx1151) con ROCm 7.15; no hay evidencia de soporte para GPUs NVIDIA u otras plataformas.
- El rendimiento depende criticamente del almacenamiento NVMe y de la cache de expertos; configuraciones con SSD mas lento o menor memoria pueden degradar el throughput.
- El perfil Turbo esta marcado como experimental.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin historial publico de validacion por terceros.
- No se publican benchmarks de calidad (MMLU, HumanEval, GSM8K u otros), por lo que no hay evidencia independiente del rendimiento cognitivo del sistema completo.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/BlackRiverAI/DeepRiver-Flash-Server
- GitHub: https://github.com/BlackRiver-AI/DeepRiver-Flash-Server
- Release v0.4.1: https://github.com/BlackRiver-AI/DeepRiver-Flash-Server/releases/tag/v0.4.1
- Documentacion ROCm: https://rocm.docs.amd.com/
- Perfil de BlackRiver AI en Hugging Face: https://huggingface.co/BlackRiverAI
