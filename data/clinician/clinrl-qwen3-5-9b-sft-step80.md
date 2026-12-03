# Clinician/ClinRL-Qwen3.5-9B-SFT-step80

## Resumen

ClinRL-Qwen3.5-9B-SFT-step80 es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos sobre Qwen3.5-9B, desarrollado por el usuario Clinician. El modelo está especializado en razonamiento clínico por etapas: recibe la información de un caso médico tal como se ha revelado hasta un punto de decisión concreto y genera un diagnóstico diferencial, un razonamiento clínico breve y las siguientes acciones a realizar (historia, exploración, laboratorio, imagen, tratamiento, etc.). El problema que aborda es el de la toma de decisiones clínicas incrementales, donde el médico solo dispone de la evidencia divulgada hasta el momento y debe actualizar sus hipótesis sin comprometerse prematuramente con un diagnóstico final.

El modelo se entrenó sobre puntos de decisión del dataset ClinTRACE y se exporta como pesos fusionados en safetensors junto con el tokenizador y la configuración. Cuenta con 9.409.813.744 parámetros totales y un tamaño de repositorio de 18,8 GB. El checkpoint seleccionado corresponde al paso 80 de entrenamiento, con una pérdida de validación de 1,4394. El entrenamiento y la evaluación de ejemplo se realizaron con la plantilla de chat de Qwen y el modo de razonamiento desactivado (etiquetas think deshabilitadas).

Se trata de un checkpoint de investigación orientado a la evaluación en benchmarks, no a uso clínico. El propio autor advierte que el modelo puede emitir JSON malformado, puede omitir acciones que los expertos incluyeron en la discusión del caso y que la pequeña comparación pareada en el conjunto de desarrollo no estableció una mejora en la alineación de las siguientes acciones. El uso clínico no ha sido evaluado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), multimodal image-text-to-text |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos exportados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados, más tokenizador y configuración) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text, y se somete a un ajuste fino supervisado de parámetros completos (full-parameter SFT) sobre los puntos de decisión del dataset ClinTRACE. Cada ejemplo de entrenamiento se construye con tres mensajes: un mensaje de sistema fijo que define el rol de médico adjunto y el formato de salida JSON, un mensaje de usuario con la presentación del caso y la evidencia divulgada desde la etapa 1 hasta la etapa actual, y un mensaje de asistente con la respuesta experta en forma de cadena JSON con los campos `hypotheses`, `reasoning` y `next_actions`. La plantilla de chat utilizada es la de Qwen, con el modo de razonamiento desactivado (etiquetas think deshabilitadas).

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de su origen en ClinTRACE, ni sobre si se aplicaron técnicas de RLHF o DPO. El checkpoint publicado corresponde al paso 80, seleccionado por su pérdida de validación de 1,4394. La innovación principal es el formato de salida estructurado en JSON que fuerza al modelo a separar hipótesis diagnósticas, razonamiento y acciones siguientes, lo que facilita su integración en pipelines de evaluación automática de razonamiento clínico.

## Capacidades

- Generación de diagnósticos diferenciales estructurados con probabilidades opcionales por hipótesis.
- Razonamiento clínico por etapas: actualiza el diferencial a medida que se revela nueva evidencia.
- Generación de siguientes acciones clínicas tipadas (historia, exploración, laboratorio, imagen, prueba, tratamiento, consulta, espera, diagnóstico, traslado, otro).
- Salida en JSON estructurado con los campos `hypotheses`, `reasoning` y `next_actions`.
- Procesamiento de entrada multimodal image-text-to-text, heredado del modelo base Qwen3.5-9B.
- Soporte de conversación multi-turno mediante la plantilla de chat de Qwen.
- Capacidad de abstenerse de nombrar un diagnóstico final cuando la evidencia no lo respalda, según las instrucciones del mensaje de sistema.

## Casos de uso

- Evaluación de benchmarks de razonamiento clínico: el modelo está diseñado específicamente para medir la alineación de las siguientes acciones frente a las decisiones de expertos en puntos de decisión del dataset ClinTRACE.
- Investigación en razonamiento diagnóstico incremental: permite estudiar cómo un modelo actualiza su diferencial a medida que se revela evidencia por etapas, gracias a su formato de entrada por stages.
- Generación de datos sintéticos de razonamiento clínico: la salida JSON estructurada facilita la creación de trazas de razonamiento etiquetadas para entrenar o evaluar otros sistemas.
- Prototipado de asistentes de apoyo a la decisión clínica: sirve como base para experimentar con interfaces que sugieren preguntas, pruebas o tratamientos siguientes, siempre en entorno de investigación.
- Análisis de errores en sistemas de razonamiento médico: su tendencia conocida a emitir JSON malformado y a omitir acciones permite estudiar modos de fallo en pipelines de evaluación automática.
- Comparación de estrategias de ajuste fino en dominios clínicos: al ser un SFT de parámetros completos sobre un modelo base conocido, sirve como referencia para comparar con variantes con RLHF, DPO u otras técnicas.
- Extracción estructurada de hipótesis y acciones a partir de texto clínico: el formato JSON permite parsear directamente las salidas para su integración en bases de datos o sistemas de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la pérdida de validación de 1,4394 en el paso 80. El autor indica que la pequeña comparación pareada en el conjunto de desarrollo no estableció una mejora en la alineación de las siguientes acciones.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 18-19 GB solo para los pesos, más memoria para el contexto y activaciones, por lo que se recomienda al menos 24 GB.
- VRAM estimada con cuantización a 8 bits: en torno a 10-11 GB para los pesos.
- VRAM estimada con cuantización a 4 bits: en torno a 5-6 GB para los pesos.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4090 o GPUs con 12-16 GB para cuantización a 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con contexto moderado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería indicada en la model card), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF a partir de los safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| ClinRL-Qwen3.5-9B-SFT-step80 | 9,41 B | no disponible | Apache 2.0 | Razonamiento clínico por etapas (SFT) | Hugging Face |
| Qwen3.5-9B (base) | no disponible | no disponible | no disponible | Modelo general multimodal | Hugging Face |
| Otros SFT clínicos sobre Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de razonamiento clínico por etapas con los que realizar una comparación cuantitativa. La comparación más directa es con su modelo base Qwen3.5-9B, del que hereda arquitectura y capacidades multimodales, pero no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que es para evaluación en benchmarks y que el uso clínico no ha sido evaluado.
- Puede emitir JSON malformado, lo que requiere validación y manejo de errores en producción.
- Puede omitir acciones que los expertos incluyeron en la discusión del caso.
- La pequeña comparación pareada en el conjunto de desarrollo no estableció una mejora en la alineación de las siguientes acciones.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en dominio clínico.
- Aunque la licencia es Apache 2.0, el uso clínico real requiere validación regulatoria y clínica independiente que no se ha realizado.
- El modo de razonamiento (etiquetas think) está desactivado en el entrenamiento y la evaluación, por lo que su comportamiento con razonamiento activado no está caracterizado.
- Solo 35 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clinician/ClinRL-Qwen3.5-9B-SFT-step80
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
