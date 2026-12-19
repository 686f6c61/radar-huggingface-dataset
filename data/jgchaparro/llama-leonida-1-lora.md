# jgchaparro/Llama-Leonida-1-lora

## Resumen

Llama-Leonida-1-lora es un adaptador LoRA para traduccion bidireccional entre griego moderno y tsaconio, una lengua helenica en peligro critico de extincion hablada en el Peloponeso y descendiente del dorico laconio antiguo. Lo desarrolla el usuario jgchaparro dentro del proyecto Tsakonian Digital, y se construye sobre el modelo base ilsp/Llama-Krikri-8B-Instruct-v1.5, una adaptacion al griego de Llama 3.1 8B realizada por el ILSP (Athena Research Center) con vocabulario griego ampliado.

El adaptador resuelve un problema de traduccion automatica de muy bajos recursos: el tsaconio apenas cuenta con corpus paralelos y carece de soporte en los sistemas comerciales. Leonida se entrena exclusivamente con fuentes abiertas, principalmente el sitio tsakonika.online de Panos Marneris, y emplea un esquema en dos fases: ajuste supervisado sobre 19.004 pares de frases y posterior aprendizaje por refuerzo con GRPO sobre 2.132 pares adicionales no vistos en la primera fase.

Es relevante ahora porque demuestra que un modelo de 8.000 millones de parametros, ejecutable en un portatil con cuantizacion Q4_K_M, puede alcanzar chrF++ 83,8 y BLEU 71,3 en un dominio de traduccion extremadamente nicho. No obstante, el propio autor advierte de que esta ficha corresponde a una version anterior (actualizacion GRPO 350 de una ejecucion previa) y recomienda usar Llama-Leonida para trabajos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B adaptado al griego por ILSP), con adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA se distribuye por separado en un repo de 0,7 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso longitud maxima de secuencia de 768 tokens) |
| Tipos de cuantizacion | El adaptador se publica en safetensors; el autor referencia versiones GGUF Q8_0, Q5_K_M y Q4_K_M en repositorios hermanos |
| Idiomas soportados | Griego moderno y tsaconio (codigo `el`); el tsaconio se escribe en ortografia Kostakis |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF disponible en repositorios separados |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 64 aplicado sobre las capas de atencion y MLP del modelo base ilsp/Llama-Krikri-8B-Instruct-v1.5, que a su vez es Llama 3.1 8B con entrenamiento adicional en griego y vocabulario griego extendido. El ajuste se realizo con Unsloth en precision bf16, tasa de aprendizaje 0,0002 con decaimiento coseno y 3 % de warmup, AdamW de 8 bits, tamano de lote efectivo 16, longitud maxima de secuencia de 768 tokens y hasta 3 epocas (7.128 pasos). La perdida se calcula unicamente sobre la respuesta del modelo.

El entrenamiento consta de dos fases. La primera es ajuste supervisado sobre 19.004 pares tsaconio-griego usados en ambas direcciones (38.008 ejemplos), con seleccion de checkpoint cada 750 pasos mediante chrF++ sobre 400 ejemplos de validacion, alcanzando chrF++ 80,78. La segunda fase aplica Group Relative Policy Optimization (perdida Dr. GRPO, sin termino KL) sobre 2.132 pares adicionales en 4.045 prompts, muestreando 8 traducciones por prompt a temperatura 0,9. La recompensa combina mitad chrF++ de frase, mitad (1 - TER) y una bonificacion por coincidencia exacta, con penalizaciones automaticas por errores de puntuacion, numeros, mayusculas y diacriticos. Tras 400 actualizaciones de 16 prompts, el adaptador publicado corresponde a la actualizacion 350 con chrF++ de validacion 81,30.

## Capacidades

- Traduccion bidireccional griego moderno a tsaconio y viceversa en un unico modelo.
- Lectura y escritura de tsaconio en ortografia Kostakis con diacriticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Salida restringida a la traduccion: el prompt de sistema instruye al modelo a devolver solo la traduccion, sin texto adicional.
- Seguimiento de plantilla de chat Llama 3.1 con indicacion explicita del idioma de origen y destino.
- Capacidad de ejecucion local en hardware de consumo gracias al tamano de 8.000 millones de parametros y a las versiones GGUF.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion historica y etnografica: el modelo permite verter textos en tsaconio a griego moderno para investigadores que trabajan con fuentes escritas en ortografia Kostakis, aprovechando que ha sido entrenado especificamente sobre ese sistema de escritura.
- Preservacion digital de lengua amenazada: instituciones culturales pueden generar versiones en griego moderno de materiales en tsaconio para hacerlos accesibles a un publico mas amplio, con un modelo de licencia Llama 3.1 y ejecucion local que evita dependencias de servicios en la nube.
- Creacion de materiales didacticos bilingues: educadores pueden producir pares de frases griego-tsaconio para cursos o aplicaciones de aprendizaje, dado el chrF++ 83,8 en el benchmark TDB.
- Subtitulado y traduccion de contenido audiovisual comunitario: grabaciones de hablantes nativos pueden transcribirse y traducirse al griego moderno con un modelo que cabe en un portatil, facilitando el archivo en comunidades locales.
- Evaluacion comparativa de tecnicas de RL para lenguas de bajos recursos: investigadores pueden reproducir el pipeline SFT + GRPO del autor, con hiperparametros y curva de validacion documentados, como linea base en experimentos de traduccion de bajos recursos.
- Integracion en herramientas de escritorio para hablantes: aplicaciones de traduccion offline basadas en llama.cpp, Ollama o LM Studio pueden incorporar las versiones GGUF Q4_K_M para asistir a hablantes de tsaconio sin conexion a internet.
- Normalizacion y conversion de ortografias: aunque el modelo esta optimizado para Kostakis, puede emplearse como apoyo en la revision de textos tsaconios convertidos desde otras ortografias, un paso que el autor documento en la preparacion del corpus.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark Bench V2.2:

| Metrica | Valor |
|---|---|
| chrF++ | 83,8 |
| BLEU | 71,3 |
| TER | 16,7 |

Evolucion durante la fase GRPO (validacion, 400 ejemplos):

| Actualizacion | chrF++ validacion | TER | Tsaconio a griego chrF++ | Griego a tsaconio chrF++ |
|---|---|---|---|---|
| 0 (fase 1) | 80,78 | 20,23 | 81,31 | 80,29 |
| 50 | 80,92 | 20,20 | 81,56 | 80,32 |
| 100 | 80,95 | 20,12 | 81,50 | 80,44 |
| 150 | 81,12 | 19,91 | 81,67 | 80,60 |
| 200 | 81,23 | 19,76 | 81,76 | 80,74 |
| 250 | 81,25 | 19,78 | 81,91 | 80,64 |
| 300 | 81,16 | 19,82 | 81,75 | 80,61 |
| 350 (seleccionado) | 81,30 | 19,67 | 81,79 | 80,84 |
| 400 | 81,17 | 19,84 | 81,80 | 80,58 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos en MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en bf16 para el modelo fusionado de 8.000 millones de parametros; aproximadamente 5-6 GB con cuantizacion Q4_K_M y 8-9 GB con Q8_0, segun el tamano habitual de Llama 3.1 8B (estimacion, no confirmada en la informacion proporcionada).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 o similar con 24 GB para inferencia en 16 bits; GPUs de 8-12 GB para las versiones GGUF cuantizadas.
- Compatibilidad con GPU de consumo: si, el autor indica explicitamente que el archivo Q4_K_M se ejecuta en un portatil.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante las versiones GGUF; transformers con el adaptador LoRA o el modelo fusionado; Unsloth (`FastModel.from_pretrained` con `load_in_4bit=True`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida-1-lora (esta ficha) | 8.000 millones (base) + LoRA | No disponible | chrF++ 83,8 / BLEU 71,3 / TER 16,7 (Bench V2.2) | llama3.1 | Adaptador LoRA, modelo fusionado y GGUF en Hugging Face |
| Llama-Leonida (version recomendada) | 8.000 millones (base) | No disponible | chrF++ 84,80 (TDB) | llama3.1 | Modelo fusionado, LoRA y GGUF en Hugging Face |
| ilsp/Llama-Krikri-8B-Instruct-v1.5 (modelo base) | 8.000 millones | No disponible | No disponible para tsaconio | Llama 3.1 | Hugging Face |
| Modelos de traduccion genericos (p. ej. NLLB) | No disponible | No disponible | No disponible para tsaconio en la informacion proporcionada | No disponible | No disponible |

La comparativa con sistemas genericos de traduccion no puede cuantificarse porque no se han proporcionado resultados de esos modelos sobre tsaconio. La comparacion mas directa es con la version posterior Llama-Leonida del mismo autor, que mejora el chrF++ de 83,8 a 84,80 en el benchmark TDB.

## Limitaciones y advertencias

- Version obsoleta: el propio autor advierte de que este repositorio contiene una version anterior (actualizacion GRPO 350 de una ejecucion previa) y recomienda usar Llama-Leonida, Llama-Leonida-3-lora o Llama-Leonida-GGUF para trabajos nuevos.
- Dependencia de la ortografia: el modelo solo rinde bien con tsaconio escrito en ortografia Kostakis; textos en otras ortografias se traducen peor.
- Dominio muy restringido: entrenado exclusivamente para traduccion griego-tsaconio; no debe esperarse capacidad general de chat, razonamiento o codigo.
- Sesgo de fuente: el corpus proviene casi en su totalidad del sitio tsakonika.online de Panos Marneris, por lo que el estilo y el vocabulario del modelo reflejan esa fuente.
- Riesgo de alucinacion en traduccion: aunque el entrenamiento con GRPO penaliza salidas vacias, copias de la fuente, longitudes discrepantes y truncamientos, no se documentan tasas de error por tipo de texto ni evaluaciones fuera de dominio.
- Restricciones de licencia: la licencia llama3.1 impone condiciones de uso comercial y de redistribucion que deben revisarse antes de desplegar el modelo en productos.
- Longitud de contexto: no se especifica la ventana efectiva del modelo; el entrenamiento se realizo con secuencias de hasta 768 tokens, por lo que frases o parrafos largos pueden degradar la calidad.
- Ausencia de datos de produccion: no hay informacion sobre latencia, throughput ni estabilidad en despliegues concurrentes.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/jgchaparro/Llama-Leonida-1-lora
- Modelo fusionado 16 bits: https://huggingface.co/jgchaparro/Llama-Leonida-1
- Versiones GGUF: https://huggingface.co/jgchaparro/Llama-Leonida-1-GGUF
- Version recomendada (Llama-Leonida): https://huggingface.co/jgchaparro/Llama-Leonida
- Adaptador LoRA de la version recomendada: https://huggingface.co/jgchaparro/Llama-Leonida-3-lora
- GGUF de la version recomendada: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente principal del corpus: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
