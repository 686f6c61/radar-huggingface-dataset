# azemel/Qwen3.5-2B-CoreML-4bit

## Resumen

Qwen3.5-2B-CoreML-4bit es una conversion no oficial del modelo de texto Qwen/Qwen3.5-2B al formato Core ML, realizada por el usuario azemel para su ejecucion en Apple Silicon. El paquete ocupa 1.42 GB y esta disenado para iOS 18 o macOS 15 en adelante, con cuantizacion GPTQ de 4 y 8 bits segun la matriz de pesos.

La conversion conserva unicamente la parte de texto del modelo original (sin entrada de imagen ni cabeza de prediccion multi-token), lee un token por llamada y mantiene los estados de convolucion, recurrencia y clave-valor en los estados nativos de Core ML, con una ventana maxima de 2.048 tokens compartida entre prompt y respuesta. Es relevante para desarrolladores que necesitan inferencia local en dispositivos Apple sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y recurrente (texto unicamente), conversion a Core ML |
| Parametros totales | 2B (heredados de Qwen/Qwen3.5-2B; distribucion exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | 4 bits (`gate_proj`, `up_proj`, `q/k/v/o_proj`, `in_proj_qkv`); 8 bits (`down_proj`, `out_proj`, `in_proj_z`, tabla de tokens); float16 (normas, convoluciones, `in_proj_a`, `in_proj_b`), con grupos de 64 y escala propia |
| Idiomas soportados | en, pl, ru (declarados en la card; otros no verificados) |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML (`.mlpackage`/`.mlmodelc`), estado interno en Core ML states |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea un transformer con capas de atencion lineal y recurrente, segun se deduce de los nombres de pesos mencionados (`in_proj_qkv`, `out_proj`, `in_proj_z`, `in_proj_a`, `in_proj_b`) junto a las proyecciones `q/k/v/o_proj` y `gate_proj`/`up_proj`/`down_proj`. La conversion a Core ML expone una interfaz token a token: entradas `token` (int32, forma 1x1) y `position` (int32), y salida `logits` de forma 1x248320 en float16. El estado recurrente y la cache clave-valor residen en los Core ML states gestionados por el runtime, con un maximo de 2.048 tokens por conversacion.

Los pesos se eligieron mediante GPTQ calibrado sobre libros de dominio publico en ingles, polaco y ruso. Segun la propia card, frente al original en float32, sobre 570 a 590 tokens por idioma no usados en calibracion, la divergencia KL fue de 0.017 (ingles), 0.020 (ruso) y 0.023 (polaco), con coincidencia del token mas probable del 90%, 91% y 90% respectivamente. No se menciona entrenamiento adicional ni RLHF/DPO posterior; se trata de una cuantizacion pura.

## Capacidades

- Generacion de texto autoregresiva (un token por llamada) con motivo conversacional y plantilla de chat originales.
- Razonamiento breve orientado a respuestas cortas mediante la plantilla con `enable_thinking=False` (etiquetas think en el calibrado original).
- Capacidad multilingue limitada a los idiomas declarados: ingles, polaco y ruso.
- Soporte de chat multi-turno mediante estados de Core ML separados por conversacion.
- Sin capacidades de vision (la card indica explicitamente que no se incluye entrada de imagen).
- Sin cabeza de prediccion multi-token.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte de audio.

## Casos de uso

- Asistente conversacional embebido en apps de iOS 18/macOS 15: el modelo mantiene prompt y respuesta en un estado de Core ML de hasta 2.048 tokens, adecuado para turnos de chat cortos sin salida a red.
- Autocompletado o generacion de texto en editores nativos: la inferencia token a token con latencia aproximada de 42 ms por token en M1 Pro permite sugerencias en tiempo real.
- Traduccion o asistencia entre ingles, polaco y ruso en escenarios offline: los tres idiomas fueron calibrados con GPTQ y verificados con divergencia KL baja frente al original.
- Clasificacion y etiquetado ligero en pipelines locales: la salida `logits` de 248.320 posiciones permite extraer la distribucion de siguiente token para tareas de scoring.
- Prototipado sin servidor en Mac: la carga de un `mlpackage` de 1.42 GB con `MLModelConfiguration.computeUnits = .cpuAndGPU` es sencilla con Swift y no requiere stack de inferencia adicional.
- Evaluacion de cuantizacion GPTQ en dispositivo: util como referencia para medir el impacto de la cuantizacion 4/8 bits frente a float32 en tareas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card unicamente reporta la calidad de la conversion frente al original en float32:

| Metrica (comparacion con original float32) | Ingles | Ruso | Polaco |
|---|---:|---:|---:|
| Divergencia KL | 0.017 | 0.020 | 0.023 |
| Coincidencia del token mas probable | 90% | 91% | 90% |

Tambien se indica que el paquete Core ML final se valido con 24 tareas cortas (sin detallar resultados numericos) y que la velocidad medida es de unos 42 ms por token en GPU en un Mac con M1 Pro, con Swift.

## Requisitos de hardware

- Tamano del paquete en disco: 1.42 GB (repositorio de 1.5 GB), apto para iPhone y Mac con Apple Silicon.
- Sistema operativo: iOS 18 o macOS 15 en adelante.
- VRAM/RAM estimada: no disponible de forma explicita; el paquete Core ML de 1.42 GB sugiere una huella en memoria del orden de 2 GB o superior, aunque no se detalla.
- GPU recomendadas: Apple Silicon (M1 Pro validado); no se ha medido el rendimiento en Neural Engine ni en iPhone.
- Inferencia en consumer GPU (NVIDIA/AMD): no aplicable, al ser un formato Core ML especifico de Apple.
- Opciones de despliegue: Core ML nativo desde Swift (`MLModel.compileModel` y `MLModel.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: aproximadamente 42 ms por token en GPU con M1 Pro, tanto para procesar el prompt como para generar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| azemel/Qwen3.5-2B-CoreML-4bit | 2B | 2.048 | Core ML | Apache 2.0 | Conversion no oficial, solo texto, 4/8 bits |
| Qwen/Qwen3.5-2B | 2B | no disponible | no disponible | Apache 2.0 | Modelo original, incluye imagen y cabeza multi-token |
| Qwen3.5-2B en GGUF (formatos comunitarios) | 2B | no disponible | GGUF | Apache 2.0 | Pensado para llama.cpp/Ollama en CPU/GPU, no disponible en la informacion proporcionada |
| Otros modelos Core ML de 2B on-device | no disponible | no disponible | Core ML | no disponible | No se identifican alternativas concretas en la informacion disponible |

Las entradas distintas de la primera y de la fila del modelo base figuran con datos "no disponible" por no constar en la informacion proporcionada; se incluyen unicamente como referencia estructural.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por el equipo de Qwen.
- Libre de capacidades de vision y de prediccion multi-token, presentes en el modelo original.
- Ventana de contexto limitada a 2.048 tokens conjuntos de prompt y respuesta.
- La card advierte de que un modelo de este tamano comete errores de hechos y de gramatica, especialmente en polaco.
- Los idiomas distintos de en, pl y ru no se han comprobado; se recomienda no asumir su calidad.
- La divergencia KL de 0.017 a 0.023 mide solo la fidelidad frente al original, no la calidad absoluta de las respuestas.
- La validacion final del paquete Core ML se hizo con 24 tareas cortas, lo que no constituye una bateria completa.
- Velocidad no medida en iPhone ni en Neural Engine; los 42 ms/token corresponden a M1 Pro en GPU con Swift.
- Licencia Apache 2.0 (compatible con uso comercial); los derechos del modelo original pertenecen a sus autores.
- Requiere iOS 18 o macOS 15 como minimo.
- No se documenta tool calling ni modo agente; no conviene asumir su existencia.
- Es necesario usar la plantilla con `enable_thinking=False` para respuestas cortas; no se describen comportamientos con thinking activado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/azemel/Qwen3.5-2B-CoreML-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Articulo de GPTQ: https://arxiv.org/abs/2210.17323
