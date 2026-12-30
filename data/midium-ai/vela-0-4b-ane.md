# midium-ai/vela-0.4b-ane

## Resumen

Midium Vela 0.4B (ANE) es un derivado de tipo modelo de decisión (*decision model*) construido sobre `vllm-sr/vela3.1-pico-380m` (UltraBERT-380M), un transformer de 380 millones de parámetros con atención de ventana deslizante. Lo publica el usuario `midium-ai` y está destilado con QAT (quantization-aware training) y calibrado mediante WiSE-FT para ejecutarse íntegramente en el Apple Neural Engine (ANE) con streaming de pesos desde SSD. Resuelve el problema de latencia en tareas de "System One": decisiones rápidas de enrutamiento, selección de herramientas, detección de inyección de prompts o generación de respuestas prefijadas dentro de un asistente conversacional.

Su relevancia técnica está en la combinación de tres factores: 760 MB de checkpoint BF16 en disco pero solo ~45 MB residentes en RAM IOSurface gracias al doble búfer de streaming sobre ANE (0 % de contienda con la GPU/Metal que usa el LLM principal), latencias de 13,8–23 ms por decisión y una cuantización INT8 por canal simétrica con pérdida prácticamente nula (100 % de acuerdo en argmax con BF16 en 300 ejemplos reservados). La licencia es Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UltraBERT (transformer tipo BERT), 24 capas, ventana deslizante de 128 tokens + capa global cada 3 capas |
| Parametros totales | 380.961.025 (~380 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens efectivos (buckets ANE hasta 1.024; fallback automático a MLX BF16 por encima) |
| Tipos de cuantizacion | INT8 simétrica por canal de salida (QAT / STE), BF16 (MLX fallback) |
| Idiomas soportados | No disponibles (no documentados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (esquema `render31`, compatible con `DecisionEncoder`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `vllm-sr/vela3.1-pico-380m` (UltraBERT-380M), un transformer encoder de 24 capas con atención de ventana deslizante de 128 tokens combinada con atención global en cada tercera capa. La salida no es de generación libre, sino un esquema de decisión `render31` con readout bi-lineal coseno/MLP que puntúa opciones predefinidas. Se trata de un encoder que, dada una pregunta y un conjunto de opciones con criterios (por ejemplo, elegir entre `vault`, `web` o `general`), devuelve respuestas y tokens.

El entrenamiento es de destilación sobre 9.251 ejemplos sintéticos y de replay estrictamente deduplicados, repartidos en 16 familias de tareas de System One y sin solapamiento con los sets de evaluación. Las etiquetas provienen de un teacher frontera de doble verificación (distribuciones soft). Se aplica L2-SP con `lambda=2.0` para anclaje al modelo base y aumento de datos por permutación aleatoria del orden de las opciones. El ajuste final es WiSE-FT: interpolación en el espacio de pesos de 40 % QAT-destilado + 60 % base, con calibración de temperatura `T=1.3032` ajustada en un split interno de validación de 5 % (461 filas) que reduce el ECE medio un 37 %.

## Capacidades

- Decisión de enrutamiento (`routing`, `routing_v2`) entre destinos como bóveda personal, búsqueda web o conocimiento general.
- Selección de herramientas (`tools`, `tools_hard`) en esquemas de tipo `route` con opciones y criterios.
- Detección de inyección de prompts (`injection`).
- Generación de respuestas prefijadas/template (`replies`, `replies_v2`) frente a respuesta libre.
- Verificación de grounding de la respuesta (`grounding`).
- Decisión de notificación programada (`scheduled_notify`).
- Gestión de seguimiento conversacional (`followup`).
- Clasificación de modo "thinking" (`thinking`).
- Robustez al orden de opciones: 97 % de invariancia bajo inversión del orden.
- Compatibilidad con endpoints (`endpoints_compatible`) y clasificación de texto vía pipeline `text-classification`.

## Casos de uso

- **Enrutamiento de consultas en asistentes locales**: dado un mensaje del usuario y tres destinos (`vault`, `web`, `general`), el modelo devuelve la opción correcta en ~14 ms, permitiendo que el LLM principal reciba solo el contexto necesario sin ejecutar un segundo modelo en GPU.
- **Selección de herramientas en un agente**: con la lista de funciones disponibles y sus descripciones como opciones, el modelo decide cuál invocar antes de que el LLM genere la llamada completa, reduciendo la carga de cómputo del modelo grande.
- **Detección de inyección de prompts en entrada**: filtrar mensajes sospechosos antes de pasarlos al LLM, con 93,2 % de precisión de detección a 16 ms por decisión.
- **Respuestas prefijadas en soporte**: elegir entre un conjunto curado de respuestas (por ejemplo, `replies` con 100 % de acierto en el benchmark) y evitar generar texto largo para casos frecuentes, reduciendo tiempo y tokens.
- **Verificación de grounding**: para una respuesta candidata y las fuentes recuperadas, comprobar si está respaldada por esas fuentes (81 % de acierto), útil en sistemas de recuperación aumentada.
- **Mensajería y notificaciones programadas**: decidir si un evento debe generar notificación y en qué franja (85 % de acierto en `scheduled_notify`), a 16,9 ms.
- **Detección de continuidad conversacional**: distinguir si un mensaje es seguimiento del hilo previo o nueva consulta (83,8 % en `followup`), evitando recuperaciones innecesarias.
- **Clasificación de modo "thinking"**: decidir si una consulta requiere razonamiento extendido o respuesta directa (76,9 % en `thinking`), enrutando al nivel de cómputo adecuado.
- **Integración en Midium**: instalación mediante `midium models install midium-vela-0.4b-ane` o desde el endpoint `/v1/systemone/decider/install`, con streaming de pesos desde SSD y 0 % de contienda GPU.

## Benchmarks y rendimiento

Evaluación end-to-end sobre Apple Neural Engine con streaming de pesos (44,8 MB de RAM residente, 0 % GPU) sobre 27 datasets estrictamente reservados:

| Grupo | Stock `vela3.1-pico-380m` | `midium-ai/vela-0.4b-ane` | Delta |
|---|---:|---:|---:|
| Phase A Core (10 sets) | 78,19 % | 89,95 % | +11,76 |
| Phase B Midium Tasks (11 sets) | 68,92 % | 79,28 % | +10,36 |
| Untouched Zero-Shot Canaries (6 sets) | 72,54 % | 73,14 % | +0,60 |
| Todos los 27 sets | 73,16 % | 81,87 % | +8,71 |
| ECE medio (menor es mejor) | 0,1194 | 0,0754 | −37 % |

Destacados por tarea en ANE puro:

| Tarea | Stock Vela | Midium Vela 0.4B (ANE) | Delta | Latencia |
|---|---:|---:|---:|---:|
| `routing` | 52,1 % | 85,7 % | +33,6 | 13,8 ms |
| `routing_v2` | 59,0 % | 84,3 % | +25,3 | 13,8 ms |
| `replies` | 86,1 % | 100,0 % | +13,9 | 18,1 ms |
| `replies_v2` | 89,3 % | 98,3 % | +9,0 | 19,3 ms |
| `tools` | 95,0 % | 96,7 % | +1,7 | 13,9 ms |
| `tools_hard` | 94,0 % | 96,3 % | +2,3 | 13,9 ms |
| `injection` | 91,0 % | 93,2 % | +2,3 | 16,0 ms |
| `grounding` | 76,1 % | 81,0 % | +4,9 | 80,4 ms |
| `scheduled_notify` | 48,1 % | 85,0 % | +36,9 | 16,9 ms |
| `followup` | 56,9 % | 83,8 % | +26,9 | 13,9 ms |
| `thinking` | 56,9 % | 76,9 % | +20,0 | 14,0 ms |
| `routing_public` (canary) | 75,7 % | 77,0 % | +1,3 | 14,0 ms |
| `replies_public` (canary) | 84,7 % | 88,0 % | +3,3 | 28,6 ms |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval o GSM8K; el modelo no está orientado a generación libre.

## Requisitos de hardware

- **VRAM/RAM**: el checkpoint BF16 ocupa ~760 MB en disco (repo de 0,8 GB). En Apple Neural Engine la RAM residente es ~45 MB (IOSurface) con streaming de pesos desde SSD en doble búfer. En ejecución MLX BF16 pura, la huella es mayor (no especificada).
- **GPU/SoC recomendados**: Apple Silicon con Neural Engine (M-series). Optimizado específicamente para ANE con 0 % de contienda con GPU/Metal.
- **Compatibilidad con GPU de sobremesa**: BP16 en PyTorch debería caber en cualquier GPU consumer; no obstante, el flujo optimizado se describe para Apple Silicon ANE, sin datos de despliegue en CUDA.
- **Cuantización**: INT8 simétrica por canal de salida (QAT), lista para el compilador ANE.
- **Despliegue**: Midium (`midium models install midium-vela-0.4b-ane` o endpoint `/v1/systemone/decider/install`), PyTorch con `DecisionEncoder` (`vela3_encoder.py`), o MLX BF16 con fallback automático por encima de 1.024 tokens.
- **Latencia/throughput**: 13,8–23 ms por decisión en ANE; `grounding` hasta 80,4 ms; `replies_public` hasta 28,6 ms. No hay throughput (decisiones/segundo) publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `midium-ai/vela-0.4b-ane` | 380 M | 8.192 tokens (buckets ANE hasta 1.024) | Decision model System One, QAT INT8, ANE | Apache 2.0 | Hugging Face + Midium |
| `vllm-sr/vela3.1-pico-380m` | 380 M | Similar (base del anterior) | Decision model UltraBERT-380M | Apache 2.0 | Hugging Face |
| `dmis-lab/UltraBERT-380M` | 380 M | UltraBERT estándar | Clasificación / embedding de texto | Apache 2.0 | Hugging Face |
| Decodificadores LLM pequeños (p. ej. modelos 0,5–1 B) | 500–1.000 M | 4.096–32.768 tokens | Generación libre | Variadas | Hugging Face |

Las dos primeras filas comparten arquitectura; `midium-ai/vela-0.4b-ane` aporta cuantización INT8 con QAT, calibración WiSE-FT y despliegue en ANE. Los modelos de generación libre no son directamente comparables porque su tarea (generación) difiere de la clasificación/decisión.

## Limitaciones y advertencias

- **Modelo de decisión, no generador**: su salida es la puntuación de opciones predefinidas, no texto libre. No sirve para redactar respuestas.
- **Idiomas**: la model card no documenta los idiomas soportados; con 380 M parámetros y datos sintéticos, la cobertura multilingüe no está garantizada.
- **Esquema de evaluación reducido**: los benchmarks son tareas de decisión internas de Midium, no comparables con MMLU/HumanEval/GSM8K.
- **Rendimiento en tareas de conocimiento débil**: `thinking` (76,9 %), `grounding` (81,0 %) y los canaries zero-shot (~73 %) tienen margen claro de mejora.
- **Dependencia del compilador ANE y MLX**: la eficiencia descrita (45 MB residentes, 0 % GPU) asume el runtime de Midium y Apple Silicon; fuera de ese entorno, las promesas de latencia y huella no son aplicables.
- **Cuantización INT8 fija**: la calibración es para salida BF16 vs INT8 simétrica por canal; no hay datos sobre otros esquemas (INT4, GPTQ, AWQ).
- **Calibración de temperatura**: `T=1.3032` se ajustó en 461 filas; fuera de la distribución de esas tareas la calibración del ECE puede degradar.
- **Licencia**: Apache 2.0, sin restricciones para uso comercial, pero se recomienda mantener las atribuciones del modelo base y UltraBERT.
- **Creado y actualizado el mismo día**: el repositorio tiene 0 descargas y 1 like; es un lanzamiento reciente sin validación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/midium-ai/vela-0.4b-ane
- Modelo base: https://huggingface.co/vllm-sr/vela3.1-pico-380m
- Modelo original UltraBERT-380M: https://huggingface.co/dmis-lab/UltraBERT-380M
- No se han encontrado papers, blogs, repos de código ni demos adicionales en la información disponible.
