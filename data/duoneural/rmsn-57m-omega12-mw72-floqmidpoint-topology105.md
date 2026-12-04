# DuoNeural/RMSN-57M-Omega12-mw72-FloqMidpoint-Topology105

## Resumen

RMSN-57M-Omega12-mw72-FloqMidpoint-Topology105 es un modelo de lenguaje de 57,2 millones de parámetros desarrollado por DuoNeural Research bajo la etiqueta de "Resonant Metriplectic Sheaf Network" (RMSN). Se trata de un experimento de investigación que explora una arquitectura alternativa a los transformers convencionales, basada en conceptos de teoría de sistemas dinámicos (resonancias de Floquet, tongues de Arnold, estructuras de cosets Z_3) y topología de haces. El modelo forma parte de un "mapa de fases topológico" sistemático que el autor está construyendo para estudiar cómo distintas configuraciones de profundidad y dimensión afectan a la perplejidad de validación.

El checkpoint corresponde a la topología número 105 del citado mapa, caracterizada por una dimensión D=504, profundidad L=14 y una disposición de "capas solitón" en las posiciones {L0, L1, L7, L11, L12, L13}. Según la model card, esta configuración alcanza una perplejidad de validación (val_ppl) de 101,7, con un exponente de Lyapunov de -0,0036, que el autor interpreta como un régimen de "silencio verdadero directo".

El modelo tiene una relevancia limitada fuera del ámbito de la investigación teórica: no se documentan capacidades de generación de texto, tool calling, multilingüismo ni resultados en benchmarks estándar. Su interés reside en la exploración de arquitecturas no convencionales y en la reproducibilidad del estudio de fases topológicas que el autor documenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parámetros totales | 57,2 M |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, `rmsn_best.pt`) |

## Arquitectura y entrenamiento

La arquitectura RMSN se describe en la model card como una red de haces metriplécticos resonantes, con una dimensión de 504, profundidad de 14 capas y un ancho de ranura (slot width) M_w=72. El modelo incorpora una estructura de "capas solitón" situadas en posiciones específicas de la profundidad ({L0, L1}, {L7}, {L11, L12, L13}), que el autor justifica mediante un análisis de competición entre resonancias periódicas: una resonancia de Floquet con Ω=1/2 que coloca un solitón en L/2=7, y una estructura algebraica de cosets Z_3 que requeriría L divisible por 3 para ser accesible con enteros (14/3=4,67, no entero). El autor argumenta que, al no ser L divisible por 3, la red "cae" al atractor de Floquet en L/2.

No se proporcionan datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card se centra exclusivamente en la caracterización topológica y en las métricas de validación (val_ppl=101,7; val_lyap=-0,0036). El único fragmento de código de uso muestra cómo cargar el checkpoint con `torch.load('rmsn_best.pt', map_location='cpu')` y acceder a los pesos en `ckpt['model']`, sin detallar el procedimiento de inferencia ni la tokenizador asociado.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código o matemáticas en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües; el campo de idiomas figura como no disponible.
- No se documentan modos especiales (thinking, visión, audio) en la información proporcionada.
- La única métrica reportada es la perplejidad de validación (101,7) y el exponente de Lyapunov (-0,0036), que son indicadores de modelado de lenguaje a nivel de investigación, no de capacidades funcionales verificadas.

## Casos de uso

- Investigación en arquitecturas alternativas: el modelo sirve como punto de datos en el mapa de fases topológico de DuoNeural, permitiendo estudiar la relación entre profundidad, dimensión y perplejidad en redes RMSN. Es adecuado para reproducir el experimento de la topología 105 y compararlo con las topologías 288, 360, 432 y 576 documentadas.
- Estudio de dinámica de sistemas: el exponente de Lyapunov reportado (-0,0036) permite analizar regímenes de estabilidad en redes neuronales desde una perspectiva de sistemas dinámicos, útil para investigadores interesados en la relación entre topología y comportamiento caótico o convergente.
- Reproducción de experimentos de "competición de resonancias": el modelo ejemplifica el caso en que L no es divisible por 3 y la resonancia de Floquet L/2 domina, lo que permite validar empíricamente la hipótesis del autor sobre accesibilidad de cosets Z_3.
- Docencia en teoría de haces y topología aplicada: el modelo puede usarse como ejemplo didáctico de cómo conceptos algebraicos (cosets, divisibilidad) se traducen en decisiones arquitectónicas concretas (posiciones de capas solitón).
- Benchmarking de perplejidad en modelos pequeños: con 57,2 M de parámetros y val_ppl=101,7, sirve como referencia para comparar con otros modelos de tamaño similar en tareas de modelado de lenguaje, siempre que se disponga del tokenizador y del pipeline de evaluación.
- Exploración de formatos de checkpoint PyTorch: el fragmento de carga proporcionado permite a desarrolladores integrar el modelo en flujos de trabajo de PyTorch para inspección de pesos, análisis de activaciones o experimentos de fine-tuning, aunque sin garantías de que el modelo produzca texto coherente.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| val_ppl | 101,7 | Perplejidad de validación reportada por el autor |
| val_lyap | -0,0036 | Exponente de Lyapunov ("Direct True Silent") |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única comparación interna es la tabla de fases topológicas del autor:

| D | L | 3\|L? | M_eff | Clase topológica | val_ppl |
|---|---|---|---|---|---|
| 288 | 8 | No (8/3=2,67) | 1 | Z_3-stub (merged) | 124,4 |
| 360 | 10 | No (10/3=3,33) | 2 | Partial-Z_3 (1 coset aislado) | 125,8 |
| 432 | 12 | Sí (12/3=4) | 2 | Z_3-Bracket (orbit L/3=4) | 114,6 |
| 504 | 14 | No (14/3=4,67) | 3 | Floquet-L/2 Midpoint (este modelo) | 101,7 |
| 576 | 16 | No (16/3=5,33) | 4 | Full Trisection | 93,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 57,2 M de parámetros, los pesos en precisión completa (FP32) ocuparían aproximadamente 229 MB; en FP16, unos 114 MB; en cuantización de 8 bits, unos 57 MB. El tamaño del repositorio es de 0,7 GB, lo que sugiere que el checkpoint incluye estado del optimizador u otros artefactos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4060 o incluso una GPU integrada con suficiente memoria podrían alojar el modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre, asumiendo que el checkpoint se carga en FP32.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El único método documentado es la carga directa con `torch.load` en PyTorch. No se proporciona tokenizador ni script de generación.
- Latencia y throughput estimados: no disponibles. Al no documentarse el pipeline de inferencia ni el tokenizador, no es posible estimar latencia o throughput de forma fiable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RMSN-57M-Omega12-mw72-FloqMidpoint-Topology105 | 57,2 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Arquitectura experimental RMSN, sin benchmarks estándar |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Hugging Face, ampliamente disponible | Transformer convencional, benchmarks públicos |
| DistilGPT-2 | 82 M | 1.024 tokens | Apache 2.0 | Hugging Face, ampliamente disponible | Transformer destilado, benchmarks públicos |
| Pythia-70M | 70 M | 2.048 tokens | Apache 2.0 | Hugging Face, ampliamente disponible | Transformer convencional, suite de investigación con checkpoints intermedios |

La comparación es limitada porque el modelo RMSN no reporta resultados en benchmarks estándar ni documenta su tokenizador o pipeline de inferencia. Los modelos alternativos citados son transformers convencionales con documentación completa y métricas públicas, por lo que la comparación directa de rendimiento no es posible con la información disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al no especificarse el corpus de entrenamiento, no es posible evaluar sesgos de género, raza, idioma o ideología.
- Riesgo de alucinación: no evaluado. Al no documentarse capacidades de generación ni benchmarks de fidelidad, no se puede estimar la tasa de alucinación.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles, lo que impide garantizar su uso en producción multilingüe o con contextos largos.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de copyright y la licencia. No obstante, al ser un modelo de investigación sin pipeline documentado, su uso comercial es arriesgado por falta de garantías de funcionamiento.
- Caveat para producción: el modelo no incluye tokenizador, script de generación ni instrucciones de inferencia más allá de la carga del checkpoint. No se recomienda su uso en producción sin una validación exhaustiva previa.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.
- La model card utiliza terminología muy específica del autor (RMSN, solitones, Floquet, cosets Z_3) que no se corresponde con arquitecturas estándar y no ha sido revisada por pares en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-57M-Omega12-mw72-FloqMidpoint-Topology105
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
