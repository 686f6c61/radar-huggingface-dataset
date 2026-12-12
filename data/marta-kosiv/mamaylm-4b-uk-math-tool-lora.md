# Marta-Kosiv/MamayLM-4B-uk-math-tool-lora

## Resumen

MamayLM-4B-uk-math-tool-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4 mil millones de parametros derivado de la familia Gemma 3 de Google. Lo desarrolla Marta-Kosiv en el contexto del curso de IA de la UCU (Universidad Catolica de Ucrania), como trabajo para la competicion Kaggle *ukrainian-school-math-slm-hw4-ucu-ai-2026*. El adaptador esta especializado en resolver problemas matematicos de enunciado verbal de quinto de primaria en ucraniano mediante el uso de herramientas: el modelo genera una explicacion breve y un bloque de codigo Python que almacena el resultado en una variable `answer`, que el sistema invocante ejecuta.

El modelo resuelve un problema concreto: los modelos pequenos cometen errores aritmeticos al resolver problemas de varios pasos, y la estrategia de delegar el calculo a un ejecutor de Python reduce drasticamente esos fallos. Sobre la validacion retenida de 306 problemas y 29 habilidades, el adaptador alcanza un 97,4 % de exactitud en modo greedy y un 99,3 % con 8 muestras y voto mayoritario, frente al 87,6 % del modelo base con prompt de herramienta en greedy.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de destilacion de datos (soluciones generadas por Qwen3-4B-Instruct-2507 y filtradas por ejecucion correcta) aplicada a un adaptador LoRA muy ligero (0,2 GB de repositorio); por otro, ilustra el patron de tool use en modelos pequenos para dominios educativos y lenguas de bajos recursos como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max length 1024) |
| Tipos de cuantizacion | base entrenada en QLoRA 4-bit; el adaptador se distribuye en safetensors (bf16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con Unsloth QLoRA sobre el modelo base cuantizado a 4 bits con computo en bf16. La configuracion LoRA es r=16, alpha=16, aplicada a las capas del modelo de lenguaje, con 2 epocas, learning rate 2e-4 con scheduler cosine, batch efectivo de 8 x 2 de acumulacion de gradiente, optimizador AdamW de 8 bits y longitud maxima de 1024 tokens. El entrenamiento completo se ejecuto en una unica RTX 4070 Laptop de 8 GB en aproximadamente 22 minutos, con una perdida de entrenamiento que bajo de 0,89 a 0,19. La perdida se calcula solo sobre la completion, no sobre el prompt.

Los datos de entrenamiento son 1.220 problemas del pliegue de entrenamiento del `train.csv` de la competicion (se retuvieron 306 problemas para validacion, sin datos de test). Las soluciones fueron generadas por Qwen3-4B-Instruct-2507 con 4 muestras por problema a temperatura 0,7 en el mismo formato de herramienta; solo se conservo una solucion si el codigo ejecutado devolvia la respuesta correcta, lo que dio 2.221 soluciones para 1.147 problemas (como maximo 2 por problema). Se realizo tambien un experimento con datos sinteticos adicionales (1.323 problemas generados por Qwen3-4B y filtrados por consenso entre 4 soluciones Python y 2 soluciones escritas) que alcanzo 93,5 % greedy y 98,0 % con SC@8, por debajo del adaptador final, y no se uso.

## Capacidades

- Resolucion de problemas matematicos de enunciado verbal de quinto de primaria en ucraniano, con explicacion breve y generacion de un bloque de codigo Python ejecutable.
- Tool use / function calling en un sentido acotado: el modelo produce codigo que el invocador ejecuta y del que se lee la variable `answer`.
- Razonamiento multi-paso estructurado en el formato "explicacion + codigo + resultado".
- Generacion de codigo Python para calculo aritmetico de problemas escolares.
- Capacidad multilingue limitada al ucraniano para esta tarea (el modelo base MamayLM tiene cobertura mas amplia, pero el adaptador se entreno solo en ucraniano).
- No dispone de vision, audio ni modo de pensamiento explicito segun la informacion disponible.

## Casos de uso

- Tutoria matematica automatizada en ucraniano: el adaptador recibe el enunciado de un problema de quinto de primaria y devuelve una explicacion y un bloque de codigo; el sistema ejecuta el bloque y muestra el resultado al alumno, con la ventaja de que el calculo es verificable y reproducible.
- Generacion de ejercicios resueltos para plataformas educativas: dado un catalogo de habilidades (29 en la validacion), el modelo produce soluciones paso a paso que un docente puede revisar antes de publicar.
- Evaluacion automatica de respuestas de alumnos: el modelo puede generar la solucion de referencia y el codigo que la calcula, lo que permite comparar con la respuesta del estudiante sin depender de la aritmetica interna del modelo.
- Integracion en pipelines de agentes con ejecutor de codigo: el adaptador encaja en un bucle de tipo ReAct donde la herramienta es un interprete de Python restringido; el 99,3 % con voto mayoritario sobre 8 muestras lo hace adecuado para entornos con tolerancia a latencia.
- Prototipado rapido en hardware de consumo: al ocupar 0,2 GB y entrenarse en una GPU de portatil de 8 GB, sirve para experimentar con tecnicas de destilacion y tool use en lenguas de bajos recursos sin infraestructura dedicada.
- Investigacion sobre sesgos de datos sinteticos: el propio autor documenta que el adaptador con datos sinteticos adicionales rindio peor (93,5 % frente a 97,4 %), lo que lo convierte en un caso de estudio util para quien disene pipelines de aumento de datos.
- Despliegue en entornos educativos con requisitos de licencia: al heredar la licencia Gemma, puede usarse en productos comerciales bajo los terminos de dicha licencia, con las obligaciones de atribucion correspondientes.

## Benchmarks y rendimiento

Resultados sobre validacion retenida de 306 problemas y 29 habilidades, segun la model card:

| Configuracion | Exactitud |
|---|---|
| MamayLM-4B base, prompt de herramienta, greedy | 87,6 % |
| MamayLM-4B base, prompt de herramienta + 3-shot, greedy | 97,4 % |
| Este adaptador, prompt de herramienta, greedy | 97,4 % |
| Este adaptador, prompt de herramienta, 8 muestras T=0,7 + voto mayoritario | 99,3 % |
| Adaptador alternativo con datos sinteticos, greedy | 93,5 % |
| Adaptador alternativo con datos sinteticos, SC@8 | 98,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en 4 bits ocupa aproximadamente 2,5-3 GB de VRAM; el adaptador anade unos pocos cientos de MB. En bf16 completo, el modelo base ronda los 8 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para la version cuantizada; A100, H100 o RTX 4090 para despliegues en bf16 con mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Laptop 8 GB (usada para el entrenamiento) y similares.
- Opciones de despliegue: vLLM y TGI para servir el modelo base con el adaptador cargado (soporte PEFT), llama.cpp y Ollama para versiones GGUF del modelo base fusionado con el adaptador, y transformers con peft para prototipado.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo tardo unos 22 minutos en una RTX 4070 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-4B-uk-math-tool-lora) | 4B (base) + LoRA | no disponible | 97,4 % greedy / 99,3 % SC@8 | gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | 87,6 % greedy / 97,4 % 3-shot | gemma | Hugging Face |
| Qwen3-4B-Instruct-2507 (profesor de los datos) | 4B | no disponible | no evaluado en esta tarea | Apache 2.0 (segun informacion publica) | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de otros adaptadores equivalentes para matematicas escolares en ucraniano.

## Limitaciones y advertencias

- Entrenado unicamente con los tipos de problema de quinto de primaria del dataset de la competicion; no generaliza a otros niveles educativos ni a otros dominios matematicos.
- El modelo espera un ejecutor de Python y no calcula de forma fiable sin el; usarlo como generador de texto puro degrada la exactitud.
- Los errores restantes son en su mayoria errores de lectura del enunciado (por ejemplo, confundir la parte fraccionaria con la parte entera de un numero mixto).
- El adaptador solo cubre ucraniano; no se ha evaluado su comportamiento en castellano ni en otras lenguas.
- Riesgo de alucinacion en la explicacion textual, aunque el resultado numerico queda anclado por la ejecucion del codigo.
- La licencia Gemma impone obligaciones de atribucion y restricciones de uso recogidas en los Gemma Terms of Use; conviene revisarlas antes de un despliegue comercial.
- El modelo base puede heredar sesgos de sus datos de preentrenamiento; no se documentan evaluaciones de sesgo en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Marta-Kosiv/MamayLM-4B-uk-math-tool-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Competicion Kaggle: *ukrainian-school-math-slm-hw4-ucu-ai-2026* (referenciada en la model card; no se proporciona URL directa)
- Repositorio de codigo con `prompts.py` y `SYS_TOOL`: referenciado en la model card pero sin URL disponible en la informacion proporcionada
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web realizada.
