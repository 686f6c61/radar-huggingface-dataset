# keepsloading/Linfer-4B

## Resumen
Linfer-4B es un checkpoint GGUF de 4.326.350.848 parametros derivado del modelo base Qwen/Qwen3.5-4B, publicado por el usuario keepsloading bajo licencia Apache 2.0. Se trata de un ajuste fino (SFT) orientado a mejorar la adherencia a instrucciones, el razonamiento logico y matematico y la generacion de codigo y JSON en un formato listo para inferencia local con llama.cpp. El paquete se distribuye como un unico archivo cuantizado en Q4_K_M de 2.815.891.616 bytes (2,82 GB) destinado a la aplicacion de escritorio y Android Linfer, que comparte computo cifrado entre dispositivos.

El modelo hereda del base el soporte conversacional y capacidades multimodales, aunque el archivo principal contiene solo pesos de texto: la parte de vision se carga de forma condicional desde el mmproj-F16.gguf de unsloth/Qwen3.5-4B-GGUF cuando se adjunta una imagen. La evaluacion publicada por el autor (36 prompts sobre T4 con CUDA) reporta un 97,2 % de aciertos frente al 88,9 % del modelo stock, con reduccion de generaciones truncadas de 5 a 0 y mejores metricas de velocidad y memoria.

Es relevante porque demuestra un flujo de ajuste fino reproducible en hardware modesto (2x T4 en Kaggle) sobre un modelo de 4B, cuantizado despues para inferencia en CPU o GPU de consumo, y porque documenta de forma transparente una fuga de datos parcial en su conjunto de entrenamiento v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B); no se detalla en la informacion disponible |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint publicado); merge previo en 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 (los pesos derivados quedan sujetos a la licencia del modelo base Qwen/Qwen3.5-4B) |
| Formato de pesos | GGUF (llama.cpp), archivo linfer-4b-v1.Q4_K_M.gguf |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only heredada de Qwen3.5-4B, con 4.326.350.848 parametros totales. No se dispone de informacion sobre la composicion del dataset base ni sobre si el modelo original incluyo RLHF o DPO; el ajuste fino aplicado aqui es exclusivamente SFT (supervisado), sin etapa de preferencias documentada.

El ajuste se realizo en Kaggle con 2 GPU T4, con autofallback a float32 y LoRA de rango 32, alpha 32, learning rate 1,5e-4, 2 epocas y 152 pasos. Tras el entrenamiento se fusionaron los adaptadores en un modelo de 16 bits y se cuantizo a Q4_K_M con llama-b13793. El autor advierte que el conjunto de entrenamiento v1 (build_dataset.py v1) solapaba dos prompts de evaluacion de Python (clamp y is_palindrome), por lo que los resultados deben interpretarse como evaluacion parcialmente vista.

## Capacidades
- Generacion de texto conversacional y seguimiento de instrucciones en un solo turno.
- Generacion y correccion de codigo (evaluacion 6/6 en la categoria code).
- Generacion de JSON estructurado y salida formateada (6/6).
- Razonamiento logico y resolucion de problemas matematicos (6/6 en math frente a 3/6 del base).
- Respuestas fundamentadas en contexto proporcionado (grounded, 5/6 en la evaluacion).
- Capacidad multimodal de vision ilustrada mediante un proyector externo mmproj-F16.gguf, cargado de forma condicional al adjuntar una imagen.
- No se documenta soporte de tool calling, function calling, uso de agentes ni modo de razonamiento explicito.

## Casos de uso
- Asistente local offline en escritorio o Android: el checkpoint de 2,82 GB en Q4_K_M se carga con llama.cpp en el terminal del usuario sin conexion, encaja con el enfoque de Linfer de ejecucion local y bajo consumo de memoria.
- Generacion de codigo en entornos sin red: el modelo alcanza 6/6 en la categoria de codigo de la evaluacion y puede usarse dentro de editores o scripts para completar y revisar funciones Python.
- Produccion de JSON estructurado para integraciones internas: la puntuacion 6/6 en la categoria json lo hace adecuado cuando se requiere salida de esquema fijo sin servidor externo.
- Apoyo en tareas matematicas y logicas de complejidad media: mejora el modelo base de 3/6 a 6/6 en matematicas en el conjunto de evaluacion, por lo que es util para ejercicios verificables.
- Reparto de computo entre dispositivos: el checkpoint puede desplegarse en el flujo de multi-device compute sharing de Linfer, asignando inferencia a moviles o equipos con recursos limitados.
- Base para ajustes de dominio: su receta de LoRA reproducible sobre 2x T4 sirve como plantilla para adaptar el modelo a tareas especificas en hardware modesto.
- Clasificacion y etiquetado de texto con formato controlado: la mejora en adherencia a instrucciones (6/6 frente a 5/6) reduce respuestas truncadas (0 frente a 5).
- Analisis de imagenes en Linfer: combinando el archivo de texto con mmproj-F16.gguf se habilita entrada visual para consultas sobre imagenes adjuntas.

## Benchmarks y rendimiento

| Metrica | Linfer-4B (Q4_K_M) | Qwen3.5-4B stock |
|---|---|---|
| Tasa de acierto (36 prompts) | 35/36 (97,2 %) | 32/36 (88,9 %) |
| Respuestas truncadas | 0 | 5 |
| Codigo | 6/6 | no disponible |
| JSON | 6/6 | no disponible |
| Logica | 6/6 | no disponible |
| Matematicas | 6/6 | 3/6 |
| Instrucciones | 6/6 | 5/6 |
| Grounded | 5/6 | 6/6 |
| Velocidad de decodificacion | 70,13 tok/s | 69,08 tok/s |
| Velocidad de prefill | 504,27 tok/s | 487,61 tok/s |
| Caida de MemAvailable | 656,6 MB | 861,2 MB |

Evaluacion realizada con ml/eval/linfer_eval.py sobre 2x T4 con CUDA. No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,82 GB de peso mas margen de contexto y cache KV, lo que situa el uso tipico en torno a 4-5 GB con ventanas moderadas.
- Ejecucion estimada en GPU: en la evaluacion con 2x T4 (16 GB cada una) se obtuvo 70,13 tok/s de decodificacion y 504,27 tok/s de prefill.
- GPU recomendadas: T4 para servidor economico, A100 o H100 para lotes; el modelo tambien es viable en GPU de consumo de 8 GB o superiores (por ejemplo, RTX 3070, RTX 4060 Ti 8GB, RTX 4090).
- GPU de consumo: cabe en tarjetas de 6-8 GB con cuantizacion Q4_K_M; en 4 GB solo con cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: llama.cpp, servidor gguf de Ollama, y cualquier runtime compatible con GGUF; el hub marca endpoints_compatible. Para uso multimodal en Linfer se anade mmproj-F16.gguf de unsloth/Qwen3.5-4B-GGUF.
- Memoria del sistema: la caida de MemAvailable fue de 656,6 MB frente a 861,2 MB del base en la misma prueba.
- No se dispone de mediciones de latencia por token en CPU ni en dispositivos Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en evaluacion Linfer | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Linfer-4B (Q4_K_M) | 4.326.350.848 | no disponible | 35/36 (97,2 %) | Apache 2.0 (sujeto a Qwen3.5-4B) | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (stock) | igual base | no disponible | 32/36 (88,9 %) | Apache 2.0 | safetensors y GGUF (unsloth) |
| unsloth/Qwen3.5-4B-GGUF | igual base | no disponible | no disponible | Apache 2.0 | GGUF, incluye mmproj-F16.gguf |

No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Fuga de datos en el conjunto de entrenamiento v1: solapa con dos prompts de evaluacion Python (clamp y is_palindrome), por lo que parte de la mejora reportada esta inflada; el autor recomienda reevaluar con la version v3/v4 sin fuga.
- El portafolio de evaluacion es pequeno (36 prompts) y no incluye benchmarks estandar (MMLU, HumanEval, GSM8K), lo que limita la comparacion con otros modelos.
- Solo soporta ingles; no hay datos sobre rendimiento en castellano u otros idiomas.
- La arquitectura base puede presentar sesgos de generacion y riesgo de alucinacion propios de los modelos de 4B; no se publica ninguna analisis de seguridad ni mitigaciones.
- El unico formato publicado es Q4_K_M, lo que puede degradar calidad en tareas sensibles a precision.
- La capacidad de vision depende de un archivo mmproj externo de terceros, no incluido en el repositorio.
- Licencia Apache 2.0 nominal, pero con la advertencia de que los pesos derivados siguen sujetos a la licencia del modelo base Qwen/Qwen3.5-4B; conviene revisar los terminos del modelo original antes de uso comercial.
- El repositorio tiene pocas descargas y ningun "me gusta" en el momento de la consulta; no hay evidencia externa de adopcion en produccion.
- No se documentan soporte de tool calling, agentes ni modos de razonamiento, y tampoco se especifica la longitud de contexto.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/keepsloading/Linfer-4B
- Repositorio Linfer: https://github.com/keepsloading/Linfer
- Modelo base: Qwen/Qwen3.5-4B (https://huggingface.co/Qwen/Qwen3.5-4B)
- Proyector de vision: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
