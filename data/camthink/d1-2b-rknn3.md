# CamThink/d1-2B-RKNN3

## Resumen

d1-2B-RKNN3 es una conversión al formato RKNN3 del modelo LiquidAI/d1-2B, realizada por CamThink con el toolkit `rknn3-toolkit 1.2.0` para los coprocesadores Rockchip RK1828 de 8 núcleos. No es un export autoregresivo convencional: el paquete exporta el modelo como un par de grafos estáticos sin caché KV (`KV-free`), pensado para tomar decisiones sobre lecturas de slots en lugar de generar texto token a token. El backbone de texto (S=512, W4A16) excluye la matriz compartida `embed_tokens`/`lm_head` (`[128000, 2048]`), que se mantiene en CPU mediante `mmap` en FP16.

El modelo resuelve un problema de despliegue: la arquitectura LFM3 de LiquidAI depende de `cvt_conv_streaming` y estado convolucional que RKNN3 v1.2.0 no soporta en modo autoregresivo. La conversión lo esquiva mediante un grafo estático de hasta 32 slots de lectura de decisión en un solo forward pass, acompañado de un codificador de visión de 384×384 (rejilla 24×24, 144 tokens de 2048 dimensiones) cuantizado en W8A16. El paquete está diseñado para coexistir en memoria con otros modelos en el mismo RK1828, con cifras medidas de residencia simultánea junto a Spark-X2.6-1.7B (contexto 64K) y MiniCPM-V-4.7-1B.

Por su relevancia: se trata de un export de nicho para hardware edge de Rockchip (AIBox NE3000 con RK3572 + RK1828), con licencia LFM Open 1.0 y sin datos publicados de benchmarks estándar. Es útil para desarrolladores que integran toma de decisiones multimodal en NPU con presupuesto de memoria muy ajustado (menos de 200 MiB libres medidos en el escenario de coexistencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida basada en LFM3 (texto) con codificador de visión; exportada como grafo estático sin caché KV (RKNN3) |
| Parametros totales | 2B (modelo base LiquidAI/d1-2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | S=512 tokens fijos en el grafo de texto (grafo estático de una sola forma) |
| Tipos de cuantizacion | Texto W4A16; visión W8A16; embeddings en CPU FP16 |
| Idiomas soportados | No disponibles (se citan pruebas en inglés y chino en la model card) |
| Licencia | LFM Open 1.0 (campo `license: other`) |
| Formato de pesos | RKNN3 (grafo estático para NPU RK1828); embeddings en `d1-2B.embed.bin` (FP16, `mmap` en CPU) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/d1-2B, y esta conversión conserva su arquitectura LFM3 pero la reestructura para RKNN3 v1.2.0: un grafo de texto estático de longitud fija S=512 con hasta 32 slots de lectura de decisión (`MAX_SLOTS=32`, `HIDDEN=2048`), que devuelve vectores ocultos por slot en un único forward pass en lugar de generar tokens autoregresivamente. Las entradas del grafo de texto son `inputs_embeds`, `full_attn_mask`, `sliding_attn_mask`, `cos_full`, `sin_full`, `cos_sliding`, `sin_sliding` y `slot_indices`; las máscaras full/sliding y las tablas cos/sin confirman attention híbrida con ventana deslizante y attention completa. La matriz de embeddings/lm_head se mantiene fuera de la NPU para ahorrar DDR.

El codificador de visión procesa 384×384 con rejilla 24×24 (144 tokens de 2048 dimensiones) en W8A16; el autor justifica esta precisión frente a W4A16 porque preserva `cos = 0.9985` frente a PyTorch FP32 (frente a `0.9040` en W4A16) a cambio de solo +78 MiB de pesos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; son datos del modelo base que no se detallan en este repositorio.

## Capacidades

- Toma de decisiones multimodal por slots: clasificación de intención/elección (`choice`), detección de necesidad (`noul`), etiquetado múltiple (`multiple`), valores numéricos (`number`) y puntuación escalar (`score`), con hasta 32 slots por forward pass.
- Comprensión de imagen: codificación de imágenes 384×384 a embeddings de 144 tokens; la model card reporta resultados de detección de objetos y localización (`box`, IoU mediana 0.9918 frente a PyTorch FP32 sobre `bus.jpg`).
- Razonamiento con salida estructurada: devuelve vectores de slot, no texto libre; la decisión se materializa con cabeceras de lectura definidas en aplicación.
- Multilingüe: las pruebas documentadas incluyen inglés y chino; no se declara cobertura de idiomas.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso ni thinking mode (el export es un grafo estático de decisión, no un generador de texto).

## Casos de uso

- Detección de riesgo de incendio en IoT industrial: la model card documenta un escenario `S3_zh_iot_fire` donde el modelo combina texto de telemetría y decide clase (`emergency` con 0.9869) y severidad media 1.836 sobre escala, con P50 de texto de 792.75 ms en RK1828; apto porque la latencia subsegundo cabe en el presupuesto de un bucle de control en NPU.
- Inspección visual en edge con cámara: codificar un fotograma 384×384 en 62.66 ms y fusionarlo con texto en 896.27 ms E2E; adecuado para vigilancia o control de calidad que requieran clasificación de escena y presencia de personas (`has_bus=0.9935`, `has_people=0.9874`).
- Enrutado de tickets de atención al cliente: con el patrón `S2 team/urgency` (elección entre `billing` con 0.9952 en PT y 0.9942 en HW), el modelo puede asignar la cola de triaje en local sin enviar datos a la nube.
- Extracción de campos numéricos en formularios/logística: el caso `S4 days (number 0..20)` devuelve 7 con p=0.9960; útil para parsear plazos y respuestas estructuradas en terminales de la industria.
- Multipropiedad con otros modelos en el mismo SoC: con 185.31 MB libres medidos tras cargar Spark-X2.6-1.7B (64K) y MiniCPM-V-4.7-1B, el modelo cabe junto a un LLM mayor y un servidor de voz, para asistentes en vehículo o dispositivos industriales.
- Clasificación de estado (normal/anómalo) en sensores: el caso `S3b` devuelve `fire_risk=0.0100`, decisión `ignore` (0.9780) y severidad 0.004; sirve como filtro rápido que solo despierta consultas al LLM grande cuando hay anomalía.
- Verificación en producción por determinismo: en estrés concurrente de 12 ejecuciones alternas, `max_diff = 0.000000` bit-exact frente a ejecución solitaria, lo que permite usar el modelo en pipelines con verificación de regresión numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento disponibles en la model card son de fidelidad numérica y latencia en hardware real:

| Metrica | Valor |
|---|---|
| Carga e inicializacion (Vision, luego Text) | 11.93 s (vis=2.34 s + text=9.30 s) |
| P50 texto (`S3_zh_iot_fire`, idle / concurrente) | 792.75 ms / 798.99 ms |
| P50 codificacion vision (384×384, idle / concurrente) | 62.66 ms / 62.89 ms |
| P50 E2E multimodal (`bus.jpg`, idle / concurrente) | 896.27 ms / 898.24 ms (vs DeepX DX-M1 1,564–1,892 ms) |
| Cos fidelidad Vision W8A16 vs PyTorch FP32 | 0.998498 (mae=0.001175) |
| Cos fidelidad E2E (HW vs SIM) | min_cos 0.999861, avg_cos 0.999949 |
| Estres concurrente (12 alternados con modelo 64K activo) | ok=12, failed=0, max_diff=0.000000 |
| Tasa de decodificacion de Spark 1.7B durante uso de `d1` | 94.3 tok/s (idle previo 97.0–97.5); 15.2 tok/s en solapamiento con HTTP 200 |
| Temperatura pico en estres concurrente | 53.0 °C |
| DDR RK1828 con 3 modelos residentes | 185.31 MB libres (1,095.16 MB usados) |

## Requisitos de hardware

- Hardware objetivo: coprocesador Rockchip RK1828 de 8 núcleos (PCIe `0001:11:00.0`), probado en CamThink AIBox NE3000 (`RK3572 + RK1828`). No se documenta ejecución en GPU convencional (A100, H100, RTX 4090): el paquete RKNN3 está ligado al runtime de Rockchip.
- VRAM/DDR: el repositorio ocupa 1.6 GB; los pesos de texto (W4A16) y visión (W8A16) caben junto a otros modelos, con 185.31 MB libres medida tras cargar Spark-X2.6-1.7B (64K) y MiniCPM-V-4.7-1B. Embeddings en CPU FP16 por `mmap` (0 MB NPU DDR).
- Cabecera por núcleo con Spark 1.7B activo: ~158 MiB libres en `core 0` y ~184 MiB en `cores 1..7`; se recomienda iniciar Vision primero, luego Text, con `user_mem_internal = 1`, workspace compartido por núcleo (`max(vis.internal_size, text.internal_size)`, 71.95 MiB totales) y alias de buffers I/O de Vision sobre `text.ins[0]`/`text.ins[1]`.
- Opciones de despliegue: runtime RKNN3 (`rknn3-toolkit 1.2.0`); llamadas `rknn3_set_internal_mem` y `rknn3_destroy` para gestión de contexto. No aplica vLLM, llama.cpp, Ollama ni TGI (formatos incompatibles).
- Latencia/throughput: P50 de texto 792.75 ms, visión 62.66 ms, E2E multimodal 896.27 ms (medidos).
- Orden de liberación al terminar: liberar I/O de Vision no aliaseado, luego I/O de Text, buffers internos compartidos sobre `text.ctx`, y después `rknn3_destroy(vis.ctx)` y `rknn3_destroy(text.ctx)`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CamThink/d1-2B-RKNN3 | 2B | 512 fijo (grafo estático) | RK1828 (8-core) | RKNN3 (W4A16 texto, W8A16 visión) | LFM Open 1.0 | Repo HF público (0 descargas, 0 likes en la fecha de la ficha) |
| LiquidAI/d1-2B | 2B | No disponible en la info | GPU/CPU (PyTorch/GGUF según distribución del autor) | No disponible en la info | LFM Open 1.0 | Repo HF base referenciado |
| Spark-X2.6-1.7B (64K) | 1.7B | 64K | RK1828 (coexistente, ~3.84 GB) | No disponible | No disponible | No disponible |
| MiniCPM-V-4.7-1B | 1B | No disponible | RK3572 nativo (coexistente) | No disponible | No disponible | No disponible |

La comparativa de rendimiento entre estos modelos no está disponible en la información: solo se ofrecen cifras de coexistencia (Spark 1.7B mantiene 94.3–98.4 tok/s con `d1` activo). Como referencia ajena al repo, la model card cita DeepX DX-M1 con 1,564–1,892 ms en E2E multimodal, frente a 896.27 ms medidos aquí.

## Limitaciones y advertencias

- Contexto fijo de 512 tokens: el grafo de texto es de forma única `S=512` y no admite secuencias más largas sin recompilar; las máscaras `full_attn_mask` y `sliding_attn_mask` ocupan `[1, 1, 512, 512]` fijo.
- No es un modelo generativo textual: devuelve vectores de slot; cualquier aplicación necesita cabeceras de lectura y lógica de decisión propias. No apto para chat libre.
- Deriva numérica en casos límite: en `S2 urgency`, la salida FP32 de PyTorch era casi empate `[0.395, 0.462, 0.143]` y la cuantización W4A16 sin calibración desplazó la media de 0.748 a 0.697, cambiando el `argmax` de 1 a 0. La model card señala que datos de calibración pueden mitigar esta deriva.
- Acoplamiento al runtime: requiere `rknn3-toolkit 1.2.0` y RK1828; no hay ruta documentada para GPU x86. El aliasado de buffers y la gestión manual de memoria interna (`rknn3_set_internal_mem`, liberación ordenada) son pasos críticos para producción multipropósito.
- Sin datos de idioma publicados: se documentan e incertidumbre de cobertura fuera de inglés y chino; no confiar en cobertura multilingüe no verificada.
- Licencia LFM Open 1.0: el campo aparece como `license: other` con nombre `lfm-open-1.0`; revisar los términos del archivo LICENSE del repo antes de uso comercial, ya que las restricciones concretas no se detallan en la información disponible.
- Sesgos y alucinación: no hay evaluación publicada de sesgos; el riesgo de alucinación es estructuralmente distinto al de un LLM (salidas numéricas por slot), pero las cabeceras calibradas deficientemente pueden producir decisiones confiadas erróneas.
- Hardware exclusivo y de bajo volumen: 0 descargas y 0 likes en la fecha de creación (2026-12-25); el soporte de la comunidad y la actualización del toolkit son riesgos de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/CamThink/d1-2B-RKNN3
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Licencia (archivo en el repo): https://huggingface.co/CamThink/d1-2B-RKNN3/blob/main/LICENSE
- Toolkit de conversión citado: `rknn3-toolkit 1.2.0` (sin URL en la información disponible)
- Hardware de referencia: CamThink AIBox NE3000 (`RK3572 + RK1828`) (sin URL en la información disponible)
