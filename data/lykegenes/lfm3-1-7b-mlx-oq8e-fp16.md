# Lykegenes/LFM3-1.7B-MLX-oQ8e-fp16

## Resumen

LFM3-1.7B-MLX-oQ8e-fp16 es una cuantizacion mixta en formato MLX del modelo LFM3-1.7B, publicada por el usuario Lykegenes. Se ha generado con la herramienta oQ (oMLX v0.8.6rc1), que aplica cuantizacion de precision mixta orientada a la inferencia en Apple Silicon mediante el framework MLX. El checkpoint completo ocupa 1.837 GB (1.711 GiB) en disco, con un promedio efectivo de 8.502 bits por peso.

El modelo base tiene 1.729 mil millones de parametros logicos, de los cuales el 99.978% se almacena en formato affine de 8 bits con grupos de 64 y un 0.022% permanece en FP16. La ficha del autor no incluye informacion sobre la arquitectura del modelo original, el proceso de entrenamiento, los idiomas soportados ni la licencia, por lo que estos datos figuran como no disponibles.

Su relevancia practica radica en que permite ejecutar un modelo de 1.7B en equipos Apple Silicon con un consumo de memoria reducido (en torno a 1.7 GiB de pesos), manteniendo una precision cercana a 8 bits por peso. Es un artefacto de despliegue, no un modelo nuevo: no anade capacidades respecto al LFM3-1.7B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-1.7B; el checkpoint es una cuantizacion MLX) |
| Parametros totales | 1.729B (parametros logicos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit con grupo de 64 (99.978% de los pesos) y FP16 (0.022%); promedio efectivo 8.502 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, con `custom_code`) |
| Tamano del repositorio | 3.7 GB |
| Almacenamiento del checkpoint | 1.837 GB / 1.711 GiB |
| Descargas | 90 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base LFM3-1.7B en la documentacion proporcionada: no se especifica si es un transformer denso, un modelo hibrido o de otro tipo, ni el numero de capas, cabezas de atencion o dimensiones del estado oculto. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: el checkpoint se genero con oQ (oMLX v0.8.6rc1), una herramienta de cuantizacion de precision mixta para MLX. La distribucion de bits es casi uniforme: 1.728B de parametros se almacenan en affine de 8 bits con tamano de grupo 64 (1.710 GiB), mientras que solo 0.000B (redondeado, 0.022% del total) se mantienen en FP16 (0.001 GiB). El resultado es un promedio efectivo de 8.502 bits por peso, ligeramente por encima de los 8 bits nominales debido a las escalas y los sesgos de la cuantizacion por grupos.

## Capacidades

La informacion disponible no documenta las capacidades del modelo base, por lo que no es posible confirmar ninguna de forma especifica. A partir de la categoria del modelo (LFM3-1.7B, un modelo de lenguaje de 1.7B) cabria esperar las capacidades habituales de un LLM de ese tamano, pero al no estar documentadas en la model card se listan como no verificadas:

- Generacion de texto: no disponible en la documentacion.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

La unica capacidad tecnicamente verificable es la de ejecucion en MLX con pesos cuantizados a 8 bits por grupo, lo que permite inferencia en Apple Silicon con menor huella de memoria que el checkpoint original en FP16.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint esta pensado para ejecutarse con MLX en equipos con chip M1/M2/M3/M4. Al ocupar 1.711 GiB en pesos, cabe en configuraciones con 8 GB de memoria unificada o superiores, dejando margen para el contexto y el runtime.
- Prototipado rapido de aplicaciones de texto en desarrollo: un modelo de 1.7B cuantizado a 8 bits permite iterar sobre prompts y flujos de generacion en un portatil sin depender de GPU dedicada ni de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve para medir la perdida de calidad frente al LFM3-1.7B original en FP16 o BF16, ya que documenta de forma precisa la distribucion de bits y el almacenamiento por componente.
- Despliegue en entornos con memoria limitada: en aplicaciones donde el presupuesto de RAM es restrictivo (por ejemplo, un servicio local que deba convivir con otros procesos), 1.7 GiB de pesos deja espacio para el contexto y las estructuras de atencion.
- Generacion de texto offline en aplicaciones de escritorio: al no requerir conexion a red, el modelo puede integrarse en herramientas nativas de macOS mediante MLX para tareas de resumen, clasificacion o reescritura.
- Base para ajuste fino ligero (LoRA/QLoRA) en local: el formato MLX y la cuantizacion de 8 bits reducen los requisitos de memoria para experimentar con adaptadores sobre el modelo base, siempre que la licencia del modelo original lo permita (dato no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el almacenamiento del checkpoint, sin metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo original en precision completa.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 1.711 GiB solo para los pesos; con el runtime de MLX, el contexto y las estructuras de atencion, se recomienda un minimo de 4-8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4). No es directamente compatible con CUDA ni con GPUs NVIDIA/AMD sin conversion previa a otro formato.
- Cabe en GPU consumer: si, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada; en equipos con 16 GB o mas el margen para contexto largo es amplio.
- Opciones de despliegue: MLX (libreria `mlx` y `mlx-lm`) es el runtime nativo. Para otros entornos seria necesario convertir los pesos a GGUF (llama.cpp/Ollama) o a safetensors estandar, lo que no esta documentado en la model card.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: la model card no documenta arquitectura, contexto, licencia ni benchmarks del modelo base, y no se han proporcionado resultados de modelos alternativos. La tabla siguiente recoge unicamente los datos verificables del checkpoint frente al modelo base del que deriva.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-MLX-oQ8e-fp16 | 1.729B logicos | no disponible | Affine 8-bit grupo 64 + FP16 (8.502 bits/peso) | no disponible | Hugging Face (90 descargas) |
| LFM3-1.7B (base) | 1.7B (segun nombre) | no disponible | original (no especificada) | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al tratarse de un LLM de 1.7B, es previsible una tasa de alucinacion mayor que en modelos de mayor tamano, pero no hay datos que lo confirmen.
- No se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del que se uso en el entrenamiento original.
- La licencia no esta disponible: antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base LFM3-1.7B en su repositorio original.
- La cuantizacion a 8 bits por grupo introduce una perdida de precision respecto al checkpoint original en FP16/BF16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El checkpoint esta vinculado a MLX y a codigo personalizado (`custom_code`), por lo que no es portable directamente a vLLM, TGI, llama.cpp u Ollama sin conversion.
- El repositorio tiene 90 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion por parte de la comunidad.
- El campo de parametros de Hugging Face figura como no verificado; los datos de 1.729B proceden de la model card del autor y deben tratarse como declarados, no comprobados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Lykegenes/LFM3-1.7B-MLX-oQ8e-fp16
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
