# Duc1212/DucGPT-v0.1

## Resumen

DucGPT-v0.1 es un modelo de lenguaje de tipo GPT, decoder-only y basado en Transformer, publicado por el usuario Duc1212 en Hugging Face. Segun la propia model card, se trata de un proyecto personal e independiente desarrollado por un estudiante de 17 anos, con el objetivo de explorar de principio a fin el ciclo de vida de un modelo de lenguaje: preprocesado del dataset, tokenizacion, definicion de la arquitectura Transformer, entrenamiento, inferencia y publicacion. El autor lo describe explicitamente como un modelo incompleto y en desarrollo continuo, no como un modelo listo para produccion.

El modelo cuenta con 10.990.592 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos muy pequenos (del orden de 11 millones de parametros), por debajo de la mayoria de modelos ligeros orientados a dispositivos. El repositorio ocupa 0,2 GB y la licencia declarada es MIT. El idioma declarado es el ingles y el pipeline es text-generation.

Su relevancia actual es fundamentalmente educativa y de referencia: sirve como ejemplo minimo y reproducible de un modelo GPT entrenado de forma independiente, con codigo de carga estandar via Transformers y una licencia permisiva. No debe considerarse una alternativa a modelos de proposito general para tareas reales de produccion, dado su tamano, la ausencia de datos de evaluacion y el estado declarado de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo GPT |
| Parametros totales | 10.990.592 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only de estilo GPT, segun la descripcion del autor. No se detallan el numero de capas, la dimension oculta, el numero de cabezas de atencion, la funcion de activacion ni la posicion de las normalizaciones. Tampoco se especifica la longitud de contexto maxima soportada ni el vocabulario del tokenizador. El modelo se entrena desde cero: la model card indica "Finetuned from model: None".

El dataset declarado es `health360/Ultrachat-Multiple-Conversations-Alpaca-Tinyllama-Tokenized`, una version tokenizada de conversaciones de tipo UltraChat y Alpaca orientada a TinyLlama. No se documentan el numero de tokens de entrenamiento, la composicion exacta del corpus, la precision usada (fp32, fp16, bf16) ni los hiperparametros de entrenamiento; la model card deja estos campos como "More Information Needed". Tampoco se menciona el uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, segun el pipeline declarado (text-generation).
- Carga e inferencia mediante la interfaz estandar de Hugging Face Transformers (`AutoTokenizer` y `AutoModelForCausalLM`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles declarado.
- No se documentan capacidades especiales como modo thinking, vision o audio.
- No se documentan capacidades de codigo ni matematicas evaluadas.

## Casos de uso

- Aprendizaje y docencia: el modelo sirve como ejemplo minimo y completo de un GPT entrenado desde cero, util para cursos o talleres donde se quiera mostrar el ciclo completo de preprocesado, tokenizacion, entrenamiento e inferencia sin depender de infraestructura grande.
- Experimentacion con fine-tuning ligero: con 11 millones de parametros, se puede ajustar en una unica GPU de consumo para estudiar el efecto de distintos datasets o hiperparametros sin coste elevado.
- Pruebas de integracion de pipelines: permite validar codigo de carga, tokenizacion y generacion con Transformers en entornos de CI sin consumir recursos significativos.
- Prototipado de interfaces de chat: sirve para probar la plomeria de una aplicacion de conversacion (entrada, generacion, salida) antes de sustituir el modelo por uno mayor.
- Investigacion sobre modelos pequenos: util para comparar curvas de aprendizaje y comportamiento de modelos de ~10M de parametros frente a alternativas mayores en tareas controladas.
- Demostraciones educativas de limitaciones: permite ilustrar de forma tangible por que un modelo de este tamano no es fiable para tareas de conocimiento factual o razonamiento, sin necesidad de desplegar modelos grandes.
- Reproducibilidad de experimentos: al tener licencia MIT y pesos en safetensors, se puede replicar y modificar libremente en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 10.990.592 parametros (aproximadamente 44 MB de pesos) mas el coste de activaciones y tokenizador; en la practica cabe en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria, incluidas GTX 1050, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovechara la capacidad de GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales y en la mayoria de CPUs.
- Opciones de despliegue: Transformers con PyTorch es la via documentada por el autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no se puede usar directamente en llama.cpp u Ollama sin conversion.
- Latencia y throughput: no disponibles; por el tamano, se espera una latencia muy baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DucGPT-v0.1 | 10.990.592 | no disponible | MIT | Hugging Face | Proyecto educativo en desarrollo, sin benchmarks |
| TinyLlama-1.1B | ~1.100 millones | 2.048 tokens (version base) | Apache 2.0 | Hugging Face | Modelo ligero con entrenamiento documentado y evaluaciones publicadas |
| GPT-2 small | 124 millones | 1.024 tokens | MIT | Hugging Face | Referencia clasica de modelo pequeno con evaluaciones publicadas |
| SmolLM-135M | 135 millones | 2.048 tokens | Apache 2.0 | Hugging Face | Modelo pequeno moderno con benchmarks publicados |

La comparacion es orientativa: DucGPT-v0.1 es aproximadamente un orden de magnitud menor que GPT-2 small y dos ordenes menor que TinyLlama, y carece de evaluaciones publicadas, por lo que no es directamente comparable en rendimiento con ninguno de ellos.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es incompleto y esta en desarrollo continuo; no es apto para produccion.
- Con 10.990.592 parametros, la capacidad de conocimiento factual, razonamiento y coherencia de texto largo es muy limitada.
- Riesgo elevado de alucinacion y de generar texto incoherente o repetitivo.
- No hay datos publicados sobre sesgos; al entrenarse sobre un dataset de conversaciones, puede heredar sesgos presentes en ese corpus.
- El idioma soportado declarado es unicamente el ingles; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- No se documentan la longitud de contexto ni el tokenizador, lo que dificulta planificar su uso en aplicaciones con entradas largas.
- La licencia MIT permite uso comercial, pero la falta de evaluacion y el estado del modelo desaconsejan cualquier despliegue en produccion.
- La model card contiene campos sin completar (datos de entrenamiento, hiperparametros, evaluacion, impacto ambiental), lo que limita la trazabilidad y reproducibilidad.
- El ejemplo de codigo de la model card usa `model.GENERATE` en mayusculas, que no es el metodo estandar de Transformers; habria que usar `model.generate` para que funcione.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duc1212/DucGPT-v0.1
- Dataset declarado: https://huggingface.co/datasets/health360/Ultrachat-Multiple-Conversations-Alpaca-Tinyllama-Tokenized
- Referencia citada en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML CO2 Impact: https://mlco2.github.io/impact
- Plantilla de model card de Hugging Face: https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/templates/modelcard_template.md
