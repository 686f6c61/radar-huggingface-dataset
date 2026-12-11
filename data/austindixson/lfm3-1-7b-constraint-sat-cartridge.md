# austindixson/lfm3-1.7b-constraint-sat-cartridge

## Resumen

El LFM3-1.7B Constraint Satisfaction Skill Cartridge es un ajuste fino por eliminación selectiva de pesos (deletion tuning) sobre el modelo base LiquidAI/LFM3-1.7B, publicado por el usuario austindixson. No se trata de un modelo nuevo entrenado desde cero, sino de una máscara dispersa aplicada sobre las 24 capas `feed_forward.w1` del transformer original, que elimina 1.507.969 de 377.487.360 parámetros (un 0,3995 % del total). El objetivo es especializar al modelo en una tarea muy concreta: validación de restricciones múltiples y devolución del identificador exacto de la restricción violada en formato JSON estructurado.

La relevancia del artefacto es metodológica más que de producto. Frente a un ajuste con LoRA de rango 8 sobre las mismas capas, la máscara de deletion tuning iguala o supera el rendimiento (91,0 % frente a 87,5 % de exact match en el conjunto de test retenido de 200 ejemplos) con un coste de almacenamiento de solo 3,11 MB comprimidos y sin modificar los pesos originales más allá de la eliminación. El modelo base conserva su licencia LFM Open License v1.0, y el cartucho se distribuye en formato MLX con safetensors.

El modelo está pensado para entornos Apple Silicon (la librería declarada es `mlx`), y su caso de uso natural es el de un "skill cartridge" intercambiable: un módulo ligero que se acopla al modelo base para dotarlo de una habilidad muy específica sin reentrenar ni duplicar los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B) con máscara dispersa de deletion tuning sobre las 24 capas `feed_forward.w1` |
| Parametros totales | 377.487.360 en el modelo base; 1.507.969 eliminados por la máscara (0,3995 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye como máscara dispersa en `packbits_zstd`, no como pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm-open-license-v1.0`) |
| Formato de pesos | safetensors + máscara dispersa comprimida con `packbits_zstd` (3,11 MB); librería MLX |

## Arquitectura y entrenamiento

El cartucho no introduce una arquitectura nueva: hereda la del modelo base LFM3-1.7B de LiquidAI y aplica sobre él una máscara de eliminación estructurada. La intervención se limita a las 24 capas `feed_forward.w1` (las proyecciones de la primera capa del bloque feed-forward), donde se eliminan 1.507.969 pesos. La máscara se serializa con codificación `packbits_zstd`, lo que reduce el artefacto a 3,11 MB. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si hubo RLHF o DPO.

El procedimiento de entrenamiento es el "deletion tuning": en lugar de añadir parámetros (como LoRA) o reentrenar, se seleccionan y eliminan pesos del modelo base guiados por la tarea objetivo. La model card compara esta estrategia con dos baselines de control a la misma dispersión: eliminación aleatoria y poda por magnitud, y con un LoRA de rango 8 sobre las mismas capas. Los resultados (ver sección de benchmarks) muestran que la máscara guiada por la tarea supera claramente a los controles aleatorios y por magnitud, y supera ligeramente al LoRA en exact match, lo que sugiere que la señal de deletion tuning captura estructura relevante para la tarea y no es un simple efecto de regularización.

## Capacidades

- Validación de restricciones múltiples: dado un conjunto de restricciones etiquetadas (C1, C2, ...), el modelo devuelve `{"valid": bool, "violated": ["C1", ...]}` identificando exactamente qué restricciones se incumplen.
- Generación de JSON estructurado: la model card reporta un 100 % de JSON válido en el conjunto de test con `max_tokens=25.000` y decodificación greedy.
- Generalización a dominios de política no vistos: el cartucho se evalúa en 4 dominios de política estrictamente no vistos durante el ajuste, con un 88 % de exact match (53/60), frente al 48 % del modelo base.
- Razonamiento de múltiples pasos sobre restricciones: la tarea requiere comprobar varias condiciones simultáneamente y aislar la que falla.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Validación de políticas de acción estructuradas: el modelo comprueba si una acción propuesta (por ejemplo, una llamada a una API o una transición de estado) cumple un conjunto de restricciones de política y devuelve el ID de la restricción violada, lo que permite a un orquestador rechazar o corregir la acción de forma programática.
- Verificación de salidas en pipelines de generación: se puede usar como "juez" ligero que valida que una respuesta generada por otro modelo cumple restricciones de formato, longitud o contenido antes de publicarla, gracias a su salida JSON estricta.
- Cumplimiento de instrucciones tipo IFEval: el cartucho se evalúa sobre el dataset público `argilla/ifeval-like-data`, por lo que encaja en sistemas que necesitan comprobar si una respuesta respeta instrucciones verificables (por ejemplo, "responde en menos de 100 palabras" o "incluye una palabra clave").
- Enrutamiento y guardarraíles en agentes: integrado como paso de verificación previo a la ejecución de una acción, identifica qué restricción bloquea la operación y permite generar un mensaje de error específico en lugar de uno genérico.
- Filtrado de datos sintéticos: en la generación de datasets, el modelo puede descartar automáticamente ejemplos que incumplen el esquema de restricciones definido, reduciendo la revisión manual.
- Despliegue en Apple Silicon con MLX: al distribuirse como máscara de 3,11 MB sobre el modelo base, permite añadir la habilidad de validación de restricciones en un Mac sin duplicar el modelo completo ni depender de GPUs dedicadas.
- Investigación en edición de modelos: sirve como referencia reproducible para comparar deletion tuning frente a LoRA y poda por magnitud en tareas de verificación estructurada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test retenido (n=200, decodificación greedy, `max_tokens=25.000`, 100 % de JSON válido):

| Arm | Exact match | Violation F1 | McNemar vs base (b/c/p) | Tokens/solved | Seg/solved |
|---|---:|---:|---|---:|---:|
| Base (sin tocar, 1 loop) | 96/200 (48,0 %) | 0,723 | — | 810,7 | 9,82 s |
| Solo prompt | 82/200 (41,0 %) | 0,690 | b=14, c=28, p=0,0436 | 963,7 | 11,26 s |
| Eliminación aleatoria (misma dispersión) | 99/200 (49,5 %) | 0,735 | b=7, c=4, p=0,549 | 462,7 | 5,51 s |
| Poda por magnitud (misma dispersión) | 98/200 (49,0 %) | 0,735 | b=2, c=0, p=0,500 | 505,0 | 5,95 s |
| **DT Cartridge (seed 0)** | **182/200 (91,0 %)** | **0,943** | **b=92, c=6, p=7,10e-21** | **15,6** | **0,29 s** |
| DT Cartridge (seed 1) | 174/200 (87,0 %) | 0,919 | b=86, c=8, p=1,24e-17 | 16,4 | 0,30 s |
| LoRA r=8 (mismas capas) | 175/200 (87,5 %) | 0,938 | b=84, c=5, p=1,42e-19 | 16,4 | 0,30 s |

Desglose por subconjunto:

| Subconjunto | Base | DT Cartridge |
|---|---:|---:|
| IFEval público (HF) | 36/80 (45 %) | 71/80 (89 %) |
| Política conocida | 31/60 (52 %) | 58/60 (97 %) |
| Dominios de política estrictamente no vistos | 29/60 (48 %) | 53/60 (88 %) |

Coste en capacidad general: WikiText-2 (32×512) KL = 0,02241 nats/token; perplejidad 31,574 → 31,502 (ratio 0,9977).

## Requisitos de hardware

- El artefacto es una máscara dispersa de 3,11 MB que se aplica sobre el modelo base LFM3-1.7B; los requisitos de memoria son los del modelo base más la máscara.
- VRAM estimada para inferencia: no disponible en la información proporcionada (depende de la cuantización elegida para el modelo base de 1,7 B).
- GPU recomendadas: no disponible. La librería declarada es MLX, orientada a Apple Silicon (chips M-series), no a GPUs NVIDIA.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 1,7 B del modelo base, pero no se aportan cifras concretas de VRAM ni de qué modelos de GPU lo soportan.
- Opciones de despliegue: MLX (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el modelo reporta 0,29 s por ejemplo resuelto y 15,6 tokens por ejemplo resuelto con el cartucho, frente a 9,82 s y 810,7 tokens del modelo base, en el hardware de evaluación del autor (no especificado).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (cartuchos de deletion tuning para validación de restricciones). La comparación más directa que aporta la model card es interna, frente a las alternativas de ajuste sobre el mismo modelo base:

| Alternativa | Exact match | Violation F1 | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| DT Cartridge (este modelo) | 91,0 % | 0,943 | LFM Open License v1.0 | Hugging Face (0 descargas) |
| LoRA r=8 sobre las mismas capas | 87,5 % | 0,938 | depende del autor | no disponible como artefacto público |
| Poda por magnitud (misma dispersión) | 49,0 % | 0,735 | — | no disponible |
| Eliminación aleatoria (misma dispersión) | 49,5 % | 0,735 | — | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: el cartucho está ajustado para una única tarea (validación de restricciones con salida JSON `{"valid": bool, "violated": [...]}`); no se documentan capacidades generales de conversación, código o matemáticas más allá de las del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado específicamente; la model card solo reporta la tasa de JSON válido (100 %) y el exact match, no la fiabilidad semántica de las restricciones identificadas en casos ambiguos.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: se hereda la LFM Open License v1.0 del modelo base; es una licencia "other" que conviene revisar antes de uso comercial, ya que puede imponer condiciones adicionales a las de una licencia permisiva estándar.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día (2026-12-11), sin pipeline declarado; no hay evidencia de uso en producción ni de mantenimiento.
- Dependencia de MLX: el formato y la librería están orientados a Apple Silicon, lo que limita el despliegue en infraestructura NVIDIA o en servidores x86 convencionales sin conversión adicional.
- El tamaño del repo figura como 0.0 GB, lo que puede indicar que los pesos del modelo base no se incluyen y deben descargarse por separado; conviene verificar la integridad del artefacto antes de usarlo.
- Los resultados provienen de un único conjunto de test de 200 ejemplos y de dos semillas; la varianza entre semillas (91,0 % frente a 87,0 %) sugiere que el rendimiento real puede oscilar varios puntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/austindixson/lfm3-1.7b-constraint-sat-cartridge
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de evaluación IFEval-like: https://huggingface.co/datasets/argilla/ifeval-like-data
