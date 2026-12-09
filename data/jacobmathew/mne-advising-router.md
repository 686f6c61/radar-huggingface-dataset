# jacobmathew/mne-advising-router

## Resumen

El modelo `jacobmathew/mne-advising-router` es un clasificador de texto de cinco categorías construido como adaptador LoRA sobre TinyLlama-1.1B-Chat. Lo desarrolla Jacob Mathew en el contexto de un trabajo de clase (INFO 642) y su función concreta es enrutar preguntas de estudiantes de la titulación MNE (Mecánica y Energía, presumiblemente) hacia una de cinco etiquetas: requisitos de titulación, prerrequisitos, política de notas, sustitución de asignaturas o derivación a un asesor humano. No es un modelo generativo en el sentido habitual, sino una cabeza de clasificación de secuencias sobre un transformer causal de 1.100 millones de parámetros.

La relevancia del modelo es acotada y de carácter demostrativo: sirve como pieza de un pipeline de asesoría académica en el que la clasificación decide si la pregunta la responde un agente automático o se escala a una persona. El entrenamiento se hizo sobre 250 preguntas sintéticas generadas con ayuda de IA, con 35 de entrenamiento, 5 de validación y 10 de test por categoría, lo que da un conjunto de test de solo 50 ejemplos. La precisión reportada es del 60% en test (30 de 50), con un 72% en validación (18 de 25).

Arquitectónicamente es un TinyLlama (transformer decoder-only de 1.1B parámetros y 2.048 tokens de contexto) con LoRA de rango 8, alpha 16 y dropout 0,05 sobre las proyecciones de atención q_proj, k_proj, v_proj y o_proj, más una cabeza de clasificación de cinco clases entrenada y guardada aparte. Los parámetros entrenables suman 2.263.040, aproximadamente el 0,2183% del modelo base. La licencia no está declarada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama-1.1B-Chat) con adaptador LoRA y cabeza de clasificación de secuencias de 5 clases |
| Parámetros totales | 1.100.000.000 (modelo base) + 2.263.040 entrenables (adaptador + cabeza) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (heredada de TinyLlama-1.1B-Chat) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de PEFT, pero no documentada por el autor) |
| Idiomas soportados | inglés (declarado en la model card como `en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA + cabeza de clasificación) |

## Arquitectura y entrenamiento

El modelo parte de `TinyLlama/TinyLlama-1.1B-Chat-v1.0`, un transformer decoder-only de 1.1B parámetros con 2.048 tokens de contexto entrenado sobre 3 billones de tokens según la documentación pública del modelo base. Sobre él se aplica un adaptador LoRA de rango 8, alpha 16 y dropout 0,05 en las cuatro proyecciones de atención (q, k, v, o), y se añade una cabeza lineal de clasificación de cinco clases que se entrena junto con el adaptador. No se hace fine-tuning completo del modelo base.

Los datos de entrenamiento son 250 preguntas sintéticas de estudiantes, 50 por categoría, generadas con asistencia de IA y sin conversaciones reales. El reparto es de 175 preguntas de entrenamiento, 25 de validación y 50 de test, agrupando por patrones de frase para evitar filtración entre splits. El entrenamiento usó 3 épocas, batch size 8 y learning rate 0,0002. No se documenta uso de RLHF, DPO ni datos humanos reales. La innovación técnica es mínima: se trata de una aplicación estándar de PEFT para clasificación, sin decodificación especulativa ni mecanismos de atención alternativos.

## Capacidades

- Clasificación de texto en cinco categorías cerradas: `degree_requirements`, `prerequisites`, `grade_policy`, `course_substitution` y `advisor_needed`.
- Enrutamiento de preguntas de asesoría académica hacia un agente de respuesta o hacia derivación a un asesor humano.
- Salida de una puntuación de confianza softmax por clase, utilizable como umbral de derivación (el autor probó un corte de 0,60 en validación).
- Funcionamiento en CPU: el autor verificó la recarga del adaptador, la cabeza y el tokenizador en una sesión limpia de Colab sobre CPU.
- No soporta generación de texto libre, tool calling, function calling, razonamiento multi-paso, visión, audio ni capacidades de agente más allá del enrutamiento.
- Capacidad multilingüe: solo inglés declarado; sin evaluación en otros idiomas.

## Casos de uso

- Enrutamiento de preguntas en un chatbot de asesoría académica: el clasificador recibe la pregunta del estudiante y decide si va al agente que consulta el catálogo de asignaturas o a un asesor humano. Es adecuado por su latencia baja y su tamaño reducido, aunque la precisión del 60% en test limita su uso sin revisión humana.
- Triaje previo en un sistema de tickets de un departamento universitario: cada mensaje entrante se etiqueta con una de las cinco categorías para asignarlo a la cola correcta, con derivación automática a `advisor_needed` cuando la confianza supera un umbral configurable.
- Filtro de seguridad en flujos de aprobación: cualquier pregunta clasificada como `advisor_needed` (firmas, overrides, situaciones personales) se bloquea para respuesta automática y se escala, evitando que un agente generativo conteste decisiones que requieren una persona.
- Prototipo educativo de PEFT: sirve como ejemplo reproducible de fine-tuning con LoRA para clasificación de secuencias sobre un modelo causal pequeño, útil en cursos de NLP o talleres de despliegue de adaptadores.
- Preprocesado en pipelines RAG de asesoría: la etiqueta predicha puede seleccionar qué subconjunto de documentos (reglamento de notas, catálogo de prerrequisitos, políticas de transferencia) se recupera antes de la generación de la respuesta.
- Clasificación de bajo coste en entornos sin GPU: al ser un adaptador sobre 1.1B y funcionar en CPU, puede desplegarse en un servidor modesto o en un portátil para demos y pruebas de integración.
- No es adecuado para conceder sustituciones de asignaturas, confirmar elegibilidad de graduación ni tomar decisiones de inmigración o estado de matrícula, según advierte el propio autor.

## Benchmarks y rendimiento

El autor reporta resultados sobre su propio conjunto de test de 50 preguntas sintéticas. No hay resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Modelo / configuración | Precisión en test (50 preguntas) |
|---|---|
| LoRA sobre TinyLlama (este modelo) | 60% (30/50) |
| BART zero-shot | 56% |
| TinyLlama con prompting | 36% |
| GPT-OSS 120B vía API | no ejecutado (sin clave de Groq en la sesión) |

Desglose por categoría en el conjunto de test:

| Categoría | Aciertos | Precisión |
|---|---:|---|
| degree_requirements | 4 de 10 | 40% |
| prerequisites | 5 de 10 | 50% |
| grade_policy | 7 de 10 | 70% |
| course_substitution | 6 de 10 | 60% |
| advisor_needed | 8 de 10 | 80% |

En validación (25 preguntas) la precisión fue del 72% (18/25). Con umbral de confianza 0,60 se retuvieron 23 preguntas y se acertaron 17, con 2 derivadas; el autor señala que el umbral deja pasar predicciones incorrectas. La confusión principal se da entre `degree_requirements` y `prerequisites` (6 preguntas de requisitos predichas como prerrequisitos y 5 en sentido inverso), y 4 preguntas de sustitución predichas como prerrequisitos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en fp16 para el modelo base de 1.1B, más el adaptador (unos 9 MB en fp32) y la cabeza de clasificación. En cuantización de 8 bits baja a ~1,1 GB y en 4 bits a ~0,6 GB, aunque el autor no documenta cuantizaciones probadas.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; también funciona en CPU, como verificó el autor en Colab.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: PEFT + Transformers con `AutoModelForSequenceClassification` y `PeftModel`; el adaptador se carga junto con la cabeza guardada. No hay integración documentada con vLLM, llama.cpp, Ollama o TGI, que están orientados a generación y no a clasificación de secuencias con cabeza custom.
- Latencia y throughput: no disponibles. Por el tamaño del modelo (1.1B) y la tarea (una pasada de forward sin generación), se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mne-advising-router (este) | 1.1B + 2,26M entrenables | 2.048 | Clasificación 5 clases | 60% test / 72% validación | no disponible | Hugging Face (45 descargas) |
| BART zero-shot | ~0,4B (según variante) | 1.024 | Clasificación zero-shot | 56% test | MIT (según variante) | Hugging Face |
| TinyLlama-1.1B-Chat con prompting | 1.1B | 2.048 | Clasificación por prompt | 36% test | Apache 2.0 (modelo base) | Hugging Face |
| GPT-OSS 120B vía API | 120B | no disponible | Clasificación por prompt | no ejecutado | no disponible | API (Groq) |

La comparación es la que reporta el propio autor sobre su conjunto de test de 50 preguntas; no hay evaluación independiente. El modelo base TinyLlama-1.1B-Chat está publicado con licencia Apache 2.0, pero la licencia del adaptador y de la cabeza no se declara.

## Limitaciones y advertencias

- Prototipo de aula entrenado con 250 preguntas sintéticas; no evaluado con conversaciones reales de estudiantes.
- Precisión del 60% en el conjunto de test de 50 preguntas, con solo 10 ejemplos por categoría; el intervalo de confianza es muy amplio y los resultados no son concluyentes.
- Confusión sistemática entre `degree_requirements` y `prerequisites`, y de `course_substitution` con `prerequisites`.
- La puntuación de confianza es un softmax del modelo, no una probabilidad calibrada de acierto; un valor alto no garantiza una clasificación correcta.
- El umbral de 0,60 probado en validación deja pasar predicciones incorrectas; el flujo necesita comprobación documental y revisión humana.
- No debe usarse para conceder sustituciones de asignaturas, confirmar elegibilidad de graduación ni tomar decisiones de inmigración o estado de matrícula.
- Solo inglés declarado; sin evaluación multilingüe.
- Licencia no declarada: no hay autorización explícita para uso comercial y conviene contactar con el autor antes de cualquier despliegue en producción.
- Sin datos de sesgos; al entrenarse con datos sintéticos generados por IA, puede heredar sesgos de ese proceso de generación.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto libre), pero sí de clasificación errónea en preguntas ambiguas o fuera de las cinco categorías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jacobmathew/mne-advising-router
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Librería PEFT: https://huggingface.co/docs/peft
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales del autor.
