# DuloVod/hw4-ucu-mamaylm-sft-b-uk-math-lora

## Resumen

MamayLM-SFT-B es un adaptador LoRA entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante en ucraniano de Gemma 3 de 4B parametros. Lo desarrolla el usuario DuloVod en el contexto de la asignatura "Homework 4" del curso de IA de la UCU (Universidad Catolica Ucraniana) de 2026, bajo el titulo "Ukrainian School Math with Small LLMs". El objetivo es resolver problemas de matematicas de quinto grado del curriculo escolar ucraniano mediante la estrategia de program-of-thought: el modelo no responde directamente con el numero, sino que escribe un pequeno programa Python cuya ejecucion produce la variable `answer`, que se toma como prediccion.

El adaptador resuelve el problema de la baja fiabilidad aritmetica de los modelos pequenos cuando razonan en lenguaje natural: al delegar el calculo a un interprete Python, se eliminan errores de computo y se obtiene una respuesta exacta. Es relevante como ejemplo de destilacion de un profesor mayor (Qwen3-4B-Instruct-2507) hacia un modelo pequeno con rejection sampling, y como caso practico de fine-tuning eficiente con Unsloth sobre una unica GPU Tesla T4.

El repositorio ocupa 0,4 GB y contiene unicamente los pesos del adaptador LoRA en safetensors, no el modelo base. La validacion reportada por el autor alcanza un 100,00 % de acierto greedy sobre una particion estratificada del 20 % de train.csv (306 problemas), aunque se trata de una validacion interna y no de un test independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es una fraccion (r=16, alpha=16, todas las capas lineales del language model) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | no disponible; el entrenamiento se realizo en fp16 |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo Gemma 3 de 4B parametros ajustado para ucraniano. El entrenamiento usa LoRA con rango 16, alpha 16, aplicado a todas las capas lineales del language model, con optimizador de tasa de aprendizaje 2e-4 y scheduler coseno, 2 epocas, batch de 16 y precision fp16 sobre una Tesla T4. La perdida se calcula unicamente sobre las respuestas (loss on responses only), lo que concentra el aprendizaje en el bloque de codigo Python generado.

Los datos de entrenamiento son 6485 problemas con soluciones Python escritas por el profesor Qwen/Qwen3-4B-Instruct-2507, conservados solo si el resultado ejecutado coincide con la respuesta de referencia (rejection sampling). Se combinan con problemas sinteticos generados por una plantilla propia que cubre 29 habilidades, con respuestas exactas en `Fraction`/`Decimal` y concordancia nominal en ucraniano; se eliminaron los problemas que coincidian con enunciados de validacion o test. La innovacion tecnica principal es el uso de program-of-thought con verificacion por ejecucion, que convierte la generacion aritmetica en un problema de sintesis de codigo verificable.

## Capacidades

- Generacion de codigo Python a partir de un enunciado matematico en ucraniano, con la respuesta final almacenada en la variable `answer`.
- Razonamiento aritmetico exacto mediante ejecucion del programa generado (fracciones y decimales).
- Resolucion de problemas de matematicas de quinto grado del curriculo escolar ucraniano, organizados en 29 habilidades.
- Comprension de enunciados en ucraniano con concordancia nominal correcta (entrenado con datos sinteticos que la respetan).
- Autoconsistencia (self-consistency) con multiples votos: el autor reporta 9 votos con el mismo resultado que greedy.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Correccion automatica de deberes de matematicas: el modelo lee el enunciado en ucraniano, genera un programa Python y el sistema ejecuta el codigo para obtener la respuesta exacta, lo que permite comparar con la solucion del alumno sin depender de la aritmetica del modelo.
- Generacion de bancos de ejercicios verificados: integrado en un pipeline que ejecuta cada programa generado y descarta los que no producen una respuesta valida, sirve para crear conjuntos de problemas con solucion comprobada.
- Tutoria escolar automatizada: dado un problema de quinto grado, el modelo produce una solucion paso a paso en forma de codigo que puede mostrarse al estudiante como explicacion ejecutable.
- Evaluacion de modelos pequenos en tareas STEM: el adaptador actua como referencia de un modelo de 4B con program-of-thought para comparar con modelos mayores en tareas de matematicas escolares.
- Investigacion en destilacion: sirve como caso de estudio de destilacion desde Qwen3-4B-Instruct-2507 hacia un modelo de 4B con rejection sampling y LoRA, replicable con Unsloth en una T4.
- Procesamiento por lotes de examenes: al ser un adaptador ligero (0,4 GB) sobre un base de 4B, puede desplegarse en una GPU consumer para corregir lotes de examenes escolares en ucraniano.
- Generacion de datos sinteticos: el generador de plantillas del autor, combinado con el modelo, permite producir problemas con respuesta exacta para ampliar el conjunto de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Validacion interna (20 % estratificado de train.csv, 306 problemas) | Precision greedy | 100,00 % |
| Validacion interna (mismos 306 problemas) | Precision self-consistency (9 votos) | 100,00 % |

No se han publicado resultados sobre un conjunto de test independiente ni comparaciones con otros modelos en la informacion disponible. Los datos de validacion proceden del autor y corresponden a una particion de train.csv, por lo que no deben interpretarse como rendimiento en generalizacion.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,4 GB; el modelo base de 4B requiere aproximadamente 8-9 GB en fp16 y en torno a 3-4 GB en cuantizacion de 4 bits, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 (16 GB); para inferencia basta una GPU consumer con 8 GB o mas, como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU consumer: si, con el modelo base cuantizado o en fp16 en tarjetas de 8-16 GB.
- Opciones de despliegue: la libreria indicada es peft; el adaptador puede cargarse con transformers + peft. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La inferencia requiere ademas ejecutar el codigo Python generado en un entorno aislado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-SFT-B (este adaptador) | 4B (base) + LoRA | no disponible | Program-of-thought sobre base ucraniano | gemma | Hugging Face, 40 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | Chat/IT en ucraniano, sin PoT especifico | gemma | Hugging Face |
| Qwen3-4B-Instruct-2507 (profesor) | 4B | no disponible | Instruccion general, usado como generador de soluciones | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La precision del 100 % corresponde a una particion de validacion interna de train.csv, no a un test independiente; el rendimiento real en problemas nuevos puede ser inferior.
- El modelo esta especializado exclusivamente en matematicas de quinto grado del curriculo ucraniano; fuera de ese dominio su utilidad es limitada.
- Solo soporta ucraniano; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- La generacion de codigo Python ejecutado introduce riesgos de seguridad: es imprescindible ejecutar el codigo en un sandbox con recursos limitados y sin acceso a red.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos y destilados de Qwen3 puede heredar sesgos del profesor y del generador de plantillas.
- La licencia es "gemma", sujeta a los terminos de uso de Gemma de Google; es necesario revisar las restricciones de uso comercial antes de desplegarlo en produccion.
- El adaptador no incluye el modelo base; hay que descargar MamayLM-Gemma-3-4B-IT-v1.0 por separado y respetar su licencia.
- No se documentan tecnicas de mitigacion de alucinacion; la verificacion por ejecucion reduce errores aritmeticos pero no garantiza que el programa modele correctamente el enunciado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/DuloVod/hw4-ucu-mamaylm-sft-b-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del curso (referenciado en la model card como `prompts.py`): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
