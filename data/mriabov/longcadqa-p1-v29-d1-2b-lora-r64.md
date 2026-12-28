# MRiabov/longcadqa-p1-v29-d1-2b-lora-r64

## Resumen
longcadqa-p1-v29-d1-2b-lora-r64 es un adaptador PEFT LoRA desarrollado por MRiabov sobre el modelo base LiquidAI/d1-2B, afinado para la tarea de preguntas y respuestas sobre el conjunto LongCAD-QA (variante p1 v29, renderizado con longcadqa-decision-v3). Se plantea como modelo de decisión para un benchmark local de QA sobre CAD extenso y busca estudiar el efecto del rango del adaptador (r=64, cuatro veces el r=16 de referencia).

Es relevante porque documenta un resultado negativo: r=64 no supera a r=16 en el mismo split de test (44,67 % frente a 45,38 % de exact match), con una diferencia emparejada de -0,71 puntos (IC 95 % -3,84 a +2,42, McNemar p=0,72). Se publica únicamente para reproducibilidad de la línea experimental, no como modelo recomendado de producción.

El adaptador entrena 61.538.304 parámetros (3,11 % del total del modelo base de 2 B), con un tamaño de repositorio de 0,3 GB y longitud máxima de secuencia de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre Lucy/arquitectura del modelo base LiquidAI/d1-2B (no detallada en la información) |
| Parametros totales | LiquidAI/d1-2B es un modelo de 2 B; el adaptador entrena 61.538.304 (3,11 %) |
| Parametros activos | No es MoE según la información disponible |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other; se rige por la LFM Open License v1.0 del modelo base LiquidAI/d1-2B |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (r=64, alpha=128, dropout 0,05) aplicado sobre la revisión `8d1a2371d74692795ed438fef5c425f2978c80f0` de LiquidAI/d1-2B. Utiliza los mismos módulos objetivo que el experimento con r=16, sin cambios estructurales en el backbone. La arquitectura interna del modelo base no se detalla en la model card.

El entrenamiento se realizó sobre el conjunto LongCAD-QA p1 v29 con 2.353 tareas de entrenamiento, 733 de validación y 703 de test, renderizadas con longcadqa-decision-v3. Hiperparámetros: 2 épocas, batch efectivo 32, tasa de aprendizaje 2e-4 con decaimiento coseno, warmup del 5 %, precisión BF16, longitud máxima 4.096 y semilla 42. La selección de checkpoint se hizo en el paso 148 con 323/733 (44,07 %) en validación. No se informa de RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades
- Generación de salidas de decisión para preguntas sobre CAD extenso (QA) en el formato del benchmark LongCAD-QA.
- Modelo de decisión acotado a la tarea de entrenamiento; no se documentan capacidades generalistas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.
- No se ha validado rendimiento en otros dominios fuera del conjunto LongCAD-QA.

## Casos de uso
- Reproducibilidad experimental: reentrenar y verificar la comparación r=16 frente a r=64 descrita en la model card, con las mismas semillas, hiperparámetros y splits.
- Estudio de ablación de rango LoRA en modelos de 2 B: usar este adaptador como punto medio (r=64) en una curva r=8/16/32/64/128 sobre la tarea LongCAD-QA para analizar rendimiento frente a radio de adaptación.
- Evaluación de benchmarks locales de QA sobre CAD: ejecutar la partición de test de 703 tareas para medir exact match con un pipeline PEFT reproducible.
- Referencia negativa en documentación técnica: citar este modelo en informes de ablación como caso en que duplicar el rango no mejora al r=16 (delta -0,71 puntos, p=0,72).
- Baseline de comparación en investigación en ajuste fino: usar la combinación base LiquidAI/d1-2B + LoRA r=64 como punto contra el que medir nuevos métodos (técnicas de selección de datos, entrenamiento con RLHF/DPO, cuantización del adaptador).
- Experimentos de fusión de adaptadores: al incluir `merge_and_unload()` en el uso, se puede integrar en flujos que mezclan múltiples adaptadores LoRA sobre el mismo modelo base para tareas de decisión con contexto de hasta 4.096 tokens.

Casos de uso como atención al cliente, generación de código o búsqueda de información no son adecuados: el adaptador no está entrenado ni evaluado para esas tareas.

## Benchmarks y rendimiento

| Modelo / adaptador | Test (703 tareas) | Exact match | Notas |
|---|---|---|---|
| r=64 (este adaptador) | 703 | 314/703 = 44,67 % | Checkpoint en paso 148 |
| r=16 (referencia) | 703 | 319/703 = 45,38 % | Delta emparejado -0,71 pts (IC 95 % -3,84 a +2,42; McNemar p=0,72) |
| Validación 1.ª época, r=64 | 733 | 288/733 = 39,29 % | — |
| Validación 1.ª época, r=16 | 733 | 320/733 = 43,66 % | — |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- El adaptador LoRA r=64 pesa aproximadamente 0,3 GB en safetensors; la inferencia requiere cargar completos LiquidAI/d1-2B (2 B) en BF16, lo que equivale a unos 4-5 GB de VRAM solo en pesos, más overhead de activaciones.
- Con cuantización del base no documentada para este adaptador; valores orientativos para un base de 2 B en BF16: 6-10 GB de VRAM según longitud de contexto. No es un dato publicado.
- GPU recomendadas: no disponible en la model card.
- Cabe en GPU de consumo (RTX 3060/4060 de 8 GB o superior) si se cuantiza el base, aunque la combinación de adaptador LoRA y base cuantizado no está documentada ni validada. No hay datos específicos de consumo en GPU de consumo.
- Opciones de despliegue probadas: Transformers + PEFT (ver ejemplo de la model card con `AutoModel.from_pretrained` y `PeftModel.from_pretrained`, luego `merge_and_unload()`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en LongCAD-QA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcadqa-p1-v29-d1-2b-lora-r64 | 2 B base + 61,5 M LoRA | 4.096 | 44,67 % exact match (test, 703) | other (LFM Open License v1.0) | Hugging Face |
| longcadqa-p1-v29-d1-2b-lora-r16 | 2 B base + adaptador r=16 | 4.096 (según referencia) | 45,38 % exact match (test, 703) | other | Hugging Face (repositorio CC0/no verificado en esta búsqueda) |
| LiquidAI/d1-2B base | 2 B | no disponible | no evaluado en la model card | LFM Open License v1.0 | Hugging Face |
| Alternativas generalistas de 2 B (por ejemplo, otras familias de 1-3 B) | 1-3 B | variable | no disponible | variable | no disponible |

No hay comparación con otros benchmarks generalistas ni con modelos similares fuera del mismo experimento.

## Limitaciones y advertencias
- Rendimiento modesto: 44,67 % de exact match en el split de test, lo que deja más de la mitad de las tareas sin resolver correctamente.
- No mejora al adaptador r=16; el r=64 es un experimento de mayor capacidad que no se justifica usar en producción.
- Tarea muy acotada: entrenado solo en LongCAD-QA p1 v29 con el renderer longcadqa-decision-v3; no se garantiza comportamiento fuera de ese dominio ni con otros renderizados.
- Datos de idioma, cuantización y pipeline no disponibles; no se puede asumir soporte multilingüe.
- Licencia "other": el uso comercial está condicionado por la LFM Open License v1.0 del modelo base; revisar sus términos antes de cualquier uso comercial.
- Riesgo de alucinación no evaluado de forma independiente; solo se mide exact match.
- Longitud máxima de entrenamiento de 4.096 tokens: entradas más largas pueden degradar el rendimiento.
- Repositorio con 0 descargas y publicado para reproducibilidad; soporte y mantenimiento no garantizados.
- Sesgos no documentados en la información disponible.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/MRiabov/longcadqa-p1-v29-d1-2b-lora-r64
- Modelo base LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
- Revisión base utilizada: `8d1a2371d74692795ed438fef5c425f2978c80f0` (en https://huggingface.co/LiquidAI/d1-2B)
- PEFT (librería): https://github.com/huggingface/peft
