# i-good-ai/I.Good-1.3-max

## Resumen

I.Good-1.3-max es un modelo de lenguaje de muy pequeno tamano (SLM) desarrollado por i-good-ai, orientado exclusivamente al idioma ruso y entrenado desde cero, sin reutilizar pesos de otros modelos. Con 25,76 millones de parametros, una arquitectura transformer de 11 capas, 384 dimensiones ocultas y 6 cabezas de atencion, se posiciona como un experimento de generacion de texto conversacional de bajo coste computacional. Su ventana de contexto es de 1024 tokens y emplea un tokenizador BPE de 16.000 entradas.

El modelo se distribuye principalmente en formato GGUF (F16, 62,1 MB), pensado para ejecutarse en herramientas de inferencia local ligera como KoboldCpp, y tambien con pesos compatibles con transformers. Su proposito declarado es generar continuaciones de texto y respuestas conversacionales en ruso, aunque el propio autor advierte que en la mayoria de los casos el resultado se asemeja a una continuacion de texto simple mas que a una respuesta de asistente.

Es relevante ahora como ejemplo de modelo minimo entrenado desde cero para un idioma concreto, util para experimentacion con pipelines de entrenamiento, cuantizacion y despliegue en entornos con recursos muy limitados. No obstante, sus capacidades practicas son muy reducidas y no esta pensado para tareas de codigo, asistencia medica ni uso como asistente general. El repositorio tiene un tamano de 0,1 GB y acumula 46 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (11 capas, 384 hidden, 6 cabezas) |
| Parametros totales | 25.764.480 (segun model card); 32.055.936 segun safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | F16 (GGUF); no se documentan otras |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16), safetensors/transformers |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11 capas con 384 dimensiones ocultas y 6 cabezas de atencion, entrenado desde cero sin pesos preentrenados de terceros. Usa un tokenizador BPE con un vocabulario de 16.000 tokens y una longitud de contexto de 1024 tokens. El entrenamiento alcanzo el paso 7000 y se realizo sobre un corpus de dialogos en ruso con un total declarado de mas de 200 millones de tokens.

No se documentan innovaciones tecnicas destacables como decodificacion especulativa, atencion lineal o mezclas de expertos. Tampoco se especifica si hubo fases de RLHF, DPO o ajuste por instrucciones; el autor indica que el modelo fue entrenado con datos de dialogos y que su comportamiento se asemeja a una continuacion de texto. Los tokens especiales `<|user|>` y `<|assistant|>` estan registrados como USER_DEFINED, lo que segun el autor corrigio un problema previo en el que el GGUF generaba caracteres latinos.

## Capacidades

- Generacion de texto en ruso con continuidad tematica ocasional.
- Produccion de frases y oraciones relacionadas entre si dentro de una conversacion breve.
- Formato conversacional basico mediante los tokens `<|user|>` y `<|assistant|>`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades de codigo, matematicas avanzadas, vision ni audio.
- Capacidad multilingue practicamente nula: solo ruso.
- No dispone de modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Experimentacion educativa con entrenamiento desde cero: sirve para estudiar el pipeline completo de un SLM, desde la tokenizacion BPE hasta la exportacion a GGUF, dado su bajo coste de entrenamiento e inferencia.
- Pruebas de despliegue en CPU: su tamano de 62,1 MB en F16 permite validar flujos con KoboldCpp o llama.cpp en maquinas sin GPU, usando una configuracion de contexto de 1024 tokens.
- Generacion de continuaciones de texto en ruso: util para demostraciones de modelos de lenguaje minimos donde se busca ilustrar el comportamiento de un modelo no alineado.
- Benchmark de referencia para modelos pequenos en ruso: puede emplearse como linea base inferior en evaluaciones comparativas de SLM.
- Prototipado de interfaces conversacionales de bajo coste: permite montar un endpoint de chat con formato `<|user|>...<|assistant|>` para pruebas de integracion, asumiendo respuestas de baja calidad.
- Investigacion sobre cuantizacion y formatos: al estar disponible en GGUF F16, sirve para probar conversiones y medir el impacto en la perplejidad de un modelo diminuto.
- Docencia sobre limitaciones de los LLM: ejemplifica de forma clara por que un modelo de 25M de parametros no puede realizar tareas de asistente, codigo o medicina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (62,1 MB de pesos); cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con al menos 1 GB de memoria es suficiente.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: KoboldCpp (verificado en la version 1.123.1), llama.cpp, transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I.Good-1.3-max | 25,76 M | 1024 | Ruso | Apache 2.0 | Hugging Face (GGUF, transformers) |
| Modelos SLM comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo "a veces responde" y que en la mayoria de los casos produce una simple continuacion de texto.
- No es adecuado como asistente: no escribe codigo ni responde a preguntas de medicina.
- Riesgo elevado de alucinacion y de respuestas incoherentes o fuera de tema.
- Ventana de contexto muy limitada (1024 tokens), insuficiente para conversaciones largas o documentos.
- Solo soporta ruso; no hay capacidades multilingues.
- No se documentan sesgos especificos, pero al entrenarse con dialogos rusos sin filtrado declarado puede reproducir sesgos presentes en esos datos.
- Licencia Apache 2.0 permite uso comercial, pero el autor indica explicitamente que no se deben esperar "milagros" de rendimiento.
- No apto para produccion en tareas que requieran fiabilidad, precision factual o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/i-good-ai/I.Good-1.3-max
- Repositorio referenciado en la model card: https://huggingface.co/MatUserMTV/I.Good-1.3-max
- KoboldCpp (herramienta de inferencia mencionada): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible
