# JSW5307/qwen35-2b-no-hanja

## Resumen

qwen35-2b-no-hanja es un adaptador LoRA publicado por el usuario JSW5307 sobre el modelo base Qwen/Qwen3.5-2B. Su objetivo declarado es reducir la mezcla de caracteres hanja (sinogramas chinos) en las respuestas en coreano del modelo base, un fenomeno frecuente en modelos multilingues entrenados con predominio de datos en chino e ingles. El autor lo describe explicitamente como un ejercicio de aprendizaje ("학습 실습용"), no como un modelo listo para produccion.

El repositorio contiene unicamente los pesos del adaptador en formato safetensors (0,1 GB), no el modelo completo, por lo que requiere cargar Qwen/Qwen3.5-2B como base y aplicar el adaptador mediante la libreria PEFT. La licencia declarada es Apache 2.0 y el unico idioma indicado es el coreano.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin descargas ni validacion externa, y sus propios resultados reportados muestran un empeoramiento del objetivo que dice perseguir (mas respuestas con hanja tras el entrenamiento), lo que lo convierte en un caso instructivo sobre como no evaluar un ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3.5-2B; r=16, alpha=32, all-linear |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base Qwen3.5-2B no se detalla en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todas las capas lineales ("all-linear") del modelo Qwen3.5-2B. El entrenamiento se realizo con TRL SFTTrainer en modalidad de ajuste supervisado. Los datos de entrenamiento fueron generados por el propio modelo: se identificaron respuestas con mezcla de hanja, se bloquearon los tokens correspondientes a sinogramas y se regeneraron las respuestas, que se usaron como pares de entrenamiento. No se reporta el numero de ejemplos, el numero de tokens ni la composicion del dataset.

No hay informacion sobre RLHF, DPO ni sobre innovaciones tecnicas adicionales. La evaluacion declarada consistio en 200 preguntas de examen, decodificacion greedy y un system prompt fijo en coreano ("당신은 친절한 도우미입니다. 한국어로 답하세요.").

## Capacidades

- Generacion de texto en coreano heredada del modelo base Qwen3.5-2B.
- Supuesta reduccion de caracteres hanja en respuestas en coreano (objetivo del adaptador, no cumplido segun los propios datos del autor).
- Capacidades de razonamiento, codigo, matematicas o tool calling: no documentadas para este adaptador; dependerian integramente del modelo base.
- Soporte multilingue: no documentado; el autor solo declara coreano.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Estudio de tecnicas de ajuste fino con LoRA: el repositorio sirve como ejemplo practico de configuracion r16/alpha 32/all-linear con TRL SFTTrainer para quien quiera replicar el pipeline.
- Analisis de generacion de datos sinteticos: el metodo de bloquear tokens de hanja y regenerar respuestas es un patron reutilizable para construir datasets de preferencia o de correccion.
- Investigacion sobre contaminacion linguistica: util para estudiar por que los modelos multilingues filtran caracteres de otros sistemas de escritura en idiomas concretos.
- Docencia sobre evaluacion de modelos: el caso ilustra la importancia de definir metricas correctas, dado que el autor reporta un empeoramiento de la metrica objetivo.
- Pruebas de integracion de PEFT: permite validar flujos de carga de adaptadores sobre Qwen3.5-2B en entornos de experimentation.
- Base para un ajuste posterior corregido: el adaptador puede servir como punto de partida para reintentar el objetivo con datos y evaluacion mejor definidos.

## Benchmarks y rendimiento

Unico resultado reportado por el autor (200 preguntas, greedy):

| Metrica | Antes del entrenamiento | Despues del entrenamiento |
|---|---|---|
| Proporcion de respuestas con hanja | 28,5 % | 63,0 % |

El resultado indica que el adaptador incremento la presencia de hanja en lugar de reducirla. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base de 2B en precision completa requiere del orden de 4-6 GB, y en cuantizacion de 4 bits alrededor de 2 GB (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM seria suficiente para un modelo de 2B en la mayoria de configuraciones; no hay datos especificos del autor.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se aporta confirmacion.
- Opciones de despliegue: PEFT para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto y requeririan conversion o fusion con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JSW5307/qwen35-2b-no-hanja | Adaptador LoRA sobre 2B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Experimentacion personal; empeora su metrica objetivo |
| Qwen/Qwen3.5-2B | 2B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face | Modelo base; capacidades multilingues sin ajuste especifico |
| Alternativas de ajuste coreano sobre modelos pequenos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El propio autor advierte de que la mezcla de hanja puede no desaparecer por completo; los datos reportados muestran que de hecho aumento del 28,5 % al 63,0 %.
- El autor declara que no se entreno ni verifico la veracidad factual de las respuestas, por lo que el riesgo de alucinacion es el del modelo base, sin mitigacion adicional.
- El dataset de entrenamiento fue generado por el propio modelo, lo que puede amplificar sesgos y errores preexistentes.
- Solo se declara soporte de coreano; el comportamiento en otros idiomas no esta documentado.
- La evaluacion se limita a 200 preguntas con decodificacion greedy y un unico system prompt, sin validacion externa ni comparacion con lineas base robustas.
- Es un adaptador, no un modelo autonomo: requiere descargar y cargar Qwen/Qwen3.5-2B, cuyos terminos y limitaciones se aplican.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el uso en produccion no esta recomendado dado el estado experimental y los resultados negativos reportados.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso o validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JSW5307/qwen35-2b-no-hanja
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
