# JJchih/Swift-Qwen4-35B-A3B-zhTW-oQ4e

## Resumen

Swift-Qwen4-35B-A3B-zhTW-oQ4e es una cuantizacion en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez deriva del modelo multimodal Qwen/Qwen4-35B-A3B. Lo publica el usuario JJchih y su proposito es ofrecer una version de pesos reducidos (4 bits con precision mixta) ejecutable en hardware Apple Silicon mediante la libreria MLX, incorporando ademas una capa de configuracion orientada a la salida en chino tradicional de Taiwan. El modelo conserva la arquitectura MoE multimodal del original, incluyendo los pesos de vision y los pesos MTP.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo de cuantizacion oQe (oMLX affine de precision mixta) sobre un modelo MoE de gran tamano; por otro, ilustra una tecnica de control de idioma en tiempo de inferencia basada en mascaras de tokens (suppress_tokens) y plantillas de chat, sin reentrenamiento. El repositorio ocupa 35,2 GB y contiene 56.823.261.843 parametros totales segun el indice de safetensors.

Conviene subir la cautela: el autor declara explicitamente que no se han ejecutado pruebas de generacion, benchmarks ni tests de contexto largo, y que la version del cuantizador oMLX usada es una release candidate. Por tanto, la ficha describe lo que el repositorio declara, no capacidades verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Qwen4), con pesos de vision y MTP |
| Parametros totales | 56.823.261.843 (segun indice safetensors); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo, no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (MLX affine de precision mixta, oq_level=4, enhanced=true, group size 64, pesos no cuantizados en BF16) |
| Idiomas soportados | no disponible de forma oficial; orientado a chino tradicional de Taiwan mediante configuracion de inferencia |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 35.215.477.491 bytes), libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen4, con torre de vision y pesos MTP (multi-token prediction) conservados en esta cuantizacion. El repositorio no documenta el proceso de entrenamiento del modelo original: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla el mecanismo de atencion ni innovaciones de decodificacion mas alla de la mencion a MTP.

La innovacion tecnica de esta publicacion es la cuantizacion. Se aplica oMLX 0.8.6rc1 con la funcion `quantize_oq_streaming` en nivel oQ4e: esquema affine de MLX con precision mixta, donde los tensores sensibles reciben mas bits y no todos los pesos quedan fijados a 4 bits. La calibracion usa el dataset `oqe_code_multilingual` con 128 muestras iniciales de longitud 512, ampliadas de forma adaptativa hasta 1.024 muestras, con 785 items de calibracion procesados y cobertura de 31.476 de 31.488 expertos activados (12 expertos no activados). Los tensores PLE y N-gram de Qwen4 se cuantizan con la politica por defecto del cuantizador, sin preservar precision original. El indice contiene 3.260 tensores, de los cuales 76 son MTP.

## Capacidades

- Generacion de texto conversacional y razonamiento: la etiqueta `reasoning` aparece en el repositorio y el modelo base pertenece a una familia Qwen4 con modo de razonamiento (etiquetas think), aunque esta version no documenta pruebas al respecto.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text` y se conservan los pesos de vision del modelo original.
- Mezcla de expertos: enrutamiento disperso con aproximadamente 3B de parametros activos segun el nombre del modelo.
- Salida orientada a chino tradicional de Taiwan: mediante plantilla de chat con instrucciones de estilo y mascara de 27.618 tokens suprimidos en `generation_config.json`.
- Prediccion multi-token (MTP): se conservan los pesos MTP del modelo fuente, lo que habilita decodificacion especulativa si el runtime lo soporta.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card solo detalla la configuracion para chino tradicional.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion oQ4e permiten cargar un MoE multimodal de gran tamano en equipos con memoria unificada amplia, usando oMLX como runtime y manteniendo todos los ficheros de configuracion en la raiz del directorio del modelo.
- Prototipado de asistentes en chino tradicional de Taiwan: la plantilla de chat incorpora instrucciones de estilo regional y la mascara de tokens reduce la probabilidad de caracteres simplificados, util para demos y pruebas de UX linguisticas sin reentrenar.
- Evaluacion de tecnicas de cuantizacion de precision mixta: el repositorio incluye `oq_imatrix_report.json` con el registro de calibracion y cobertura de expertos, lo que sirve como caso de estudio para comparar estrategias de cuantizacion sobre MoE.
- Tareas image-text-to-text en local: al conservar los pesos de vision, puede emplearse para descripcion de imagenes o respuesta a preguntas visuales en entornos sin GPU dedicada, siempre que el runtime MLX soporte el pipeline multimodal.
- Experimentacion con decodificacion especulativa: los pesos MTP conservados permiten probar tecnicas de prediccion multi-token en runtimes que las implementen, midiendo aceleracion frente a decodificacion autoregresiva estandar.
- Base para ajustes posteriores en chino tradicional: al estar liberado bajo Apache-2.0 y en safetensors, puede servir de punto de partida para fine-tuning real (no solo control por prompt) de un modelo MoE multimodal orientado a zh-TW.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecutaron pruebas de generacion independientes, evaluaciones de referencia ni tests de contexto largo, y que no se ofrece informacion sobre la diferencia de capacidad respecto a los pesos BF16 originales.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 35,2 GB en safetensors; la carga en MLX requiere al menos esa cantidad mas el overhead del runtime, por lo que se recomienda un minimo practico de 40-48 GB de memoria unificada.
- Hardware objetivo: equipos Apple Silicon con memoria unificada amplia (por ejemplo, configuraciones de 64 GB o superiores); no esta pensado para GPU NVIDIA, ya que el formato es MLX y no GGUF.
- GPU consumer: no aplica en el sentido habitual; en el ecosistema Apple, los chips M-series con 64 GB o mas son el objetivo realista. No se documenta compatibilidad con CUDA.
- Opciones de despliegue: oMLX (runtime indicado por el autor) con soporte MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es directamente compatible con ellos.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| JJchih/Swift-Qwen4-35B-A3B-zhTW-oQ4e | 56,8B totales (3B activos segun nombre) | no disponible | safetensors MLX oQ4e | Apache-2.0 | Cuantizacion zh-TW con mascara de tokens; sin benchmarks |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | Modelo fuente directo de esta cuantizacion |
| Qwen/Qwen4-35B-A3B | 35B (3B activos segun nombre) | no disponible | no disponible | Apache-2.0 (heredada) | Modelo base original de la familia Qwen4 MoE multimodal |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de validacion: el autor declara que no se han realizado pruebas de generacion, benchmarks ni tests de contexto largo, y no se cuantifica la perdida de calidad frente a BF16.
- Control de idioma no garantizado: la supresion de tokens es una mascara en tiempo de inferencia, no un fine-tuning; no asegura que todas las rutas de decodificacion produzcan solo caracteres tradicionales, especialmente en caminos de decodificacion especiales o跨-token.
- Dependencia de assets externos: las tablas Unicode de `zhTW/` requieren un cargador externo compatible y no se ejecutan por si solas.
- Version pre-release del cuantizador: oMLX 0.8.6rc1 esta marcado como release candidate, lo que implica riesgo de cambios de comportamiento o incompatibilidades.
- Cobertura de calibracion incompleta: 12 expertos no se activaron durante la calibracion, lo que puede afectar a la calidad en dominios poco representados en `oqe_code_multilingual`.
- Compatibilidad limitada: el formato MLX restringe el despliegue a ecosistema Apple; no es portable a vLLM, llama.cpp u otros runtimes sin conversion.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al no haber evaluaciones, no puede descartarse un comportamiento degradado respecto al modelo original.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y del modelo intermedio ukisai/Swift-Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JJchih/Swift-Qwen4-35B-A3B-zhTW-oQ4e
- Modelo fuente directo: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
