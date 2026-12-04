# DuoNeural/RMSN-46M-Omega12-mw52s2-SoftTopology-Topology104

## Resumen

RMSN-46M-Omega12-mw52s2-SoftTopology-Topology104 es un modelo de lenguaje de 46,3 millones de parámetros desarrollado por DuoNeural Research dentro de su programa de investigación en redes neuronales de inspiración física. La arquitectura, denominada Resonant Metriplectic Sheaf Network (RMSN), se presenta como una alternativa a los transformers convencionales, basada en conceptos de resonancia de Arnold, haces (sheaves) y sistemas metriplécticos. Este checkpoint concreto corresponde a la "Topología #104" dentro de un mapa sistemático de configuraciones topológicas del mismo modelo base.

El modelo se enmarca en una línea de investigación experimental ("wave research") que documenta hallazgos sobre multistabilidad post-cascada, detuning de Farey y leyes topológicas. El autor reporta una perplejidad de validación de 109,75 sobre un conjunto de validación no especificado, y destaca que la topología #104 comparte arquitectura con la #103 pero difiere en la estructura de solitones y en el número efectivo de haces (M_eff=3 frente a M_eff=4).

Por su tamaño (46,3M de parámetros), el modelo se sitúa en la categoría de modelos pequeños, adecuado para experimentación en entornos con recursos limitados. No obstante, la documentación disponible es eminentemente descriptiva de la investigación topológica y no proporciona información sobre el corpus de entrenamiento, los idiomas soportados ni resultados de benchmarks estándar, lo que limita seriamente su evaluación como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parametros totales | 46,3 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint `rmsn_best.pt`) |
| Dimension (D) | 416 |
| Profundidad (L) | 16 |
| Slot width (M_w) | 52 |
| Omega (Arnold Tongue) | 1/2 |
| M_eff (fiber bundles) | 3 |
| Capas soliton | L0, L1, L3, L5 |
| val_ppl | 109,75 |
| val_lyap | ~-0,001 a -0,006 (Post-Cascade True Silent) |
| Topologia | #104, 1-cascade Post-Cascade TS (Farey p=13), Soft M_eff=3 |

## Arquitectura y entrenamiento

La arquitectura RMSN se describe como una red de haces resonantes metriplécticos, con una dimensión de 416, profundidad de 16 capas y un ancho de slot de 52. El diseño incorpora capas denominadas "soliton" en las posiciones L0, L1, L3 y L5, distribuidas como un par aguas arriba ({L0, L1}) más dos singletons ({L3} y {L5}). El modelo opera bajo una configuración de resonancia de Arnold con Omega=1/2 y un detuning de Farey de delta=1/26, derivado de M_w=52=2²×13.

El autor documenta hallazgos de investigación asociados a las "waves" 158, 164 y 165, que describen leyes de detuning de Farey, topología suave y multistabilidad post-cascada. Se afirma que la topología #104 presenta un exponente de Lyapunov de validación cercano a -0,001 (rango "True Silent"), lo que según el autor evita el "cemento topológico" (congelamiento) que ocurriría con valores de Lyapunov muy negativos. No se proporciona información sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto: el modelo se presenta como un language model, aunque no se detallan capacidades específicas más allá de la generación.
- Razonamiento: no disponible.
- Generación de código: no disponible.
- Matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se especifican idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio. La documentación se centra en propiedades topológicas internas (solitones, Lyapunov, haces) más que en capacidades funcionales.

## Casos de uso

- Investigación en arquitecturas alternativas a transformers: el modelo sirve como banco de pruebas para estudiar redes basadas en haces y resonancia de Arnold, permitiendo reproducir los experimentos de topología descritos en la model card.
- Estudio de dinámica de entrenamiento: los valores de Lyapunov y la estructura de solitones permiten analizar estabilidad y multistabilidad en redes pequeñas, comparando las topologías #103 y #104.
- Experimentación educativa con modelos de 46M: su tamaño reducido permite ejecutarlo en CPU o GPU de gama baja para explorar el comportamiento de la arquitectura RMSN.
- Reproducción de hallazgos de "wave research": investigadores interesados en las leyes de Farey y el detuning pueden cargar el checkpoint y verificar las métricas reportadas (val_ppl=109,75, val_lyap≈-0,001).
- Comparación de clases topológicas: al compartir arquitectura con #103 pero diferir en M_eff y número de solitones, permite aislar el efecto de la topología sobre la perplejidad.
- Prototipado de bajo coste: para tareas de generación de texto muy simples en entornos con restricciones de memoria, aunque sin garantías de calidad al no haber benchmarks estándar.

## Benchmarks y rendimiento

| Metrica | Topologia #104 (s2) | Topologia #103 (s1) |
|---|---|---|
| val_ppl | 109,75 | 110,57 |
| M_eff | 3 | 4 |
| M* (solitones) | 4 | 7 |
| Layout de solitones | upstream-only cluster | upstream+mid+terminal |
| Lyapunov | TS (True Silent) | TS (True Silent) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son la perplejidad de validación y el exponente de Lyapunov, sin especificar el conjunto de validación utilizado.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 46,3M de parámetros en precisión completa (fp32), el peso de los parámetros ocupa aproximadamente 185 MB; el repositorio completo es de 0,6 GB. En fp16, unos 93 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: el autor solo documenta carga mediante `torch.load('rmsn_best.pt', map_location='cpu')`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la compatibilidad con estos frameworks es no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| RMSN-46M Topologia #104 | 46,3 M | no disponible | Apache 2.0 | PyTorch .pt | val_ppl 109,75 (dataset no especificado) |
| RMSN-46M Topologia #103 | 46,3 M | no disponible | Apache 2.0 | PyTorch .pt | val_ppl 110,57 (dataset no especificado) |
| GPT-2 small | 124 M | 1024 tokens | MIT | safetensors, GGUF | benchmarks públicos estándar |
| SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | safetensors, GGUF | benchmarks públicos estándar |

La comparación con modelos de la misma categoría (pequeños modelos de lenguaje) es difícil porque RMSN no reporta métricas en benchmarks estándar ni especifica su ventana de contexto. La comparación más directa es con la topología #103 del mismo autor, que comparte arquitectura y difiere en la clase topológica.

## Limitaciones y advertencias

- Ausencia de benchmarks estándar: no hay resultados en MMLU, HumanEval, GSM8K ni otras evaluaciones reconocidas, lo que impide valorar su calidad real frente a alternativas.
- Corpus de entrenamiento no documentado: se desconoce la composición, el tamaño y la procedencia de los datos, así como posibles sesgos heredados.
- Idiomas no especificados: no se declara qué lenguas soporta, por lo que el rendimiento multilingüe es incierto.
- Longitud de contexto desconocida: no se indica la ventana de contexto, lo que limita su uso en tareas que requieran contexto largo.
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño y sin benchmarks, el riesgo es presumiblemente alto en tareas de conocimiento factual.
- Documentación orientada a investigación: la model card describe propiedades topológicas internas más que capacidades funcionales, lo que dificulta su adopción en producción.
- Formato de pesos no estándar: solo se ofrece un checkpoint PyTorch, sin versiones GGUF ni safetensors, lo que complica su integración con herramientas habituales de despliegue.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluación de calidad ni de sesgos, su uso en producción conlleva riesgos no cuantificados.
- Madurez: modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-46M-Omega12-mw52s2-SoftTopology-Topology104
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
