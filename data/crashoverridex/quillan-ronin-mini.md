# CrashOverrideX/Quillan-Ronin-Mini

## Resumen

Quillan-Ronin Mini es un checkpoint de investigación de 0,6B parámetros publicado por CrashOverrideX bajo el identificador `CrashOverrideX/Quillan-Ronin-Mini`. Se presenta como el miembro compacto de la familia Quillan-Ronin, una arquitectura cognitiva que combina un consejo de 34 expertos con enrutamiento denso (todos los expertos contribuyen en cada token), pesos ternarios BitNet 1.58b y recurrencia GRT con R=2. El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct` como base y está orientado a inferencia en hardware de consumo.

El propio autor declara explícitamente que el checkpoint v5.5 está "pipeline-done, not converged": el entrenamiento se detuvo con la pérdida todavía descendiendo y la generación actual es repetitiva. Con una entropía cruzada en held-out de 5,5117 (perplejidad 247,6) y un resultado de 0,128 en lm-eval con límite de 100 muestras por tarea, el modelo no debe emplearse como chatbot terminado, sino para inspeccionar la arquitectura y reproducir mediciones.

Su relevancia radica en la propuesta arquitectónica (consejo denso de 34 expertos, pesos ternarios y gobernanza a nivel de sistema) y en la transparencia del autor al publicar métricas negativas y criterios de parada, algo poco habitual en checkpoints de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con consejo de 34 expertos de enrutamiento denso (dense-pull), recurrencia GRT R=2, pesos ternarios BitNet 1.58b con straight-through estimation |
| Parametros totales | 0,6B (según model card; el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | 0,6B (enrutamiento denso: todos los expertos se activan en cada token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios nativos BitNet 1.58b ({−1, 0, +1}); el repositorio incluye safetensors y GGUF |
| Idiomas soportados | Inglés (`en` en los tags); no se detallan más idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Dimension oculta / capas | 896 / 24 |
| Vocabulario | 200.005 tokens |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Tamano del repositorio | 3,7 GB |

## Arquitectura y entrenamiento

La arquitectura se aparta del MoE convencional: en lugar de enrutar top-k tokens a un subconjunto de expertos, emplea un "consejo" de 34 expertos con dense-pull, de modo que cada experto aporta en cada token sin descarte de tokens. Los pesos son ternarios BitNet 1.58b con straight-through estimation, lo que reduce el tamaño de memoria y permite inferencia en CPU y GPU Pascal mediante el runtime propio `quillan.cpp`. El bloque central se ejecuta dos veces por token (recurrencia GRT con R=2), lo que según el autor supone una mejora medida de −0,021 en entropía cruzada frente a una sola pasada en el modelo Mini.

El entrenamiento utiliza la arquitectura completa en cada paso, con sondas de held-out y anclas cada 20 pasos y criterios de parada por meseta, regresión de anclas y bucles de generación. Se intercala Weight-Space Programming (WSP / EGGROLL-ES), una evolución de adaptadores sin gradientes con rollback monotónico sobre datos de validación. Un segmento de solo adaptadores LoRA midió plano (CE 5,5117 → 5,5136). La model card indica además que no hay todavía un merge correcto, que el "core bind" está bloqueado y que las activaciones de papers sobre checkpoint están en 0/137.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation` y orientación conversacional declarada en los tags.
- Arquitectura pensada para razonamiento estructurado mediante el consejo de 34 expertos y la recurrencia GRT, aunque el estado actual del checkpoint no produce generación utilizable.
- Gobernanza a nivel de sistema integrada en la arquitectura (restricciones en el diseño, no filtros posteriores a la generación).
- Runtime propio `quillan.cpp` para inferencia en CPU y GPU Pascal.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Investigación de arquitecturas MoE densas: el checkpoint permite inspeccionar un consejo de 34 expertos con dense-pull y medir el efecto de la recurrencia GRT R=2 frente a una pasada única, reproduciendo la diferencia de −0,021 CE reportada por el autor.
- Estudio de cuantización ternaria BitNet 1.58b: sirve para analizar el comportamiento de pesos en {−1, 0, +1} con straight-through estimation y comparar el tamaño de memoria frente a checkpoints de precisión completa del mismo tamaño.
- Evaluación de runtimes de inferencia: al incluir `quillan.cpp` y pesos GGUF, es un banco de pruebas para medir throughput en CPU y GPU Pascal con modelos ternarios.
- Reproducción de mediciones de entrenamiento: las sondas de held-out cada 20 pasos y los criterios de parada documentados permiten replicar el protocolo de evaluación (CE 5,5117, perplejidad 247,6, lm-eval 0,128).
- Base para experimentos de Weight-Space Programming: el segmento LoRA plano documentado (CE 5,5117 → 5,5136) ofrece una línea base para probar EGGROLL-ES con rollback monotónico.
- Docencia y divulgación sobre fallos de entrenamiento: el checkpoint ilustra de forma explícita un caso de modelo no convergido con generación repetitiva, útil para enseñar criterios de parada y detección de bucles.

## Benchmarks y rendimiento

| Modelo | Tamano | CE held-out | Perplejidad | lm-eval (limite 100/tarea) | Estado |
|---|---|---|---|---|---|
| Mini v5.5 | 0,6B | 5,5117 | 247,6 | 0,128 | No convergido |

Objetivo declarado por el autor: perplejidad ≤ 7 (CE ≤ 1,95) a este tamaño fijo, no alcanzado. El autor advierte que cualquier cifra de benchmark a escala frontier asociada al proyecto corresponde al harness cognitivo Quillan ejecutando un modelo frontier de terceros, no a este checkpoint. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el autor indica que los pesos ternarios son aproximadamente un 87 % más pequeños que modelos comparables, y el repositorio completo ocupa 3,7 GB (incluyendo safetensors y GGUF).
- GPU recomendadas: no disponibles. El autor menciona inferencia en CPU y GPU Pascal mediante `quillan.cpp`.
- GPU de consumo: el diseño está orientado a hardware de consumo según la model card, aunque no se especifican modelos concretos.
- Opciones de despliegue: `quillan.cpp` (runtime propio), GGUF y safetensors; compatibilidad con endpoints declarada en los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quillan-Ronin Mini v5.5 | 0,6B | No disponible | CE 5,5117 / PPL 247,6 (no convergido) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible en la información | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de ~0,5B con pesos ternarios BitNet | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible es con su modelo base, Qwen2.5-0.5B-Instruct, del que hereda el punto de partida; no se dispone de métricas del base en la información proporcionada para contrastar.

## Limitaciones y advertencias

- Checkpoint no convergido: el entrenamiento se detuvo con la pérdida descendiendo y la generación es repetitiva; no es un modelo de chat terminado.
- Perplejidad de 247,6 frente a un objetivo de ≤ 7: el rendimiento está muy lejos del umbral que el propio autor considera aceptable.
- Resultado lm-eval de 0,128 con límite de 100 muestras por tarea, lo que indica capacidad prácticamente nula en las tareas evaluadas.
- Estado del proyecto: sin merge correcto, "core bind" bloqueado y activaciones de papers sobre checkpoint en 0/137.
- Sin reclamación de AGI: el autor aclara que el comportamiento "AGI-adjacent" corresponde al harness con modelos de terceros, no a este checkpoint.
- Idiomas: solo inglés declarado; no hay información sobre otros idiomas.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el estado técnico del modelo desaconseja cualquier despliegue en producción.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- La model card contiene numerosas afirmaciones internas de diseño (consejo de 34 expertos, jerarquías de tiers, cifras de swarm) que el propio autor marca como placeholders ajustables o deuda de sincronización; no deben tomarse como especificaciones verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/CrashOverrideX/Quillan-Ronin-Mini
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
