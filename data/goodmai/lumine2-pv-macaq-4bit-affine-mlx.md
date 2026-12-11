# goodmai/Lumine2-PV-MACaQ-4bit-Affine-MLX

## Resumen

Lumine2-PV-MACaQ-4bit-Affine-MLX es una cuantizacion en formato MLX del modelo LumineResearch/Lumine2, publicada por el usuario goodmai. Se trata de un checkpoint de 9.410.895.088 parametros (aproximadamente 9,4 mil millones) convertido a 4 bits mediante la tecnica PV-MACaQ, una variante de cuantizacion por bloques con rotacion Hadamard, orientada especificamente a la inferencia en Apple Silicon a traves del framework MLX. El resultado es un repositorio de 6,5 GB que puede ejecutarse en equipos Mac con memoria unificada.

El modelo base pertenece a la familia Qwen3.5 segun las etiquetas del repositorio, y ha sido afinado por LumineResearch bajo el nombre Lumine2. La contribucion de esta publicacion no es el modelo en si, sino el proceso de cuantizacion: reduce el peso de los pesos de aproximadamente 18,8 GB en precision de 16 bits a 6,47 GB, manteniendo una relacion senal-ruido de cuantizacion (SQNR) media de 21,64 dB medida sobre 200 modulos PV-MACaQ.

La relevancia de esta ficha es practica: permite a desarrolladores que trabajan en macOS evaluar si un modelo de casi 10.000 millones de parametros cuantizado a 4 bits es viable en su hardware. No obstante, la informacion publicada es muy limitada: no hay model card del modelo base incluida, no se declaran idiomas, licencia ni resultados de benchmarks, y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, segun etiquetas del repo); detalles no disponibles |
| Parametros totales | 9.410.895.088 (aproximadamente 9,4 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en expertos y en capas densas, group_size=64, hadamard_block=64 (PV-MACaQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del checkpoint | 6,47 GB |
| SQNR medio | 21,64 dB sobre 200 modulos PV-MACaQ |
| Modelo base | LumineResearch/Lumine2 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Lumine2 en la documentacion proporcionada. Las etiquetas del repositorio indican la familia qwen3_5, lo que sugiere una arquitectura transformer densa derivada de Qwen3.5, con aproximadamente 9,4 mil millones de parametros. No se especifican el numero de capas, dimensiones ocultas, cabezas de atencion ni el mecanismo exacto de atencion empleado.

Respecto al entrenamiento, no hay datos sobre el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica documentada corresponde exclusivamente a la cuantizacion: PV-MACaQ combina cuantizacion por grupos (group_size=64) con una rotacion Hadamard por bloques (hadamard_block=64), una tecnica que redistribuye la energia de los pesos para reducir el error de cuantizacion en modelos con valores atipicos. El autor reporta un SQNR medio de 21,64 dB, metrica que mide la fidelidad de la reconstruccion tras cuantizar; valores en torno a 20-25 dB son habituales en cuantizaciones de 4 bits de calidad media-alta, aunque la interpretacion depende de la distribucion de pesos del modelo concreto.

## Capacidades

- Generacion de texto: el modelo base es un modelo de lenguaje de ~9,4B parametros, por lo que se espera capacidad de generacion coherente en conversacion y redaccion, aunque no hay evaluacion publicada que lo confirme.
- Razonamiento y matematicas: no hay datos especificos del modelo base; la familia Qwen3.5 suele incluir capacidades de razonamiento, pero no se puede confirmar para Lumine2.
- Generacion de codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas en el repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local en macOS: el checkpoint MLX de 6,47 GB permite ejecutar un modelo de ~9,4B parametros en un Mac con memoria unificada de 16 GB o superior, ideal para desarrollar y probar aplicaciones de IA generativa sin depender de la nube.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar la calidad de PV-MACaQ frente a otras cuantizaciones de 4 bits (GPTQ, AWQ, MLX nativo) usando el SQNR reportado y pruebas cualitativas propias.
- Asistentes de escritorio offline: al ejecutarse con MLX en Apple Silicon, encaja en aplicaciones de escritorio que requieren privacidad y no pueden enviar datos a servidores externos.
- Generacion de texto en pipelines de edicion: con 6,47 GB de pesos, se puede cargar en memoria junto con otras herramientas en equipos de 32 GB o mas, sirviendo para tareas de resumen, reescritura o clasificacion.
- Fine-tuning ligero sobre MLX: el formato safetensors MLX permite adaptar el modelo con LoRA en hardware Apple, aunque el soporte depende del ecosistema MLX y no esta documentado por el autor.
- Benchmarking de hardware Apple: util para medir throughput y latencia de un modelo de ~9,4B en chips M1/M2/M3/M4 con distintas configuraciones de memoria, como referencia para decisiones de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el SQNR medio de 21,64 dB sobre 200 modulos PV-MACaQ, que mide la fidelidad de la cuantizacion, no la calidad de la tarea.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 6,47 GB; para inferencia con cache KV y overhead del runtime MLX se recomienda un minimo de 10-12 GB de memoria unificada, y 16 GB para trabajar con comodidad.
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o mas (M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). No esta pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en consumer GPU: si, en Mac con 16 GB o mas de memoria unificada. En GPUs de consumo NVIDIA no es directamente compatible sin conversion a otro formato.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm para generacion, y herramientas del ecosistema Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Lumine2-PV-MACaQ-4bit-Affine-MLX | ~9,4B | No disponible | 4 bits PV-MACaQ | No disponible | MLX safetensors |
| LumineResearch/Lumine2 (base) | ~9,4B | No disponible | Sin cuantizar (presumiblemente 16 bits) | No disponible | No disponible |
| Qwen3.5 (familia de referencia) | Variable | No disponible | Multiples | No disponible | Multiples |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad respecto al modelo base; el SQNR de 21,64 dB indica una fidelidad moderada, pero no se ha evaluado el impacto en tareas concretas.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido. Es imprescindible contactar con el autor o consultar el repositorio del modelo base antes de usarlo en produccion.
- No se declaran idiomas soportados; no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto del modelo base.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA sin conversion.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- El modelo base Lumine2 no incluye model card detallada en la informacion disponible, por lo que se desconoce su procedencia de datos y proceso de entrenamiento.
- La fecha de creacion del repositorio (2026-12-11) es posterior a la fecha actual en muchos entornos, lo que puede indicar un error de metadatos o un repositorio de prueba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Lumine2-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Libreria MLX: https://github.com/ml-explore/mlx
- Herramienta basalt (mencionada en la model card): no se proporciona enlace directo en la informacion disponible.
