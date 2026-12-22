# Lucasgitguy-co/Crev-0.5B

## Resumen

Crev 0.5B es un sistema de decisión multimodal desarrollado por Lucasgitguy-co que devuelve probabilidades calibradas en lugar de texto generado. Se construye apilando seis cabezales entrenados (3,0M de parámetros, 12 MB) sobre tres modelos congelados: SmolVLM2-500M-Video-Instruct para imágenes y fotogramas, multilingual-e5-small para intenciones y atributos de comentarios, y DistilBERT-MNLI para entailment. El conjunto suma 647.801.617 parámetros.

El modelo resuelve cuatro primitivas de decisión (sí/no, elección múltiple, score y bounding box) sobre texto, capturas de pantalla, documentos y fotogramas de vídeo en un único forward pass. Su relevancia radica en que expone confianza calibrada (ECE reducido de 0,0236 a 0,0136 en elección múltiple) y resiste inversión de opciones, texto inyectado e imágenes inyectadas, lo que lo hace útil en pipelines donde se necesita una señal probabilística auditable en lugar de generación libre.

Fue entrenado en GPUs Kaggle T4 gratuitas y publicado bajo licencia MIT. El autor reconoce que no supera por completo su propia release gate (la calibración empeora ligeramente en algunos slices de sí/no y documentos), pero lo publica porque supera a los baselines OpenJev en el panel emparejado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de cabezales de decisión sobre modelos congelados (SmolVLM2-500M, multilingual-e5-small, DistilBERT-MNLI) |
| Parámetros totales | 647.801.617 (3,0M entrenables en 6 cabezales) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (inferencia en FP16 documentada) |
| Idiomas soportados | en (inglés); MASSIVE evaluado en 11 idiomas |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (librería pytorch) |

## Arquitectura y entrenamiento

Crev no es un transformer único, sino un sistema compuesto: seis cabezales pequeños entrenados (3,0M de parámetros totales, 12 MB) montados sobre tres backbones congelados y fijados por versión. SmolVLM2-500M-Video-Instruct aporta la codificación visual para imágenes y fotogramas; intfloat/multilingual-e5-small codifica intenciones y atributos de comentarios; kweinmeister/distilbert-mnli aporta la señal de entailment. El enrutado entre cabezales se decide por el formato de la pregunta y el contenido del estado (readouts `intent`, `nli`, `finance`, `route`, `attribute`, `proxy`, `vision`, `action`, `motion`, `general`).

El entrenamiento se realizó en GPUs Kaggle T4 gratuitas y se apoya en datasets como AmazonScience/massive, google/civil_comments, anespo28/fincalc-nli, timm/imet-open-access y RedCatTeam/Roboarm-v1. La calibración se ajustó en un split separado del de test. El autor indica que el sistema fue desarrollado bajo el nombre provisional Veldiq. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO; el enfoque no es generativo, por lo que esas técnicas no aplican de forma estándar.

## Capacidades

- Decisión sí/no con probabilidad calibrada (`noul`): devuelve `p`, la probabilidad de "sí".
- Elección múltiple (`choice`): devuelve `label`, `probabilities` y `confidence`; validado como invariante a reordenar o invertir opciones.
- Score numérico (`score`): devuelve `value` esperado y distribución de probabilidades sobre niveles.
- Localización de cajas (`box`): devuelve coordenadas normalizadas `left`, `top`, `right`, `bottom` (0 a 1) y `presence`.
- Clasificación de intenciones MASSIVE en 11 idiomas (83,30% en 32.201 preguntas).
- Evaluación de afirmaciones financieras FinCalc (93,70% en 4.000 preguntas).
- Moderación por categoría estilo OpenAI (91,38% accuracy, AUROC 0,79 en 9.249 preguntas).
- Atributos de toxicidad, insulto y amenaza sobre comentarios (readouts `attribute` y `proxy`).
- Enrutado sobre árboles de accesibilidad GUI con formato `[id] role name` y opciones `click <id>` (100% en 360 árboles generados).
- Percepción visual en escenas generadas y fotogramas (readouts `vision`, `action`, `motion`).
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso en el sentido habitual.

## Casos de uso

- Enrutado de acciones GUI en agentes de navegador: el modelo consume el árbol de accesibilidad y devuelve la opción `click <id>` con su probabilidad, lo que permite al agente elegir control con una señal calibrada y auditable (100% en 360 árboles generados).
- Moderación de comentarios: evalúa categorías de toxicidad, insulto y amenaza sobre texto con probabilidades calibradas (AUROC 0,79 en 9.249 preguntas), adecuado para pipelines que necesitan umbrales ajustables en lugar de texto generado.
- Verificación de afirmaciones financieras: dado un estado con cifras parseables y una pregunta NLI, devuelve entailment/neutral/contradiction con 93,70% de acierto en 4.000 casos FinCalc.
- Clasificación de intenciones multilingüe: identifica una de las 60 intenciones MASSIVE sobre texto en 11 idiomas con 83,30% de precisión, útil como router previo a un LLM generativo.
- Localización de elementos en capturas: devuelve bounding box normalizado y probabilidad de presencia (IoU medio 0,996 en 480 cajas presentes), aplicable a automatización de documentos y pantallas.
- Análisis de fotogramas de vídeo: los readouts `vision`, `action` y `motion` permiten etiquetar o decidir sobre frames sin generar texto, con 99,79% en sí/no y score sobre escenas generadas.
- Control de robot simulado: predicción de estado de pinza (52,38% en 63 casos), útil como clasificador auxiliar en entornos Roboarm aunque con rendimiento limitado.

## Benchmarks y rendimiento

Panel emparejado de elección múltiple (test held-out, FP16 en dos T4):

| Dominio | Preguntas | Crev 0.5B | OpenJev 0.8B | OpenJev 2B |
|---|---:|---:|---:|---:|
| General | 560 | 83,75% | 46,61% | 65,54% |
| GUI | 360 | 100,00% | 67,78% | 88,06% |
| Documents | 4.303 | 92,68% | 51,50% | 53,94% |
| Streams | 423 | 92,91% | 56,50% | 65,72% |

El autor advierte que el panel usa formatos propios de tarea, que Crev fue entrenado con ejemplos separados de los mismos tipos de pregunta y que OpenJev no vio ninguno; 4.000 preguntas de documentos son FinCalc aprendidas con supervisión frente a zero-shot de OpenJev, y las pantallas GUI son generadas.

Resultados por fuente de test:

| Fuente | Preguntas | Métrica |
|---|---:|---:|
| MASSIVE intents, 11 idiomas | 32.201 | 83,30% accuracy |
| FinCalc financial claims | 4.000 | 93,70% accuracy |
| OpenAI moderation (sí/no por categoría) | 9.249 | 91,38% (AUROC 0,79) |
| Escenas generadas, cuatro primitivas | 2.880 | 93,44% choice, 99,79% sí/no y score, 100% box |
| Árboles de accesibilidad generados | 360 | 100,00% |
| iMet museum catalog classes | 1.533 | 45,99% |
| Roboarm gripper prediction | 63 | 52,38% |

Calibración: ECE de elección múltiple bajó de 0,0236 a 0,0136; sí/no quedó prácticamente igual (0,02009 → 0,02012). IoU medio de 0,996 en 480 cajas presentes. No se reportan MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 647,8M de parámetros en FP16 el peso ronda 1,3 GB, más activaciones de SmolVLM2-500M.
- GPU recomendadas: no hay recomendaciones oficiales; el autor entrenó y evaluó en Kaggle T4.
- Compatibilidad consumer: por tamaño debería caber en GPUs consumer con 4-8 GB, aunque no está verificado en la model card.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería es PyTorch con Transformers 5.20/5.27 y Python 3.12/3.13. Selección automática de dispositivo CUDA → Apple MPS → CPU, sobrescribible con `CREV_DEVICE`.
- Latencia y throughput: no disponibles. La inferencia se ejecuta en un único forward pass por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento panel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crev 0.5B | 647,8M (3,0M entrenables) | no disponible | 83,75% general, 100% GUI, 92,68% docs, 92,91% streams | MIT | Hugging Face (15 descargas) |
| OpenJev 0.8B | 0,8B | no disponible | 46,61% general, 67,78% GUI, 51,50% docs, 56,50% streams | no disponible | Hugging Face (AlexWortega/openjev) |
| OpenJev 2B | 2B | no disponible | 65,54% general, 88,06% GUI, 53,94% docs, 65,72% streams | no disponible | Hugging Face (AlexWortega/openjev) |

La comparación debe leerse con cautela: el panel es propio del autor, Crev fue entrenado con supervisión en formatos análogos y OpenJev en zero-shot.

## Limitaciones y advertencias

- Modelo muy estrecho: los cabezales visuales aprendieron códigos numéricos en escenas generadas, clases de catálogo del museo Met (46%) y un brazo robótico simulado (52%). El autor advierte explícitamente de no confiar en él fuera de los formatos documentados.
- Ejemplo de fallo documentado: preguntado "Where is the save button?" sobre una imagen en blanco, devuelve una caja con presencia 0,996.
- No es generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; cualquier uso que requiera generación debe combinarse con otro modelo.
- Release gate no cumplida: la calibración empeora ligeramente en sí/no agrupado y en slices de documentos (0,020088 → 0,020115); en streams sí/no obtuvo 119/120 frente a 120/120 de OpenJev 0.8B.
- Idioma: la model card declara solo inglés, aunque MASSIVE se evaluó en 11 idiomas; no hay garantía de cobertura multilingüe fuera de ese conjunto.
- Sesgos: no se documentan análisis de sesgo; los datasets de moderación (google/civil_comments) y MASSIVE pueden introducir sesgos de etiquetado.
- Alucinación: al devolver probabilidades sobre opciones cerradas, el riesgo se traslada a sobreconfianza en formatos no vistos; la invariante a reordenar opciones no garantiza corrección semántica.
- Licencia MIT permite uso comercial, pero el sistema depende de tres modelos base con sus propias licencias (SmolVLM2, multilingual-e5-small, DistilBERT-MNLI) que deben verificarse por separado.
- Repositorio de 0,0 GB y solo 15 descargas: ecosistema mínimo, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Crev-0.5B
- Código: https://github.com/Gitguy268/crev
- Resultados V3: https://github.com/Gitguy268/crev/blob/main/docs/V3_RESULTS.md
- Auditoría de checks emparejados: https://github.com/Gitguy268/crev/blob/main/evals/v3-audit.json
- Baseline OpenJev: https://huggingface.co/AlexWortega/openjev
- Modelo base SmolVLM2: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Modelo base E5: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo base DistilBERT MNLI: https://huggingface.co/kweinmeister/distilbert-mnli
