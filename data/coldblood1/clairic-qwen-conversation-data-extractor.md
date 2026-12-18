# coldblood1/Clairic-Qwen-Conversation-Data-Extractor

## Resumen

Clairic-Qwen-Conversation-Data-Extractor es un ajuste fino del modelo MoE Qwen4-35B-A3B de Alibaba, desarrollado por el usuario coldblood1, orientado a la extraccion estructurada de informacion en conversaciones de atencion al cliente y centros de llamadas. El modelo aplica la filosofia "System One" de Cloudflare Clairic: elimina la prosa conversacional y el coste de la cadena de razonamiento para volcar directamente campos tipados (intencion primaria, sub-intencion jerarquica, motivos de retencion y escalado anclados a turnos, estado de resolucion, resumen, idioma detectado y trayectoria de sentimiento).

El backbone es un MoE disperso de 35B parametros con 256 expertos enrutados (8 enrutados + 1 compartido, unos 3B activos por token) y 40 capas, de las cuales 30 usan estados recurrentes lineales Gated DeltaNet intercalados 3:1 con Qwen Sparse Attention. Ademas, Qwen4-35B-A3B incorpora una tabla N-gram por capa de 20B parametros que puede descargarse a RAM del host, lo que permite ejecutar el backbone en GPUs de 16 GB (T4) y 24 GB (L4, RTX 4090).

El modelo cubre ingles, hindi en devanagari, hinglish, espanol y conversaciones con cambio de codigo, y se distribuye en formato GGUF con licencia Apache 2.0. Su relevancia actual radica en que ofrece extraccion estructurada con restricciones gramaticales GBNF, telemetria calibrada de `p_null` y `confidence`, y anclaje de eventos por turno resistente a errores de ASR, todo ello sin sobrecoste de razonamiento en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention, intercalado 3:1) y tabla N-gram por capa (Engram) |
| Parametros totales | 35B en el backbone MoE + 20B en la tabla N-gram por capa (Engram) |
| Parametros activos | Aproximadamente 3B por token (8 expertos enrutados + 1 compartido de 256 expertos enrutados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q3_K_S, Q4_K_M, Q8_0, adaptador LoRA en F16 |
| Idiomas soportados | Ingles (en), hindi devanagari (hi), hinglish (hi_latn), espanol (es), conversaciones bilingues con cambio de codigo (mixed) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (modelo base y adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE disperso con 256 expertos enrutados del que se activan 8 mas 1 compartido por token, lo que da unos 3B parametros activos. De las 40 capas, 30 emplean estados recurrentes lineales Gated DeltaNet y 10 usan Qwen Sparse Attention, intercaladas en proporcion 3:1. El backbone incluye ademas una tabla N-gram por capa (Engram) de 20B parametros (`per_layer_token_embd.weight`), que en la variante con descarga a host se mantiene en RAM o NVMe via `mmap`, permitiendo que el backbone MoE se ejecute integramente en GPU.

El ajuste fino se realizo sobre seis datasets de conversaciones de soporte al cliente y centros de llamadas en ingles, hindi, hinglish y espanol (NebulaByte, strova-ai, Faramir/Bitext-spanish, datadhara, ankitdhiman y FreedomIntelligence/alpaca-gpt4-hindi). Se ofrecen dos lineups entrenados y calibrados de forma independiente: uno sobre `wolledotai/Qwen4-35B-A3B-TableFree` (tabla N-gram destilada en el backbone, archivo unico) y otro sobre `unsloth/Qwen4-35B-A3B-GGUF` (tabla N-gram descargada a RAM). En ambos casos el LoRA entrenado esta integrado en los pesos, sin sobrecoste en tiempo de ejecucion.

Innovaciones tecnicas destacadas: supresion de la cadena de razonamiento cerrando el bloque de razonamiento en el tokenizador (`reasoning_effort=off`); decodificacion paralela de slots en dos fases compatible con Gated DeltaNet (calentamiento del prefijo compartido y fan-out de los 5 slots restantes con `--parallel 6`); puerta binaria nula en el paso 0 con restriccion GBNF (`NULL` vs `VAL`) y calibracion por Temperature Scaling para obtener `p_null` exacto; y anclaje de eventos por turno `[T01]..[TNN]` con referencias `@Txx` que hidratan etiquetas de hablante y citas textuales.

## Capacidades

- Extraccion estructurada de intencion primaria y sub-intencion jerarquica en conversaciones de soporte.
- Deteccion de motivos de retencion y escalado anclados a turnos concretos (`@Txx`).
- Clasificacion de estado de resolucion y generacion de resumen conciso en ingles.
- Deteccion de idioma y trayectoria de sentimiento del cliente.
- Soporte multilingue: ingles, hindi devanagari, hinglish, espanol y conversaciones con cambio de codigo.
- Salidas tipadas con restricciones gramaticales GBNF y telemetria calibrada de `p_null` y `confidence`.
- Ejecucion sin cadena de razonamiento (modo System One) para maximizar el rendimiento en extraccion.
- Anclaje de eventos por turno resistente a transcripciones ASR ruidosas.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Enrutamiento de tickets en centros de contacto: el modelo clasifica intencion primaria y sub-intencion de cada conversacion y permite dirigir el ticket al equipo adecuado con la telemetria de confianza como criterio de derivacion.
- Deteccion de retenciones y escalados en llamadas: los slots `hold_reasons` y `escalation_reasons` anclados a turnos `@Txx` permiten auditar donde se produjo la retencion o el escalado y con que evidencia textual.
- Analitica de sentimiento del cliente: la trayectoria de sentimiento extraida por conversacion alimenta paneles de calidad y alertas tempranas de insatisfaccion.
- Procesamiento de transcripciones ASR: el anclaje por turno `[T01]..[TNN]` evita depender de offsets de caracteres, por lo que es adecuado para transcripciones con ruido de reconocimiento de voz.
- Soporte multilingue en mercados hispanohablantes y de la India: cubre espanol, hindi, hinglish y conversaciones con cambio de codigo en un mismo pipeline.
- Generacion de resumenes de resolucion para agentes humanos: el slot `resolution_summary` produce un resumen conciso en ingles que puede mostrarse en el CRM.
- Calibracion de umbrales de automatizacion: la probabilidad `p_null` calibrada permite rechazar rellenos conversacionales y decidir cuando un campo debe marcarse como ausente.
- Despliegue en infraestructura modesta: las variantes TableFree Q3_K_S y Q4_K_M caben en GPUs de 16 GB y 24 GB, lo que facilita su uso en contenedores con poca RAM de host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (lineup TableFree, archivo unico):
  - Q3_K_S (14,76 GiB): GPU de 16 GB (NVIDIA T4), L4 de 24 GB, RTX 4080/4090, Mac de 24 GB o mas.
  - Q4_K_M (20,41 GiB): NVIDIA L4 de 24 GB, RTX 3090/4090 de 24 GB, A10G.
  - Q8_0 (35,59 GiB): A100 de 40/80 GB, L40S de 48 GB, G4 de 96 GB, H100.
- Lineup con Engram descargado a host: el shard 2 con la tabla N-gram de 20B se mantiene en RAM del host o NVMe via `mmap` con `-ot "per_layer_token_embd=CPU" --load-mode mmap --lazy-mode on`, dejando el backbone MoE en GPU (16 GB T4 o 24 GB L4/RTX 4090).
- Adaptador LoRA independiente de 2,36 GiB en F16 para acoplar a cualquier cuantizacion de `wolledotai/Qwen4-35B-A3B-TableFree-GGUF`.
- Opciones de despliegue: llama.cpp / `llama-server` con `--parallel 6` y `--cache-reuse 64` para la decodificacion paralela de slots; el modelo se distribuye en formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Clairic-Qwen-Conversation-Data-Extractor | 35B MoE (unos 3B activos) + 20B Engram | No disponible | Apache 2.0 | GGUF, LoRA F16 | Especializado en extraccion estructurada de conversaciones de soporte en en/hi/es |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (unos 3B activos) + 20B Engram | No disponible | No disponible en la informacion | Safetensors, GGUF | Modelo base generalista sin ajuste para extraccion estructurada |
| wolledotai/Qwen4-35B-A3B-TableFree | 35B MoE (unos 3B activos) | No disponible | No disponible en la informacion | GGUF | Variante base con tabla N-gram destilada en el backbone; sin ajuste de extraccion |

No se dispone de datos de benchmarks ni de contexto para establecer comparativas de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre datasets de soporte al cliente en ingles, hindi y espanol, el comportamiento fuera de esos dominios e idiomas no esta validado.
- Riesgo de alucinacion: el modelo esta disenado para extraccion con restricciones GBNF y telemetria `p_null`, pero no se han publicado evaluaciones de fidelidad de las citas textuales ni de los resumenes generados.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte se limita a en, hi, hi_latn, es y conversaciones con cambio de codigo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los datasets de entrenamiento y del modelo base.
- Caveats de produccion: la decodificacion paralela de slots requiere configuracion especifica de `llama-server` (`--parallel 6`, `--cache-reuse 64`) y la variante con Engram exige descargar la tabla N-gram a RAM del host; el uso de `reasoning_effort=off` implica que el modelo no produce trazas de razonamiento, lo que puede afectar a la depuracion.
- El recuento de parametros del repositorio no esta verificado; el tamano del repo es de 194,1 GB y las cifras de VRAM deben tomarse como orientativas segun la documentacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coldblood1/Clairic-Qwen-Conversation-Data-Extractor
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante TableFree: https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree
- GGUF TableFree: https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree-GGUF
