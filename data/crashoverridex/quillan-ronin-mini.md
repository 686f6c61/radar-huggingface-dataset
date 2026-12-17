# CrashOverrideX/Quillan-Ronin-Mini

## Resumen

Quillan-Ronin-Mini es un checkpoint de investigación de 0,6B de parámetros desarrollado por CrashOverrideX (JD), construido sobre Qwen/Qwen2.5-0.5B-Instruct. Pertenece a la familia Quillan-Ronin, una arquitectura cognitiva compacta que prioriza el diseño arquitectónico sobre el número de parámetros, orientada a ejecutarse en hardware de consumo. Incorpora pesos ternarios BitNet 1.58b, un consejo de 34 expertos con "dense-pull" (todos los expertos contribuyen en cada token) y recurrencia GRT con R=2.

El modelo es relevante como objeto de estudio para quienes investigan arquitecturas de escala reducida, inferencia ternaria y diseño de mezclas de expertos sin enrutamiento top-k. Sin embargo, el propio autor advierte que el checkpoint v5.5 está "pipeline-done, not converged": el entrenamiento se detuvo con la pérdida aún descendiendo y la generación es repetitiva. Se trata, por tanto, de un artefacto para inspeccionar la arquitectura y reproducir mediciones, no de un asistente conversacional terminado.

Con 3,7 GB de tamaño de repositorio, licencia Apache-2.0 y formatos safetensors y GGUF, el modelo está pensado para inferencia en CPU y GPU Pascal mediante quillan.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con consejo de 34 expertos dense-pull, pesos ternarios BitNet 1.58b y recurrencia GRT (R=2) |
| Parametros totales | 0,6B (según model card; recuento sin verificar) |
| Parametros activos | No aplica en sentido estricto: todos los expertos contribuyen en cada token (dense-pull, sin top-k) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios BitNet 1.58b (valores en {-1, 0, +1}) con straight-through estimation; GGUF disponible |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

Datos adicionales de arquitectura: dimensión oculta 896, 24 capas, vocabulario de 200.005 tokens, 34 expertos.

## Arquitectura y entrenamiento

La arquitectura combina un transformer de 24 capas y dimensión oculta 896 con un consejo de 34 expertos en configuración dense-pull: cada experto aporta en cada token, sin enrutamiento top-k ni salto de tokens. Los pesos son ternarios BitNet 1.58b con straight-through estimation, lo que reduce la huella de memoria y habilita inferencia en CPU y GPU Pascal a través de quillan.cpp. Sobre el bloque central se aplica recurrencia GRT con R=2, es decir, el bloque se ejecuta dos veces por token; el autor mide una mejora de −0,021 CE frente a una sola pasada en Mini.

El entrenamiento usa la arquitectura completa en cada paso, con sondas held-out y anchor cada 20 pasos y criterios de parada por meseta, regresión de anchors y bucles de generación. Se probó también un segmento solo de adaptadores LoRA, que resultó plano (CE 5,5117 → 5,5136 en 60 pasos, 2026-12-16) y se cerró con esa evidencia; en esa fecha estaba en marcha un segmento de entrenamiento con alcance de backbone. El autor menciona además Weight-Space Programming (WSP / EGGROLL-ES), una evolución de adaptadores sin gradientes intercalada con el entrenamiento por gradientes y con rollback monotónico sobre datos held-out. El orden de trabajo declarado es Mini, después Flagship y después Dragon.

## Capacidades

- Generación de texto en inglés, con pipeline `text-generation` y etiqueta `conversational`.
- Arquitectura de mezcla de expertos dense-pull con 34 expertos, orientada a investigación sobre diseño de consejos/MoE.
- Inferencia con pesos ternarios BitNet 1.58b, pensada para CPU y GPU Pascal mediante quillan.cpp.
- Recurrencia GRT (R=2) como mecanismo de profundidad efectiva por token.
- Gobernanza a nivel de sistema: las restricciones se integran en la arquitectura, no como filtros posteriores a la generación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés declarado).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre arquitecturas de escala reducida: el checkpoint permite inspeccionar cómo se comporta un consejo de 34 expertos dense-pull en 0,6B de parámetros y comparar mediciones de CE y perplejidad con los valores publicados por el autor.
- Estudio de inferencia ternaria BitNet 1.58b: sirve para reproducir la ejecución de pesos en {-1, 0, +1} con straight-through estimation en CPU o GPU Pascal mediante quillan.cpp y medir huella de memoria y velocidad.
- Reproducción de experimentos de entrenamiento: el autor documenta criterios de parada, sondas held-out cada 20 pasos y el resultado del segmento LoRA plano, lo que permite replicar el protocolo de evaluación.
- Evaluación de recurrencia GRT: el checkpoint permite medir el efecto de R=2 frente a una sola pasada, dado que el autor reporta −0,021 CE en Mini.
- Banco de pruebas para pipelines de evaluación: con lm-eval (límite 100 por tarea) el modelo obtiene 0,128, por lo que puede usarse como caso de referencia de un modelo no convergido en herramientas de evaluación.
- Estudio de gobernanza arquitectónica: útil para analizar el enfoque de restricciones integradas en la arquitectura frente a filtros post-generación en modelos pequeños.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (checkpoint v5.5, 2026-12-16):

| Metrica | Valor |
|---|---|
| Held-out CE | 5,5117 |
| Perplejidad | 247,6 |
| lm-eval (límite 100/tarea) | 0,128 |
| Objetivo declarado | Perplejidad ≤ 7 (CE ≤ 1,95) — no alcanzado |
| Estado | No convergido |

El autor advierte explícitamente de que cualquier cifra de benchmark a escala frontier asociada al proyecto corresponde al harness cognitivo Quillan conduciendo un modelo frontier de terceros, no a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 0,6B de parámetros en pesos ternarios BitNet 1.58b, la huella es muy reducida, pero el autor no publica cifras de VRAM.
- GPU recomendadas: el autor indica inferencia en CPU y GPU Pascal mediante quillan.cpp; no se especifican modelos concretos.
- GPU de consumo: el diseño está orientado a hardware de consumo según la model card, pero no se detallan modelos compatibles.
- Opciones de despliegue: quillan.cpp (runtime propio del autor), GGUF (compatible con runtimes GGUF), safetensors. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quillan-Ronin-Mini v5.5 | 0,6B | No disponible | PPL 247,6; CE 5,5117; lm-eval 0,128 (no convergido) | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| BitNet b1.58 (referencia ternaria) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base declarado y a la referencia conceptual de BitNet 1.58b; no hay datos de benchmarks de los alternativos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint no convergido: el entrenamiento se detuvo con la pérdida aún descendiendo; la generación es repetitiva y el modelo no es apto como asistente de propósito general en su estado actual.
- Perplejidad de 247,6 frente a un objetivo de ≤ 7: la distancia al objetivo declarado es muy grande.
- lm-eval de 0,128 con límite de 100 por tarea: rendimiento muy bajo en evaluaciones estándar.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada; el estado no convergido y la repetición agravan el riesgo en cualquier uso generativo.
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Longitud de contexto: no disponible, lo que impide planificar usos con ventanas largas.
- Licencia Apache-2.0: permite uso comercial, pero el estado del checkpoint desaconseja cualquier despliegue en producción.
- Las cifras de benchmark a escala frontier del proyecto pertenecen al harness Quillan con modelos de terceros, no a este checkpoint.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/CrashOverrideX/Quillan-Ronin-Mini
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
