# mihotel9/Llama-3.1-and-Qwen-Temporal-QA-Archive

## Resumen

El repositorio `mihotel9/Llama-3.1-and-Qwen-Temporal-QA-Archive` es un archivo de experimentos historicos orientado a la respuesta de preguntas sobre hechos temporales (temporal question answering). Lo publica el usuario `mihotel9` y no constituye un modelo unico, sino una coleccion de ejecuciones independientes (incluidos controles) sobre modelos base de terceros: Llama 3.1 8B Instruct, Qwen3-8B y Qwen3.5-0.8B.

La mayoria de las ejecuciones son adaptadores PEFT LoRA que deben cargarse sobre el modelo base correspondiente con `PeftModel.from_pretrained`. Las ejecuciones de Qwen3.5-0.8B son en cambio diccionarios de estado PyTorch completos de la clase `Qwen3_5ForCausalLM`, inicializados a partir de la configuracion de texto base indicada en `run.json`.

Su relevancia es limitada y de caracter puramente investigador: el autor advierte explicitamente de que las salidas pueden ser incorrectas y de que no se incluyen ni datos de entrenamiento ni ejemplos de evaluacion. Con 0 descargas y 0 likes, y un tamano de repositorio de 19,6 GB, se trata de un artefacto de archivo, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptadores LoRA sobre Llama 3.1 8B Instruct, Qwen3-8B y checkpoints completos de Qwen3.5-0.8B) |
| Parametros totales | No disponible (depende del modelo base: 8B en Llama 3.1 y Qwen3, 0,8B en Qwen3.5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Llama 3.1 (licencia de Meta y politica de uso aceptable) para los adaptadores Llama; Apache 2.0 para los adaptadores y checkpoints Qwen |
| Formato de pesos | safetensors (adaptadores PEFT LoRA) y diccionarios de estado PyTorch para Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El repositorio agrupa ejecuciones separadas bajo directorios `Llama-3.1-8B-Instruct` y `Qwen3-8B`, cada una con un adaptador PEFT LoRA que debe cargarse sobre el modelo base en la revision indicada en `adapter_config.json`, usando el tokenizador original. Las ejecuciones de `Qwen3.5-0.8B` son checkpoints completos en texto plano de `Qwen3_5ForCausalLM`, que se inicializan desde la configuracion de texto base de `run.json` y se cargan con `load_state_dict` mediante `torch.load(path, map_location="cpu", weights_only=True)`.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas. El autor indica que las ejecuciones son instantaneas experimentales historicas para responder preguntas sobre hechos temporales suministrados, e incluyen controles, pero no detalla la metodologia ni los hiperparametros.

## Capacidades

- Respuesta a preguntas sobre hechos temporales suministrados en el contexto (temporal question answering).
- Generacion de texto y razonamiento heredados del modelo base (Llama 3.1 8B Instruct, Qwen3-8B, Qwen3.5-0.8B).
- Soporte de tool calling y function calling: no disponible de forma especifica en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; las ejecuciones de Qwen3.5-0.8B son explicitamente solo texto.

## Casos de uso

- Investigacion academica sobre QA temporal: el repositorio sirve como material de reproduccion para comparar ejecuciones con y sin controles sobre hechos temporales, cargando cada adaptador sobre su modelo base.
- Analisis de adaptadores LoRA: permite estudiar como se comporta un ajuste fino de bajo rango sobre Llama 3.1 8B Instruct y Qwen3-8B en una tarea acotada, inspeccionando `adapter_config.json` y `run.json`.
- Experimentos de control en evaluacion: las ejecuciones de control incluidas permiten contrastar resultados frente a condiciones experimentales, siempre que el investigador aporte su propio conjunto de evaluacion.
- Estudio de checkpoints completos de modelos pequenos: las ejecuciones de Qwen3.5-0.8B permiten analizar el comportamiento de un modelo de 0,8B en tareas de QA temporal con recursos muy limitados.
- Reproduccion de pipelines PEFT: el repositorio documenta el flujo de carga (`PeftModel.from_pretrained` y `load_state_dict`) para integrarlo en scripts de evaluacion propios.
- Docencia y formacion: puede utilizarse como ejemplo practico de archivo de experimentos con licencias mixtas y separacion entre adaptadores y modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 19,6 GB en disco, pero el consumo en inferencia depende del modelo base y del adaptador cargado.
- GPU recomendadas: no disponibles; por tamano del modelo base, Llama 3.1 8B y Qwen3-8B requieren GPUs con al menos 16-24 GB de VRAM en precision reducida, y Qwen3.5-0.8B puede ejecutarse en GPUs consumer de gama media.
- Cabe en GPU consumer: probablemente si para Qwen3.5-0.8B; para los modelos de 8B depende de la cuantizacion y de la GPU concreta (no disponible en la informacion proporcionada).
- Opciones de despliegue: carga mediante PEFT (`PeftModel.from_pretrained`) sobre el modelo base; para Qwen3.5-0.8B, `torch.load` con `load_state_dict`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-and-Qwen-Temporal-QA-Archive (este repo) | Depende del base (8B / 0,8B) | No disponible | No disponible | Mixta (Llama 3.1 + Apache 2.0) | Publico en Hugging Face, 0 descargas |
| Llama 3.1 8B Instruct (modelo base) | 8B | 128K (segun model card de Meta) | No disponible en esta ficha | Licencia Llama 3.1 | Publico en Hugging Face |
| Qwen3-8B (modelo base) | 8B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Publico en Hugging Face |
| Qwen3.5-0.8B (modelo base) | 0,8B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Publico en Hugging Face |

La comparativa se limita a los modelos base referenciados en la model card, ya que no se dispone de datos de rendimiento ni de modelos alternativos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que las salidas pueden ser incorrectas; no es un modelo validado para uso en produccion.
- No se incluyen datos de entrenamiento ni ejemplos de evaluacion, lo que impide reproducir o auditar los resultados.
- No hay informacion sobre sesgos, riesgos de alucinacion especificos ni limitaciones de contexto o idioma.
- Licencia mixta: los adaptadores Llama estan sujetos a la licencia de Llama 3.1 y a su politica de uso aceptable; los adaptadores y checkpoints Qwen estan bajo Apache 2.0. Es necesario obtener acceso al modelo base por separado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (28 de diciembre de 2026), lo que sugiere un artefacto de archivo sin validacion comunitaria.
- No se documenta el pipeline de inferencia ni los parametros de generacion recomendados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mihotel9/Llama-3.1-and-Qwen-Temporal-QA-Archive
- Licencia del repositorio: https://huggingface.co/mihotel9/Llama-3.1-and-Qwen-Temporal-QA-Archive#licenses
- Modelo base Llama 3.1 8B Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
