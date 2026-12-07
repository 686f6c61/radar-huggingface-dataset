# ke1rro/hm4-gemma-qwen3-lora

## Resumen

hm4-gemma-qwen3-lora es un adaptador PEFT (LoRA/QLoRA) entrenado por el usuario ke1rro sobre el modelo base google/gemma-3-4b-it. El adaptador especializa el modelo base para resolver problemas de matematicas de nivel de quinto de primaria en ucraniano, en modalidad exclusivamente de texto. Se trata, por tanto, de un fine-tuning de tarea concreta y no de un modelo fundacional: su valor esta en el ajuste fino sobre un dominio linguistico y educativo muy delimitado.

El adaptador se entreno mediante SFT con QLoRA sobre trayectorias de razonamiento generadas por un profesor (Qwen3-4B), con perdida calculada solo en tokens de asistente. El conjunto de datos de entrenamiento consta de 1.144 filas, con 382 filas de validacion, procedentes del subconjunto Kmit Math 5 del reto UCU AI 2026 HW4.

Es relevante como ejemplo de pipeline de destilacion de razonamiento (teacher Qwen3-4B sobre alumno Gemma-3-4B) aplicado a una competicion educativa, con evaluacion exacta sobre un split fijo y metricas de comparacion emparejada publicadas. El repositorio pesa 0,1 GB y contiene unicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Gemma 3 4B Instruct) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base google/gemma-3-4b-it tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (limite de secuencia en entrenamiento: 768 tokens) |
| Tipos de cuantizacion | NF4 con cuantizacion doble y computo FP32 (bitsandbytes); el adaptador se publica en safetensors |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder de 4.000 millones de parametros en su variante instruct. El fine-tuning emplea PEFT QLoRA con rango 16, alpha 32 y dropout 0,05, sobre un runtime NVIDIA T4 con cuantizacion NF4, computo FP32 y cuantizacion doble. Se realizaron dos epochs con 113 actualizaciones AdamW por epoch, tasa de aprendizaje inicial de 1e-4, microbatch de un ejemplo con ocho pasos de acumulacion, limite de secuencia de 768 tokens y semilla 2026. La perdida se calcula solo sobre tokens de asistente.

Los datos de entrenamiento proceden del subconjunto de matematicas Kmit Math 5 (solo texto) del reto UCU AI 2026 HW4, con 1.144 filas de entrenamiento y 382 de validacion. El profesor Qwen3-4B (revision 1cfa9a72...) genero dos candidatos solo con enunciado y dos candidatos condicionados por pista por cada problema de entrenamiento. Las respuestas finales de los candidatos se contrastaron con las etiquetas canonicas; la coincidencia exacta de respuesta final actua como evidencia de la trayectoria de razonamiento. La cohorte F01 final contiene 897 ejemplos, todos del split de entrenamiento. El adaptador seleccionado es el segundo epoch del run ke1rro/hm4-qlora/9.

## Capacidades

- Generacion de texto y razonamiento matematico en ucraniano a nivel de quinto de primaria (enteros, decimales y fracciones con representacion canonica).
- Resolucion de problemas con enunciado y con pistas condicionadas (el profesor genero candidatos en ambas modalidades).
- Razonamiento multi-paso guiado por trayectorias de profesor (destilacion de cadenas de razonamiento).
- Generacion de respuestas finales en formato canonico (enteros, decimales, fracciones) apta para evaluacion por coincidencia exacta.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ucraniano segun la model card; no se documenta transferencia a otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el adaptador es exclusivamente de texto.

## Casos de uso

- Evaluacion de tecnicas de destilacion de razonamiento: el adaptador sirve como referencia reproducible de un pipeline teacher-alumno (Qwen3-4B a Gemma-3-4B) sobre un split fijo con metricas emparejadas y bootstrap, util para investigacion en SLM.
- Tutoria automatica de matematicas escolares en ucraniano: el modelo puede resolver problemas de quinto de primaria con enunciado y con pistas, adecuado para un asistente educativo de refuerzo en ese nivel y idioma.
- Generacion de datos sinteticos de razonamiento matematico: las trayectorias del adaptador pueden filtrarse por coincidencia exacta de respuesta y reutilizarse como datos de entrenamiento para modelos menores.
- Benchmark interno de robustez linguistica: al estar especializado en ucraniano, permite medir la degradacion del modelo base en tareas fuera de su distribucion original.
- Prototipado de asistentes educativos con despliegue ligero: al ser un adaptador de 0,1 GB sobre un base de 4B cuantizable en NF4, encaja en entornos con una sola GPU T4 o consumer de gama media.
- Analisis de errores en evaluacion exacta: la comparacion entre recetas (greedy, few-shot, voto por desacuerdo) documentada por el autor permite estudiar el efecto de estrategias de decodificacion sobre la precision exacta.
- Reproducibilidad de competiciones: el adaptador y su configuracion (qlora.toml, notebook 07_qlora.ipynb) permiten replicar el resultado de 90,05% de precision exacta en el split de validacion.

## Benchmarks y rendimiento

Resultados sobre el split fijo de 382 IDs de validacion, con precision de coincidencia exacta de cadena canonica:

| Receta | Respuestas exactas | Precision |
|---|---:|---:|
| Gemma P02, greedy | 338/382 | 88,48% |
| Gemma P04r, greedy few-shot | 348/382 | 91,10% |
| Gemma T01 opcional, replay de respuesta marcada | 356/382 | 93,19% |
| Gemma voto por desacuerdo, tres prompts | 362/382 | 94,76% |
| Gemma F01, epoch 1 | 341/382 | 89,27% |
| Gemma F01, epoch 2 (adaptador publicado) | 344/382 | 90,05% |

El adaptador F01 epoch 2 se evaluo con P02, una completion greedy, presupuesto de generacion de 512 tokens y batch de 8. La diferencia emparejada frente a P04r es de -1,05 puntos porcentuales, con intervalo de confianza bootstrap al 95% de -5,24 a +2,88. Las ejecuciones base de prompting usaron pesos FP32, mientras que F01 uso pesos NF4 con computo FP32. La fila T01 de replay de respuesta marcada es un diagnostico retrospectivo. Los resultados caracterizan unicamente este split fijo de problemas de matematicas escolares ucranianas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB; el modelo base Gemma-3-4B en NF4 requiere aproximadamente 3-4 GB de VRAM, mas overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA T4 (configuracion usada en entrenamiento), RTX 3090, RTX 4090, A100, H100.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM usando cuantizacion NF4; en FP32 el base de 4B requiere aproximadamente 16 GB.
- Opciones de despliegue: Transformers con PEFT y bitsandbytes (documentado por el autor); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor fija un presupuesto de generacion de 512 tokens y batch de 8 para evaluacion, sin publicar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision exacta (split 382) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ke1rro/hm4-gemma-qwen3-lora (F01 epoch 2) | 4B (base) + LoRA | No disponible | 90,05% | Gemma | Hugging Face (adaptador) |
| google/gemma-3-4b-it (P04r few-shot) | 4B | No disponible | 91,10% | Gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor, sin evaluacion en este split) | 4B | No disponible | No disponible | Apache 2.0 (segun modelo base) | Hugging Face |

La comparacion directa con alternativas fuera de este split no esta documentada en la informacion proporcionada. El unico contraste cuantitativo disponible es interno: el adaptador queda 1,05 puntos porcentuales por debajo de la receta few-shot P04r sobre el mismo split.

## Limitaciones y advertencias

- Dominio muy restringido: matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio no esta evaluado y probablemente degrade el comportamiento general del base.
- Riesgo de alucinacion en razonamientos: al entrenarse sobre trayectorias de profesor filtradas por coincidencia exacta de respuesta, el adaptador puede imitar el formato de razonamiento sin garantizar correccion fuera del split.
- Sesgo de evaluacion: la metrica es coincidencia exacta de cadena canonica sobre un unico split fijo de 382 problemas; no hay evaluacion en otros conjuntos ni en otros idiomas.
- Limitacion de contexto en entrenamiento: secuencias de 768 tokens; problemas mas largos pueden truncarse.
- Restricciones de licencia: uso y distribucion sujetos a Gemma Terms of Use y Gemma Prohibited Use Policy; el uso comercial esta condicionado por dichos terminos.
- Caveat de reproducibilidad: las ejecuciones base usaron FP32 y F01 uso NF4 con computo FP32, lo que introduce una diferencia de precision entre recetas comparadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- El adaptador no incluye el modelo base; es necesario descargar google/gemma-3-4b-it en la revision 093f9f388b31de276ce2de164bdc2081324b9767.

## Enlaces

- Hugging Face: https://huggingface.co/ke1rro/hm4-gemma-qwen3-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio del proyecto: https://github.com/ke1rro/hm4
- Dataset y atribucion de la competicion: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy/
- Metricas legibles por maquina: eval_results.json (en el repositorio del modelo)
