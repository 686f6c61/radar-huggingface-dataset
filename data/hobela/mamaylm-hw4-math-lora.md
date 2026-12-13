# Hobela/mamaylm-hw4-math-lora

## Resumen

Hobela/mamaylm-hw4-math-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario Hobela sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros derivado de la familia Gemma 3 y ajustado para el idioma ucraniano. El adaptador esta especializado en la resolucion de problemas matematicos de quinto de primaria en ucraniano mediante la generacion de codigo Python: el modelo escribe un programa, este se ejecuta y el numero impreso se toma como respuesta final (enfoque program-of-thought).

El modelo resuelve un problema muy concreto: mejorar la precision de un modelo pequeno en tareas de aritmetica escolar en ucraniano sin necesidad de reentrenar todos los pesos. Con solo 1.548 ejemplos de entrenamiento y un adaptador de rango 16, consigue pasar de una precision greedy de 0,8900 en el modelo base a 0,9833, y de 0,9367 a 0,9967 cuando se combinan 8 muestras con voto mayoritario.

Es relevante como ejemplo de ajuste eficiente (PEFT) sobre modelos multilingues pequenos y como pieza reutilizable en pipelines de evaluacion matematica o en competiciones tipo Kaggle. El repositorio ocupa 0,2 GB y se distribuye en formato safetensors compatible con la libreria PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3) con adaptador LoRA |
| Parametros totales | Aproximadamente 4.000 millones en el modelo base; el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa max length 1536) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en bfloat16) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0,05 |
| Capas adaptadas | Todas las capas de atencion y MLP del modelo de lenguaje |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros. El ajuste LoRA usa rango 16, alpha 32 y dropout 0,05, e inyecta las matrices de bajo rango en todas las capas de atencion y MLP del modelo de lenguaje. El entrenamiento emplea AdamW con tasa de aprendizaje 1e-4, schedule coseno, 2 epocas, batch efectivo de 16 (2 x 8 de acumulacion), longitud maxima de 1536 tokens y precision bfloat16, ejecutado en una unica RTX 4090.

Los datos de entrenamiento combinan los problemas de `train.csv` de la competicion de Kaggle (excluyendo una particion de validacion de 300 problemas) con 658 problemas sinteticos generados por scripts Python propios, hasta un total de 1.548 ejemplos. Las soluciones fueron generadas por el modelo profesor Qwen/Qwen3-4B-Instruct-2507 con 4 muestras por problema; solo se conservaron aquellas cuya ejecucion producia la respuesta correcta, lo que constituye un filtrado por verificacion de resultado. El prompt de inferencia (denominado `POT_FT` en el cuaderno del autor) induce el enfoque program-of-thought: el modelo genera codigo Python, se ejecuta y el numero impreso se considera la respuesta.

## Capacidades

- Generacion de codigo Python para resolver problemas aritmeticos y de logica de nivel escolar.
- Razonamiento matematico de quinto de primaria en ucraniano mediante program-of-thought.
- Resolucion de problemas con verificacion por ejecucion del codigo generado.
- Auto-consistencia: el modelo admite muestreo multiple y voto mayoritario (8 muestras) para mejorar la precision.
- Capacidades heredadas del modelo base MamayLM-Gemma-3-4B-IT-v1.0 (generacion de texto e instrucciones en ucraniano), si bien el adaptador esta especializado en matematicas.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el flujo es de un solo paso (generar codigo, ejecutar, responder).
- Capacidades multilingues: limitadas al ucraniano segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no documentadas.

## Casos de uso

- Evaluacion de modelos matematicos en ucraniano: el adaptador sirve como referencia de precision en problemas de quinto de primaria, con una linea base medida (0,9833 greedy) para comparar otros modelos.
- Competiciones tipo Kaggle: el pipeline de program-of-thought con ejecucion de codigo y voto mayoritario es directamente reutilizable en competiciones de resolucion matematica.
- Tutoria escolar automatizada: el modelo puede generar explicaciones paso a paso en ucraniano para problemas aritmeticos, con la ventaja de que la respuesta numerica se verifica ejecutando el codigo.
- Generacion de datos sinteticos: el adaptador puede producir soluciones verificadas en formato codigo que sirvan para ampliar datasets de entrenamiento matematico.
- Investigacion en PEFT: sirve como caso de estudio de ajuste LoRA de bajo coste (una RTX 4090, 1.548 ejemplos) sobre un modelo multilingue pequeno.
- Validacion de pipelines de ejecucion de codigo: util para probar entornos de sandbox que ejecutan codigo generado por el modelo y extraen la salida numerica.
- Integracion en asistentes educativos: desplegado junto al modelo base, permite responder consultas matematicas en ucraniano con alta fiabilidad en el dominio entrenado.

## Benchmarks y rendimiento

Resultados de validacion sobre 300 problemas de `train.csv` (semilla 36), segun la model card:

| Modelo | Greedy | 8 muestras + voto |
|---|---|---|
| MamayLM base, mismo prompt | 0,8900 | 0,9367 |
| Este adaptador LoRA | 0,9833 | 0,9967 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 4.000 millones de parametros requiere aproximadamente 8 GB en bfloat16 y alrededor de 3-4 GB en cuantizacion de 4 bits.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090; para inferencia cabe en GPUs consumer con 8-16 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con transformers + peft; tambien puede fusionarse y convertirse a GGUF para llama.cpp u Ollama, o servirse con vLLM o TGI tras la fusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hobela/mamaylm-hw4-math-lora | ~4B (base) + LoRA | No disponible | 0,9833 greedy / 0,9967 con voto | No disponible | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | ~4B | No disponible | 0,8900 greedy / 0,9367 con voto | No disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (profesor) | ~4B | No disponible | No evaluado en esta tarea | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de otros adaptadores matematicos comparables.

## Limitaciones y advertencias

- Dominio muy restringido: solo se ha entrenado para problemas de matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio no esta documentado.
- Dependencia de ejecucion de codigo: la respuesta final requiere ejecutar el Python generado; un fallo de ejecucion o un codigo mal formado invalida la respuesta.
- Riesgo de alucinacion: aunque el filtrado por verificacion reduce errores, el modelo puede generar codigo que se ejecute sin error pero con logica incorrecta.
- Idiomas: la model card solo declara ucraniano; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Licencia: no disponible, por lo que no puede confirmarse el uso comercial; ademas, la licencia del modelo base Gemma 3 impone sus propias condiciones que deben verificarse.
- Sesgos: no documentados en la informacion proporcionada.
- Contexto: la longitud de contexto del modelo base no se especifica; el entrenamiento usa 1536 tokens, lo que limita problemas muy largos.
- Madurez: repositorio con 0 descargas y 0 likes, publicado en diciembre de 2026; sin mantenimiento ni comunidad documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hobela/mamaylm-hw4-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Libreria PEFT: https://huggingface.co/docs/peft
