# FardoX/Qwen2.5-1.5B-KageBunshin

## Resumen

Qwen2.5-1.5B-KageBunshin es un adaptador LoRA (74 MB) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el autor FardoX. Su interes no esta tanto en el checkpoint en si como en el metodo de destilacion empleado, denominado VOPD (verifiable on-policy distillation), descrito en un preprint alojado en Zenodo. El adaptador ensena al modelo de 1.5B a resolver problemas de matematicas y codigo usando un profesor de 7B que nunca escribe tokens de cadena de razonamiento: unicamente puntua, con un forward pass, los intentos del propio alumno que han sido validados por un verificador.

El resultado principal del estudio es que la destilacion sin cadena de razonamiento del profesor (zero-CoT) alcanza una precision estadisticamente equivalente a la destilacion secuencial clasica (SeqKD): pass@1 de 26,2 % frente a 27,2 % de media en 3 semillas, con 0 tokens de razonamiento escritos por el profesor frente a 69.357. El coste es mayor tiempo de entrenamiento (4.750 s frente a 1.643 s en 2xT4, 2,89 veces mas), porque hay que recolectar los intentos del alumno.

En evaluacion sobre 300 problemas retenidos de matematicas y codigo, este adaptador mejora al base en +10,4 puntos de pass@1 (27,7 % frente a 17,3 %) y +13,0 puntos de pass@4 (40,7 % frente a 27,7 %), aunque la mejora en problemas fuera de distribucion no es significativa. El adaptador se puede fusionar con el modelo base y ejecutar en CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen2.5-1.5B-Instruct tiene ~1.540 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5, 32.768 tokens segun la documentacion de Qwen, no confirmado aqui) |
| Tipos de cuantizacion | No disponible; el autor indica que no se ha probado ninguna build cuantizada (int8, GGUF) |
| Idiomas soportados | No disponible (no declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, 74 MB); requiere fusion con el base para inferencia |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El entrenamiento se realiza mediante VOPD, un metodo de destilacion on-policy con verificacion: el alumno genera multiples intentos por problema (metafora de los "clones de sombra" o *kage bunshin*), un verificador de codigo y matematicas filtra los intentos correctos, y un profesor de 7B puntua cada token de esos intentos en un unico forward pass sin generar texto. El alumno aprende de sus propios intentos verificados, ponderados por esas puntuaciones.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se indica que el conjunto de tareas de entrenamiento era de 180 tareas y que el profesor procesa 265.826 tokens en total durante el entrenamiento. En la comparativa contra SeqKD se reportan 69.357 tokens de cadena de razonamiento generados por el profesor en el metodo clasico frente a 0 en VOPD. El adaptador se entrega en formato PEFT y requiere `merge_and_unload()` para ejecutarse; el proceso de fusion no altera la arquitectura ni el tamano del modelo base. Se comparan 3 semillas de entrenamiento; este checkpoint es la mejor de las 3 por pass@1.

## Capacidades

- Generacion de texto con plantilla de chat compatible con Qwen2.5 (`apply_chat_template`).
- Razonamiento matematico y resolucion de problemas de codigo, objetivo principal del adaptador.
- Destilacion zero-CoT: las respuestas se generan sin cadena de razonamiento extensa inducida por el profesor.
- Ejecucion en CPU sin GPU: tras fusionar, el modelo corre en un CPU de escritorio de 12 hilos.
- Soporte de cuantizacion no verificado: el autor indica que no se ha probado int8 ni GGUF.
- Capacidades de tool calling, agentes y vision: no disponibles (heredadas o no declaradas en la informacion proporcionada).
- Multilingue: no declarado; los datos de la model card no especifican idiomas.

## Casos de uso

- Evaluacion de metodos de destilacion: el adaptador sirve como referencia reproducible para comparar destilacion zero-CoT (VOPD) frente a SeqKD en tareas de matematicas y codigo, con el codigo de entrenamiento y evaluacion en `code.zip`.
- Generacion de funciones y snippets de codigo en entornos sin GPU: un desarrollador puede fusionar el adaptador sobre el base y ejecutarlo en una estacion de trabajo CPU para autocompletar funciones sencillas (por ejemplo, fibonacci o utilidades de cadenas).
- Tutoria de matematicas de nivel basico: para resolver problemas aritmeticos y algebraicos dentro de un servicio offline, aunque el alargamiento de las respuestas (~36 %) aumenta la latencia.
- Prototipado rapido en pipelines de CI sin GPU: el modelo cabe en 9,5 GiB de RAM pico en CPU a float32, por lo que puede integrarse en pruebas automatizadas de generacion de codigo.
- Fine-tuning de partida: como punto de apoyo para quien quiera aplicar LoRA sobre Qwen2.5-1.5B-Instruct y reutilizar el flujo de verificacion y destilacion del preprint.
- Investigacion sobre coste de las senales del profesor: la comparativa de tokens y de tiempo de GPU (2,89x mas en VOPD) permite justificar decisiones de presupuesto de entrenamiento en proyectos de distilacion de razonamiento.
- Validacion de modelos pequenos en problemas con verificador automatico: util en entornos academicos donde existen tests unitarios o comprobadores de expresiones matematicas que filtran las generaciones del alumno.

## Benchmarks y rendimiento

Resultados sobre 300 problemas retenidos de matematicas y codigo (180 en distribucion, 120 fuera de distribucion), 3 semillas:

| Modelo | pass@1 | pass@4 |
|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | 17,3 % | 27,7 % |
| Este adaptador (mejor de 3 semillas) | 27,7 % (+10,4) | 40,7 % (+13,0) |
| Este adaptador (media de 3 semillas) | 26,2 ± 2,0 % | 41,4 ± 0,7 % |

Comparativa de metodos de destilacion (media de 3 semillas):

| Metrica | SeqKD | VOPD (este metodo) |
|---|---|---|
| Tokens de CoT escritos por el profesor | 69.357 | 0 |
| pass@1 | 27,2 % | 26,2 % |
| pass@4 | 40,6 % | 41,4 % |
| Tiempo GPU (2xT4) | 1.643 s | 4.750 s (2,89x mas) |

No se reportan MMLU, HumanEval ni GSM8K. La evaluacion se limita al conjunto de 300 problemas descrito.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible de forma explicita; el modelo base tiene ~1.540 millones de parametros, por lo que en cuantizacion int4 necesitaria aproximadamente 1 GB y en float16 unos 3 GB.
- RAM pico en CPU medida por el autor: 9,5 GiB (float32, 6 hilos de PyTorch, 384 tokens generados).
- Velocidad en CPU: 2,4 a 4,6 tokens/s en un CPU de escritorio de 12 hilos; el autor advierte que son cifras aproximadas y no un benchmark riguroso.
- GPU recomendadas: el autor no indica GPU especificas para inferencia; para entrenamiento usaron 2xT4.
- Cabe en GPU de consumo: si, por tamano del modelo base (en float16 ~3 GB); no confirmado por el autor.
- Opciones de despliegue: transformers + PEFT (`merge_and_unload()`), con `device_map="auto"` para GPU; vLLM, llama.cpp, Ollama y TGI no estan verificados en la informacion proporcionada. No hay build GGUF publicado.
- Latencia y throughput: en CPU, 2,4 a 4,6 tokens/s; en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (conjunto del preprint) | pass@4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-1.5B-KageBunshin (LoRA) | ~1,54 B (heredados del base) | No disponible | 27,7 % (mejor semilla) / 26,2 % media | 40,7 % / 41,4 % | Apache 2.0 | Hugging Face (74 MB) |
| Qwen2.5-1.5B-Instruct (base) | ~1,54 B | 32.768 (segun documentacion de Qwen, no confirmado en la model card) | 17,3 % | 27,7 % | Apache 2.0 | Hugging Face |
| SeqKD sobre Qwen2.5-1.5B-Instruct | ~1,54 B | No disponible | 27,2 % | 40,6 % | Segun el base | No publicado como checkpoint en la informacion |
| Profesor de 7B usado en VOPD | No disponible (7B, modelo no identificado) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado comparaciones con modelos de la misma categoria (por ejemplo, otros modelos de ~1.5B con LoRA de razonamiento) en la informacion disponible; la unica comparativa publicada es la del propio preprint.

## Limitaciones y advertencias

- En problemas fuera de distribucion, el pass@1 no mejora de forma significativa respecto al modelo base.
- Las respuestas son aproximadamente un 36 % mas largas que las del base (media de 3 semillas), lo que incrementa el tiempo de generacion.
- Configuracion unica: un par profesor/alumno y solo 180 tareas de entrenamiento; generalizacion limitada fuera del dominio probado.
- Requiere fusionar el adaptador con el base para ejecutar; el repo solo contiene el adaptador (74 MB).
- No hay builds cuantizadas probadas (int8, GGUF); el propio autor asume que podrian reducir memoria y mejorar velocidad, pero no lo ha verificado.
- Los datos de idiomas no estan declarados; no hay garantias de rendimiento multilingue.
- No hay evidencia de soporte de tool calling ni de uso como agente en la informacion proporcionada.
- Riesgo de alucinacion no medido en la model card; al estar entrenado sobre tareas verificadas, el comportamiento en dominios abiertos es incierto.
- Licencia Apache 2.0 heredada del base: uso comercial permitido, pero conviene revisar los terminos de Qwen2.5-1.5B-Instruct y del preprint de Zenodo.
- Las metricas de rendimiento en CPU son advertencia explicita del autor: "rough numbers, not a benchmark".

## Enlaces

- Hugging Face: https://huggingface.co/FardoX/Qwen2.5-1.5B-KageBunshin
- Preprint: https://doi.org/10.5281/zenodo.25570037
- Codigo de entrenamiento, verificacion y evaluacion: `code.zip` incluido en el repo de Hugging Face
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
