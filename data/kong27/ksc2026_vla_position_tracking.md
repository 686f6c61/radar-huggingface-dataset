# Kong27/KSC2026_VLA_position_tracking

## Resumen

KSC2026_VLA_position_tracking es una colección de 18 políticas de visión-lenguaje-acción (VLA) afinadas mediante LoRA sobre el checkpoint público de preentrenamiento VLA-JEPA (ginwind/VLA-JEPA). El modelo lo publica el usuario Kong27 como material reproducible del artículo "Object-Position Tracking in a VLA: Effects of LoRA Placement" (KSC 2026), centrado en medir cómo la ubicación de los adaptadores LoRA dentro del transformer afecta al seguimiento de posición de objetos en tareas de manipulación robótica.

No es un modelo de propósito general, sino un conjunto de checkpoints experimentales para el benchmark LIBERO (cuatro suites: libero_object, libero_spatial, libero_goal y libero_10). Se entrenaron seis condiciones distintas (sin LoRA con el modelo de lenguaje congelado, LoRA en las primeras 7 capas, en las 7 intermedias, en las últimas 7, en las 28 capas con rango 2 y en las 28 con rango 16) con tres semillas cada una, más una réplica independiente para una comprobación de ablación.

El interés actual reside en que aísla una decisión de diseño concreta del fine-tuning (dónde colocar el LoRA) sobre una arquitectura VLA basada en VLA-JEPA, con un rango de parámetros entrenables que va de 0 a 6,42 M. El repositorio ocupa 6,0 GB y los pesos se distribuyen en formato "slim": solo se almacenan los tensores que difieren del checkpoint de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en VLA-JEPA; transformer con adaptadores LoRA en las proyecciones de atención (W_Q, W_K, W_V, W_O) |
| Parametros totales | no disponible (el repo de 6,0 GB contiene 18 checkpoints en formato slim; el recuento total del modelo base no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.pt` de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`final_model/pytorch_model.pt`), formato slim con solo los tensores diferenciales respecto a `VLA-JEPA-pretrain.pt` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint público de preentrenamiento VLA-JEPA y se afina con LoRA sobre las matrices de atención W_Q, W_K, W_V y W_O en distintas combinaciones de capas. Se comparan seis condiciones: sin LoRA (modelo de lenguaje congelado, 0 parámetros entrenables), LoRA de rango 16 en las capas 1-7 (1,61 M parámetros), rango 16 en las capas 11-17 (1,61 M), rango 16 en las capas 22-28 (1,61 M), rango 2 en las 28 capas (0,80 M) y rango 16 en las 28 capas (6,42 M).

Cada condición se entrena con tres semillas (42, 43, 44) sobre las cuatro suites de LIBERO, durante 30.000 pasos, con batch size 8, en una única RTX 3090 por ejecución. Existe además `all_r16_s42_replicate`, una segunda ejecución independiente de la configuración all_r16 con la misma semilla 42, destinada a la comprobación de desactivación de LoRA descrita en la sección 4.4 del artículo.

Los pesos se publican en formato slim: `pytorch_model.pt` contiene únicamente el generador de acciones y los tensores LoRA, ya que el resto de pesos son idénticos bit a bit al checkpoint de preentrenamiento. El cargador del repositorio de GitHub expande automáticamente el checkpoint combinándolo con `VLA-JEPA-pretrain.pt`. Cada carpeta incluye `config.yaml`, `dataset_statistics.json`, `final_model/pytorch_model.pt` y `manifest.json` con el sha256.

## Capacidades

- Control robótico de manipulación: generación de acciones a partir de observaciones visuales e instrucciones en lenguaje natural sobre las tareas de LIBERO.
- Seguimiento de posición de objetos: eje central del estudio, que evalúa si la ubicación de LoRA afecta a esta habilidad.
- Fine-tuning parametrizado eficiente: seis configuraciones de LoRA con distinto rango y cobertura de capas, comparables entre sí bajo el mismo protocolo.
- Reproducibilidad experimental: tres semillas por condición y una réplica independiente para ablaciones.
- Evaluación estandarizada: integración con las cuatro suites de LIBERO mediante `scripts/eval/run_eval.sh`.
- Registro de rollouts: conjunto de datos de logs de ejecución publicado por separado para auditoría.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento extendido.

## Casos de uso

- Investigación sobre fine-tuning eficiente en VLA: comparar directamente el efecto de colocar LoRA en capas tempranas, intermedias o tardías manteniendo constante todo lo demás (datos, pasos, semilla, hardware), lo que permite aislar la variable de ubicación.
- Reproducción de resultados académicos: reejecutar las 18 políticas con los comandos del repositorio de GitHub y verificar los números del artículo KSC 2026 con los manifiestos sha256 incluidos.
- Selección de configuración para despliegue con recursos limitados: usar `all_r2_s*` (0,80 M parámetros entrenables) como opción de compromiso cuando el presupuesto de adaptación es reducido, o `all_r16_s*` (6,42 M) cuando se prioriza capacidad.
- Estudio de seguimiento de objetos en manipulación: emplear las políticas sobre libero_object para analizar fallos específicos de localización y tracking, contrastando condiciones con y sin LoRA.
- Ablación de desactivación de adaptadores: utilizar `all_r16_s42_replicate` para comprobar si el rendimiento depende realmente de los pesos LoRA o de otros factores del entrenamiento.
- Base para nuevos experimentos de VLA: partir de cualquiera de los 18 checkpoints como inicialización para tareas de manipulación distintas de LIBERO, aprovechando que el formato slim reduce el almacenamiento necesario.
- Docencia y divulgación: ilustrar con un caso concreto y reproducible cómo decisiones aparentemente menores de fine-tuning afectan al comportamiento de un modelo VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo y a los logs de rollout publicados en el dataset `Kong27/KSC2026_VLA_position_tracking_rollouts`, pero no incluye cifras de éxito por suite ni comparaciones numéricas en el texto proporcionado.

## Requisitos de hardware

- Entrenamiento: una RTX 3090 por ejecución, según la model card (30.000 pasos, batch size 8).
- VRAM de inferencia: no disponible de forma explícita; el repo completo ocupa 6,0 GB, pero corresponde a 18 checkpoints en formato slim, no al modelo expandido en memoria.
- GPU recomendadas: no disponible; por el hardware de entrenamiento declarado, una RTX 3090 es el mínimo razonable documentado.
- Cabe en GPU de consumo: sí, al menos para entrenamiento según la model card (RTX 3090); no se confirma para inferencia con el modelo expandido.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es el script `scripts/eval/run_eval.sh` del repositorio de GitHub, que requiere `VLA_JEPA_PRETRAIN` y `MODELS_DIR` con Qwen3-VL-2B-Instruct y vjepa2-vitl-fpc64-256.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KSC2026_VLA_position_tracking | no disponible (LoRA de 0 a 6,42 M) | no disponible | LIBERO (sin cifras publicadas en la info) | Apache 2.0 | Hugging Face, 18 checkpoints |
| ginwind/VLA-JEPA (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras políticas LIBERO afinadas con LoRA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Alcance restringido: son políticas afinadas exclusivamente para las cuatro suites de LIBERO; no hay evidencia de generalización a otros entornos, robots o tareas.
- Sin datos de rendimiento en la información disponible: no se pueden extraer conclusiones de calidad sin consultar el artículo o los logs de rollout.
- Dependencia del checkpoint de preentrenamiento: los pesos son diferenciales y no funcionan sin `VLA-JEPA-pretrain.pt` de `ginwind/VLA-JEPA`; el cargador del repositorio de GitHub es obligatorio para expandirlos.
- Dependencia de modelos auxiliares: la evaluación requiere Qwen3-VL-2B-Instruct y vjepa2-vitl-fpc64-256 en `MODELS_DIR`.
- Riesgo de alucinación: no evaluado en la información disponible; en un VLA se traduce en acciones incorrectas o inseguras, no en texto inventado.
- Sesgos: no documentados.
- Idiomas: no especificados; las instrucciones de LIBERO están en inglés y no se declara soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los modelos auxiliares pueden tener condiciones propias que deben verificarse por separado.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-11-29; es material de investigación reciente, no un artefacto con validación de producción.
- Reproducibilidad dependiente de semillas: solo tres semillas por condición, insuficiente para estimaciones robustas de varianza en algunos análisis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kong27/KSC2026_VLA_position_tracking
- Dataset de rollouts: https://huggingface.co/datasets/Kong27/KSC2026_VLA_position_tracking_rollouts
- Código, datos e instrucciones: https://github.com/kkyongmn/KSC2026_VLA_position_tracking
- Modelo base: https://huggingface.co/ginwind/VLA-JEPA
