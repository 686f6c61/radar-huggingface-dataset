# jcmps/medreason-8b-medcasereasoning-sft

## Resumen

MedReason-8B fine-tuned on MedCaseReasoning es un ajuste fino completo de UCSC-VLAA/MedReason-8B, un modelo de 8.030.261.248 parametros derivado de Llama 3.1 8B, especializado en razonamiento clinico y diagnostico medico. Lo desarrolla el usuario jcmps y se entrenó sobre el split de entrenamiento del dataset zou-lab/MedCaseReasoning siguiendo la receta del articulo MedCaseReasoning (arXiv 2505.11733).

El modelo resuelve el problema de generar razonamiento clinico estructurado y trazable: se le entrena para emitir una cadena de razonamiento numerada y convertida en narrativa dentro de etiquetas think y el diagnostico final dentro de etiquetas answer. Es relevante porque demuestra la reproducibilidad de la receta del paper sobre un modelo base abierto de 8B, con pesos en bf16 y licencia Apache 2.0 (sujeta ademas a la Llama 3.1 Community License por herencia del modelo base).

El ajuste se realizo con pesos completos (no LoRA) mediante el trainer FSDP SFT de verl v0.3.0.rc0, 3 epocas, learning rate 2e-5, batch global 256, perdida solo sobre la respuesta y secuencias de hasta 1.536 tokens, con 12.951 ejemplos de entrenamiento y 131 de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con secuencias de hasta 1.536 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (sujeta ademas a Llama 3.1 Community License) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base UCSC-VLAA/MedReason-8B, que a su vez deriva de Llama 3.1 8B: un transformer decoder-only denso de 8.030.261.248 parametros. No se dispone de informacion detallada sobre la composicion del dataset de preentrenamiento del modelo base ni sobre si MedReason-8B incorporo etapas de RLHF o DPO; la informacion disponible solo documenta el ajuste fino supervisado realizado por jcmps.

El entrenamiento de este checkpoint es un SFT de pesos completos con verl v0.3.0.rc0 (FSDP SFT trainer), 3 epocas, learning rate 2e-5, batch global 256, perdida calculada unicamente sobre la respuesta y secuencias de hasta 1.536 tokens, sobre 12.951 ejemplos de entrenamiento y 131 de validacion. Los datos proceden del split de entrenamiento de zou-lab/MedCaseReasoning (revision 469a5365bc534b5b2b9cfbc52b2ef2a10f43a339): los puntos de razonamiento numerados de cada caso se unieron en una narrativa mediante el Prompt 4 del paper (generado con claude-haiku-5-5) y el modelo se entreno a responder al Prompt 6 incluyendo el razonamiento unido dentro de etiquetas think y el diagnostico final dentro de etiquetas answer. Los pesos se publican en bf16.

## Capacidades

- Generacion de texto en ingles con foco en razonamiento clinico y diagnostico medico.
- Produccion de cadenas de razonamiento estructuradas dentro de etiquetas think y respuesta final dentro de etiquetas answer.
- Razonamiento multi-paso orientado a casos clinicos (analisis de sintomas, historial y datos del paciente hasta el diagnostico).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (tag language: en).
- Capacidades especiales: no se documentan vision, audio ni modo de pensamiento adicional distinto de las etiquetas think/answer del formato de entrenamiento.

## Casos de uso

- Asistencia al diagnostico diferencial en entornos de formacion clinica: el modelo genera una cadena de razonamiento trazable dentro de etiquetas think y un diagnostico final dentro de etiquetas answer, lo que permite a estudiantes y tutores revisar el proceso, no solo el resultado.
- Generacion de explicaciones clinicas para casos de estudio: dado un caso de MedCaseReasoning, el modelo produce una narrativa razonada que puede usarse como material docente o como borrador de informe.
- Evaluacion comparativa de modelos medicos: sirve como checkpoint de referencia para reproducir la receta del paper MedCaseReasoning (arXiv 2505.11733) y comparar el efecto del SFT sobre el modelo base.
- Investigacion en razonamiento verificable: el formato think/answer facilita extraer y auditar la cadena de razonamiento de forma automatica en pipelines de evaluacion.
- Prototipado de sistemas de apoyo a la decision con revision humana: el modelo puede integrarse en un flujo donde un profesional revisa tanto el razonamiento como el diagnostico propuesto antes de cualquier uso.
- Fine-tuning adicional o destilacion: al ser un modelo denso de 8B con pesos abiertos en safetensors y licencia Apache 2.0, puede servir de punto de partida para ajustes en subdominios clinicos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para pesos (8.030.261.248 parametros x 2 bytes), mas memoria para el contexto y el runtime; en cuantizacion de 8 bits se situaria en torno a 8-9 GB y en 4 bits en torno a 4-5 GB (estimaciones, no datos publicados).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo en bf16 encaja en GPU de 24 GB o superiores (por ejemplo, A10G, L4 de 24 GB, RTX 4090) y en A100/H100 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en bf16 y en tarjetas de 12-16 GB con cuantizacion (estimacion).
- Opciones de despliegue: no se documentan en la informacion proporcionada; al publicarse en safetensors con arquitectura Llama, es compatible con runtimes habituales para modelos Llama, aunque no hay confirmacion en la ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jcmps/medreason-8b-medcasereasoning-sft | 8.030.261.248 | no disponible | Razonamiento clinico con SFT sobre MedCaseReasoning | apache-2.0 (mas Llama 3.1 Community License) | Hugging Face |
| UCSC-VLAA/MedReason-8B | 8B (derivado de Llama 3.1 8B) | no disponible | Razonamiento medico (modelo base) | no disponible en la informacion proporcionada | Hugging Face |
| Llama 3.1 8B | 8B | no disponible en la informacion proporcionada | Modelo generalista | Llama 3.1 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Llama 3.1 8B y entrenarse solo en ingles, hereda los sesgos del modelo base y del dataset MedCaseReasoning.
- Riesgo de alucinacion: relevante en un dominio clinico; el modelo puede generar razonamientos plausibles pero incorrectos y diagnosticos erroneos. No debe usarse como sustituto de juicio clinico profesional.
- Limitaciones de contexto e idioma: solo ingles; el entrenamiento uso secuencias de hasta 1.536 tokens, por lo que el comportamiento mas alla de esa longitud no esta validado en la informacion disponible.
- Restricciones de licencia: Apache 2.0, pero el modelo base deriva de Llama 3.1 8B y su uso esta sujeto tambien a la Llama 3.1 Community License, que impone condiciones adicionales (por ejemplo, en despliegues con mas de 700 millones de usuarios mensuales).
- Caveats para produccion: checkpoint con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni pipeline declarado; el dataset de entrenamiento es pequeno (12.951 ejemplos) y la validacion consta de solo 131 ejemplos. No apto para uso clinico real sin evaluacion externa y supervision profesional.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jcmps/medreason-8b-medcasereasoning-sft
- Modelo base: https://huggingface.co/UCSC-VLAA/MedReason-8B
- Dataset: https://huggingface.co/datasets/zou-lab/MedCaseReasoning
- Codigo: https://github.com/jcmps/diagnostic-reranking-privileged-traces (carpeta `medreason/`)
- Paper de referencia: arXiv 2505.11733 (MedCaseReasoning)
