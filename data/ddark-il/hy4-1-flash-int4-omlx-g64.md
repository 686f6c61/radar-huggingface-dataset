# ddark-il/Hy4.1-flash-INT4-oMLX-g64

## Resumen

Hy4.1-flash-INT4-oMLX-g64 es una conversion de pesos, no oficial y de la comunidad, del checkpoint cuantizado a 4 bits `tencent/Hy4.1-flash-INT4` de Tencent. El autor, `ddark-il`, repackea los pesos de los expertos enrutados para que puedan cargarse en oMLX, un runtime de inferencia para Apple Silicon basado en MLX, sin volver a cuantizar los valores. Se trata de un modelo multimodal de texto e imagen con arquitectura MoE, 220B parametros totales, 12B activos por token, ventana de contexto de 1M de tokens y un drafter especulativo DFly2.1 de 0,85B.

La relevancia de esta variante es practica: el release INT4 original usa tensores pack-quantized de `compressed-tensors` y un drafter mixto FP8/INT4 que el loader Hy4 de oMLX no consume. Esta conversion resuelve ambos problemas con un repack de expertos a layout affine de MLX de grupo 64 (bit-exacto respecto al origen) y un shard BF16 del drafter DFly2.1 extraido del release BF16. Requiere oMLX 0.8.10.dev1 o superior y el offload a SSD de las tablas Engram para caber en 128 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (vision-language), 41 capas MoE, 512 expertos enrutados; drafter DFly2.1 de 5 capas |
| Parametros totales | 220B (incluye 63,5B en tablas Engram BF16); drafter DFly2.1: 0,85B |
| Parametros activos | 12B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Expertos enrutados INT4 (affine MLX, grupo 64); atencion FP8 (E4M3 con escala de bloque 128x128); Engram BF16; resto BF16 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (132 shards, ~223 GB / 207 GiB en disco), layout MLX para oMLX |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture-of-Experts multimodal con 41 capas MoE y 512 expertos enrutados, que activa 12B de sus 220B parametros totales por token. Un componente destacado son las tablas Engram en BF16 (63,5B parametros, unos 127 GB), que pueden descargarse a SSD mediante `hy4_engram_ssd_offload`. Las capas de atencion usan pesos FP8 con escala de bloque 128x128, que oMLX expande a BF16 en la carga. Para decodificacion especulativa incorpora un drafter DFly2.1 con soporte de Lightning MTP (depth fija en 4 en la configuracion probada).

Esta conversion no reentrena ni cuantiza de nuevo: copia los q-values de los expertos sin cambios y traduce la representacion `compressed-tensors` de 4 bits simetricos con grupo 128 a layout affine de MLX con grupo 64. El punto cero implicito 8 se convierte en un bias explicito `-8 * scale` y la escala de grupo 128 se duplica en dos escalas identicas de grupo 64, de modo que `q * scale + bias` equivale exactamente a `(q - 8) * scale` del origen. El drafter se sustituye por el shard BF16 de `tencent/Hy4.1-flash` (91 tensores, 5 capas). No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni RLHF/DPO.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Razonamiento con opciones de `reasoning_effort` en la plantilla de chat, heredadas del modelo original.
- Contexto de 1M tokens para entradas de texto e imagen.
- Decodificacion especulativa con DFly2.1 Lightning MTP (depth 4) en oMLX 0.8.10.dev1 o superior.
- Arquitectura MoE con 512 expertos enrutados y 12B activos por token.
- Soporte de tool calling, agentes o modo thinking explicito: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: la ventana de 1M tokens permite procesar manuales, informes con graficos o expedientes completos en una sola pasada sin trocear el contexto.
- Asistencia visual sobre capturas de pantalla y diagramas: el modelo acepta texto e imagen y puede responder preguntas sobre interfaz, tablas o esquemas tecnicos.
- Prototipado local en Apple Silicon: con oMLX y el offload a SSD de las tablas Engram, investigadores pueden probar un modelo de 220B MoE en un M5 Max de 128 GB sin depender de servicios en la nube.
- Revision de documentacion tecnica con contexto largo: summarizacion y extraccion de requisitos sobre repositorios de documentacion completos gracias al contexto de 1M.
- Evaluacion de decodificacion especulativa: el drafter DFly2.1 con Lightning MTP sirve para medir ganancias de velocidad en entornos de investigacion sobre MLX.
- Base para fine-tuning o adaptacion experimental en flujos de trabajo con oMLX, partiendo de pesos con tolerancia de cuantizacion CONTROLADA y validacion bit-exacta frente al origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica validacion reportada es tecnica: los 132 shards parsean correctamente (2378 tensores en el indice), el repack de los tensores de expertos de la capa 1 es bit-exacto con diferencia absoluta maxima 0,0, las 41 capas MoE verifican formas y dtypes esperados, y con oMLX 0.8.10.dev1 la carga base con DFly2.1 y Lightning MTP funciona (`mtp_enabled=true`, depth 4).

## Requisitos de hardware

- Tamano en disco: ~223 GB (207 GiB) repartidos en 132 shards de safetensors.
- Memoria: caben en un Apple M5 Max de 128 GB de memoria unificada solo si se activa el offload a SSD de las tablas Engram BF16 (~127 GB); sin offload requiere bastante mas memoria unificada.
- GPU recomendadas: el formato es exclusivo de MLX/oMLX, por lo que se ejecuta en Apple Silicon (se menciona el M5 Max de 128 GB); no se reporta soporte en A100, H100 ni RTX 4090.
- Opciones de despliegue: unicamente oMLX (0.8.10.dev1 o superior para DFly2.1/Lightning MTP; el modelo INT4 original se valido con 0.8.9). No carga en vLLM, SGLang, `mlx-vlm` estandar ni `transformers`.
- Latencia y throughput: no disponible. Se documenta la existencia de decodificacion especulativa con DFly2.1 a depth 4, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-INT4-oMLX-g64 | 220B totales / 12B activos | 1M | MLX safetensors (INT4 grupo 64 + FP8) | Tencent Hy License | Comunidad, 237 descargas |
| tencent/Hy4.1-flash-INT4 | 220B totales / 12B activos | 1M | compressed-tensors INT4 grupo 128, drafter mixto | Tencent Hy License | Oficial de Tencent |
| tencent/Hy4.1-flash | 220B totales / 12B activos | 1M | BF16 | Tencent Hy License | Oficial de Tencent |

Frente a los releases oficiales, esta variante no mejora la precision ni reduce el tamano neto de forma significativa (conserva los pesos INT4 y suma el drafter BF16), pero hace el checkpoint cargable en oMLX con decodificacion especulativa DFly2.1. No se dispone de comparacion de rendimiento con otros modelos MoE de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial de la comunidad: no es un artefacto de Tencent y no sustituye al release original.
- Compatibilidad muy restringida: solo funciona en oMLX; DFly2.1 y Lightning MTP exigen oMLX 0.8.10.dev1 o superior. No carga en vLLM, SGLang ni `mlx-vlm` estandar.
- El drafter incluido es el BF16 del release BF16, no el drafter mixto FP8/INT4 del checkpoint INT4.
- Es una conversion de formato desde un checkpoint ya cuantizado, no una cuantizacion nueva; los posibles efectos de la cuantizacion original a 4 bits se heredan.
- Sin GPU convencionales documentadas: el offload a SSD de ~127 GB de tablas Engram es imprescindible para 128 GB de memoria unificada, lo que previsiblemente penaliza la latencia por las lecturas desde disco.
- Idiomas soportados, datos de entrenamiento y benchmarks no disponibles; no hay evidencia publicada de sesgos ni de tasas de alucinacion.
- Licencia Tencent Hy License: revisar el archivo `LICENSE` del repositorio antes de cualquier uso comercial; se etiqueta como `other` en Hugging Face.
- Herramientas incluidas: `OMLX_CONVERSION.md`, `convert_hy41_int4.py` y `add_hy41_dfly.py`, utiles para auditar la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddark-il/Hy4.1-flash-INT4-oMLX-g64
- Modelo base (INT4 oficial): https://huggingface.co/tencent/Hy4.1-flash-INT4
- Modelo BF16 fuente del drafter: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio oMLX: https://github.com/jundot/omlx
