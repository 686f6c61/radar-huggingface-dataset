# jamescaden/DudZ-Qwen3-0.6B-Math-Code-Experimental

## Resumen

DudZ-Qwen3-0.6B-Math-Code-Experimental es un modelo de lenguaje de 0,6 mil millones de parametros publicado por el usuario jamescaden (bajo la etiqueta DudZ). Se trata de un merge experimental de pesos: combina al 50 % dos adaptaciones del modelo base Qwen/Qwen3-0.6B realizadas por suayptalha, una orientada a matematicas (Qwen3-0.6B-Math-Expert) y otra a codigo (Qwen3-0.6B-Code-Expert). El objetivo declarado es estudiar como un modelo pequeno gestiona aritmetica y Python cuando se fusionan dos especializaciones.

El merge se realizo promediando de forma igual los pesos correspondientes de ambos checkpoints y redondeando a BF16, conservando el tokenizer, la configuracion y la arquitectura Qwen3 originales. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors compatibles con Transformers, sin necesidad de codigo personalizado.

Su relevancia es acotada: se presenta como un experimento reproducible (el autor verifico los 596.049.920 valores en 310 tensores frente al punto medio esperado) para analizar si un merge sencillo de especializaciones preserva capacidades en modelos pequenos. Los resultados locales propios indican que no mejora de forma general a los modelos padre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), configuracion original de Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y configuracion de Qwen/Qwen3-0.6B, un transformer causal de 596.049.920 parametros. No se ha realizado entrenamiento adicional del merge: los pesos se obtuvieron promediando uno a uno los valores correspondientes de Qwen3-0.6B-Math-Expert y Qwen3-0.6B-Code-Expert con peso 0,5/0,5 y redondeo a BF16. Se conservan intactos el tokenizer y la configuracion del checkpoint original.

Los modelos padre, adaptados por suayptalha sobre Qwen3-0.6B, no documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. El autor del merge verifico los 596.049.920 valores de los 310 tensores almacenados frente al punto medio esperado, documentandolo mediante NOTICE, LICENSE y el archivo SHA256SUMS.txt para comprobar la integridad de las descargas.

## Capacidades

- Generacion de texto conversacional mediante plantilla de chat (apply_chat_template).
- Razonamiento aritmetico y resolucion de problemas matematicos basicos, aunque con resultados limitados segun la evaluacion del autor.
- Generacion de codigo Python, incluyendo funciones sencillas (por ejemplo, suma de numeros impares en una lista).
- Especializacion combinada en matematicas y programacion por fusion de dos modelos padre especializados.
- Capacidades multilingues: no disponibles documentadas.
- Tool calling, uso de agentes, modo de razonamiento extendido y capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Estudio de tecnicas de model merging: el modelo sirve como caso controlado para medir si el promedio simple de pesos preserva o degrada competencias en modelos pequenos de 0,6B parametros.
- Prototipado rapido en local de asistente de codigo Python: permite probar plantillas de chat y generacion de funciones sencillas con un modelo ligero compatible con Transformers.
- Generacion asistida de fragmentos aritmeticos y utilitarios: util para experimentos academicos sobre resolucion de problemas numericos de baja complejidad donde no se requiere precision produccion.
- Evaluacion comparativa de checkpoints: su tabla de evaluacion local (preguntas juzgadas correctas y pases automatizados) sirve para montar pipelines de evaluacion reproducibles frente a los modelos padre.
- Docencia e investigacion sobre fusion de especializaciones: ejemplo practico que ilustra como se combinan dos adaptaciones del mismo modelo base rondando a BF16.
- Despliegue en entornos con recursos muy limitados: al tratarse de un modelo de ~0,6B parametros, puede ejecutarse en CPU o GPUs de consumo como banco de pruebas, siempre con revision humana de los resultados.
- Verificacion de integridad de descargas: el repositorio incluye SHA256SUMS.txt y NOTICE, util como referencia en procesos de auditoria de modelos.

## Benchmarks y rendimiento

Resultados de la evaluacion local del autor sobre un conjunto pequeno de diez preguntas:

| Checkpoint | Respuestas juzgadas correctas | Pases automatizados | Decodificacion en caliente (tokens/s) |
|---|---:|---:|---:|
| Math Expert | 4/10 | 3/10 | 49,83 |
| Code Expert | 3/10 | 3/10 | 49,76 |
| DudZ 50/50 | 4/10 | 3/10 | 49,53 |

El autor indica que los dos metodos de puntuacion tratan algunos formatos de manera distinta, que las mediciones son locales sobre una muestra pequena y que no establecen retencion general de habilidades. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 596.049.920 parametros en BF16 el peso ronda los ~1,2 GB (el repositorio ocupa 1,2 GB), por lo que en cuantizacion FP16/BF16 deberia caber holgadamente en GPUs de consumo.
- GPU recomendadas: no se indican en la informacion proporcionada; por tamano, seria viable en GPUs de consumo tipo RTX 3060, RTX 4090 o similares, asi como en entornos CPU, aunque no hay validacion publicada.
- Cabe en GPU de consumo: si, por el tamano del modelo, aunque no hay recomendaciones oficiales.
- Opciones de despliegue: Transformers (biblioteca declarada) y text-generation-inference (etiqueta en el Hub). No hay confirmacion de soporte para vLLM, llama.cpp, Ollama o TGI mas alla de las etiquetas del Hub.
- Latencia y throughput: ~49,5 tokens/s en decodificacion en caliente segun la medicion local del autor, sin especificar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eval local) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ-Qwen3-0.6B-Math-Code-Experimental | 596.049.920 | no disponible | 4/10 correctas; 3/10 pases; ~49,5 tok/s | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Math-Expert (padre) | ~0,6B (derivado de Qwen3-0.6B) | no disponible | 4/10 correctas; 3/10 pases; ~49,8 tok/s | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Code-Expert (padre) | ~0,6B (derivado de Qwen3-0.6B) | no disponible | 3/10 correctas; 3/10 pases; ~49,8 tok/s | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596.049.920 | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo marcado como experimental: el propio autor senala que el merge no mejora de forma general al padre de matematicas y solo lo iguala en la prueba de diez preguntas.
- La evaluacion se realizo sobre una muestra pequena (10 preguntas) con dos metodos de puntuacion que difieren en el tratamiento de formatos; no establece retencion general de habilidades.
- Riesgo de alucinacion y errores de calculo: el autor recomienda verificar las computaciones y revisar el codigo generado antes de usarlo.
- Idiomas soportados no documentados; no hay garantias multilingues declaradas.
- Longitud de contexto no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion habituales, pero no hay garantia de idoneidad para produccion.
- Inferencia declarada como "false" en la model card, aunque se proporciona codigo de ejemplo funcional con Transformers.
- No se dispone de benchmarks estandar publicados; las cifras existentes provienen de mediciones locales no reproducidas por terceros.
- Verificar la integridad de los archivos con SHA256SUMS.txt antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/jamescaden/DudZ-Qwen3-0.6B-Math-Code-Experimental
- Modelo padre (Math Expert): https://huggingface.co/suayptalha/Qwen3-0.6B-Math-Expert/tree/f8088d25588a800bd60ccb8cd3ef8a2c9912dee5
- Modelo padre (Code Expert): https://huggingface.co/suayptalha/Qwen3-0.6B-Code-Expert/tree/02c021dfc15bb3c2d4bd6d26671aba778fc4e840
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Archivos de integridad en el repositorio: NOTICE, LICENSE y SHA256SUMS.txt
