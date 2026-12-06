# 1of2/h2o-lightning-4b-metal-q4

## Resumen

H2O-Lightning-4B Metal Q4 es un artefacto de inferencia cuantizado del modelo multimodal `h2oai/h2o-lightning-4b` (v2.0.3), empaquetado por el usuario `1of2` para su ejecución nativa en Apple Silicon mediante Swift y Metal 4 con MetalPerformancePrimitives. No se trata de un modelo de propósito general: es un modelo de decisión calibrado que responde consultas tipadas sobre texto y hasta cuatro imágenes, con modos de clasificación de opciones nombradas (`choice`), verificación binaria (`noul`), escalas discretas (`score`) y localización de cajas delimitadoras en JSON restringido (`box`).

El paquete contiene un único archivo alineado a página de 16 KB con `mmap` de copia cero de 3,40 GiB en disco, del cual 2,17 GiB corresponden a pesos activos del backbone. Las capas frontera (0 y 31) se almacenan en INT8 simétrico por grupo de 32, las 30 capas interiores en UINT4 asimétrico por grupo de 32, y el `readout_lm_head` de 283 filas exactas en FP16. La torre de visión de 24 bloques mantiene almacenamiento FP16 con LayerNorm y residuales en FP32.

Su relevancia es acotada pero específica: permite desplegar un modelo de decisión multimodal calibrado en Macs con 8 GB de memoria unificada, algo imposible con el checkpoint BF16 original. La licencia Apache 2.0 del modelo base se mantiene, aunque el autor aclara explícitamente que no es una publicación oficial de H2O.ai, Qwen ni Apple. El repositorio contiene únicamente el artefacto, no un runtime: el usuario debe aportar un host que implemente el contrato `H2OMETL1` y el endpoint `/v1/systemone`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet y Full-Attention (8 capas Full-Attention en índices 3, 7, 11, 15, 19, 23, 27, 31), torre de visión de 24 bloques y calibrador residual de cuatro capas (`Y_FR`) |
| Parametros totales | 4B (según nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | `box_ctx = 4096` para decodificación de cajas; contexto general no disponible |
| Tipos de cuantizacion | INT8 simétrico por grupo de 32 (`int8_g32`) en capas 0 y 31; UINT4 asimétrico por grupo de 32 (`uint4_g32`) en 30 capas interiores; INT8 por fila (`int8_row`) en embeddings; FP16 en proyecciones de visión, GDN `in_proj_ab` y `readout_lm_head`; FP32 en RMSNorm, `conv_w`, `A_log`, `dt_bias` y LayerNorm de ViT |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor binario propietario `H2OMETL1` (`.h2ometal`), con cabecera JSON y payload de tensores alineado a 256 bytes para `mmap` directo |

## Arquitectura y entrenamiento

La arquitectura subyacente combina capas Gated DeltaNet con capas de Full-Attention, un esquema híbrido que alterna mecanismos de estado recurrente y atención completa. Cada capa Gated DeltaNet almacena proyecciones fusionadas `L{i}.gdn.qkvz` de forma `[12288, 2560]` y `L{i}.gdn.ab` de forma `[64, 2560]`; cada capa Full-Attention almacena `L{i}.attn.qgkv` de forma `[10240, 2560]`. El modelo incorpora además un calibrador residual de cuatro capas (`calhead_4b_yfr.npz`) que consume estados post-residuales de las capas 10, 16, 21 y 26, y un `readout_lm_head` reducido a 283 tokens exactos de lectura.

La torre de visión procesa imágenes mediante seis buckets precalculados que preservan la relación de aspecto (`s448`, `l960x544`, `p544x960`, `s896`, `l1280x736`, `p736x1280`), con tablas bilineales pretranspuestas `[N, 4]` y tablas rotatorias 2D `[N, 64]`. El redimensionado usa BICUBIC de coma fija de 22 bits exacto a Pillow y empaquetado en orden de bloque de fusión espacial 2×2. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica del paquete es el formato de ejecución: máscara bidireccional de dos vías para `decide`, máscara causal para `PrefixSession` y `Box`, decodificación de cajas restringida por FSM de JSON con calibración de Platt, umbrales `noul_floor = 0.801` e `idk.cutoff = 0.80` definidos en `serve_config.json`, y 33 escapes de tokens de control con thinking desactivado.

## Capacidades

- Clasificación de opciones nombradas (`choice`) con hasta 255 etiquetas anchas (`wide_labels`).
- Verificación binaria (`noul`) con umbral de decisión calibrado.
- Puntuación en escalas discretas (`score`).
- Localización de cajas delimitadoras en JSON restringido (`box`) con FSM y calibración de Platt.
- Procesamiento multimodal de texto más hasta cuatro imágenes por consulta.
- Atención bidireccional de dos vías en modo `decide`.
- Modo de sesión con prefijo (`PrefixSession`) con máscara causal.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, matemáticas, generación de código libre ni audio en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Moderación de contenido visual con decisión tipada: el modelo puede clasificar imágenes y texto asociado en categorías predefinidas mediante `choice` con hasta 255 etiquetas, aprovechando la calibración del umbral `idk.cutoff = 0.80` para abstenerse en casos ambiguos.
- Verificación de documentos y recibos: el modo `noul` permite comprobar binariamente si una imagen cumple una condición (por ejemplo, si un recibo contiene un importe concreto), con umbral `noul_floor = 0.801` que reduce falsos positivos.
- Detección y localización de regiones en imágenes: el modo `box` con FSM JSON y contexto de 4096 tokens devuelve coordenadas de cajas delimitadoras calibradas, útil en pipelines de anotación o inspección visual automatizada.
- Puntuación de calidad en flujos de revisión: el modo `score` permite asignar valores en escalas discretas a pares texto-imagen, adecuado para ranking o triaje previo a revisión humana.
- Asistencia en el dispositivo en Macs de 8 GB: al ocupar 3,40 GiB en disco y 2,17 GiB de pesos activos, cabe en Macs base con memoria unificada, lo que habilita decisiones multimodales locales sin conexión a la nube.
- Enrutamiento de decisiones en aplicaciones macOS nativas: integrado mediante Swift y Metal 4, el modelo puede servir como clasificador local de consultas tipadas dentro de una app, con el contrato `/v1/systemone` como interfaz.
- Validación de paridad en pipelines de cuantización: los `receipts/` del repositorio permiten comparar la salida cuantizada contra el modelo PyTorch BF16/FP32 de referencia en los mismos fixtures, útil para auditar regresiones.

## Benchmarks y rendimiento

La model card incluye una sección de calidad que compara el modelo cuantizado contra el modelo PyTorch BF16/FP32 original sobre los mismos fixtures (`receipts/`), pero la información proporcionada se interrumpe antes de mostrar la tabla de resultados. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 3,40 GiB en disco para el contenedor completo; 2,17 GiB de pesos activos del backbone, más embeddings de tokens paginados bajo demanda vía `mmap`.
- Sistema operativo: macOS 26.2 o superior (Metal 4 y ABI `matmul2d` de MPP v2). La variante Core AI requiere macOS 27.0 o superior.
- Chips compatibles: Apple Silicon M1–M6+. Validación física únicamente en Apple M4 Max con macOS 27.2.1; la generación de código GPU para M1–M6 se verificó offline (`metal-tt` `applegpu_g13s`–`g18g`) y mediante pruebas de paridad simuladas, sin mediciones físicas en chips distintos del M4.
- Cabe en Macs con 8 GB de memoria unificada según el autor; recomendado para chips Base/Pro limitados por ancho de banda y para M5/M6 con NAX.
- Despliegue: no se soportan vLLM, llama.cpp, Ollama ni TGI. Se requiere un runtime Swift + Metal 4 que implemente el formato `H2OMETL1` y el contrato de servicio `/v1/systemone`; el repositorio no incluye runtime.
- Latencia y throughput: no disponibles (el autor menciona "peak prefill speed" para la variante q4q8 en M3/M4 Max y Ultra, sin cifras concretas).

## Comparativa con modelos similares

| Modelo | Formato y cuantización | Tamano descarga | Pesos activos | SO minimo | Orientacion |
|---|---|---:|---:|---|---|
| `1of2/h2o-lightning-4b-metal-q4` (este) | `H2OMETL1` (`affine_q4_all_g32`) | 3,40 GiB | 2,17 GiB | macOS 26.2+ | Macs de 8 GB, chips Base/Pro, M5/M6 NAX |
| `1of2/h2o-lightning-4b-metal-q4q8` | `H2OMETL1` (`affine_q4_q8_g32`) | 4,08 GiB | 2,85 GiB | macOS 26.2+ | Macs de 16 GB+, M3/M4 Max y Ultra, maxima velocidad de prefill |
| `1of2/h2o-lightning-4b-coreai-q4km` | Core AI `.aimodel` (`q4_km_attn6`) | 3,39 GiB | ~2,7 GiB | macOS 27.0+ | Runtime universal portatil de Apple Core AI |

No se dispone de comparación con modelos de la misma categoría fuera de la familia de variantes del mismo autor. Para el modelo base `h2oai/h2o-lightning-4b` en BF16/FP32 no se proporcionan métricas comparativas en la información disponible.

## Limitaciones y advertencias

- El repositorio contiene solo el artefacto del modelo, no un runtime; sin un host que implemente `H2OMETL1` y `/v1/systemone`, el archivo no es utilizable.
- Validación física limitada a un Apple M4 Max con macOS 27.2.1; el rendimiento en M1, M2, M3, M5 y M6 no está cualificado experimentalmente.
- Requiere macOS 26.2 o superior; no funciona en versiones anteriores ni en hardware no Apple Silicon.
- No es una publicación oficial de H2O.ai, Qwen ni Apple; el soporte y las garantías dependen del autor del empaquetado.
- El modelo está diseñado para decisiones tipadas restringidas, no para generación libre de texto, código o matemáticas; usarlo fuera de esos modos puede producir salidas no significativas.
- Riesgo de alucinación en modos de clasificación y verificación no cuantificado en la información disponible; los umbrales `noul_floor` e `idk.cutoff` mitigan parcialmente la confianza excesiva pero no la eliminan.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto derivado conviene verificar la licencia y condiciones del modelo base `h2oai/h2o-lightning-4b` antes de producción.
- El autor recomienda fijar una revisión o el tag `v2.0.3` en producción y verificar la integridad con `SHA256SUMS` antes de cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1of2/h2o-lightning-4b-metal-q4
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Variante q4q8: https://huggingface.co/1of2/h2o-lightning-4b-metal-q4q8
- Variante Core AI q4km: https://huggingface.co/1of2/h2o-lightning-4b-coreai-q4km
- Revision del modelo base citada: `6caf07cd88248400333048bf02f91953c0b453f9` (v2.0.3)
