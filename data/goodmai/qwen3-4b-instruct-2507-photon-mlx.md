# goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX

## Resumen

goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX es un modelo derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario goodmai en Hugging Face. Se trata de un modelo de arquitectura PHOTON (jerárquica) obtenido mediante un proceso de "upcycling" y destilación KL a partir del modelo base Qwen3-4B-Instruct-2507. El modelo está empaquetado en formato MLX, orientado a ejecución en hardware de Apple (Apple Silicon).

El modelo cuenta con 4.230.063.616 parámetros según los metadatos del Hub y un tamaño de repositorio de 685,3 GB, lo que sugiere la presencia de múltiples artefactos o checkpoints en el repositorio. La arquitectura declarada incluye 18 capas (36 bloques totales con reparto 1:1), chunk_factors=[2], conditioning_lengths=[2], qk_norm activado y modo de decodificación `rec_gen`.

Es relevante porque representa un experimento de destilación y reestructuración de un modelo instructivo de 4B parámetros hacia una arquitectura jerárquica PHOTON ejecutable en MLX. La información pública disponible es muy limitada: no se especifican licencia, idiomas soportados ni pipeline, y las métricas publicadas son de validación interna (KL, cross-entropy, perplejidad) en lugar de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHOTON jerárquica (levels=1, num_layers=18, 36 bloques totales, reparto 1:1, chunk_factors=[2], conditioning_lengths=[2], qk_norm=True, decoding_mode=rec_gen) |
| Parametros totales | 4.230.063.616 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura PHOTON de tipo jerárquico con un solo nivel (`levels=1`), 18 capas que se dividen en 36 bloques con un reparto 1:1, factores de chunk de 2 y longitudes de condicionamiento de 2. Incorpora normalización QK (`qk_norm=True`) y un modo de decodificación denominado `rec_gen`. El modelo se obtuvo mediante "upcycling" y destilación KL a partir del modelo profesor Qwen/Qwen3-4B-Instruct-2507.

Las métricas de entrenamiento publicadas en la model card muestran una evolución desde el checkpoint inicial hasta el mejor checkpoint final. El suelo del profesor (teacher floor, val=64) se sitúa en `teacher_val_ce=2.3698` y `teacher_val_ppl=10.69`. En validación, el modelo pasa de `val_kl=0.7423`, `val_ce=2.5967`, `val_ppl=13.42` al inicio, a `val_kl=0.7357`, `val_ce=2.5931`, `val_ppl=13.37` en el mejor checkpoint. Las sondas autorregresivas y de barrido de fase muestran `passkey=0.00` tanto al inicio como al final, `probes=0.30` constante, `distinct_4` que sube de 0,807 a 0,947, `repeat_3gram` que baja de 0,359 a 0,164 y `eos_rate` que pasa de 0,00 a 0,25. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en modo `rec_gen`.
- Destilado del modelo instructivo Qwen3-4B-Instruct-2507, por lo que hereda parcialmente sus capacidades de instrucción, aunque no se documentan evaluaciones específicas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Experimentación en arquitecturas jerárquicas PHOTON: el modelo sirve como referencia reproducible para investigar el upcycling y la destilación KL de modelos instructivos de 4B hacia arquitecturas PHOTON, gracias a las métricas de validación publicadas (KL, CE, perplejidad, sondas).
- Ejecución local en Apple Silicon con MLX: al estar empaquetado en formato MLX y safetensors, puede cargarse en entornos MLX para pruebas de inferencia en hardware de Apple, siempre que se verifique el tamaño real de los pesos.
- Evaluación de destilación: las sondas autorregresivas (`passkey`, `probes`, `distinct_4`, `repeat_3gram`, `eos_rate`) permiten comparar el comportamiento del estudiante frente al profesor Qwen3-4B-Instruct-2507 en tareas de repetición y diversidad.
- Estudio de la decodificación `rec_gen`: el modo de decodificación declarado permite analizar el impacto de esta variante en la generación frente a decodificación estándar.
- Base para fine-tuning posterior: al derivar de un modelo instructivo, puede servir como punto de partida para ajustes específicos, aunque la falta de licencia documentada obliga a verificar los términos antes de cualquier uso.
- Investigación sobre colapso de repetición: la reducción de `repeat_3gram` de 0,359 a 0,164 y el aumento de `distinct_4` de 0,807 a 0,947 lo convierten en un caso de estudio sobre diversidad de generación tras destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas internas de validación y sondas:

| Metrica | Inicio | Mejor checkpoint | Profesor (val=64) |
|---|---|---|---|
| val_kl | 0,7423 | 0,7357 | no disponible |
| val_rev_kl | 1,2306 | 1,2084 | no disponible |
| val_ce | 2,5967 | 2,5931 | 2,3698 |
| val_ppl | 13,42 | 13,37 | 10,69 |
| ce_b | 2,6053 | 2,6025 | no disponible |
| ce_i | 2,5883 | 2,5838 | no disponible |
| t1_b | 0,645 | 0,648 | no disponible |
| t1_i | 0,627 | 0,629 | no disponible |
| t5_b | 0,897 | 0,899 | no disponible |
| t5_i | 0,889 | 0,889 | no disponible |
| gain | +9,3259 | +9,3287 | no disponible |
| passkey | 0,00 | 0,00 | no disponible |
| probes | 0,30 | 0,30 | no disponible |
| distinct_4 | 0,807 | 0,947 | no disponible |
| repeat_3gram | 0,359 | 0,164 | no disponible |
| eos_rate | 0,00 | 0,25 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.230.063.616 parámetros, una estimación orientativa en precisión completa (fp16/bf16) rondaría los 8,5 GB de pesos, y en cuantización de 4 bits aproximadamente 2,1-2,5 GB, pero estos cálculos son estimaciones y no datos publicados por el autor.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (chips M1/M2/M3/M4), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio declara un tamaño de 685,3 GB, lo que impide asumir que el conjunto completo quepa en una GPU de consumo.
- Opciones de despliegue: MLX (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX | 4.230.063.616 | no disponible | no disponible | safetensors / MLX | Hugging Face (576 descargas, 1 like) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (referenciado como base_model) |
| Alternativas PHOTON-MLX de goodmai | no disponible | no disponible | no disponible | MLX | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría; la única referencia sólida es el modelo base Qwen/Qwen3-4B-Instruct-2507, del que este modelo es destilado.

## Limitaciones y advertencias

- La licencia no está documentada en la información disponible; antes de cualquier uso comercial es imprescindible verificar los términos del modelo base Qwen/Qwen3-4B-Instruct-2507 y del repositorio derivado.
- No se especifican idiomas soportados; no puede asumirse cobertura multilingüe.
- La longitud de contexto no está documentada.
- Las métricas publicadas son de validación interna (KL, CE, perplejidad, sondas) y no benchmarks estándar, por lo que no permiten comparar directamente con otros modelos en tareas reales.
- `passkey=0.00` en todos los checkpoints indica un fallo en la sonda de recuperación de clave, lo que sugiere debilidades en tareas de recuperación de información en contexto.
- `eos_rate=0.25` en el mejor checkpoint indica que solo una fracción de las generaciones termina con token EOS, con riesgo de generaciones truncadas o excesivamente largas.
- El tamaño del repositorio (685,3 GB) es desproporcionado respecto a los 4.230.063.616 parámetros, lo que apunta a múltiples artefactos o checkpoints; debe revisarse el contenido antes de descargar.
- Riesgo de alucinación y sesgos: no evaluado ni documentado por el autor.
- Uso en producción: no recomendado sin validación adicional, dado que no hay benchmarks estándar, licencia documentada ni información sobre cuantización y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
