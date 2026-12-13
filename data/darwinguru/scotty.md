# DarwinGuru/scotty

## Resumen

Scotty es un modelo de decisión compacto de 421 millones de parámetros desarrollado por DarwinGuru (con contacto de investigación en la Universidad de Oldenburg). No es un modelo generativo: lee conjuntamente una situación, una pregunta y un conjunto de opciones de respuesta, y puntúa todas las opciones en un único forward pass. Soporta decisiones booleanas, categóricas y ordenadas sin generar texto libre ni explicaciones.

Técnicamente combina el encoder preentrenado `answerdotai/ModernBERT-large` con una cabeza de decisión de dos capas en formato Laya, inicializada desde cero. Cada opción recibe un marcador `[MASK]`; una cabeza escalar compartida puntúa esos estados y un softmax ordena las opciones. Los candidatos se codifican de forma conjunta, no en fragmentos separados.

Su relevancia radica en el enfoque de supervisión: se entrenó con 11.948 decisiones generadas por Reflection Beam 1.0 501B-A23B más 4.320 decisiones tipadas de `LocalLLaMA/typed-decisions`. El modelo no contiene pesos de Beam, solo aprende de los ejemplos generados. La model card documenta un experimento controlado de mezcla de fuentes con tres semillas pareadas, lo que aporta trazabilidad metodológica poco habitual en modelos de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-large + cabeza de decisión Laya de dos capas |
| Parámetros totales | 421.293.830 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona "token budgets" en `scotty_config.json` sin cifra explícita) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `e79b758aea590bcc4504e6b622c206080a7d1fedc49d572d3a185321b8e2eeda`) |

## Arquitectura y entrenamiento

Scotty es un transformer encoder (ModernBERT-large) con una cabeza de decisión añadida. El encoder se afina por completo durante el entrenamiento; la cabeza de dos capas en formato Laya se inicializa desde cero. La entrada combina situación, instrucción y opciones con marcadores `[MASK]` por candidato, y la salida es un vector de puntuaciones comparativas tras softmax. No hay decodificación autoregresiva ni generación de tokens.

El entrenamiento usó 849 actualizaciones del optimizador con batch efectivo de 64, autocast BF16 y semilla 0. Cada batch efectivo se divide 50:50 entre ejemplos generados por Beam y ejemplos tipados, con muestreo uniforme con reemplazo dentro de cada fuente (lo que no garantiza que cada ítem se vea). Los datos de ajuste son 11.948 decisiones Beam más 4.320 tipadas, tras reservar 1.344 y 480 respectivamente para auditoría. El profesor Beam generó 19.878 decisiones tipadas en 18 familias de tareas. Es aprendizaje supervisado puro, sin RLHF ni DPO.

El experimento controlado del 10 de noviembre de 2026 compara cuatro condiciones de mezcla con tres semillas pareadas: la mezcla 50:50 con reemplazo alcanza 77,47 ± 0,50 en test tipado frente a 75,10 ± 0,80 de la proporcional con ciclo. El autor reporta que la mezcla equitativa mejora la precisión retrospectiva en 2,05 puntos (intervalo 1,03–3,10) bajo ciclo y 1,92 puntos (0,97–2,92) bajo reemplazo, condicionando a los tres modelos observados.

## Capacidades

- Puntuación de opciones de decisión: booleanas, categóricas y ordenadas, en un solo forward pass.
- Codificación conjunta de situación, pregunta y candidatos, lo que permite comparación directa entre opciones.
- Clasificación multi-clase mediante softmax sobre las puntuaciones de los marcadores `[MASK]`.
- No genera texto libre, explicaciones ni razonamiento oculto; la salida son puntuaciones comparativas, no confianza calibrada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Triaje de tickets de soporte: dado el texto del ticket y un conjunto cerrado de categorías (facturación, envío, devolución, técnico), Scotty puntúa cada categoría en un único paso y permite enrutar automáticamente sin coste de generación.
- Validación de formularios y checklist operativos: con una situación descrita y opciones tipo sí/no, el modelo decide si un envío está listo para despacho (el ejemplo de la model card: "The shipment is sealed, labelled, and the manifest is signed").
- Moderación de contenido con taxonomía fija: puntuar un texto contra categorías predefinidas de política y seleccionar la de mayor puntuación, útil cuando la latencia importa y no se necesita justificación textual.
- Enrutamiento de consultas en pipelines RAG: clasificar la pregunta del usuario entre un conjunto cerrado de intenciones para seleccionar el recuperador o la herramienta adecuada.
- Anotación asistida en investigación: pre-etiquetar decisiones tipadas en estudios con taxonomías cerradas, dejando la revisión humana para los casos de menor margen entre la primera y la segunda opción.
- Control de calidad en procesos industriales o logísticos: evaluar descripciones de estado contra criterios ordenados (por ejemplo, niveles de severidad) y asignar el nivel correspondiente.
- Evaluación comparativa de modelos de decisión: al ser un checkpoint pequeño y con evaluación reproducible incluida, sirve como línea base en experimentos de mezcla de datos supervisados.

## Benchmarks y rendimiento

Resultados reportados en la model card bajo el evaluador común del autor:

| Modelo | Precisión | Muestras |
|---|---:|---:|
| Scotty (release) | 76,80% | 1.536/2.000 |
| Reproducción local del especialista Laya | 74,35% | 1.487/2.000 |
| Laya general | 36,35% | no disponible |
| Especialista Laya publicado (model card externa) | 76,6% | no disponible |
| Especialista Laya, rerun independiente (arXiv 2609.33843) | 76,7% | no disponible |

El autor aclara que la ventaja descriptiva de 2,45 puntos sobre la reproducción local (intervalo pareado 0,65–4,20) no constituye una comparación pareada con el especialista Laya publicado, ya que las puntuaciones externas no las produjo su evaluador. Tampoco reclama una comparación aislada de arquitectura, por diferencias en datos, inicialización y presupuesto.

Resultados del experimento controlado de mezcla (porcentaje, media ± desviación estándar muestral sobre tres semillas):

| Mezcla | Regla | Typed dev | Beam balanced dev | Typed test |
|---|---|---:|---:|---:|
| Proporcional | Ciclo | 76,92 ± 1,51 | 92,15 ± 0,52 | 75,10 ± 0,80 |
| 50:50 | Ciclo | 79,50 ± 0,74 | 92,10 ± 0,87 | 77,15 ± 0,72 |
| Proporcional | Reemplazo | 78,14 ± 0,63 | 91,88 ± 0,33 | 75,55 ± 0,88 |
| 50:50 | Reemplazo | 78,86 ± 0,32 | 91,71 ± 0,37 | 77,47 ± 0,50 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,85 GB solo para pesos (421 M de parámetros × 2 bytes), más activaciones y overhead del runtime; en la práctica cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- En FP32, los pesos ocupan unos 1,7 GB, coherente con el tamaño del repositorio.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 quedan sobredimensionadas para este modelo. Una GTX 1650 o una iGPU con suficiente memoria compartida puede ejecutarlo.
- Cabe en GPU consumer sin problema; el autor documenta ejecución en CPU con `--device cpu` en el script de inferencia.
- Opciones de despliegue: el autor proporciona `run_scotty.py` con adaptador para Laya 0.3.28 y `requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estas herramientas no encajan directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (test tipado) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Scotty | 421 M | no disponible | 76,80% (evaluador propio) | Apache 2.0 | Hugging Face |
| Especialista Laya tipado (convaiinnovations) | no disponible | no disponible | 76,6% (model card) / 76,7% (rerun independiente) | no disponible | Hugging Face |
| Reproducción local Laya del autor | no disponible | no disponible | 74,35% | no disponible | no publicada |
| Laya general | no disponible | no disponible | 36,35% | no disponible | no disponible |

La comparación directa con el especialista Laya publicado está limitada por diferencias de evaluador, datos de entrenamiento e inicialización, tal como advierte el propio autor.

## Limitaciones y advertencias

- Las salidas son puntuaciones comparativas, no confianza calibrada; no deben interpretarse como probabilidades fiables sin calibración adicional.
- No genera explicaciones ni razonamiento; inadecuado para casos donde se requiera justificación auditable de la decisión.
- Solo maneja decisiones con opciones predefinidas; no sirve para preguntas abiertas ni generación.
- Sesgos conocidos: no documentados explícitamente, pero al entrenarse con datos sintéticos generados por Beam y un dataset tipado concreto, hereda los sesgos de esas fuentes.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones erróneas en situaciones fuera de la distribución de las 18 familias de tareas de entrenamiento.
- Idiomas soportados no documentados; no se garantiza comportamiento fuera del inglés, idioma de los ejemplos de la model card.
- Los conjuntos de desarrollo, auditoría y test ya habían sido observados históricamente; el autor reconoce que los intervalos no estiman la incertidumbre poblacional entre semillas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos a los evaluados.
- El modelo se entrenó con aprendizaje supervisado; la model card aclara que no usa manifiesto etiquetado como RL.
- El acceso a la demo está controlado; no es un recurso público abierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarwinGuru/scotty
- Código de inferencia: https://huggingface.co/DarwinGuru/scotty/blob/main/run_scotty.py
- Paper: https://huggingface.co/DarwinGuru/scotty/blob/main/paper/scotty-paper.pdf
- Demo (acceso controlado): https://spark-29fd.taile0f6e8.ts.net
- Evidencia y evaluador del experimento controlado: https://github.com/evolution-strategies/scotty/tree/main/results/controlled-20261110
- Resultados incluidos en el repo: https://huggingface.co/DarwinGuru/scotty/tree/main/results/controlled-20261110
- Model card del especialista Laya: https://huggingface.co/convaiinnovations/laya-typed-decisions/blob/main/README.md
- Rerun independiente (arXiv): https://arxiv.org/abs/2609.33843
- Contacto de investigación: oliver.kramer@uni-oldenburg.de
