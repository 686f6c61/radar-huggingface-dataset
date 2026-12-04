# DuoNeural/RMSN-137M-Omega12-mw104-L16-TS-TerminalQuintet-Topology120

## Resumen

RMSN-137M-Omega12 es un modelo de lenguaje de 137 millones de parámetros desarrollado por DuoNeural Research bajo la arquitectura propietaria "Resonant Metriplectic Sheaf Network" (RMSN). El modelo se presenta como una variante experimental dentro de una familia de configuraciones identificadas por topologías numeradas, en este caso la Topology #120, con una configuración interna de D=832, L=16 capas y M_w=104. Su publicación se enmarca en una línea de investigación sobre dinámicas de entrenamiento estables, con métricas declaradas de perplejidad de validación (val_ppl) de 80,2 y estabilidad de Lyapunov al 100% en las últimas 1000 iteraciones.

El modelo se distribuye con licencia Apache 2.0 y pesos en formato PyTorch, con un tamaño de repositorio de 1,6 GB. La model card describe conceptos como "Wave-170", "Terminal Quintet motif" y "High-M_w Coexistence Zone", que parecen referirse a patrones de organización de capas y estados de entrenamiento dentro del marco RMSN. No se especifican datos sobre el corpus de entrenamiento, el tokenizador, los idiomas soportados ni resultados en benchmarks estándar.

La relevancia de este modelo es principalmente investigadora: explora una arquitectura alternativa a los transformers convencionales y documenta fenómenos de coexistencia de estados ("TS states") bajo distintas semillas de inicialización. No obstante, la ausencia de métricas comparables, de documentación sobre el dataset y de casos de uso validados limita seriamente su aplicabilidad en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), 16 capas, dimensión 832 |
| Parámetros totales | 137,0 M |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 1,6 GB) |

## Arquitectura y entrenamiento

La arquitectura RMSN (Resonant Metriplectic Sheaf Network) es una propuesta propietaria de DuoNeural Research que no se describe en detalle en la model card. Los parámetros declarados son D=832 (dimensión del modelo), L=16 (número de capas) y M_w=104, con un valor M_eff=3. La nomenclatura sugiere un diseño inspirado en haces (sheaves) y en dinámicas metriplécticas, pero no se aporta el artículo técnico ni la formulación matemática que permita replicar o auditar la arquitectura.

El entrenamiento se documenta únicamente mediante métricas internas: val_ppl de 80,2 y estabilidad de Lyapunov del 100% en las últimas 1000 iteraciones. La model card menciona "Solitons" localizados en las capas L0, L4 y el grupo {L11-L15}, así como un motivo "Terminal Quintet" (L11-L15) y una "Wave-170" que describe una zona de coexistencia de estados TS con fases LC/MO/Cement bajo distintas semillas. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva: el modelo es un language model según los tags de Hugging Face, aunque no se documentan ejemplos de salida ni calidad lingüística.
- Razonamiento y matemáticas: no disponible; no se han publicado evaluaciones.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales: la model card menciona estados "TS" (probablemente "true silent", según los tags) y dinámicas de solitones, pero no se traducen en capacidades funcionales documentadas para el usuario final.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en arquitecturas alternativas: el modelo sirve como banco de pruebas para estudiar la familia RMSN y comparar dinámicas de entrenamiento (estabilidad de Lyapunov, perplejidad) frente a transformers de tamaño similar. Es adecuado porque expone métricas internas de entrenamiento, aunque carece de evaluaciones externas.
- Reproducción de experimentos de topología: la Topology #120 y la "Wave-170" permiten replicar configuraciones concretas (D=832, L=16, M_w=104) y analizar la coexistencia de estados TS bajo distintas semillas, un fenómeno que el autor documenta explícitamente.
- Estudio de dinámicas metriplécticas: investigadores interesados en sistemas dinámicos aplicados al aprendizaje profundo pueden analizar los solitones declarados en L0, L4 y L11-L15 mediante instrumentación de las activaciones internas.
- Docencia y divulgación: como ejemplo de modelo pequeño (137 M) con nomenclatura no convencional, puede usarse en cursos avanzados para discutir límites de la documentación y la reproducibilidad en IA open source.
- Pruebas de infraestructura de despliegue: al ser un modelo PyTorch de 1,6 GB, permite validar pipelines de carga, inferencia y cuantización en entornos de laboratorio antes de escalar a modelos mayores.
- Análisis de licencias y gobernanza: su licencia Apache 2.0 permite estudiar casos de publicación de modelos sin model card completa y evaluar riesgos de uso comercial sin garantías de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada es val_ppl = 80,2, que no es comparable directamente con otros modelos sin conocer el dataset de validación, el tokenizador y la configuración de evaluación.

| Métrica | Valor | Contexto |
|---|---|---|
| val_ppl | 80,2 | Dataset de validación no especificado |
| Estabilidad de Lyapunov | 100% en las últimas 1000 iteraciones | Métrica interna de entrenamiento |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB solo para pesos (137 M × 4 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,28 GB para pesos; menos de 1,5 GB con overhead.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,14 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 4 GB de VRAM, incluso en fp32.
- Opciones de despliegue: al ser pesos PyTorch sin formato GGUF declarado, el despliegue requeriría cargar el modelo con PyTorch directamente o convertirlo a GGUF/ONNX manualmente; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Benchmarks públicos |
|---|---|---|---|---|---|
| RMSN-137M-Omega12 (este) | 137 M | no disponible | Apache 2.0 | Hugging Face | No |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face | Sí (WikiText, LAMBADA) |
| Pythia-160M | 160 M | 2048 tokens | Apache 2.0 | Hugging Face | Sí (Pile, múltiples) |
| OPT-125M | 125 M | 2048 tokens | OPT-175B license | Hugging Face | Sí (varios) |

La comparación directa no es posible en términos de rendimiento porque el modelo no publica evaluaciones en benchmarks estándar. Frente a GPT-2 small, Pythia-160M u OPT-125M, el RMSN-137M carece de documentación sobre dataset, tokenizador y calidad de generación, por lo que su adopción en producción no está justificada con la información disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), lo que impide evaluar su calidad frente a alternativas consolidadas.
- No se documenta el corpus de entrenamiento, el tokenizador ni los idiomas soportados; el riesgo de sesgos y de comportamiento impredecible en dominios concretos es alto.
- La arquitectura RMSN no está descrita formalmente en la model card; no hay artículo técnico enlazado, lo que impide auditar el diseño.
- Riesgo elevado de alucinación y de generación incoherente, dado que no hay ejemplos de salida ni evaluaciones cualitativas.
- La licencia Apache 2.0 permite uso comercial, pero la falta de garantías sobre calidad y seguridad hace desaconsejable su uso en producción sin una evaluación previa exhaustiva.
- Las métricas declaradas (val_ppl, estabilidad de Lyapunov) son internas y no verificables de forma independiente; no se especifica el dataset de validación.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación por parte de la comunidad.
- La nomenclatura de la model card (Wave-170, Terminal Quintet, solitones) no se traduce en especificaciones funcionales verificables.
- No se documenta compatibilidad con herramientas de despliegue estándar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-137M-Omega12-mw104-L16-TS-TerminalQuintet-Topology120
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
