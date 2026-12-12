# harlanb/pubmed-raft-qwen3-4b-v5

## Resumen

PubMed RAFT v5 es un adaptador LoRA sobre el modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario harlanb, disenado especificamente para responder preguntas biomedicas de tipo si/no a partir de cinco fragmentos de resumenes de PubMed recuperados mediante BM25. Su caracteristica diferencial no es tanto la calidad de las respuestas como su capacidad de abstenerse cuando los documentos proporcionados no resuelven la pregunta, un comportamiento critico para reducir alucinaciones en entornos clinicos y de investigacion.

El adaptador mantiene el formato de salida de la version anterior: primero una decision (si, no o abierto), despues la cita de un unico documento y finalmente una cita textual exacta entre marcadores begin_quote y end_quote. Segun la model card, v5 declina responder aproximadamente con la misma frecuencia que modelos sin ajustar de 31 a 35 mil millones de parametros cuando los fragmentos no son concluyentes, mientras que modelos de 4 a 9 mil millones, incluido su propio modelo base, responden en exceso (entre el 31 y el 54 % de los casos no resueltos, frente al 8-20 % de v5).

El modelo es relevante porque aborda un problema practico de los sistemas RAG biomedicos: la tendencia de los modelos pequenos a inventar respuestas cuando el contexto recuperado es insuficiente. Con solo 4 mil millones de parametros y un adaptador de 253 MB, ofrece un punto de equilibrio interesante entre coste computacional y fiabilidad en la abstención, aunque con limitaciones claras que el propio autor documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-4B-Instruct-2507 (transformer decoder-only) |
| Parametros totales | 4 mil millones (modelo base) + adaptador LoRA de 253 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (no hay build GGUF para v5) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); sin modelo fusionado ni GGUF |
| Configuracion LoRA | r32, alpha 32, rsLoRA, learning rate 2e-4 |
| Tamano del repositorio | 0.3 GB |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 mil millones de parametros. La tecnica de ajuste es LoRA con rango 32, alpha 32 y rsLoRA, con learning rate 2e-4, calentamiento del 5 %, weight decay de 0.01, batches de hasta 8.192 tokens, acumulacion de gradientes de 2 y 3 epocas (864 pasos, 24 minutos en una GH200). La epoca se selecciono sobre 490 preguntas reservadas, no sobre el conjunto de test.

El conjunto de entrenamiento consta de 7.506 filas (4.384 si, 1.622 no, 1.500 abstencion). 6.425 provienen de preguntas si/no generadas por un modelo de lenguaje a partir de resumenes individuales de PubMed, y 1.081 de preguntas de entrenamiento de BioASQ Task B. No se usaron filas de PubMedQA. Para cada fila se realizo recuperacion real con BM25 sobre fragmentos de resumenes de PubMed (top 5), en dos variantes: tal cual o eliminando el articulo fuente de la pregunta; la mitad de las filas de cada clase usa cada vista. Los objetivos fueron validados por dos modelos jueces que debian coincidir entre si y con la respuesta prevista (o con la respuesta experta en BioASQ); las filas de abstencion son aquellas en las que ambos jueces consideran que ningun fragmento resuelve la pregunta. Se aplicaron controles contra atajos: barajado de documentos antes de numerarlos, emparejamiento de filas si/no por redaccion de la pregunta y recorte al 30 % de las filas a 3 o 4 documentos.

## Capacidades

- Generacion de texto biomedico con formato estructurado: decision (si/no/abstencion), cita de documento y cita textual exacta.
- Razonamiento sobre contexto recuperado: responde exclusivamente a partir de los cinco fragmentos proporcionados.
- Abstención calibrada: declina responder cuando los documentos no resuelven la pregunta, con una tasa de abstencion comparable a modelos de 31-35 mil millones sin ajustar.
- Citacion verificable: las citas textuales son subcadenas exactas del documento citado (100 % en la evaluacion reportada).
- Respuesta a preguntas de tipo si/no en el dominio biomedico (PubMed, BioASQ).
- No soporta tool calling ni function calling de forma explicita en la model card.
- No se documentan capacidades de agente, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistencia a revision sistematica: el modelo puede evaluar si un conjunto de resumenes recuperados respalda una hipotesis concreta (por ejemplo, si un farmaco reduce la mortalidad en un subgrupo), citando la frase exacta que lo sustenta y absteniendose cuando la evidencia es ambigua. Es adecuado por su formato de cita verificable y su calibracion en la abstencion.
- Filtrado de evidencia en pipelines RAG biomedicos: integrado tras un recuperador BM25, actua como capa de verificacion que descarta respuestas no fundamentadas antes de mostrarlas al usuario final, reduciendo alucinaciones en herramientas de busqueda medica.
- Preguntas y respuestas sobre literatura cientifica: investigadores pueden formular preguntas si/no sobre un conjunto de articulos y obtener respuestas con la frase exacta del resumen que las respalda, lo que facilita la verificacion manual.
- Anotacion asistida de conjuntos de datos biomedicos: el modelo puede preetiquetar pares pregunta-fragmento como resueltos o no resueltos, ayudando a construir datasets de entrenamiento o evaluacion con menor esfuerzo humano.
- Control de calidad en sistemas de atencion al paciente: en un asistente que responde a preguntas sobre condiciones medicas a partir de una base documental, el adaptador puede decidir cuando derivar a un profesional en lugar de responder, gracias a su tasa de abstencion calibrada.
- Investigacion sobre calibracion y abstención: sirve como referencia reproducible (con codigo y benchmark publicos) para estudiar el comportamiento de modelos pequenos en tareas de abstención con contexto recuperado.

## Benchmarks y rendimiento

Evaluacion sobre 600 preguntas si/no de expertos de BioASQ no vistas durante el entrenamiento, con recuperacion BM25 top 5, decodificacion greedy, vLLM y bf16. Un lector ciego etiqueto 250 filas como resueltas (160) o no resueltas (90) por los fragmentos. Intervalos de confianza bootstrap del 95 % entre corchetes.

| Metrica | Base (sin ajustar) | v5 |
|---|---|---|
| Responde cuando los fragmentos no resuelven | 59.9 [49, 70] | 19.2 [8, 31] |
| Responde cuando si resuelven | 99.0 | 93.1 [90, 96] |
| Declara si o no (cobertura, 600) | 92.3 | 80.2 |
| Precision balanceada sobre las respondidas | 83.9 | 88.4 |
| Un "no" declarado es erroneo | 18.0 | 16.5 |
| Correctas contando toda abstencion como error | 82.2 | 74.3 |
| Citas que son subcadenas exactas | 90.7 | 100 |
| Respuestas que citan solo fragmentos de antecedentes, objetivos o metodos | 5.1 | 7.7 |

Una segunda semilla de entrenamiento de v5 obtiene 20.1 y 94.1 en las dos primeras filas y una cobertura de 80.8. La model card indica que v4 no aparece en la tabla porque se entreno con 459 de estas preguntas; en esas filas declaraba un "no" erroneo el 26.5 % de las veces y respondia el 74 % de las primeras 55 filas que el lector considero no resueltas. Tambien se menciona que un modelo cerrado (Gemini 3.7 Flash) declina con mayor fiabilidad que v5. No se proporcionan resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el modelo base en bf16 requiere aproximadamente 8 GB; con cuantizacion de 4 bits podria reducirse a unos 2.5-3 GB, aunque no hay build GGUF oficial para v5.
- GPU recomendadas: el entrenamiento se realizo en una GH200; para inferencia son suficientes GPU consumer como RTX 4090 (24 GB) o RTX 3090 (24 GB), e incluso GPUs de 8-12 GB con cuantizacion.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con al menos 8 GB de VRAM en bf16.
- Opciones de despliegue: vLLM (usado en la evaluacion), transformers + PEFT, TGI. No hay build GGUF ni Ollama para v5.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo tardo 24 minutos en una GH200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PubMed RAFT v5 | 4B + LoRA | no disponible | RAG biomedico con abstención | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Generacion general | Apache 2.0 | Hugging Face |
| Modelos sin ajustar de 31-35B (mencionados) | 31-35B | no disponible | Generacion general | variable | no disponible |
| Gemini 3.7 Flash (modelo cerrado) | no disponible | no disponible | Generacion general | propietaria | API |

La model card compara v5 con su modelo base y con modelos sin ajustar de 31-35B en tasa de abstencion, y menciona a Gemini 3.7 Flash como referencia de mayor fiabilidad en la abstención. No se detallan otros adaptadores o modelos especializados en RAG biomedico con los que comparar directamente.

## Limitaciones y advertencias

- Responde menos preguntas en total que su modelo base: la cobertura baja del 92.3 % al 80.2 %, y algunas preguntas que declina eran respondibles.
- La precision global contando toda abstencion como error es inferior a la del base (74.3 frente a 82.2), lo que refleja el coste de la calibracion en abstención.
- Un 7.7 % de las respuestas citan solo fragmentos de antecedentes, objetivos o metodos, frente al 5.1 % del base.
- Un 16.5 % de los "no" declarados son erroneos.
- Gemini 3.7 Flash declina con mayor fiabilidad que v5, segun la propia model card.
- Entrenado y evaluado unicamente en ingles; no se documenta soporte multilingue.
- Disenado exclusivamente para preguntas si/no con 3-5 fragmentos; otros formatos de prompt no fueron entrenados.
- No hay modelo fusionado ni build GGUF, lo que limita el despliegue en entornos sin PEFT.
- Riesgo de sesgo heredado del modelo base y del corpus PubMed, no cuantificado en la model card.
- Aunque la licencia es Apache 2.0, el uso en entornos clinicos requiere validacion adicional y supervision profesional.

## Enlaces

- Hugging Face: https://huggingface.co/harlanb/pubmed-raft-qwen3-4b-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de benchmark: https://huggingface.co/datasets/harlanb/pubmed-rag-abstention-benchmark
- Codigo del toolkit: https://github.com/thirtysix/biomedical-RAFT-toolkit
