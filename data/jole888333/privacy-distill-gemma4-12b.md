# jole888333/privacy-distill-gemma4-12b

## Resumen

privacy-distill-gemma4-12b es un modelo de lenguaje especializado en responder preguntas sobre protección de datos personales en croata, desarrollado por el usuario jole888333 como proyecto de fin de grado (završni rad) en diciembre de 2026. Se trata de un ajuste fino por destilación (SFT) del modelo base unsloth/gemma-4-12B-it, entrenado para responder exclusivamente a partir de pasajes adjuntos del RGPD (GDPR) y de la ley croata de aplicación (Zakon o provedbi Opće uredbe o zaštiti podataka, NN 42/18), citando cada afirmación con una referencia [n] y rechazando responder cuando la respuesta no está en los pasajes proporcionados.

El modelo resuelve un problema muy concreto: ofrecer un asistente legal local que no envía ninguna consulta a la nube, pensado para ejecutarse en un portátil con Ollama (por ejemplo, un Mac con 32 GB de RAM). Con 11.907.350.576 parámetros totales (aproximadamente 12B), el repositorio incluye una versión cuantizada GGUF Q4_K_M de unos 7,4 GB, además del adaptador LoRA (PEFT) sobre el modelo base.

Su relevancia radica en el enfoque de destilación black-box: el profesor DeepSeek V4.1 Flash generó respuestas a 2.406 preguntas sintéticas derivadas de 719 pasajes legales, que sirvieron para entrenar al estudiante mediante QLoRA. Es un prototipo de investigación, no un asesoramiento legal, y su licencia Apache 2.0 facilita la reutilización y el estudio del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B; no se detallan variantes MoE ni híbridas) |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la longitud máxima de entrenamiento fue de 3.072 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 7,4 GB); adaptador LoRA en precisión PEFT |
| Idiomas soportados | croata (hr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado y cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/gemma-4-12B-it, un transformer de aproximadamente 12B parámetros, y se ajusta mediante QLoRA con Unsloth: base en 4 bits, LoRA con r = 16, α = 16 aplicado a las proyecciones de atención y MLP, tasa de aprendizaje 2e-4, 2 épocas, batch efectivo de 8 y longitud máxima de 3.072 tokens. La pérdida se calcula únicamente sobre los tokens de la respuesta. El entrenamiento se realizó en una única NVIDIA RTX PRO 6000 (vast.ai) y se exportó a GGUF Q4_K_M.

La innovación principal es el pipeline de destilación black-box: el profesor DeepSeek V4.1 Flash respondió 2.406 preguntas sintéticas generadas a partir de 719 pasajes del RGPD y de la ley croata NN 42/18, con un prompt v2 que incluía razonamiento. Tras un proceso de limpieza automática se eliminaron 107 ejemplos, quedando 2.067 para entrenamiento y 232 para validación, con partición por artículo para evitar fuga de información. El modelo espera un prompt con instrucción de sistema, pasajes numerados y la pregunta en formato "PITANJE: …".

## Capacidades

- Generación de texto especializada en preguntas y respuestas sobre el RGPD y la ley croata NN 42/18.
- Respuesta fundamentada exclusivamente en los pasajes adjuntos, con cita [n] para cada afirmación.
- Rechazo explícito cuando la respuesta no está contenida en los pasajes proporcionados.
- Funcionamiento local sin envío de datos a la nube (privacidad por diseño).
- Soporte de despliegue mediante Ollama con un Modelfile que replica la plantilla de chat del entrenamiento.
- Capacidad multilingüe limitada al croata; no se documentan otras lenguas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think no mencionadas en la información disponible).

## Casos de uso

- Consulta interna de cumplimiento en empresas croatas: el modelo responde preguntas sobre obligaciones del RGPD citando el artículo correspondiente, siempre que se le adjunten los pasajes relevantes, lo que permite a un equipo legal verificar la fuente.
- Asistencia a delegados de protección de datos (DPO): uso como primer filtro para preguntas frecuentes sobre base jurídica del tratamiento, derechos del interesado o plazos, con rechazo cuando la consulta excede el corpus.
- Formación y divulgación: despliegue local en un portátil para talleres sobre protección de datos, sin riesgo de filtrar consultas de alumnos a servicios externos.
- Prototipado de asistentes legales verticales: el pipeline de destilación y el adaptador LoRA sirven como plantilla para construir asistentes equivalentes en otras jurisdicciones o normativas.
- Investigación académica sobre destilación: el repositorio documenta el proceso completo (generación de preguntas, limpieza, QLoRA, evaluación con juez automático), útil para reproducir o comparar metodologías.
- Evaluación de privacidad en despliegues edge: al ejecutarse con Ollama en hardware de consumo, permite validar arquitecturas de asistencia legal sin conexión en entornos con requisitos estrictos de soberanía del dato.
- Docencia universitaria: ejemplo práctico de ajuste fino con Unsloth y cuantización GGUF para asignaturas de IA aplicada.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test AZOP (76 preguntas de casos reales de la autoridad croata de protección de datos, no vistas en entrenamiento):

| Modelo | Rechazo correcto ↑ | Falso rechazo ↓ | Éxito ↑ | Juez (1–5) ↑ | Fidelidad ↑ | Calidad extremo a extremo ↑ |
|---|---|---|---|---|---|---|
| Gemma 4 12B sin entrenar | 1,00 | 0,54 | 0,44 | 3,41 | 1,00 | 0,24 |
| Este modelo (GGUF Q4_K_M) | 0,88 | 0,33 | 0,65 | 3,80 | 0,79 | 0,47 |
| Profesor DeepSeek (v2 + razonamiento) | 0,82 | 0,02 | 0,98 | 4,35 | 0,95 | 0,82 |

El éxito se define como responder y citar un pasaje que contiene la respuesta. El juez es GLM 5.3, calibrado contra 32 valoraciones humanas (dentro de ±1 punto en el 88 % de los casos). La calidad extremo a extremo cuenta como 0 el rechazo de una pregunta respondible. El conjunto de test es pequeño: diferencias inferiores a unos 10 puntos porcentuales no son fiables.

## Requisitos de hardware

- VRAM estimada para inferencia: la versión GGUF Q4_K_M ocupa aproximadamente 7,4 GB en disco; en ejecución requiere del orden de 8–10 GB de memoria (no se publica una cifra oficial de VRAM).
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA RTX PRO 6000. Para inferencia, una GPU con 12–16 GB de VRAM es suficiente para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); también se ejecuta en un Mac con 32 GB de RAM según la model card.
- Opciones de despliegue: Ollama (método documentado mediante Modelfile), llama.cpp y otros runners compatibles con GGUF; el adaptador LoRA puede cargarse con PEFT sobre el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| privacy-distill-gemma4-12b | ~12B | no disponible (entrenado a 3.072) | RGPD + ley croata, QA con citas | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| unsloth/gemma-4-12B-it (base) | ~12B | no disponible | Propósito general, multilingüe | según modelo base (no detallada) | Hugging Face |
| DeepSeek V4.1 Flash (profesor) | no disponible | no disponible | Propósito general con razonamiento | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables fuera de los incluidos en la evaluación AZOP recogida en la model card.

## Limitaciones y advertencias

- Solo conoce el RGPD y la ley croata NN 42/18 (719 pasajes); las preguntas que dependen de otras leyes deberían rechazarse, pero puede fallar en ese rechazo.
- Puede errar matices jurídicos: por ejemplo, no siempre indica que la oposición al marketing directo es incondicional.
- Más errores ortográficos en croata tras la cuantización a 4 bits: las respuestas con palabras desconocidas pasan del 8 % al 18 %.
- Solo admite preguntas individuales, sin historial de conversación.
- Las multas de la ley están en kunas y no se actualizaron tras la adopción del euro.
- Es un prototipo de investigación y no constituye asesoramiento legal.
- El conjunto de evaluación es pequeño (76 preguntas), por lo que las diferencias inferiores a 10 puntos porcentuales no son fiables.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones del modelo Gemma 4 original para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/jole888333/privacy-distill-gemma4-12b
- Modelo base: https://huggingface.co/unsloth/gemma-4-12B-it
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
