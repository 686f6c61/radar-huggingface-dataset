# artao/tpn-koth-v4r-g-1205-v1-w1

## Resumen

`artao/tpn-koth-v4r-g-1205-v1-w1` es una cuantización GGUF en formato Q8_0 del modelo base HuggingFaceTB/SmolLM2-135M-Instruct, publicada por el usuario artao dentro de la competición "King of the TPN" (koth-v4r-g-1205, versión 1) organizada por True Performance Network. No se trata de un modelo entrenado desde cero ni de un fine-tuning: es una conversión cuantizada del SmolLM2-135M-Instruct original, derivada a su vez del repositorio `artao/c53-3` en el commit `3027dc3cf9bfbb4da872279c621cde9efd52d873`.

El interés de esta ficha es doble. Por un lado, documenta un modelo extremadamente pequeño (134.515.008 parámetros, unos 0,1 GB de repositorio) pensado para inferencia en entornos con recursos muy limitados. Por otro, ilustra el tipo de artefactos que genera la infraestructura TPN Workbench: modelos evaluados con métricas de fidelidad (KL divergence respecto al original) y de conocimiento (Fluid Knowledge), con trazabilidad de las ejecuciones de benchmark.

La relevancia práctica es acotada pero concreta: sirve como referencia de cuantización Q8_0 de SmolLM2-135M-Instruct con una fidelidad medida del 99,5 % en retención de predicciones del siguiente token (KL medio de 0,00514 nats, perplejidad +0,4 %). Es un artefacto de evaluación y competición, no un modelo de propósito general para producción exigente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (unico formato publicado en este repo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo `SmolLM2-135M-Instruct-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct, un transformer decoder-only de la familia SmolLM2 de Hugging Face. Al ser una cuantización, no hay entrenamiento adicional ni ajuste fino: el proceso consiste en convertir los pesos del modelo base a Q8_0 (cuantización de 8 bits con escala por bloque), preservando el comportamiento del original tanto como permite el esquema de cuantización.

La model card documenta dos mediciones de calidad. La sección Fidelity compara esta cuantización Q8_0 con el SmolLM2-135M-Instruct original (commit `12fd25f`): KL medio de 0,00514 nats, retención ("Keeps") del 99,5 % de las predicciones del siguiente token y un incremento de perplejidad del +0,4 %. La sección de competición reporta además un KL de 0,02003 nats en P99 sobre el corpus privado de la competición (score KL 0,9802), medido contra un control F16. La memoria GPU medida durante la evaluación fue de 589.824 KB (aproximadamente 576 MB). No se dispone de información sobre datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) más allá de lo que herede del modelo base.

## Capacidades

- Generación de texto conversacional, heredada de SmolLM2-135M-Instruct (tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidad multilingüe: no documentada en esta ficha; depende del modelo base.
- Razonamiento, código, matemáticas y tool calling: no documentados para este artefacto concreto; el tamaño del modelo (135M) limita fuertemente estas capacidades.
- Sin soporte de visión, audio ni modo de razonamiento extendido.
- Uso previsto como sujeto de evaluación dentro de TPN Workbench (benchmarks de fidelidad y conocimiento).

## Casos de uso

- Evaluación de pipelines de cuantización: sirve como referencia para validar que un conversor GGUF Q8_0 mantiene la fidelidad respecto al original (KL 0,00514, retención 99,5 %).
- Pruebas de integración en llama.cpp u Ollama: al ocupar ~0,1 GB, permite validar el flujo completo de carga e inferencia en CI sin consumir recursos significativos.
- Prototipado de aplicaciones conversacionales triviales: respuestas cortas y de baja complejidad en entornos con menos de 1 GB de VRAM.
- Benchmarking comparativo de infraestructura: útil como carga de trabajo mínima para medir latencia y throughput de un servidor de inferencia.
- Docencia y demostraciones: ejemplo didáctico de cómo se documenta una cuantización con métricas de fidelidad y trazabilidad de ejecuciones.
- Reproducción de la competición TPN: sirve para replicar las condiciones de la koth-v4r-g-1205 con el mismo artefacto evaluado.

## Benchmarks y rendimiento

| Benchmark | Score | ± stderr | Setting | Medido |
|---|---:|---|---|---|
| Fluid Knowledge · Q8_0 | 1,9 | – | 0-shot | 2026-12-02 |

| Comprobacion de fidelidad | Comparado con | Cuantizacion | KL medio | Retencion | Perplejidad | Medido |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | Q8_0 | 0,00514 | 99,5 % | +0,4 % | 2026-11-17 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El KL en P99 sobre el corpus privado de la competición es de 0,02003 nats (score KL 0,9802).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 576 MB medidos durante la evaluación (589.824 KB), coherente con un Q8_0 de 135M parámetros.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| tpn-koth-v4r-g-1205-v1-w1 | 134,5M | No disponible | GGUF Q8_0 | No disponible | Cuantización Q8_0 de SmolLM2-135M-Instruct con fidelidad medida |
| SmolLM2-135M-Instruct | 134,5M | No disponible | safetensors | No disponible en esta ficha | Modelo base original; referencia de fidelidad |
| SmolLM2-360M-Instruct | 360M | No disponible | safetensors, GGUF | No disponible en esta ficha | Alternativa de mayor tamaño de la misma familia |

La comparación con modelos de otras familias (p. ej. Qwen2.5-0.5B o Llama-3.2-1B) no se incluye porque sus parámetros y contextos no están disponibles en la información proporcionada para esta ficha.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: sus capacidades son exactamente las de SmolLM2-135M-Instruct, con la ligera degradación medida (perplejidad +0,4 %).
- Con 135M parámetros, el riesgo de alucinación es alto y la calidad en razonamiento, código y matemáticas es muy limitada.
- Longitud de contexto no documentada en esta ficha; conviene consultar la model card del modelo base antes de usarlo en conversaciones largas.
- Idiomas soportados no documentados; no asumir cobertura multilingüe amplia.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Verificar la licencia del modelo base (SmolLM2) antes de cualquier despliegue en producción.
- Artefacto orientado a competición y evaluación; no está pensado como modelo de producción para tareas exigentes.
- Sin garantías de soporte, mantenimiento ni actualizaciones por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-v4r-g-1205-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de origen de la cuantización: https://huggingface.co/artao/c53-3
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
