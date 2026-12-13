# hayevska/hw4-ukrainian-math-lora

## Resumen

hw4-ukrainian-math-lora es un adaptador LoRA entrenado sobre el modelo base google/gemma-3-4b-it para resolver problemas de matematicas de quinto de primaria en ucraniano. Lo desarrolla el usuario hayevska en el contexto de la competicion de Kaggle *ukrainian-school-math-slm-hw4-ucu-ai-2026*, dentro de un ejercicio academico (HW4). El modelo no responde directamente con el resultado, sino que genera una explicacion breve en ucraniano seguida de un programa Python que, al ejecutarse en un sandbox restringido, imprime la respuesta final. Es un ejemplo de la tecnica program-of-thought aplicada a un dominio linguistico y educativo muy concreto.

El adaptador es un LoRA de rango 16 sobre las proyecciones de atencion y las capas MLP del transformer de Gemma 3 4B, con la torre de vision congelada. Se entrena con 2264 ejemplos reales procedentes del conjunto de entrenamiento de la competicion, destilados por rechazo desde Qwen/Qwen3-4B en modo no-thinking. El resultado reportado es una exactitud de 0,9800 con decodificacion greedy sobre una validacion fija de 300 filas.

Su relevancia es doble: por un lado, demuestra que un adaptador pequeno (0,3 GB) sobre un modelo de 4B puede alcanzar una precision muy alta en una tarea acotada; por otro, ilustra un patron de entrenamiento barato (30,6 minutos en una sola T4) y de evaluacion estricta (sandbox, normalizacion de respuesta) que es replicable en otros dominios de matematicas escolares con bajo presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 3 4B IT); torre de vision congelada |
| Parametros totales | no disponible (adaptador LoRA; el modelo base google/gemma-3-4b-it tiene aproximadamente 4 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; entrenamiento con max_len 768 |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder-only con atencion por ventanas y capas MLP, y modifica las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje; la torre de vision permanece congelada. Los hiperparametros de LoRA son rank 16, alpha 32 y dropout 0,05, con AdamW (weight decay 0), warmup lineal del 3 % y decaimiento coseno. Se entrenan 2 epocas con micro-batch 2 y acumulacion de gradiente 8, max_len 768, learning rate 2e-4 y semilla 42, en precision fp16 con flujo residual en fp32 (denominado float16res) sobre una unica GPU T4. El entrenamiento completo son 284 pasos de optimizador (4 descartados por el loss scaler), 758 508 tokens y una perdida final de 0,0984, en 30,6 minutos.

Los datos son exclusivamente reales: 2264 ejemplos derivados de 1162 problemas del train.csv de la competicion, excluyendo el split de validacion. El profesor es Qwen/Qwen3-4B en modo no-thinking con temperatura 0,7, top-p 0,8 y hasta 512 tokens nuevos, al que se le pide el mismo formato de salida (explicacion breve en ucraniano seguida de programa Python). Se aplica muestreo por rechazo: solo se conserva una muestra si su programa, al ejecutarse, imprime la respuesta dorada; entre las validas se retienen las mas cortas, con un maximo de 2 por problema. No se usan datos sinteticos. La innovacion principal no esta en la arquitectura sino en el pipeline: destilacion por rechazo con verificacion ejecutable y formato program-of-thought, que traslada el calculo a un interprete Python en lugar de forzar al modelo a hacer aritmetica en los pesos.

## Capacidades

- Resolucion de problemas de matematicas de quinto de primaria en ucraniano, con enunciados organizados por tema o skill.
- Generacion de una explicacion breve en ucraniano (2 a 4 lineas) antes del codigo.
- Generacion de programas Python que calculan la respuesta, usando solo `fractions`, `decimal` y `math`.
- Formato de salida verificable: el ultimo bloque Python cercado se ejecuta y su ultima linea impresa se normaliza a entero, decimal con punto o fraccion reducida `a/b`.
- Ajuste al template de chat de Gemma con mensajes de sistema y usuario.
- No soporta tool calling generico ni uso como agente multi-paso; su "herramienta" es el propio interprete Python del pipeline de evaluacion.
- Capacidades multilingues limitadas al ucraniano para esta tarea; el modelo base conserva sus capacidades originales, pero el adaptador no las refuerza.
- No dispone de modo thinking ni de vision activa en el adaptador.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria en ucraniano: el adaptador recibe el enunciado y devuelve explicacion y programa; el pipeline ejecuta el codigo en sandbox y compara la salida normalizada con la respuesta del alumno, lo que permite dar feedback sin depender de un corrector humano.
- Generacion de soluciones explicadas para plataformas educativas ucranianas: el modelo produce una justificacion breve en el idioma del estudiante y un calculo reproducible, adecuado para bancos de ejercicios y material de refuerzo.
- Evaluacion de modelos pequenos en tareas acotadas: sirve como referencia de hasta donde llega un LoRA de rango 16 sobre un 4B con solo 2264 ejemplos y 30 minutos de entrenamiento en una T4.
- Prototipado de pipelines program-of-thought: el par explicacion + programa ejecutable es un patron reutilizable para otras asignaturas (fisica, quimica, economia) donde la respuesta final deba ser verificable numericamente.
- Investigacion sobre destilacion por rechazo: el adaptador documenta un flujo completo (profesor Qwen3-4B, filtrado por ejecucion correcta, seleccion de las muestras mas cortas) que se puede replicar con otros profesores y dominios.
- Base para fine-tuning adicional en ucraniano: al ser un adaptador PEFT pequeno y con licencia gemma, se puede combinar con otros adaptadores o continuar el entrenamiento para cubrir cursos superiores, manteniendo el mismo formato de salida.
- Demostracion docente de evaluacion estricta: el sandbox con limite de 2 s de CPU y la normalizacion de respuestas son un ejemplo de como evitar falsos positivos por coincidencia textual en benchmarks de matematicas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud exact-match, decodificacion greedy (validacion de 300 filas, estratificada por skill, semilla 42) | 0,9800 |
| Exactitud exact-match, self-consistency (k=5, temperatura 0,7, voto mayoritario) | 0,9767 |

No se han publicado en la informacion disponible resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) ni comparaciones con otros modelos en la misma validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 0,3 GB y se suma al modelo base google/gemma-3-4b-it, que en fp16 ronda los 8 GB y en cuantizaciones de 4 bits baja a unos 2,5-3 GB.
- GPU recomendadas: el entrenamiento se hizo en una sola T4; para inferencia son suficientes GPUs consumer con 8-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) o GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU consumer: si, con el modelo base cuantizado a 4 u 8 bits; en fp16 requiere al menos 8-10 GB de VRAM.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador, vLLM o TGI para servir el modelo base con el adaptador fusionado, y llama.cpp/Ollama si se convierte a GGUF (no documentado en la model card).
- Latencia y throughput: no disponibles; el entrenamiento completo tardo 30,6 minutos en una T4, y la evaluacion usa greedy con un maximo de 320 tokens nuevos por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hayevska/hw4-ukrainian-math-lora | LoRA sobre 4B | no disponible (max_len 768 en entrenamiento) | Program-of-thought en ucraniano, curso 5 | gemma | Hugging Face, 0 descargas |
| google/gemma-3-4b-it (base) | aproximadamente 4B | no disponible en esta ficha | Modelo generalista multimodal | gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor) | aproximadamente 4B | no disponible en esta ficha | Modelo generalista, usado en modo no-thinking | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparados en la misma validacion, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas de matematicas de quinto de primaria en ucraniano; fuera de ese alcance el comportamiento no esta garantizado.
- Dependencia del sandbox: la respuesta solo es valida si el programa Python se ejecuta con el interprete y las restricciones descritas (solo `fractions`, `decimal`, `math`, 2 s de CPU); sin ese paso, la salida textual no es la respuesta final.
- Riesgo de alucinacion en la explicacion: el texto en ucraniano puede contener afirmaciones incorrectas aunque el programa calcule bien; la verificacion se apoya en la ejecucion, no en la prosa.
- Datos de entrenamiento derivados de una competicion: 2264 ejemplos de 1162 problemas, sin datos sinteticos; la cobertura de temas depende de la distribucion del train.csv y puede no representar todos los skills del curriculo.
- Sesgos y calidad linguistica no evaluados: no se han publicado analisis de sesgo, y el ucraniano generado procede de destilacion de Qwen3-4B, no de hablantes nativos.
- Licencia gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma, que impone restricciones y obligaciones de atribucion; conviene revisarlos antes de desplegar en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que limita la evidencia externa sobre su robustez.
- Sin benchmarks estandar ni comparaciones publicas: la unica metrica es la exactitud exact-match en una validacion de 300 filas del propio conjunto de la competicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hayevska/hw4-ukrainian-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Competicion de referencia: *ukrainian-school-math-slm-hw4-ucu-ai-2026* en Kaggle (no se dispone de URL directa en la informacion proporcionada)
