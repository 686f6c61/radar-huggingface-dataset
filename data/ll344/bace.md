# Ll344/BACE

## Resumen

BACE es un repositorio publicado por el usuario Ll344 en Hugging Face que agrupa nueve modelos completos derivados de la familia Qwen2.5-Instruct, distribuidos en tres clases de tamano (1.5B, 3B y 7B) y tres variantes por clase identificadas con las letras A, B y C. Cada carpeta del repositorio contiene un modelo autocontenido con pesos en formato safetensors y etiquetado para la tarea de generacion de texto mediante la libreria transformers. La nomenclatura indica que las letras distinguen ficheros de la misma clase de tamano y no establecen una jerarquia de rendimiento entre variantes.

El problema que aborda es la distribucion de variantes ajustadas o modificadas a partir de los modelos base Qwen/Qwen2.5-1.5B-Instruct, Qwen/Qwen2.5-3B-Instruct y Qwen/Qwen2.5-7B-Instruct, permitiendo al usuario descargar unicamente la carpeta correspondiente a la clase de tamano deseada. La relevancia actual reside en la disponibilidad de versiones compactas (1.5B y 3B) desplegables en hardware de consumo, junto con una variante de 7B para escenarios con mayor presupuesto de VRAM.

El repositorio ocupa 76,8 GB en total, lo que concuerda con la inclusion de nueve modelos completos en precision nativa. No se documentan en la informacion disponible datos de entrenamiento, composicion del dataset, idiomas soportados ni resultados de benchmarks para ninguna de las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen2.5-Instruct (detalles de la modificacion no disponibles) |
| Parametros totales | 1.5B, 3B y 7B segun la clase de tamano (nueve carpetas: 1.5B-A/B/C, 3B-A/B/C, 7B-A/B/C) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research-and-apache-2.0-by-subfolder (licencia especifica por subcarpeta; consultar LICENSE y Notice de cada carpeta) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelos base | Qwen/Qwen2.5-1.5B-Instruct, Qwen/Qwen2.5-3B-Instruct, Qwen/Qwen2.5-7B-Instruct |
| Tamano del repositorio | 76,8 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de las variantes BACE mas alla de su derivacion de los modelos Qwen2.5-Instruct en sus versiones 1.5B, 3B y 7B, que emplean arquitecturas transformer con atencion por grupos (GQA). No se especifica si las variantes A, B y C corresponden a ajustes finos por instrucciones, podas, fusiones de modelos u otras tecnicas, ni se documentan hiperparametros de entrenamiento, numero de tokens procesados, composicion del dataset o uso de tecnicas de alineacion como RLHF o DPO.

Tampoco se describe ninguna innovacion tecnica adicional, como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La unica informacion operativa de la model card es la organizacion en carpetas autocontenidas y la instruccion de mantener juntos los ficheros de cada carpeta al descargar, recomendacion relevante para evitar mezclar pesos, tokenizadores o ficheros de configuracion entre variantes.

## Capacidades

- Generacion de texto autoregresiva mediante el pipeline text-generation de transformers, heredada de la familia Qwen2.5-Instruct.
- Instrucciones conversacionales: al derivar de modelos Instruct, se espera soporte para dialogos multi-turno en formato de chat, aunque no se documenta el chat template concreto de cada variante.
- Razonamiento, codigo y matematicas: capacidades heredadas de los modelos base Qwen2.5-Instruct, sin evaluacion publicada para las variantes BACE.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio no esta cumplimentado).
- Capacidades especiales (vision, audio, etiquetas think): no disponibles.

## Casos de uso

- Generacion de texto en local con modelos de 1.5B: la variante 1.5B-A, 1.5B-B o 1.5B-C puede ejecutarse en GPUs de consumo con cuantizacion, adecuada para prototipado rapido de asistentes textuales sin depender de APIs externas.
- Ajuste fino posterior (fine-tuning): al publicarse pesos completos en safetensors y con la libreria transformers, cualquiera de las nueve carpetas puede servir de punto de partida para tareas especificas de dominio mediante LoRA o QLoRA.
- Comparacion de variantes A/B/C: la estructura de tres variantes por clase de tamano permite evaluar experimentalmente diferencias entre ellas en una misma tarea antes de elegir una para produccion.
- Despliegue en entornos con VRAM limitada: las variantes de 3B y 7B cubren escenarios de mayor calidad textual cuando el hardware lo permite, manteniendo el mismo formato de integracion que los modelos Qwen2.5 de origen.
- Investigacion sobre derivados de Qwen2.5: util para estudiar como se comportan distintas transformaciones (A, B, C) sobre una misma base Instruct y disenar evaluaciones comparativas reproducibles.
- Integracion en pipelines de generacion de texto mediante transformers: al seguir la interfaz estandar de AutoModelForCausalLM y AutoTokenizer, puede insertarse en aplicaciones existentes que ya consuman modelos Qwen2.5 sin cambiar el codigo de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de 16 bits (estimacion orientativa a partir del numero de parametros, no publicada por el autor): aproximadamente 3-4 GB para las variantes 1.5B, 5-7 GB para las de 3B y 14-16 GB para las de 7B, incluyendo overhead de contexto y activaciones.
- Con cuantizacion a 8 bits o 4 bits, las variantes de 1.5B y 3B caben en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; las de 7B en 4 bits pueden caber en GPUs de 8 GB o superiores.
- GPUs recomendadas para rendimiento alto en 7B: A100, H100, L40S o RTX 4090; para 1.5B y 3B, cualquier GPU consumer reciente con al menos 8 GB.
- Opciones de despliegue: al publicarse en safetensors para transformers, la via natural es transformers con PyTorch; vLLM o TGI son compatibles si las configuraciones de las carpetas siguen el formato estandar de Qwen2.5, aunque no se documenta soporte explicito. No se incluyen pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BACE (1.5B/3B/7B) | 1.5B, 3B, 7B en nueve variantes | No disponible | qwen-research-and-apache-2.0-by-subfolder | Hugging Face, safetensors, transformers |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (segun documentacion publica de Qwen2.5, no verificada en esta ficha) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 tokens (segun documentacion publica de Qwen2.5, no verificada en esta ficha) | Qwen Research / Apache segun uso | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K tokens (segun documentacion publica de Qwen2.5, no verificada en esta ficha) | Apache 2.0 | Hugging Face |

Los datos de contexto y licencia de los modelos base Qwen2.5 proceden de conocimiento general de la familia y no de la informacion proporcionada para esta ficha; deben verificarse en las model cards oficiales de Qwen antes de usarse. No se dispone de comparativas de rendimiento entre BACE y sus modelos base ni con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No hay informacion sobre datos de entrenamiento, ajustes realizados ni evaluaciones; se desconoce en que se diferencian las variantes A, B y C de sus modelos base, lo que impide garantizar su calidad en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos de texto y no cuantificado para este repositorio.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma y contexto: no disponibles; el campo de idiomas del repositorio esta vacio y no se documenta la ventana de contexto efectiva.
- Licencia: la licencia "qwen-research-and-apache-2.0-by-subfolder" indica condiciones que pueden variar por subcarpeta y que incluyen terminos de investigacion de Qwen; es imprescindible revisar el LICENSE y el Notice de cada carpeta antes de cualquier uso comercial.
- Al descargar un modelo, deben mantenerse juntos todos los ficheros de la misma carpeta para evitar incompatibilidades entre configuracion, tokenizador y pesos.
- El repositorio no tiene descargas ni likes registrados y fue creado y actualizado el mismo dia (1 de enero de 2027), por lo que no existe validacion comunitaria de su funcionamiento.
- El tamano total (76,8 GB) implica un coste de almacenamiento y descarga considerable si se clona el repositorio completo, en lugar de seleccionar una sola carpeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ll344/BACE
- Carpeta 1.5B-A: https://huggingface.co/Ll344/BACE/tree/main/1.5B-A
- Carpeta 1.5B-B: https://huggingface.co/Ll344/BACE/tree/main/1.5B-B
- Carpeta 1.5B-C: https://huggingface.co/Ll344/BACE/tree/main/1.5B-C
- Carpeta 3B-A: https://huggingface.co/Ll344/BACE/tree/main/3B-A
- Carpeta 3B-B: https://huggingface.co/Ll344/BACE/tree/main/3B-B
- Carpeta 3B-C: https://huggingface.co/Ll344/BACE/tree/main/3B-C
- Carpeta 7B-A: https://huggingface.co/Ll344/BACE/tree/main/7B-A
- Carpeta 7B-B: https://huggingface.co/Ll344/BACE/tree/main/7B-B
- Carpeta 7B-C: https://huggingface.co/Ll344/BACE/tree/main/7B-C
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
