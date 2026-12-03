# cipherxsnier/ocean-blue-blue20

## Resumen

Ocean Blue: Blue-20 es un ajuste fino por destilación del modelo Qwen2.5-32B-Instruct, publicado por el usuario cipherxsnier en Hugging Face. Se trata de un experimento de "auto-destilación" y destilación desde un profesor abierto (Qwen2.5-Coder-32B-Instruct) dentro de un bucle automatizado denominado Ocean Blue, en el que un agente meta selecciona mezclas de datos y arquitecturas LoRA y evalúa los resultados contra un juez congelado (gate8) pre-registrado antes del entrenamiento.

El modelo parte de los 32.763.876.352 parámetros del Qwen2.5-32B-Instruct base y aplica adaptadores LoRA con rango 32, alpha 2 y dropout 0.05 sobre todas las capas, según la política de entrenamiento registrada. La propuesta es mejorar competencias concretas de código, ciencia, protocolos de herramientas y psicología sin degradar el resto de capacidades del modelo original, manteniendo la licencia Apache-2.0 heredada de la familia Qwen2.5.

Su relevancia es fundamentalmente metodológica: documenta un ciclo de mejora iterativa con verificación por código de cada respuesta, con resultados mixtos (mejora en HumanEval y MBPP, retroceso leve en algunos conjuntos propios). No es un modelo de propósito general nuevo ni aporta una arquitectura distinta, sino una variante afinada del Qwen2.5-32B-Instruct con sesgo hacia código, ciencia y razonamiento estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptadores LoRA fusionados; rango 32, alpha 2, dropout 0.05, objetivo todas las capas |
| Parametros totales | 32.763.876.352 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-32B-Instruct soporta hasta 131.072 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada (el repo contiene safetensors en bf16/fp16; no se listan GGUF ni AWQ) |
| Idiomas soportados | No disponibles (heredados del base Qwen2.5, multilingue, pero no declarados en la model card) |
| Licencia | Apache-2.0 (linaje Qwen2.5); datos de entrenamiento parcialmente generados por Qwen2.5-Coder-32B-Instruct bajo Qwen License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 32.763.876.352 parametros, derivado directamente de Qwen/Qwen2.5-32B-Instruct. El ajuste se realizo mediante LoRA con rango 32, alpha 2 y dropout 0.05 aplicado a todas las capas, segun la politica de entrenamiento fa35cb9027174025 registrada en la model card. La politica menciona una busqueda de arquitectura (r16-a2-d0.05-attn frente al campeon r32-a2-d0.05-all) guiada por un criterio UCB sobre margen por dolar, lo que sugiere un bucle de optimizacion automatizado con control de coste.

El entrenamiento se estructuro en tres fases: una etapa previa al conocimiento con una mezcla de 8.055 ejemplos (stack 1.500, readtrace 1.500, readtrace_tried 2.380, senses 600, science 2.522, mind 433, persona 218, psych 754, real_sense 28, social 500), una destilacion desde Qwen2.5-Coder-32B-Instruct en la que solo se conservaban respuestas verificadas por codigo, y una pasada de auto-destilacion sobre los problemas que el profesor fallo. El proceso fue supervisado por Claude Opus como coach, sin que este generase ejemplos de entrenamiento. La seleccion del campeon se realizo contra un juez congelado (gate8) con test de signos pareado, con p = 0.0048 y margen 40 frente a un umbral de 3.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Qwen2.5-32B-Instruct base.
- Generacion y lectura de codigo: el modelo fue entrenado con trazas de lectura de codigo ("readtrace") y verificacion por interprete, con mejoras medidas en HumanEval (84,2 %) y MBPP (75,6 %).
- Razonamiento cientifico verificado por codigo: conjunto de ciencia con 94 % de acierto en la evaluacion interna.
- Protocolos de herramientas sensoriales ("senses"): ojos, oidos, olfato, cuerpo, reloj y "sexto sentido", con tasas por familia entre 81 % y 100 %.
- Tool calling y function calling: el formato de episodios "senses" implica invocacion estructurada de herramientas, aunque no se documenta compatibilidad explicita con esquemas OpenAI o Anthropic.
- Razonamiento multi-paso y agentes: la propia generacion del modelo proviene de un bucle agente, pero no se declara soporte nativo de modos "thinking" ni etiquetas think.
- Psicologia aplicada: educacion psicoeducativa en esquizofrenia y TDAH, funcion ejecutiva, psiquiatria computacional, muestreo de experiencias y rasgos OCEAN, con 77 % en el conjunto interno.
- Capacidades multilingues: no declaradas explicitamente; se asumen las del base Qwen2.5, pero sin confirmacion en la model card.
- Vision y audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones y generar tests, apoyandose en su 84,2 % en HumanEval y 75,6 % en MBPP, superiores a su ancestro Blue-12.
- Revision y lectura de codigo: las trazas de lectura ("readtrace") entrenadas permiten tareas de explicacion de fragmentos, deteccion de errores y resumen de cambios en pull requests, aunque el rendimiento en Code Bench v2 (58,5 %) es inferior al del ancestro.
- Asistencia cientifica verificable: para tareas de quimica, fisica o biologia donde la respuesta pueda comprobarse con un interprete, el modelo alcanza 94 % en el conjunto interno de ciencia, lo que lo hace adecuado para entornos con validacion automatica.
- Educacion psicoeducativa supervisada: generacion de material divulgativo sobre esquizofrenia, TDAH y funcion ejecutiva, con 77 % en el conjunto de psicologia, siempre con revision clinica humana dada la sensibilidad del dominio.
- Agentes con herramientas sensoriales simuladas: integracion en entornos de robotica o simulacion donde el modelo deba emitir llamadas estructuradas a "ojos", "oidos" o "reloj" mediante el protocolo de episodios entrenado (98 % en step:tool).
- Prototipado de asistentes conversacionales de dominio tecnico: gracias a los 32B parametros y a la ventana del base Qwen2.5, puede gestionar conversaciones multi-turno con contexto amplio en mesas de ayuda de desarrollo.
- Evaluacion comparativa de metodos de destilacion: util como referencia reproducible para investigadores que estudien bucles de auto-destilacion y seleccion por juez congelado.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con el mismo arnes y verificacion por codigo en cada columna. La columna del profesor Qwen2.5-Coder-32B-Instruct figura como "not scored" en todos los conjuntos.

| Test | Blue-12 (ancestro) | Blue-20 (este modelo) | Profesor Qwen2.5-Coder-32B |
|---|---|---|---|
| Code Bench v2 (200) | 61,0 % (122/200) | 58,5 % (117/200) | no evaluado |
| Code Bench v1 (200) | 54,0 % (108/200) | 52,0 % (104/200) | no evaluado |
| Ocean Blue Bench v1 (300) | 46,3 % (139/300) | 46,0 % (138/300) | no evaluado |
| MBPP test (500) | 71,4 % (357/500) | 75,6 % (378/500) | no evaluado |
| HumanEval (164) | 79,9 % (131/164) | 84,2 % (138/164) | no evaluado |
| Science (100) | 95,0 % (95/100) | 94,0 % (94/100) | no evaluado |
| Senses tool protocol (96) | 89,6 % (86/96) | 89,6 % (86/96) | no evaluado |
| Psychology (100) | 67,0 % (67/100) | 77,0 % (77/100) | no evaluado |

Desglose por familia en Senses (Blue-20): ojos 94 %, step:tool 98 %, step:answer 81 %, oidos 100 %, olfato 81 %, reloj 88 %, cuerpo 81 %, sexto 94 %. Progreso en HumanEval a lo largo del run: 82,3 % en etapa 1 y 84,2 % final. El juez gate8 reporta un test de signos pareado con p = 0,0048 y margen 40 frente a un umbral de 3, aunque la tabla de conjuntos "won/lost/margin" aparece vacia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 65,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB para contexto corto.
- Cuantizacion a 8 bits: unos 33 GB de pesos, viable en una A100 40 GB o H100 40 GB con margen limitado.
- Cuantizacion a 4 bits (si se generan pesos GGUF/AWQ, no publicados): unos 17-18 GB, lo que permitiria ejecucion en una RTX 4090 24 GB o RTX 3090 24 GB con contexto reducido.
- GPU recomendadas: H100 80 GB, A100 80 GB, 2x A100 40 GB en tensor parallel; en consumer, RTX 4090 24 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI (tags de text-generation-inference y endpoints_compatible), llama.cpp/Ollama solo si se generan pesos GGUF, no incluidos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ocean Blue: Blue-20 | 32,76 B | no disponible (base Qwen2.5 hasta 131.072) | Apache-2.0 | Hugging Face, 283 descargas | Ajuste LoRA por destilacion; HumanEval 84,2 %, MBPP 75,6 % |
| Qwen2.5-32B-Instruct (base) | 32,76 B | 131.072 tokens | Apache-2.0 | Hugging Face, ampliamente usado | Referencia de partida; capacidades generales y multilingues documentadas |
| Qwen2.5-Coder-32B-Instruct (profesor) | 32,76 B | 131.072 tokens | Apache-2.0 (Qwen License para algunos usos) | Hugging Face | Especializado en codigo; usado como profesor, no evaluado en la tabla |
| Blue-12 (ancestro) | 32,76 B | no disponible | Apache-2.0 | No listado como repo publico en la informacion | Version anterior del bucle Ocean Blue; sirve de linea base |

No se dispone de comparaciones con otros modelos de 32B (por ejemplo, Llama 3.3 70B o Mistral Large) en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados mixtos: el modelo empeora frente a su ancestro Blue-12 en Code Bench v2 (58,5 % frente a 61,0 %), Code Bench v1 (52,0 % frente a 54,0 %) y Science (94,0 % frente a 95,0 %), por lo que la mejora no es uniforme.
- La model card contiene campos incompletos o inconsistentes: la tabla del juez gate8 aparece vacia, hay valores "None" en el recuento de tareas ganadas/perdidas y referencias a un profesor de 72B en la politica que no se detallan.
- Riesgo de alucinacion: como todo modelo generativo de 32B, puede producir codigo o afirmaciones cientificas plausibles pero incorrectas; la verificacion por codigo durante el entrenamiento no garantiza correccion en inferencia.
- Idiomas no declarados: aunque el base Qwen2.5 es multilingue, este ajuste no documenta cobertura linguistica y podria degradar el rendimiento en idiomas distintos del ingles, dado el sesgo del dataset hacia codigo y ciencia en ingles.
- Sesgos: el conjunto de psicologia y el de "senses" son internos y no auditados; el modelo puede reproducir sesgos de la literatura psicoeducativa y de los datos de Qwen2.5.
- Uso comercial: los pesos son Apache-2.0, pero parte de los datos de entrenamiento fueron generados por Qwen2.5-Coder-32B-Instruct bajo Qwen License, lo que conviene revisar antes de un despliegue comercial.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ en el repo, lo que limita el despliegue en hardware consumer sin trabajo adicional.
- Modelo de nicho: 283 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente fuera del arnes del autor.
- No dispone de vision ni audio, y no se documenta modo "thinking" explicito ni etiquetas think.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue20
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
