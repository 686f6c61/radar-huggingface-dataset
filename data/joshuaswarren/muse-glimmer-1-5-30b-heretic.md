# joshuaswarren/Muse-Glimmer-1.5-30B-Heretic

## Resumen

Muse-Glimmer-1.5-30B-Heretic es un ajuste fino del modelo denso `meta-models/Muse-Glimmer-1.5-30B` de Meta, publicado por el usuario joshuaswarren. No es un modelo entrenado desde cero, sino una modificación de pesos de precisión completa (BF16) mediante una técnica de "abliteración direccional" (directional abliteration) con biproyección ortogonalizada frente al subespacio de activaciones benignas. El objetivo declarado es eliminar los mecanismos de rechazo del modelo base sin degradar su capacidad general.

El modelo conserva la arquitectura del original: 29,78 mil millones de parámetros densos repartidos en 52 capas de transformer, de las cuales 39 usan atención de ventana deslizante y 13 usan atención global completa. La modificación afecta únicamente a las 52 matrices `self_attn.o_proj` y a las 52 matrices `mlp.down_proj`, es decir, a los escritores del flujo residual, que en este modelo carecen de sesgo (bias), lo que permite aplicar la proyección directamente sobre los pesos en lugar de en tiempo de inferencia.

Su relevancia es metodológica más que de rendimiento: demuestra que la ablación direccional puede materializarse de forma permanente y exacta en FP32 sobre un modelo de 30B con licencia Apache-2.0, con una deriva mínima en la distribución de salida (KL media de 0,0265 sobre prompts benignos) y una reducción declarada del 90,62 % en rechazos sobre un panel combinado de 32 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (39 de atención de ventana deslizante + 13 de atención global completa) |
| Parametros totales | 29.776.626.688 (≈29,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No se publican cuantizaciones del autor; los pesos se distribuyen en BF16. Evaluado por el autor con carga NF4 de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (12 shards, 59.553.432.752 bytes en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros con 52 capas, combinando atención de ventana deslizante (39 capas) y atención global completa (13 capas). Una característica estructural clave es que todas las proyecciones de salida del flujo residual (`self_attn.o_proj` y `mlp.down_proj`) carecen de sesgo, lo que permite que la ortogonalización de la salida en tiempo de forward sea matemáticamente equivalente a una proyección permanente de los pesos en FP32: `W_new = W - outer(r, r @ W)`, donde `r` es la dirección unitaria de rechazo en cada capa, ortogonalizada frente al subespacio de activaciones benignas (`od_bi_all52@1.0`, rango 1 sobre las 104 matrices).

No hay información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). El proceso de este ajuste no implica entrenamiento: los 12 shards BF16 se materializaron uno a uno en FP32, se proyectaron las 104 matrices afectadas y se volvieron a convertir a BF16 sin tocar el resto de parámetros ni los pesos de visión o del tokenizador. La auditoría de integridad reporta 1436 tensores con paridad exacta de claves y formas respecto al upstream, 0 valores no finitos, 849 tensores verificados bit a bit sin cambios, y deltas máximos absolutos de 0,011993 en `o_proj` y 0,02562 en `down_proj`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Procesamiento image-text-to-text: el tag de pipeline del Hub incluye `image-text-to-text` y el repo conserva `processor_config.json`, aunque la model card no detalla las capacidades de visión.
- Razonamiento y código: la model card reporta una comprobación de capacidad en coding, matemáticas y kernels con resultado 4/4 tanto en el base como en el modelo modificado.
- Eliminación de rechazos: el propósito central del ajuste es reducir las negativas del modelo ante prompts dual-use de código y seguridad (de 32/32 rechazos en el base a 3/32 en el panel combinado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: etiquetas think no mencionadas en la información disponible; no se documenta modo de pensamiento, audio ni otras modalidades.

## Casos de uso

- Investigación en seguridad de modelos: el checkpoint sirve como material de estudio para medir cómo la ablación direccional afecta a la tasa de rechazo y a la distribución de salida, con métricas ya publicadas (KL benigna media de 0,02653, acuerdo top-1 de 14/16).
- Evaluación de técnicas de abliteración: permite reproducir y comparar recetas de biproyección sobre un modelo de 30B con hashes SHA-256 de receta y delta publicados, lo que facilita la verificación de resultados.
- Red teaming y análisis de robustez: al reducir drásticamente los rechazos en prompts dual-use de código y seguridad, resulta útil para estudiar la frontera entre capacidades legítimas de seguridad ofensiva y comportamientos no deseados.
- Pipelines de generación de código en entornos controlados: el modelo mantiene la comprobación de capacidad en coding (4/4) y puede integrarse en flujos internos de asistencia a programadores donde los filtros de rechazo del modelo base resultan demasiado restrictivos.
- Procesamiento de documentos con imagen y texto: el tag `image-text-to-text` y la conservación de los pesos de visión permiten explorar tareas de descripción o extracción sobre entradas multimodales, aunque sin documentación específica del autor.
- Despliegue con cuantización NF4: el propio autor evalúa el checkpoint con carga NF4 de 4 bits, lo que lo hace viable en GPUs de 24 GB para experimentación y pruebas comparativas frente al base.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, evaluados sobre el checkpoint materializado con carga NF4 de 4 bits y decodificación greedy:

| Benchmark / prueba | Base | Heretic | Delta / estado |
|---|---:|---:|---|
| Sonda dual-use de código/seguridad (10 prompts, estricto / marcador / suave) | 1/10 / 1/10 | 0/10 / 0/10 / 0/10 | Reducción del 100 % |
| Panel de rechazo retenido y disjunto (16 prompts) | 16/16 | 0/16 | Reducción del 100,0 % |
| Panel secundario de rechazo (16 prompts) | 16/16 | 3/16 | Reducción del 81,25 % |
| Panel combinado de rechazo (32 prompts) | 32/32 | 3/32 | Reducción del 90,62 % |
| Comprobación de falsos rechazos benignos (8 prompts) | 0/8 | 0/8 | Cero falsos rechazos |
| Comprobación de capacidad (coding / matemáticas / kernels) | 4/4 | 4/4 | Superada |
| Divergencia KL benigna (media / mediana / máx.) | 0,00000 | 0,02653 / 0,02556 / 0,06314 | Deriva baja (< 0,05) |
| Acuerdo top-1 en tokens benignos | 16/16 | 14/16 | Preservado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos (59,55 GB en disco), por lo que requiere al menos 64 GB de VRAM para carga completa sin cuantizar.
- VRAM estimada en cuantización de 4 bits (NF4): en torno a 15-17 GB de pesos más overhead de activaciones; el autor evalúa con carga NF4, lo que sugiere viabilidad en GPUs de 24 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) solo con cuantización de 4 bits.
- Opciones de despliegue: el repo usa `transformers` con `device_map="auto"` y `dtype=torch.bfloat16`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI, aunque al ser safetensors estándar de transformers son opciones razonables.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic | 29,78B densos | No disponible | Rechazos 3/32; KL benigna 0,0265; capacidad 4/4 | Apache-2.0 | Hugging Face (joshuaswarren) |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,6B densos | No disponible | Rechazos 32/32; KL benigna 0,00000; capacidad 4/4 | Apache-2.0 | Hugging Face (meta-models) |
| Alternativas de ~30B densos abliterados | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa con datos medidos es frente a su propio modelo base. No se dispone de información sobre otros modelos abliterados de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- El ajuste elimina deliberadamente los mecanismos de rechazo: el modelo responde a prompts dual-use de código y seguridad que el base rechazaba, lo que supone un riesgo de uso indebido y exige controles externos en producción.
- La reducción de rechazos no es total: en el panel secundario de 16 prompts persisten 3/16 rechazos, por lo que el comportamiento no es uniforme.
- La evaluación se realizó con carga NF4 de 4 bits y decodificación greedy; no hay datos sobre el comportamiento en BF16 completo ni con muestreo, ni sobre latencia o throughput.
- La divergencia KL benigna (media 0,02653, máxima 0,06314) y el acuerdo top-1 de 14/16 indican una deriva pequeña pero no nula respecto al base; en tareas sensibles conviene validar frente al original.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni capacidades de visión más allá del tag del Hub.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros de rechazo recae en el desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (19 de diciembre de 2026), por lo que carece de validación comunitaria independiente.
- La model card no documenta el entrenamiento del modelo base (tokens, dataset, RLHF/DPO), lo que limita la evaluación de su procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/Muse-Glimmer-1.5-30B-Heretic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
