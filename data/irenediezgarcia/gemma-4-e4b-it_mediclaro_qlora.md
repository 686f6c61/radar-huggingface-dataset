# irenediezgarcia/Gemma-4-E4B-it_MEDICLARO_qLoRA

## Resumen

El modelo `irenediezgarcia/Gemma-4-E4B-it_MEDICLARO_qLoRA` es un adaptador LoRA cuantizado (qLoRA) entrenado sobre el modelo base `google/gemma-4-E4B-it`. Lo desarrollan Vicente Almazán Rogado e Irene Díez García en el marco de la Microcredencial Universitaria "Más allá de ChatGPT: crea, ajusta y entrena tus propios modelos de lenguaje" de la Universidad Carlos III de Madrid, y se comparte a través del Grupo HULAT. Su propósito es la simplificación de textos clínicos: transformar informes médicos con terminología especializada en lenguaje llano accesible a pacientes sin formación sanitaria, dentro del proyecto PlainHealth.

Técnicamente se trata de un adaptador PEFT (LoRA/QLoRA) de aproximadamente 0,1 GB, no de un modelo completo. El modelo base sobre el que se aplica es Gemma 4 E4B IT, de Google, con arquitectura transformer y variante "E4B" (effective 4B, presumiblemente con parámetros efectivos en torno a 4 mil millones). El adaptador se entrenó con el modelo base cargado en 4 bits (NF4 con cuantización doble), por lo que la inferencia requiere replicar esa configuración.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo de ajuste eficiente en recursos (entrenamiento y ejecución en una GPU Tesla T4 de aproximadamente 9 GB de VRAM); por otro, aborda un caso de uso sanitario concreto y socialmente útil, la adaptación de lenguaje médico a lenguaje comprensible, con una licencia Apache 2.0 que facilita su reutilización. El modelo está pensado para uso académico y de investigación, no para uso clínico directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E4B IT |
| Parametros totales | No disponible (adaptador de ~0,1 GB; el modelo base E4B no detalla recuento en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | qLoRA: base en 4 bits NF4 con cuantizacion doble (bitsandbytes) |
| Idiomas soportados | Espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado mediante qLoRA sobre `google/gemma-4-E4B-it`. Durante el entrenamiento, el modelo base se cargó cuantizado en 4 bits con el formato NF4 y cuantización doble (double quantization) de bitsandbytes, lo que reduce drásticamente el consumo de memoria y permite el ajuste en hardware modesto. El adaptador resultante se distribuye como pesos safetensors dentro de la librería PEFT.

La tarea de ajuste es la simplificación de textos clínicos (text-simplification, plain-language, clinical-notes) en español, orientada al proyecto PlainHealth del Grupo HULAT. La model card declara métricas de evaluación SARI y BERTScore como referencia para medir la calidad de la simplificación, aunque no se aportan valores numéricos en la información disponible. No se detalla el volumen ni la composición exacta del dataset de ajuste, ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Simplificación de textos clínicos: transforma informes médicos con terminología especializada en lenguaje llano y accesible.
- Generación de texto en español orientada a la reescritura controlada de documentos sanitarios.
- Adaptación de registro lingüístico: convierte expresiones técnicas en formulaciones comprensibles para pacientes.
- Capacidades heredadas del modelo base Gemma 4 E4B IT (generación de texto general, conversación), si bien el ajuste está especializado en simplificación clínica.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al español según la model card.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Simplificación de informes de alta hospitalaria: el modelo recibe el texto del informe y devuelve una versión en lenguaje llano que el paciente puede entender, manteniendo la estructura del documento original.
- Traducción de resultados analíticos a lenguaje comprensible: convierte valores y términos de laboratorio en explicaciones accesibles para personas sin formación sanitaria.
- Materiales de educación para pacientes: a partir de guías clínicas o prospectos, genera versiones simplificadas para folletos y webs de salud.
- Investigación en procesamiento de lenguaje clínico: sirve como línea base ajustada para experimentos de simplificación y evaluación con métricas SARI y BERTScore en el ámbito hispanohablante.
- Apoyo a la comunicación médico-paciente: genera borradores de explicaciones que el profesional sanitario revisa y valida antes de entregarlos.
- Prototipado académico de bajo coste: al ejecutarse en una GPU T4 de ~9 GB, permite experimentar con ajuste fino y despliegue en entornos docentes y de laboratorio sin infraestructura dedicada.
- Preprocesado en pipelines de documentación clínica: integrado como paso de reescritura previo a la revisión humana en flujos de gestión documental hospitalaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara el uso de las métricas SARI y BERTScore para evaluar la simplificación, pero no incluye valores numéricos ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en la configuración probada (modelo base en 4 bits NF4 más adaptador), según la model card (Tesla T4).
- GPU recomendadas: cualquier GPU con soporte CUDA; probado en Tesla T4. Para mayor throughput, GPU de gama alta como A100 o H100.
- GPU de consumo: cabe en tarjetas consumer con 12 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), siempre que se cargue el base en 4 bits.
- Opciones de despliegue: transformers + peft + bitsandbytes + accelerate; el adaptador puede fusionarse con el base para servir con vLLM o TGI, aunque no se documenta en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it_MEDICLARO_qLoRA | Adaptador sobre E4B (~0,1 GB) | No disponible | Simplificacion clinica en espanol | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | E4B | No disponible | Proposito general | No disponible en la informacion | Hugging Face |
| Modelos de simplificacion clinica en espanol | No disponible | No disponible | Simplificacion de textos medicos | Variable | No disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de perdida de significado médico: el modelo puede omitir, modificar o malinterpretar información clínica durante la simplificación.
- Terminología médica: puede simplificar de forma incorrecta términos especializados o sustituirlos por expresiones que no conservan su significado clínico.
- Alucinaciones: puede generar información no presente en el informe original.
- Negación e incertidumbre: puede no preservar distinciones como la presencia o ausencia de síntomas, diagnósticos sospechados o el grado de incertidumbre del profesional.
- Sesgos: los resultados pueden reflejar sesgos del modelo base o del conjunto de ajuste.
- Evaluación limitada: ajustado para una tarea concreta; no debe asumirse generalizable a todo tipo de documentación médica.
- Uso clínico restringido: no debe emplearse para diagnósticos, recomendaciones de tratamiento ni decisiones clínicas sin supervisión profesional.
- Privacidad: los documentos clínicos contienen datos sensibles; su tratamiento debe cumplir el RGPD.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma tiene sus propios términos que deben respetarse.
- Dependencia del base: requiere cargar `google/gemma-4-E4B-it` en 4 bits con bitsandbytes; no funciona como modelo autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/irenediezgarcia/Gemma-4-E4B-it_MEDICLARO_qLoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper de referencia citado (QLoRA): https://arxiv.org/abs/1910.09700
- Grupo HULAT, Universidad Carlos III de Madrid: https://hulat.inf.uc3m.es/
