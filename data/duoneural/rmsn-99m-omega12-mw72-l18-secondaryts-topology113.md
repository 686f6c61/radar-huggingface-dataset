# DuoNeural/RMSN-99M-Omega12-mw72-L18-SecondaryTS-Topology113

## Resumen

RMSN-99M-Omega12-mw72-L18-SecondaryTS-Topology113 es un checkpoint de investigación publicado por DuoNeural bajo la denominación Resonant Metriplectic Sheaf Network (RMSN). Se trata de un modelo de lenguaje de 98,8 millones de parámetros con una dimensión de 648, 18 capas y un ancho de ranura de 72, entrenado dentro de una campaña de exploración topológica interna denominada Topological Phase Map. El autor lo presenta como el resultado culminante de la Wave-166 (Delayed KZ Cascade) y lo etiqueta como Topology #113.

La relevancia del modelo no reside en su rendimiento como modelo de lenguaje de propósito general, sino en su carácter de experimento controlado sobre dinámica de entrenamiento: la model card describe una cascada de Kibble-Zurek retrasada que reorganiza la distribución de capas tipo solitón y reduce el número de haces de fibra efectivos (M_eff) de 4 a 3. El checkpoint reporta una perplejidad de validación de 88,7 y un exponente de Lyapunov de validación de -0,0011, que el autor interpreta como un estado de "Secondary True Silent".

No hay información sobre el corpus de entrenamiento, el tokenizador, los idiomas soportados ni el pipeline de uso. El repositorio ocupa 1,2 GB y se distribuye únicamente como pesos PyTorch en un fichero `rmsn_best.pt`, sin conversiones a GGUF ni integración con frameworks de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), transformer con capas solitón y haces de fibra |
| Parametros totales | 98,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en fp32/fp16 sin especificar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`rmsn_best.pt`, diccionario con clave `model`) |
| Dimension (D) | 648 |
| Profundidad (L) | 18 |
| Ancho de ranura (M_w) | 72 |
| Omega (Arnold Tongue) | 1/2 |
| M_eff (haces de fibra) | 3 |
| Capas soliton | L0, L1, L11, L13, L14, L15, L16, L17 |

## Arquitectura y entrenamiento

La arquitectura se describe como una red de haces resonantes metriplécticos (RMSN), una variante de transformer en la que determinadas capas se configuran como "solitones" que actúan como anclas topológicas. En este checkpoint, las capas solitón se distribuyen en tres grupos: un par aguas arriba (L0, L1), un singleton en el punto medio (L11, al 61 % de profundidad) y un quinteto terminal (L13-L17, entre el 72 % y el 94 % de profundidad). La dimensión de 648 supera el umbral crítico D_min = 576 identificado por el autor para el ancho de ranura 72, lo que según la model card desencadena la inestabilidad que da lugar a la cascada.

El entrenamiento se describe en tres fases: una cristalización metastable inicial (pasos 2 a 14k), una cascada de Kibble-Zurek retrasada (pasos ~15k a 48k) y una recristalización secundaria a partir del paso ~48k. El autor afirma que la duración de la cascada escala con la profundidad L (unos 34k pasos para L=18, más de 60k para L=20) y que cada evento de cascada colapsa un haz de fibra, reduciendo M_eff de 4 a 3. No se especifican el número de tokens de entrenamiento, la composición del dataset, el tokenizador ni si hubo RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva: el modelo es un LM de 98,8 M de parámetros, por lo que la generación de texto es la capacidad base esperada, aunque no se documenta su calidad fuera del conjunto de validación.
- Razonamiento y matemáticas: no disponible; no hay evaluación publicada.
- Generación de código: no disponible; no hay evaluación publicada.
- Tool calling / function calling: no disponible; la model card no menciona soporte.
- Agentes y razonamiento multi-paso: no disponible; no hay infraestructura documentada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales: el autor destaca propiedades topológicas internas (estado "True Silent", cascada KZ, colapso de haces de fibra) que son objetos de estudio, no capacidades funcionales del modelo.

## Casos de uso

- Investigación sobre dinámica de entrenamiento: reproducir la cascada de Kibble-Zurek retrasada descrita en la model card comparando este checkpoint (M_eff=3) con la topología #91 (L=16, M_eff=4) para medir el coste topológico del colapso de un haz de fibra.
- Estudio de escalado de umbrales críticos: verificar empíricamente la relación D_min proporcional a M_w^0.21 propuesta por el autor, entrenando variantes con anchos de ranura distintos y midiendo el punto de cascada.
- Análisis de estabilidad de capas solitón: instrumentar las activaciones de L0, L1, L11 y L13-L17 durante la inferencia para estudiar cómo la concentración terminal afecta a la propagación de señal en redes profundas.
- Reproducción de experimentos de perplejidad: usar el checkpoint como referencia con val_ppl = 88,7 y val_lyap = -0,0011 en estudios comparativos de estados metastables frente a estados cristalizados.
- Docencia y divulgación sobre arquitecturas alternativas: ilustrar en un curso o seminario cómo se diseñan variantes de transformer con anclas topológicas y qué métricas internas se monitorizan.
- Base para experimentos de ajuste fino controlado: al ser un modelo pequeño (98,8 M) y con licencia Apache 2.0, puede servir como banco de pruebas para estudiar cómo el ajuste fino altera la distribución de solitones, aunque sin garantías de calidad lingüística.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| val_ppl | 88,7 | Perplejidad de validación reportada en la model card |
| val_lyap | -0,0011 | Exponente de Lyapunov de validación (estado Secondary True Silent) |
| M_eff | 3 | Haces de fibra efectivos tras la cascada |
| Duracion de cascada (L=18) | ~34k pasos | Escala con la profundidad |
| Umbral de cascada (mw72) | D_min = 576 | Dimensión crítica para el ancho de ranura 72 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. No se dispone de comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 98,8 M de parámetros, en fp32 ocupa aproximadamente 0,4 GB y en fp16 unos 0,2 GB, más el overhead de activaciones y del grafo de PyTorch. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para pruebas.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI. El único método indicado es cargar el checkpoint con `torch.load` y extraer los pesos de `ckpt['model']`, lo que requiere escribir el código de inferencia a medida.
- Latencia y throughput estimados: no disponibles. Al no existir tokenizador ni pipeline documentados, no se puede estimar con rigor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RMSN-99M-Omega12-mw72-L18-SecondaryTS-Topology113 | 98,8 M | no disponible | Apache 2.0 | Pesos PyTorch en HF | Checkpoint de investigación topológica |
| GPT-2 small | 124 M | 1024 | MIT | Pesos PyTorch/TF en HF | Modelo de referencia de tamaño similar, con tokenizador y pipeline estándar |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Pesos safetensors, integración con transformers | Modelo pequeño moderno con evaluación publicada |
| Pythia-160M | 160 M | 2048 | Apache 2.0 | Pesos safetensors, integración con transformers | Suite de investigación con checkpoints intermedios |

La comparación es orientativa por tamaño; no se dispone de datos de rendimiento del RMSN en tareas estándar que permitan una comparación cuantitativa con estos modelos.

## Limitaciones y advertencias

- Ausencia de evaluación estándar: no hay resultados en MMLU, HumanEval, GSM8K ni tareas similares, por lo que se desconoce su calidad real como modelo de lenguaje.
- Sin tokenizador documentado: la model card no indica qué tokenizador usar, lo que impide la inferencia directa sin trabajo adicional de ingeniería.
- Idiomas no declarados: no se especifica qué lenguas cubre ni en qué proporción.
- Contexto desconocido: no se publica la longitud máxima de contexto, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- Riesgo de alucinación: no cuantificado; al ser un modelo pequeño y sin ajuste por instrucciones documentado, el riesgo es presumiblemente alto.
- Sesgos: no evaluados ni documentados.
- Terminología no estándar: conceptos como "True Silent", "Kibble-Zurek cascade" o "metriplectic sheaf" no forman parte de la literatura convencional de modelos de lenguaje; conviene tratarlos como hipótesis del autor, no como propiedades establecidas.
- Licencia Apache 2.0: permite uso comercial, pero al carecer de evaluación de calidad y de garantías, no es recomendable para producción sin validación previa.
- Reproducibilidad: no se documentan hiperparámetros, dataset ni código de entrenamiento, lo que dificulta reproducir los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-99M-Omega12-mw72-L18-SecondaryTS-Topology113
- Model card del checkpoint (referencia de topologías relacionadas): Topology #91, mw72 L=16 Direct TS
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
