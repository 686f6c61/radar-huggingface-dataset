# JohnWang10086/BM-OPL-GS1-0.8B

## Resumen

BM-OPL-GS1-0.8B es un adaptador LoRA de clasificación de texto sobre el modelo base bigai/GS1-0.8B (0,8 mil millones de parámetros), publicado por el usuario JohnWang10086. Su propósito es puntuar diálogos de consejería psicológica y de líneas de ayuda (helplines) devolviendo distribuciones de probabilidad sobre conceptos clínicos definidos en una ontología propia denominada SWDO (Social-Work and Counseling Dialogue Ontology), en lugar de generar respuestas de consejería.

El modelo implementa lo que el autor llama Bregman-Martingale Ontology-Projected Learning (BM-OPL), un método que ajusta las probabilidades predichas para satisfacer reglas lógicas entre conceptos (por ejemplo, que la probabilidad de "pregunta abierta" no supere la de "pregunta") y que distingue entre etiquetas no anotadas en un corpus e información insuficiente en la conversación. Es relevante porque aborda un problema práctico en NLP clínico: la calibración y la coherencia lógica de las predicciones en dominios con anotaciones parciales y jerárquicas.

El repositorio ocupa 0,1 GB e incluye el adaptador LoRA (rank 16, alpha 32), una cabeza de predicción en PyTorch (`decision_head.pt`) y ficheros de configuración y catálogo de etiquetas en inglés y chino. No registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base bigai/GS1-0.8B con adaptador LoRA (PEFT); cabeza de predicción adicional en PyTorch |
| Parámetros totales | 0,8B en el modelo base; adaptador LoRA de rank 16, alpha 32 (número exacto de parámetros del adaptador no disponible) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés, chino, coreano, japonés y español |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors para el adaptador LoRA; `decision_head.pt` (PyTorch) para la cabeza de predicción; `bmopl_config.json` y `label_catalog.json` como configuración |

## Arquitectura y entrenamiento

El modelo se compone del backbone bigai/GS1-0.8B (0,8B parámetros) adaptado mediante LoRA con rank 16 y alpha 32, más una cabeza de predicción almacenada en un único fichero PyTorch. La inferencia requiere cargar de forma conjunta el modelo base, el adaptador y la cabeza de predicción correspondiente. El repositorio no incluye detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni procesos de RLHF o DPO.

La innovación técnica principal es BM-OPL: un esquema de aprendizaje que considera qué etiquetas registra cada fuente (anotación parcial) y proyecta las probabilidades mediante un proyector de Bregman (`SWDOBregmanProjector`) con reglas de polítopo (`build_swdo_polytope`) para que las puntuaciones respeten relaciones lógicas jerárquicas entre conceptos. El método distingue la ausencia de anotación en el corpus de la insuficiencia de evidencia en la conversación. El código público incluye funciones de proyección y de pérdida, aunque el autor advierte que la inferencia de extremo a extremo requiere definiciones adicionales no publicadas, como `ORDINAL_SCORE_SPECS`.

El modelo produce tres tipos de salida: `choice3` (probabilidades de presencia, ausencia e información insuficiente), `noul` (una única probabilidad para conductas observables) y `score` (distribución sobre los niveles ordenados de una escala especificada). La ontología SWDO cubre 150 conceptos evaluables: 48 conceptos core y 102 extendidos.

## Capacidades

- Clasificación de texto clínico: asignación de probabilidades sobre conceptos de la ontología SWDO en diálogos de consejería y líneas de ayuda.
- Distinción entre presencia, ausencia e información insuficiente mediante la salida `choice3`.
- Proyección probabilística sujeta a reglas lógicas jerárquicas entre conceptos (por ejemplo, subtipos frente a conceptos padre).
- Seguimiento de cómo cambia la evidencia a lo largo de los turnos de una conversación.
- Evaluación de conductas observables del consejero, como preguntas abiertas o cerradas (`noul`).
- Puntuación ordinal sobre escalas definidas (`score`).
- Capacidad multilingüe según los idiomas declarados (en, zh, ko, ja, es).
- No genera respuestas de consejería ni texto libre: su salida es exclusivamente probabilística.

## Casos de uso

- Supervisión de calidad en servicios de consejería: el modelo puntúa conversaciones reales e identifica qué proporción de ellas contiene preguntas abiertas, cerradas u otras conductas registradas en la ontología, permitiendo a los supervisores priorizar qué sesiones requieren revisión humana.
- Investigación en NLP clínico: análisis agregado de corpus de diálogos con distribuciones de probabilidad calibradas por concepto, útil para estudios sobre técnicas de intervención o sobre la evolución de la conducta del consejero a lo largo de una sesión.
- Filtrado y enrutado de líneas de ayuda: al devolver probabilidad de información insuficiente, el sistema puede marcar sesiones con documentación incompleta y derivarlas a revisión antes de incluirlas en informes estadísticos.
- Detección de conceptos ausentes en transcripciones: la salida `choice3` permite distinguir entre la ausencia documentada de un concepto y la falta de evidencia para juzgarlo, lo que evita interpretar la incertidumbre como negación.
- Evaluación de protocolos formativos: aplicando el modelo a grabaciones de una cohorte antes y después de una formación, se pueden comparar las distribuciones de conceptos observables (como preguntas abiertas) entre condiciones.
- Análisis multilingüe de diálogos de ayuda en inglés, chino, coreano, japonés y español, siempre que se verifique la calibración en cada idioma antes de usarlo, tal como el autor advierte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye experimentos numéricos de evaluación (calibración, precisión por concepto, F1, etc.); el único dato cuantitativo es el ejemplo de proyección con puntuaciones sintéticas (0,944 / 0,519 / 0,425) que ilustra la aplicación del proyector de Bregman, no el rendimiento real del modelo.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,8B en precisión completa requiere aproximadamente 1,6 GB de VRAM (0,8B × 2 bytes), más el adaptador LoRA y la cabeza de predicción, que son ligeros; en cuantización a 8 bits rondaría 0,8 GB y a 4 bits aproximadamente 0,5 GB (estimación calculada a partir del tamaño, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 2-4 GB de VRAM, como RTX 3060, RTX 4060 o similares; también funcionaría en CPU para volúmenes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual con capacidad suficiente para un modelo de 0,8B.
- Opciones de despliegue: la carga debe hacerse mediante PEFT (Hugging Face Transformers con `peft`), que soporta el adaptador LoRA. No se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el autor advierte que un cargador que solo busque ficheros `*.safetensors` omitirá la cabeza de predicción en `decision_head.pt`. La inferencia de extremo a extremo requiere definiciones no publicadas en el código de referencia, según la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-GS1-0.8B | 0,8B (base) + LoRA | No disponible | Clasificación clínica con proyección lógica | Apache 2.0 | Hugging Face y GitHub del autor |
| bigai/GS1-0.8B (modelo base) | 0,8B | No disponible | Generación de texto general | No disponible | Hugging Face |
| Otros clasificadores de diálogos clínicos | No disponible | No disponible | Clasificación | No disponible | No disponible |

La comparativa con alternativas específicas de clasificación clínica con calibración no está disponible en la información proporcionada; el modelo más directamente comparable es el backbone bigai/GS1-0.8B, sobre el que este checkpoint añade el adaptador y la cabeza de predicción con proyección lógica.

## Limitaciones y advertencias

- El modelo no genera respuestas de consejería; su uso está restringido a puntuación y clasificación.
- El autor advierte explícitamente que no debe usarse para diagnóstico autónomo ni para tomar decisiones de crisis; solo es adecuado para investigación y revisión por parte de supervisores formados.
- La calibración, las tasas de error y la carga de trabajo de revisión deben verificarse en el contexto real de uso antes de desplegarlo.
- La cobertura del catálogo de 150 conceptos no implica precisión: el propio autor señala que la pertenencia al catálogo no mide la exactitud para una etiqueta concreta, y que algunos conceptos core carecen de observaciones directas en el entrenamiento.
- La inferencia de extremo a extremo depende de definiciones ausentes del código público (por ejemplo, `ORDINAL_SCORE_SPECS`), lo que dificulta la reproducción sin acceso a ese código privado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada, aunque al tratarse de una tarea probabilística de clasificación el riesgo principal es de mala calibración y falsos negativos, no de generación inventada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las limitaciones éticas y clínicas descritas por el autor deben respetarse igualmente.
- Los corpus clínicos restringidos no están incluidos en la distribución.
- El modelo multilingüe declara cinco idiomas, pero no hay datos de evaluación por idioma; el español es uno de los idiomas declarados, sin confirmación de rendimiento específico.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-GS1-0.8B
- Repositorio de código y ejemplos BM-OPL: https://github.com/ZeqiangWangAI/BM-OPL
- Checkpoints: https://github.com/ZeqiangWangAI/BM-OPL#checkpoints
- Archivos del modelo: https://huggingface.co/JohnWang10086/BM-OPL-GS1-0.8B/tree/main
- Catálogo de etiquetas bilingüe: https://huggingface.co/JohnWang10086/BM-OPL-GS1-0.8B/blob/main/label_catalog.json
- Modelo base bigai/GS1-0.8B: https://huggingface.co/bigai/GS1-0.8B
