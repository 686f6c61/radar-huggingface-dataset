# 99xy/CoroAgent

## Resumen

CoroAgent es un framework de doble agente construido sobre CoroFound, un modelo fundacional visión-lenguaje 3D especializado en arterias coronarias. Lo desarrolla el usuario 99xy y convierte imágenes de angiotomografía coronaria computarizada (CCTA) en informes estructurados, evaluaciones de riesgo longitudinales y planes de manejo basados en guías clínicas. El componente central, CoroFoundCLIP, combina un codificador de imagen Swin Transformer 3D con un codificador de texto BERT, ambos en PyTorch.

El modelo se entrena en dos etapas: la primera aprende priors cardíacos generales a partir de TC de tórax sin contraste a gran escala, y la segunda aprende representaciones específicas de coronarias a partir de CCTA, con supervisión a nivel de vaso (LM, LAD, LCX, RCA) y una señal de supervisión denominada *unreality*. El codificador de imagen congelado de 1024 dimensiones se transfiere a tareas posteriores como detección de placa y estenosis, reestenosis intra-stent, progresión rápida de placa y predicción de eventos cardiovasculares adversos mayores (MACE).

Es relevante porque aborda un problema clínico concreto —la lectura y cuantificación de CCTA— con un enfoque fundacional multimodal en 3D, un área donde la mayoría de los modelos visión-lenguaje siguen siendo 2D. El repositorio ocupa 2,0 GB y contiene los checkpoints de ambas etapas más un clasificador MACE de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer 3D (codificador de imagen) + BERT (codificador de texto), estilo CLIP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other (sin detallar en la informacion disponible) |
| Formato de pesos | safetensors (CoroFound stage 1 y 2) y .pth (clasificador MACE) |

## Arquitectura y entrenamiento

CoroFoundCLIP es un modelo contraste imagen-texto con un codificador visual Swin Transformer 3D que procesa volúmenes de TC y un codificador textual BERT. El entrenamiento se divide en dos etapas. La etapa 1 se realiza sobre TC de tórax sin contraste a gran escala y aprende priors cardíacos generales mediante una reestructuración de informes centrada en el corazón y una pérdida InfoNCE ponderada por relevancia cardíaca. La etapa 2 parte de los pesos de la etapa 1 y se entrena sobre CCTA con InfoNCE global más una supervisión a nivel de vaso (*unreality*) sobre las arterias LM, LAD, LCX y RCA.

El codificador de imagen resultante, de 1024 dimensiones, se congela y se transfiere a tareas posteriores mediante cabezas MLP específicas (CoroFoundClassifier). El framework CoroAgent añade una capa de puntuación de informes que mapea intervalos de probabilidad adaptativos a una puntuación de riesgo 0/1/2 y a un plan de manejo. El repositorio no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Codificación visión-lenguaje 3D de volúmenes CCTA y TC de tórax sin contraste.
- Generación de informes estructurados a partir de imágenes coronarias.
- Evaluación de riesgo longitudinal y planes de manejo guiados por guías clínicas mediante el framework de doble agente.
- Detección a nivel de vaso de placa y estenosis en LM, LAD, LCX y RCA.
- Detección de reestenosis intra-stent y de progresión rápida de placa.
- Predicción de eventos cardiovasculares adversos mayores (MACE) mediante clasificador posterior.
- Puntuación de riesgo categórica (0/1/2) a partir del mapeo adaptativo de intervalos de probabilidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: el framework se describe como de doble agente, sin detallar el protocolo.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Triaje de CCTA en radiología: el codificador 3D procesa el volumen completo y genera un informe estructurado preliminar, lo que permite priorizar estudios con estenosis significativa antes de la lectura del especialista.
- Cuantificación de estenosis por vaso: la supervisión a nivel de LM, LAD, LCX y RCA permite clasificar cada territorio arterial de forma independiente y agregar el resultado en el informe.
- Seguimiento longitudinal de placa: el clasificador posterior sobre el codificador congelado permite comparar estudios sucesivos y detectar progresión rápida de placa en pacientes con enfermedad conocida.
- Predicción de MACE: el checkpoint `corofound_downstream_mace.pth` sirve como base para estimar el riesgo de eventos adversos mayores y alimentar la puntuación de riesgo 0/1/2.
- Seguimiento de reestenosis intra-stent: el modelo se transfiere a la detección de reestenosis en pacientes con stent previo, un escenario de seguimiento habitual en cardiología intervencionista.
- Investigación en imágenes cardíacas: el codificador congelado de 1024 dimensiones puede reutilizarse como extractor de características para nuevas tareas downstream sin reentrenar la parte visual.
- Generación de planes de manejo: la capa de puntuación de informes traduce la probabilidad del modelo en una recomendación de manejo alineada con guías, útil como borrador para revisión clínica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 2,0 GB, pero el tamaño de los pesos por checkpoint y el consumo en inferencia 3D no se detallan.
- GPU recomendadas: no disponible. El procesamiento de volúmenes TC 3D con Swin Transformer suele requerir GPUs con memoria amplia, pero no hay especificación del autor.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: PyTorch como framework base; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo visión-lenguaje 3D).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (visión-lenguaje 3D para CCTA) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La licencia es "other" y no se detalla su texto, por lo que el uso comercial requiere consultar los términos exactos del autor antes de cualquier despliegue.
- Es un modelo de investigación clínica: no se documenta validación regulatoria ni certificación como dispositivo médico.
- Riesgo de alucinación en la generación de informes: la información disponible no cuantifica la fiabilidad de los textos generados.
- No se detallan sesgos demográficos ni de adquisición (fabricante de escáner, protocolo de contraste) del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso comunitario ni de replicación independiente.
- El número de parámetros, la longitud de contexto y los detalles de cuantización no están disponibles, lo que dificulta planificar el despliegue.
- El framework de doble agente no describe el protocolo de interacción ni las herramientas disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/99xy/CoroAgent
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
