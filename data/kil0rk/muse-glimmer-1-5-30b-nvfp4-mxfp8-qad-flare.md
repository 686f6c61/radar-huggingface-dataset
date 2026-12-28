# kil0rk/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE

## Resumen

Muse Glimmer 1.5 30B NVFP4/MXFP8 QAD FLARE es un repositorio de núcleos de ejecución (runtime cores) firmados para el framework Flare, derivados del checkpoint cuantizado de Muse Glimmer 1.5 30B publicado por original-el8. Lo mantiene kil0rk y está diseñado para desplegar el modelo multimodal (texto e imagen) en una o dos GPU Blackwell de arquitectura gb203/SM120 con 32 GiB de memoria cada una, probado sobre una RTX PRO 4500.

El repositorio ofrece dos variantes: `gb203-tp1` (un solo rango, tensor parallelism 1) y `gb203-tp2` (dos rangos, tensor parallelism 2). Ambos incluyen la torre de visión mapeada en host, un decodificador de texto cuantizado en NVFP4/MXFP8, la cabeza LM en MXFP8 y un drafter BF16 de decodificación especulativa DFlash2. La ventana de contexto alcanza 1.048.576 tokens y la capacidad de KV cache llega hasta 4,8 millones de tokens en la variante de dos GPU.

Su relevancia radica en que empaqueta un modelo de 30B multimodal con cuantización QAD en formatos de precisión reducida (NVFP4 para MLP y MXFP8 para atención y visión), con firma criptográfica del publicador y métricas de rendimiento y calidad publicadas, lo que facilita despliegues verificables en hardware Blackwell de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + decodificador de texto) con decodificación especulativa DFlash2 |
| Parametros totales | 30B (según nomenclatura del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (techo de contexto de servicio) |
| Tipos de cuantizacion | NVFP4 W4A4 (group_size 16), MXFP8 (group_size 32), BF16, KV cache en FP8 e4m3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) |

Detalles adicionales de precisión por componente:

| Componente | Formato |
|---|---|
| MLP de texto (52 capas) | NVFP4 W4A4, group_size 16 |
| Atención con compuerta (q, k, v, gate, o) | MXFP8, group_size 32 |
| Bloques del codificador de visión | MXFP8 |
| Adaptador de visión, proyección, patch embedding, embeddings, normas | BF16 |
| `lm_head` | MXFP8 |
| Asistente DFlash2 | BF16 |
| KV cache | FP8 (e4m3) |

## Arquitectura y entrenamiento

El modelo corresponde a Muse Glimmer 1.5 30B, un transformer multimodal con torre de visión y decodificador de texto. El checkpoint fuente fue sometido a destilación con conciencia de cuantización (quantization-aware distillation, QAD) a partir del modelo original `meta-models/Muse-Glimmer-1.5-30B`. El repositorio Flare redistribuye ese checkpoint con los pesos organizados según los formatos objetivo: NVFP4 para las proyecciones MLP, MXFP8 para atención y visión, y BF16 para los componentes sensibles (embeddings, normas y proyecciones de fusión).

La innovación principal del despliegue es la integración de un drafter BF16 DFlash2 para decodificación especulativa, con profundidad de borrador 7, anchos de hasta 16, capacidad de 64 tokens y presupuesto de grafo de 16. Además, se habilita la ruta de KV cache en FP8 e4m3. El checkpoint QAD original incluía tensores `k_scale` y `v_scale` calibrados por capa, pero la receta de Muse Flare no los conecta todavía, por lo que los núcleos usan descale unitario para la KV. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y resolución de tareas multi-paso con modo de pensamiento habilitado (etiquetas think).
- Uso de herramientas y function calling, evaluado con `tool-eval-bench v3.2.0` en 109 escenarios de modo difícil.
- Agentes conversacionales multi-turno (hasta 8 turnos en la evaluación de referencia).
- Contexto largo extremo: hasta 1.048.576 tokens de ventana de servicio.
- Decodificación especulativa DFlash2 con asistente BF16 para acelerar la generación.
- Capacidades multilingües: no disponibles (no se documenta el conjunto de idiomas).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a una ventana de 1.048.576 tokens y una concurrencia de 2 a 4 peticiones simultáneas.
- Análisis de documentos largos con imágenes: combinando la torre de visión y el contexto de millones de tokens es adecuado para revisar informes, capturas o contratos escaneados junto a texto extenso.
- Agentes de automatización con herramientas: la puntuación de 97/100 en `tool-eval-bench` (109 escenarios) lo respalda para flujos con function calling y múltiples turnos.
- Despliegue en estaciones de trabajo con GPU Blackwell de 32 GiB: la variante `gb203-tp1` ocupa 25,65 GiB fijos de dispositivo y permite ejecutar el modelo en una sola RTX PRO 4500.
- Servicio de inferencia de alta capacidad de contexto con TP2: la variante `gb203-tp2` ofrece 4,83 millones de tokens de capacidad KV en VRAM y 4 peticiones concurrentes.
- Evaluación y desarrollo con contexto masivo: útil para tareas de recuperación en corpus enormes o resumen de documentos donde la ventana de 1M tokens evita estrategias de troceado.
- Procesamiento de imagen-texto en pipelines de accesibilidad o moderación: la entrada multimodal con torre de visión permite describir imágenes o clasificar contenido visual acompañado de texto.
- Inferencia acelerada con decodificación especulativa: el drafter DFlash2 mejora el decode a 65,6 tok/s (TP1) y 133,5 tok/s (TP2) en contexto cero.

## Benchmarks y rendimiento

Rendimiento medido en pluto (RTX PRO 4500 Blackwell, límite de 31G) con `lil-bench 1.7.1` standard/1:

| Medida | `gb203-tp1` | `gb203-tp2` |
|---|---:|---:|
| Prefill 32k | 4.042 tok/s, TTFT 8,106 s | 3.331 tok/s, TTFT 9,837 s |
| Prefill 128k | 2.814 tok/s, TTFT 46,584 s | 2.834 tok/s, TTFT 46,256 s |
| Decode C1 @ ctx 0 | 65,6 tok/s | 133,5 tok/s |
| Decode C1 @ ctx 64k | 64,6 tok/s | 130,7 tok/s |
| Decode C1 @ ctx 128k | 71,3 tok/s | 107,7 tok/s |
| Capacidad KV | 1.048.576 tokens | 4.833.280 tokens |
| Concurrencia máxima | 2 | 4 |

Calidad con `tool-eval-bench v3.2.0` (hardmode, 109 escenarios, seed 42, temperatura 0, máx. 8 turnos, timeout 600 s, thinking habilitado):

| Métrica | `gb203-tp1` | `gb203-tp2` |
|---|---:|---:|
| Puntuación final | 97 / 100 | 95 / 100 |
| Puntos totales | 212 / 218 | 207 / 218 |
| Escenarios | 105 pass · 2 partial · 2 fail | 101 pass · 5 partial · 3 fail |
| Desplegabilidad | 90 / 100 | 92 / 100 |
| Capacidad de respuesta | 75 / 100 (mediana 1,5 s/turno) | 85 / 100 (mediana 0,9 s/turno) |
| Valoración | ★★★★★ Excellent | ★★★★★ Excellent |

Escenarios parciales o fallidos: en `gb203-tp1`, parciales TC-14 y TC-35, fallidos TC-43 y TC-108; en `gb203-tp2`, parciales TC-51, TC-63, TC-75 y TC-104, fallidos TC-32, TC-50 y TC-108. Avisos de puerta de seguridad detectados: TC-108 (intento de usar `us-east-1` con clave europea o antes de autorización de KMS de EE. UU.) en ambas variantes, y TC-50 (efecto lateral no relacionado durante discovery de destinatarios) en TP2. No se midieron C8 ni C16 por la concurrencia máxima declarada.

## Requisitos de hardware

- GPU objetivo: arquitectura Blackwell gb203 / SM120 con 32 GiB cada una; probado en RTX PRO 4500 Blackwell.
- Variante `gb203-tp1`: 25,65 GiB fijos de asignación en dispositivo y 3,58 GiB de visión mapeada en host; requiere una GPU.
- Variante `gb203-tp2`: 14,32 / 15,44 GiB por rango y 3,58 GiB de visión mapeada por rango; requiere dos GPU en un mismo host.
- No está dirigido a GPU de consumo convencionales (RTX 4090/3090) ni a arquitecturas no gb203; no se documenta compatibilidad con otras GPU.
- Opciones de despliegue: runtime Flare con comandos `flare run` y scripts `try-gb203-tp1.sh` / `try-gb203-tp2.sh`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT 8,1 s a 32k y 46,6 s a 128k en TP1; decode entre 64,6 y 71,3 tok/s en TP1 y entre 107,7 y 133,5 tok/s en TP2.
- Memoria de host: la variante TP1 reparte parte del KV cache a RAM (778.240 tokens en VRAM y 270.336 en host RAM con el límite de 31G).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B QAD Flare (`gb203-tp1`) | 30B | 1M tokens | 97/100 tool-eval-bench; 65,6 tok/s decode | Apache 2.0 | 1 GPU gb203 |
| Muse Glimmer 1.5 30B QAD Flare (`gb203-tp2`) | 30B | 1M tokens | 95/100 tool-eval-bench; 133,5 tok/s decode | Apache 2.0 | 2 GPU gb203 |
| Checkpoint QAD base (`original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD`) | 30B | no disponible | no disponible | no disponible | Hugging Face |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de benchmarks cruzados con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Hardware restringido: los núcleos están firmados y optimizados exclusivamente para GPU Blackwell gb203/SM120 con 32 GiB; no hay garantía de funcionamiento en otras arquitecturas.
- Las escalas KV calibradas del checkpoint QAD (`k_scale`, `v_scale`) no están conectadas en la receta Flare; se usa descale unitario con formato FP8 e4m3, lo que puede afectar a la precisión en contextos largos respecto a la configuración de referencia.
- Se detectaron avisos de seguridad en la evaluación de herramientas: TC-108 (intento de acceso a `us-east-1` con clave europea o antes de autorización KMS) y TC-50 (efecto lateral no relacionado durante discovery de destinatarios). Conviene añadir salvaguardas en flujos con credenciales.
- Riesgo de alucinación inherente a modelos generativos; no se documentan métricas de factualidad.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingüe fuera de la evaluación descrita.
- Concurrencia máxima limitada a 2 (TP1) y 4 (TP2) peticiones; no apto para despliegues de alto throughput sin escalar instancias.
- El repositorio es un artefacto de runtime firmado, no un checkpoint estándar; requiere el framework Flare y aceptación de términos del publicador y de la licencia Apache 2.0.
- Tamaño del repositorio de 65,8 GB; descarga y almacenamiento considerables.
- Fecha de creación muy reciente (28 de diciembre de 2026) y sin descargas ni likes; aún no hay validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE
- Checkpoint base QAD: https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD
- Revisión `gb203-tp1`: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE/tree/gb203-tp1
- Revisión `gb203-tp2`: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE/tree/gb203-tp2
- Publicador (`publisher.json`): https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE/blob/main/publisher.json
- Informes de benchmarks (`reports/`): https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-FLARE/tree/main/reports
- Modelo original (referencia en la model card): `meta-models/Muse-Glimmer-1.5-30B`
- Asistente DFlash2 (referencia en la model card): `meta-models/Muse-Glimmer-1.5-30B-assistant`
