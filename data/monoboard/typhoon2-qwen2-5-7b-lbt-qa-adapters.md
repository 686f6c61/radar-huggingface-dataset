# monoboard/Typhoon2-Qwen2.5-7B-LBT-QA-adapters

## Resumen

Typhoon2-Qwen2.5-7B-LBT-QA-adapters es una coleccion de ocho adaptadores QLoRA publicados por el usuario monoboard sobre el modelo base Typhoon2-Qwen2.5-7B-Instruct (desarrollado por SCB 10X). Los adaptadores estan especializados en una tarea muy concreta: responder preguntas con citas verificables (citation-grounded QA) sobre el impuesto tailandes sobre tierras y edificios (land and building tax). Cada carpeta del repositorio corresponde a una ejecucion de entrenamiento distinta documentada en un articulo de investigacion.

El modelo resultante no es un modelo completo, sino un conjunto de pesos de adaptadores LoRA (rango 64, alpha igual al rango) que se cargan sobre el modelo base de 7.000 millones de parametros mediante la libreria PEFT. El repositorio ocupa 5,2 GB en total, con aproximadamente 0,65 GB por cada uno de los ocho adaptadores. La variacion entre carpetas se debe al curriculo de entrenamiento (C1 explicito frente a C4 explicito-despues-implicito), la semilla (1234, 3407, 42) y, en un caso, la tasa de aprendizaje (0,0001 y 5e-05 frente al valor por defecto de 2e-4).

Es relevante ahora porque ejemplifica el patron de adaptacion de bajo coste de modelos multilingues de 7B a dominios tecnicos muy regulados (fiscalidad), con un enfasis explicito en la trazabilidad de las respuestas mediante citas y en la reproducibilidad del entrenamiento (se publican todas las ejecuciones, semillas e hiperparametros). La licencia Apache 2.0 del adaptador y del modelo base facilita su reutilizacion, aunque el autor restringe explicitamente el uso a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA sobre atencion y proyecciones |
| Parametros totales | 7.000 millones (modelo base) + adaptadores LoRA de rango 64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-7B; valor no confirmado en la informacion) |
| Tipos de cuantizacion | QLoRA en entrenamiento (cuantizacion del base); pesos del adaptador en safetensors (fp16/bf16); cuantizacion de inferencia no especificada |
| Idiomas soportados | tailandes (th); el modelo base es multilingue pero el adaptador esta entrenado solo para tailandes |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), formato PEFT |
| Tamano del repositorio | 5,2 GB (8 adaptadores de ~0,65 GB) |
| Modelo base | scb10x/typhoon2-qwen2.5-7b-instruct |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo base Typhoon2-Qwen2.5-7B-Instruct es un transformer decoder-only de la familia Qwen2.5 con 7.000 millones de parametros, ajustado por instrucciones para tailandes e ingles. Sobre el se aplican adaptadores LoRA de rango 64 (alpha = 64) entrenados con QLoRA, es decir, con el modelo base cuantizado durante el entrenamiento para reducir el consumo de memoria. Los adaptadores se cargan con `PeftModel.from_pretrained` indicando la subcarpeta correspondiente.

El entrenamiento sigue un diseno experimental con cuatro curriculos documentados: C1 (solo ejemplos explicitos), C2 (RAFT), C3 (implicito y despues explicito) y C4 (explicito y despues implicito). El presupuesto por defecto es de dos epocas, con variantes de tres epocas marcadas con `-ep3`. Se exploran tres semillas (1234, 3407, 42) y dos tasas de aprendizaje alternativas (0,0001 y 5e-05) frente a la de referencia (2e-4). Los checkpoints conservados son el paso 5500 para las ejecuciones C1 y el 4413 para las C4. Existe ademas una variante `-full` descrita como control de actualizaciones emparejadas (todos los pasos, pesos finales). No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, salvo que se trata de pares pregunta-respuesta con citas sobre normativa fiscal tailandesa.

## Capacidades

- Generacion de respuestas con citas verificables (citation-grounded QA) sobre el impuesto tailandes sobre tierras y edificios.
- Razonamiento sobre normativa fiscal y correspondencia entre preguntas y fragmentos legales citados.
- Comprension de tailandes juridico y administrativo.
- Soporte de recuperacion aumentada (RAG): las etiquetas del repositorio incluyen `rag`, lo que sugiere su uso en pipelines con recuperacion de documentos.
- Diferenciacion entre formatos de entrada explicitos e implicitos: el autor indica que en inferencia las entradas deben usar el formato explicito.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta un modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Asistencia a contribuyentes: el adaptador responde preguntas sobre obligaciones del impuesto sobre tierras y edificios citando el articulo o fragmento normativo correspondiente, lo que permite al usuario verificar la respuesta en la fuente original.
- Revision documental en despachos fiscales: dado un fragmento de normativa recuperado por un sistema RAG, el modelo genera una respuesta fundamentada y con referencia a la fuente, reduciendo el trabajo manual de localizacion de articulos.
- Formacion interna de funcionarios: simulacion de consultas ciudadanas con respuestas trazables, util para entrenar al personal en la aplicacion de la normativa.
- Evaluacion de sistemas RAG juridicos: al publicarse ocho ejecuciones con semillas e hiperparametros distintos, el repositorio sirve como banco de pruebas para medir la sensibilidad del ajuste fino a la semilla y al curriculo.
- Investigacion sobre citation-grounded QA: reproduccion de los experimentos del articulo con los mismos checkpoints y configuraciones, incluyendo los controles de tasa de aprendizaje.
- Prototipado de asistentes legales en tailandes: integracion del adaptador sobre el base de 7B en entornos de investigacion con recursos limitados, ya que el adaptador pesa unos 0,65 GB y puede cargarse en una sola GPU.
- Analisis de sensibilidad a la cuantizacion: comparar el comportamiento del adaptador sobre el base en distintos niveles de cuantizacion para estudiar la degradacion de la fidelidad de las citas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un articulo y a su material suplementario (S1) para los prompts, pero no incluye metricas numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B en fp16 requiere aproximadamente 14 GB; en cuantizacion de 8 bits, unos 8 GB; en 4 bits, unos 5-6 GB. El adaptador anade unos 0,65 GB en fp16.
- GPU recomendadas: A100 (40/80 GB) o H100 para fp16 sin cuantizar y lotes grandes; RTX 4090 (24 GB) para fp16 con lotes pequenos o cuantizacion de 8 bits; RTX 3090 (24 GB) en las mismas condiciones.
- Cabe en GPU de consumo: si, en RTX 4090, 3090 e incluso en GPUs de 12-16 GB con cuantizacion de 4 u 8 bits (valor estimado, no confirmado por el autor).
- Opciones de despliegue: transformers + peft (metodo documentado por el autor); vLLM y TGI requieren fusionar el adaptador con el base o usar soporte de LoRA en runtime; llama.cpp y Ollama requieren conversion previa del adaptador a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Typhoon2-Qwen2.5-7B-LBT-QA-adapters | 7B + LoRA r64 | no disponible | QA fiscal tailandes con citas | Apache 2.0 | Hugging Face (adaptadores) |
| Typhoon2-Qwen2.5-7B-Instruct (base) | 7B | no disponible | Instrucciones generales en tailandes e ingles | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 128K (segun documentacion de Qwen) | Instrucciones generales multilingues | Apache 2.0 | Hugging Face |
| Modelos legales tailandeses especializados | no disponible | no disponible | Dominio juridico | no disponible | no disponible |

La comparacion directa con otros adaptadores legales tailandeses no esta disponible en la informacion proporcionada. Frente al base, la diferencia principal es la especializacion en citas normativas y el coste de almacenamiento reducido del adaptador (0,65 GB frente a los aproximadamente 15 GB del modelo completo en fp16).

## Limitaciones y advertencias

- Uso restringido a investigacion: el autor indica explicitamente "research use only; not legal advice". No debe emplearse como asesoramiento juridico real.
- Dominio muy estrecho: solo cubre el impuesto tailandes sobre tierras y edificios; fuera de ese ambito el adaptador puede degradar el comportamiento del base.
- Idioma: entrenado unicamente en tailandes; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinacion en citas: aunque el objetivo es la fundamentacion, un modelo de 7B puede generar referencias inexistentes o atribuir contenido erroneo a articulos reales; requiere verificacion humana.
- Formato de entrada obligatorio: en inferencia debe usarse el formato explicito; usar el formato implicito puede degradar la calidad.
- Sensibilidad a la semilla y al curriculo: el repositorio publica ocho ejecuciones precisamente porque los resultados varian; no hay una unica configuracion recomendada.
- Licencia Apache 2.0 en el adaptador, pero conviene verificar los terminos del modelo base y de los datos de entrenamiento antes de un uso comercial.
- Sin datos publicos de benchmarks ni de evaluacion humana en la informacion disponible.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/monoboard/Typhoon2-Qwen2.5-7B-LBT-QA-adapters
- Modelo base: https://huggingface.co/scb10x/typhoon2-qwen2.5-7b-instruct
- Modelo base alternativo referenciado en las etiquetas: https://huggingface.co/typhoon-ai/typhoon2-qwen2.5-7b-instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Articulo y material suplementario S1: no disponible (la model card los menciona sin enlace)
