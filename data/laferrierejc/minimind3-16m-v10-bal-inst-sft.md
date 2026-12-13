# LaferriereJC/minimind3-16m-v10-bal-inst-sft

## Resumen

MiniMind-3 16M v10 Balanced Instruction es un modelo de lenguaje causal de tipo transformer, con 16.963.200 parámetros, desarrollado por el usuario LaferriereJC a partir del checkpoint preentrenado `minimind3-16m-v10-cpt`. Se trata de un ajuste fino supervisado (SFT) de una sola época sobre un conjunto de 1.688 filas de instrucciones balanceadas al 50/50, con el objetivo de dotar al modelo base de comportamiento conversacional básico y seguimiento de formato.

El modelo pertenece a la familia MiniMind, una línea de modelos de escala muy reducida pensada para experimentación, docencia y pruebas de pipelines de entrenamiento, no para uso en producción. Con 16 millones de parámetros y una arquitectura `minimind_v2` con código personalizado, su relevancia es fundamentalmente metodológica: permite reproducir ciclos completos de preentrenamiento y SFT en hardware de consumo.

La model card reporta métricas internas de evaluación con resultados mixtos: una precisión perfecta en sondas de formato (`probe_5fold_acc=1.0000`) pero un rendimiento nulo en IFEval generativo (`0/200`), lo que indica que el modelo aprende a estructurar respuestas pero no a seguirlas semánticamente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`minimind_v2`, código personalizado) |
| Parametros totales | 16.963.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 16,9 millones de parámetros etiquetado como `minimind_v2` y `minimind3`, con código personalizado (`custom_code`), lo que implica que la carga requiere `trust_remote_code=True` y depende de la implementación específica del autor. No se dispone de información sobre el número de capas, dimensiones ocultas, cabezas de atención ni longitud de contexto en la documentación proporcionada.

El entrenamiento consistió en un ajuste fino supervisado de una sola época sobre 1.688 filas de instrucciones con proporción balanceada 50/50, partiendo del checkpoint `minimind3-16m-v10-cpt`. No se documenta el uso de RLHF, DPO ni decodificación especulativa. La model card reporta métricas de evaluación sobre sondas de formato y sensibilidad a mayúsculas/minúsculas, así como un IFEval generativo con resultado nulo.

## Capacidades

- Generación de texto causal básica a nivel de token, limitada por el tamaño del modelo.
- Seguimiento de formato estructurado: la sonda de formato reporta `probe_5fold_acc=1.0000 ± 0.0000` sobre 85 ejemplos, lo que sugiere que el modelo reproduce plantillas de respuesta.
- Sensibilidad a mayúsculas/minúsculas limitada: la sonda `case` reporta `median_centred_bal=0.5492` sobre 51 ejemplos, cerca del azar.
- Seguimiento de instrucciones generativo: nulo según IFEval (`0/200` en el slice de instrucciones balanceadas y `0/29` en el holdout de identificadores).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Docencia de pipelines de SFT: el modelo sirve como ejemplo mínimo reproducible para enseñar el ciclo completo de ajuste fino supervisado, desde la carga del checkpoint hasta la evaluación con sondas de formato.
- Pruebas de infraestructura de entrenamiento: con 16,9 M de parámetros cabe en cualquier GPU de consumo, por lo que es útil para validar scripts de entrenamiento, logging y checkpoints antes de escalar a modelos mayores.
- Validación de harness de evaluación: las métricas de sondas de formato y el IFEval nulo permiten comprobar que un pipeline de evaluación detecta correctamente fallos de seguimiento de instrucciones.
- Experimentos de alineación a pequeña escala: permite estudiar cómo el balanceo 50/50 del dataset de SFT afecta a sesgos de formato frente a contenido.
- Generación de plantillas de respuesta: dado su rendimiento en la sonda de formato, puede emplearse en tareas donde solo se requiere producir una estructura fija de respuesta, no contenido correcto.
- Reproducción de investigaciones sobre modelos pequeños: sirve como baseline para comparar técnicas de SFT, currículos de datos o regularización en el régimen de decenas de millones de parámetros.

## Benchmarks y rendimiento

| Benchmark | Resultado | Conjunto |
|---|---|---|
| Sonda de formato (`median_centred_bal`) | 0,9415 | `balanced_inst_slice` (n=85) |
| Sonda de formato (`probe_5fold_acc`) | 1,0000 ± 0,0000 | `balanced_inst_slice` (n=85) |
| Sonda de caso (`median_centred_bal`) | 0,5492 | `balanced_inst_slice` (n=51) |
| IFEval generativo | 0/200 | `balanced_inst_slice` |
| IFEval generativo | 0/29 | `id_holdout` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (16,9 M de parámetros ocupan unos 68 MB en pesos), más el overhead del runtime y del código personalizado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100, H100 ni RTX 4090.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, RTX 3050, RTX 4060 o superiores; también en CPU.
- Opciones de despliegue: al no haber pesos GGUF publicados, la vía natural es `transformers` con `trust_remote_code=True`; llama.cpp, Ollama, vLLM y TGI requerirían conversión previa y no están documentados para esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMind-3 16M v10 Balanced Instruction | 16,9 M | No disponible | Apache 2.0 | Hugging Face |
| MiniMind-3 16M v10 CPT (checkpoint base) | 16,9 M | No disponible | Apache 2.0 | Hugging Face |
| TinyLlama 1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparativa con TinyLlama y SmolLM es orientativa por escala: ambos superan en uno o dos órdenes de magnitud el tamaño de este modelo y disponen de contexto documentado y pesos GGUF, mientras que el modelo evaluado carece de esos datos. No se dispone de benchmarks comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento nulo en seguimiento de instrucciones generativo (IFEval 0/200 y 0/29): el modelo no sigue instrucciones semánticas, solo reproduce formato.
- Sensibilidad a mayúsculas/minúsculas cercana al azar (0,5492), lo que limita su uso en tareas que dependan de distinciones de caso.
- Sesgos conocidos: no documentados, pero el dataset de SFT es pequeño (1.688 filas) y no se describe su procedencia ni su filtrado.
- Riesgo de alucinación: alto por escala y por ausencia de evaluación factual; no debe usarse para generar información verificable.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True` y el código personalizado debe auditarse antes de desplegarlo.
- Caveat para producción: no es apto para producción; su valor es experimental y docente.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere que los pesos podrían no estar completamente subidos o que el modelo no ha sido validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/LaferriereJC/minimind3-16m-v10-bal-inst-sft
- Checkpoint base: https://huggingface.co/LaferriereJC/minimind3-16m-v10-cpt
