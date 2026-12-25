# bonsaiai/LFM3-1.7B

## Resumen

bonsaiai/LFM3-1.7B es una conversión del modelo de texto LiquidAI/LFM3-1.7B (1.728.801.600 parámetros) preparada por el proyecto bonsaiai para ejecutarse directamente sobre NPUs (unidades de procesamiento neuronal) de distintos fabricantes. No es un checkpoint para transformers, llama.cpp ni ONNX: los pesos cuantizados y los grafos compilados están empaquetados específicamente para el runtime bonsaiai, que los ejecuta sobre AMD Ryzen AI (XDNA1/XDNA2), Apple Neural Engine (Core AI) y Qualcomm Hexagon (QNN y ggml).

El modelo base es un LLM de 1.7B parámetros de Liquid AI, solo texto, pensado para tareas de agente y conversación; esta versión aplica tablas de cuantización de 6 bits (y, en el paquete GGUF para Hexagon, 8 bits con las proyecciones up y gate del MLP en 4 bits). Su relevancia radica en que permite inferencia local en portátiles y equipos con NPU sin GPU, con huellas de 1.7 a 3.3 GB de memoria en ejecución y descargas de 1.49 a 3.13 GB según la plataforma.

La licencia es lfm-open-1.0, la del modelo original: uso comercial permitido únicamente por debajo de 10 millones de dólares de ingresos anuales del grupo. El repositorio ocupa 45.4 GB porque incluye todas las variantes (AMD, Apple, Qualcomm) en un mismo lugar, aunque el cliente descarga solo la carpeta que corresponde al NPU de la máquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador del modelo base LiquidAI/LFM3-1.7B; en este repo se distribuyen exportaciones cuantizadas y grafos precompilados para NPU (IRON para AMD, Core AI para Apple, QNN/ggml para Hexagon) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 262.144 tokens en las variantes con sufijo c262144 (las variantes c128000 llegan a 128.000 y las c64512 a 64.512) |
| Tipos de cuantizacion | Tablas de 6 bits (Core AI, "lut6"); Q4/Q8 en exportaciones AMD IRON (q4, q4-c64512, q4-c128000; q8 en Core AI); GGUF para Hexagon en 8 bits con up/gate del MLP en 4 bits; paquetes QNN con tablas cuantizadas |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-1.0 (licencia del modelo base LiquidAI/LFM3-1.7B) |
| Formato de pesos | Tablas en safetensors (`any/tables.safetensors`), exportaciones IRON para AMD NPU, programas `.coreai` para Apple Neural Engine, paquetes QNN y GGUF en `ggml-hexagon`; no compatible con transformers, llama.cpp ni ONNX |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es la de LiquidAI/LFM3-1.7B, un modelo de texto de 1.728.801.600 parámetros. Este repositorio no entrena un modelo nuevo: toma el checkpoint de LiquidAI (commit `1da06bec6a819da10b54c67e5c90972b46d81871`) y lo convierte a representaciones ejecutables sobre NPUs. La cuantización se hace mediante tablas de búsqueda (lookup tables, "lut6" en Core AI) de 6 bits, un esquema orientado a los motores de NPU que no manejan bien operaciones de coma flotante de baja precisión.

Las exportaciones se generan por plataforma con parámetros concretos que aparecen en los nombres de carpeta: tamaño de página P8192, bloques de contexto intermedios (`c2048-q64`, `c128000`, `c64512`), cuantización Q8/Q128 en los estratos de caché o programa y "taps2" con versiones del perfil de compilación. Para Qualcomm Hexagon se distribuye también un paquete GGUF que explota el backend Hexagon de ggml, con pesos en 8 bits y las proyecciones up y gate del MLP en 4 bits. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline `text-generation`, etiqueta `conversational`), con la interfaz `bonsaiai-chat -m LFM3-1.7B`.
- Ejecucion local sobre NPU, sin GPU: AMD Ryzen AI XDNA1/XDNA2, Apple Neural Engine (Core AI) y Qualcomm Hexagon (Snapdragon X y X2).
- Gestion de contexto largo en las variantes que llegan a 262.144 tokens (sufijos `c262144`), y de hasta 128.000 o 64.512 en las variantes correspondientes.
- Uso como modelo de agente detras de herramientas como OpenCode, segun la model card, gracias al tamano reducido y baja latencia esperable en NPU.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision, audio, tool calling o razonamiento en varios pasos: no detalladas en la informacion disponible (la model card remite a la del modelo base para saber que hace y como de bien).

## Casos de uso

- Asistente de codigo integrado en el portatil: el modelo, con 1.7B parametros y contexto ampliable a 262.144 tokens, puede atender consultas de autocompletado y explicacion de codigo dentro de herramientas tipo OpenCode sin salir de la NPU y sin consumir bateria ni GPU.
- Chat local en portatiles Snapdragon X/X2 con Windows on Arm: los paquetes `qnn-v73`/`qnn-v81` y `ggml-hexagon` (1.49 GB de descarga, 3.3 GB en ejecucion) permiten un asistente conversacional offline que no compila nada en destino ni necesita el checkpoint original.
- Asistente conversacional en Macs con Apple Silicon: las exportaciones `coreai` (1.30 GB las variantes de contexto completo, 1.7 GB en memoria) aprovechan el Neural Engine de M1-M5; adecuado para aplicaciones de escritorio con privacidad local.
- Procesamiento de documentos largos en equipos AMD Ryzen AI: las variantes `c128000` y `c64512` permiten resumir o preguntar sobre documentos extensos con la NPU XDNA2 de Strix Point y posteriores, sin depender de la CPU.
- Prototipado de agentes en entornos sin GPU: al funcionar sobre NPUs ampliamente distribuidas y con instalacion via `bonsaiai`, sirve para validar flujos de agentes en hardware de consumo antes de migrar a modelos mayores.
- Aplicaciones de escritorio con requisitos de privacidad: inferencia completamente local (descargas de 1.49 a 3.13 GB y sin subida de datos) adecuada para sectores con datos sensibles, siempre que se cumpla la licencia.
- Evaluacion comparativa de rendimiento de NPUs: el mismo modelo empaquetado para AMD, Apple y Qualcomm permite medir throughput y latencia entre plataformas con una carga comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion remite expresamente a la del modelo base (LiquidAI/LFM3-1.7B) para conocer su calidad.

## Requisitos de hardware

- Memoria en ejecucion y descarga por plataforma, segun la model card:
  - AMD Ryzen AI NPU XDNA2 (Strix Point y posteriores): 3.2 GB en memoria, 2.28 GB de descarga; requiere maquina de al menos 8 GB.
  - AMD Ryzen AI NPU XDNA1 (Phoenix, Hawk Point): 3.2 GB en memoria, 2.28 GB de descarga; no probado aun sobre hardware XDNA1.
  - Apple Neural Engine (Mac con Core AI, macOS 27 o posterior): 1.7 GB en memoria, 3.13 GB de descarga; equivale a 8 GB de RAM minima.
  - Qualcomm Hexagon NPU (qnn-v73 Snapdragon X, qnn-v81 Snapdragon X2): 3.3 GB en memoria, 1.49 GB de descarga; Windows on Arm, 8 GB minimos.
  - Qualcomm Hexagon via ggml (GGUF, cualquier HTP): 3.3 GB en memoria, 1.49 GB de descarga; Windows on Arm.
- No requiere GPU ni VRAM dedicada: esta orientado a NPU integrada.
- Despliegue exclusivamente con el runtime bonsaiai (`bonsaiai-chat -m LFM3-1.7B`); se puede descargar una plataforma concreta con `hf download bonsaiai/LFM3-1.7B --include "<carpeta>/*"`.
- En Macs sin programa precompilado para su chip (`coreai-<chip>`: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d) se compila la variante generica `coreai` la primera vez.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| bonsaiai/LFM3-1.7B | 1.728.801.600 | Hasta 262.144 en variantes c262144 | Exportaciones NPU (AMD IRON, Core AI, QNN, GGUF Hexagon) para runtime bonsaiai | lfm-open-1.0 | Conversion del base, solo texto |
| LiquidAI/LFM3-1.7B | 1.728.801.600 | No disponible en esta ficha | Checkpoint original para su runtime/transformers | lfm-open-1.0 | Modelo base sin convertir; no ejecuta en NPU sin conversion previa |
| Alternativas de 1-2B para NPU (p. ej. modelos QNN u ONNX de otros fabricantes) | no disponible | no disponible | QNN / ONNX / ggml | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio es exclusivo del runtime bonsaiai: no es compatible con transformers, llama.cpp ni ONNX, y `config.json` no es una configuracion de transformers. Sin el runtime no es utilizable.
- Licencia lfm-open-1.0: uso comercial permitido solo por debajo de 10 millones de dolares de ingresos anuales del grupo completo. Al ser una derivacion cuantizada de los pesos originales, mtiene la misma licencia.
- Las exportaciones XDNA1 (`amd-xdna1`) y las de Windows sobre AMD via XRT no se han probado en hardware real, segun la model card.
- La variante Core AI requiere macOS 27 o posterior; el compilado en el primer arranque en chips sin programa precompilado anade tiempo de inicio.
- Idiomas soportados, sesgos, riesgo de alucinacion y rendimiento multilingue no estan documentados en la informacion disponible; remitirse a la model card de LiquidAI/LFM3-1.7B.
- El tamano del repo (45.4 GB) es grande para el modelo real debido a todas las variantes; descargar solo la carpeta de la plataforma objetivo.
- Uso de contexto muy largo (262.144 tokens) solo en variantes especificas y con mayor coste de memoria (hasta 4.95 GB en AMD XDNA2 c128000); no usar la variante reducida para esos casos.

## Enlaces

- Hugging Face: https://huggingface.co/bonsaiai/LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
