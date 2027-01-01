# arta-lab/Qwen4-35B-A3B-Broad-V2-LoRA

## Resumen

Qwen4-35B-A3B-Broad-V2-LoRA es un adaptador LoRA publicado por arta-lab que recoge la parte entrenable del ajuste fino Qwen4-35B-A3B Broad V2, derivado del modelo base Qwen/Qwen4-35B-A3B. Se distribuye como adaptador independiente para que cualquiera pueda fusionarlo en su propia copia del tronco Qwen4-35B-A3B (por ejemplo, variantes GGUF cuantizadas como AD-IQ4_XS o AD-IQ3_S) y servir el modelo resultante en su propio hardware.

El adaptador tiene 32,58 millones de parametros (un 0,1755 % del modelo base) con rango r=16, alpha=32 y dropout de 0,05, y fue entrenado mediante QLoRA sobre una base cuantizada y empaquetada en GGUF (Unsloth `gguf_packed`) en una unica GPU NVIDIA RTX 3090 Ti de 24 GB. El ajuste se realizo sobre la variante sin censura de AtomicChat, por lo que hereda ese caracter.

Es relevante porque permite aplicar el ajuste (orientado a Java, tool calling, chat, Three.js y datos factuales) sobre distintas cuantizaciones del tronco sin depender de un unico fichero fusionado, y porque el autor publica el adaptador de forma abierta con licencia Apache 2.0, lo que facilita su redistribucion y adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen4-35B-A3B (modelo base tipo Mixture of Experts segun el nombre 35B-A3B; detalles de arquitectura del tronco no disponibles) |
| Parametros totales | 32,58 M de parametros entrenables en el adaptador (0,1755 % del base); parametros totales del base no disponibles |
| Parametros activos | No disponible para el adaptador; el base indica "A3B" (aproximadamente 3B activos) segun nomenclatura, sin confirmar en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; esta pensado para fusionarse sobre troncos GGUF cuantizados (AD-IQ4_XS, AD-IQ3_S) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors, 130 MB) |

Configuracion LoRA:

| Parametro | Valor |
|---|---|
| Rango (r) | 16 |
| Alpha | 32 |
| Dropout | 0,05 |
| Modulos objetivo | 312 modulos: atencion de lenguaje, atencion lineal (GatedDeltaNet) y proyecciones de hyper-connection |
| Metodo de entrenamiento | QLoRA con base GGUF empaquetada (Unsloth `gguf_packed`) |
| Epocas | 1 |
| Pasos | 2.613 (mejor checkpoint en el paso 2.300) |
| Hardware de entrenamiento | NVIDIA RTX 3090 Ti 24 GB (EVGA KINGSPIN) |
| Modelo base | AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (AD-IQ3_S empaquetado para entrenamiento) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, que por la nomenclatura del autor corresponde a un transformer Mixture of Experts con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, aunque la model card no detalla la configuracion interna del tronco. Los modulos objetivo del LoRA incluyen atencion de lenguaje, atencion lineal basada en GatedDeltaNet y proyecciones de hyper-connection, lo que sugiere que el tronco incorpora mecanismos de atencion lineal hibridos.

El entrenamiento se realizo con QLoRA sobre una base cuantizada y empaquetada en formato GGUF (AD-IQ3_S) mediante `gguf_packed` de Unsloth, en 1 epoca, 2.613 pasos, con el mejor checkpoint en el paso 2.300, ejecutandose en una unica RTX 3090 Ti de 24 GB. El dataset de entrenamiento es el mismo que el del modelo fusionado: 20.902 filas y 40,5 millones de tokens, repartidos entre Java, tool calling, chat, 3D (Three.js) y datos factuales. No se indica si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en el rol de chat (pipeline text-generation, etiqueta conversational).
- Tool calling / function calling, segun la composicion del dataset de entrenamiento.
- Conocimiento y generacion de codigo centrado en Java.
- Generacion de contenido 3D con Three.js.
- Respuestas factuales sobre dominios incluidos en el dataset.
- Comportamiento "uncensored": el fine-tune parte de la variante sin censura de AtomicChat.
- Capacidades adicionales presentes en el modelo base (vision, audio, modo razonamiento, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el adaptador, una vez fusionado sobre el tronco Qwen4-35B-A3B, sirve para conversaciones multi-turno con la identidad ajustada en el dataset de chat; al ser el adaptador independiente del tronco, puede hospedarse self-hosted con las restricciones de cuantizacion que elija el operador.
- Generacion de codigo Java en produccion: el dataset incluye filas especificas de Java, y el tool calling permite integrar el modelo en pipelines de asistencia de codigo que consultan herramientas o repositorios.
- Asistentes de desarrollo con function calling: el modelo aprende a emitir llamadas a funciones, por lo que se puede usar como agente que invoca herramientas de consulta o ejecucion en tareas de desarrollo.
- Generacion de escenas 3D Three.js: el dataset incorpora items de 3D Three.js, lo que hace al modelo apto para prototipado de visualizaciones web 3D a partir de descripciones.
- Despliegue en hardware limitado: al publicarse como adaptador y poder fusionarse sobre quantizaciones como AD-IQ3_S o AD-IQ4_XS, se puede servir en GPUs de gama alta de consumo como la 3090 Ti usada para entrenar, reduciendo el coste frente a un despliegue en precision completa.
- Personalizacion sobre cuantizaciones propias: investigadores y equipos pueden fusionar el adaptador en su propia version del tronco Qwen4-35B-A3B para producir variantes en distintas cuantizaciones sin reentrenar.
- Experimentacion con modelos sin censura: util para evaluar el comportamiento de variantes uncensored en casos internos donde los filtros estandar resultan restrictivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los benchmarks se consulten en la model card del modelo fusionado (arta-lab/Qwen4-35B-A3B-Broad-V2-Q4-GGUF), pero no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene unos 35.000 millones de parametros totales (nomenclatura 35B-A3B), lo que implica requisitos elevados; la cuantizacion exacta dependera del tronco GGUF elegido (AD-IQ3_S, AD-IQ4_XS u otro).
- GPU recomendadas: no especificadas por el autor. El entrenamiento del adaptador se realizo en una NVIDIA RTX 3090 Ti de 24 GB, lo que indica que ese tipo de GPU es suficiente para QLoRA sobre la base cuantizada.
- Cabe en GPU de consumo: si se fusiona sobre cuantizaciones bajas como AD-IQ3_S o AD-IQ4_XS, segun la intencion del autor ("serve the stronger model on their own hardware"), aunque no se aportan mediciones concretas de memoria.
- Opciones de despliegue: llama.cpp (incluye `merge-lora` para fusionar el adaptador en un GGUF), scripts de bake GGUF, y servidores compatibles con el modelo base Qwen4-35B-A3B; vLLM, Ollama, TGI u otros no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Broad-V2-LoRA (adaptador) | 32,58 M entrenables | No disponible | Benchmarks en el modelo fusionado; no incluidos | Apache 2.0 | Hugging Face (arta-lab) |
| Qwen4-35B-A3B-Broad-V2-Q4-GGUF (modelo fusionado) | Base 35B-A3B | No disponible | Benchmarks referidos en su model card | Licencia no disponible en la informacion proporcionada | Hugging Face (arta-lab) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base de entrenamiento) | Base 35B-A3B | No disponible | No disponible | No disponible | Hugging Face (AtomicChat) |

Otras alternativas comparables (mismo tamano o misma tarea) no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: no puede usarse directamente como modelo de generacion sin fusionarlo en un tronco compatible con los 312 tensores objetivo.
- La fusion solo es valida si el tronco contiene esos mismos 312 tensores; el autor cita como compatibles los troncos AD-IQ4_XS y AD-IQ3_S de AtomicChat.
- El adaptador hereda el comportamiento "uncensored" de la base AtomicChat, lo que puede llevar a contenido sensible no filtrado y supone un riesgo para produccion con requisitos de moderacion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, no se documentan mecanismos de control de factualidad; los datos factuales del dataset pueden ser insuficientes para dominios no cubiertos.
- El dataset es pequeno (20.902 filas, 40,5 M de tokens) y se concentra en Java, tool calling, chat, Three.js y datos factuales, por lo que el rendimiento fuera de esos dominios no esta garantizado.
- Idiomas: no se especifican, por lo que la calidad multilingue es una incognita.
- No hay benchmarks publicados en la informacion disponible; cualquier evaluacion en produccion debe hacerse antes de desplegar.
- Apache 2.0: en principio permite uso comercial y modificaciones con los requisitos de atribucion de la licencia, aunque debe revisarse la licencia del modelo base y de la base de AtomicChat antes de redistribuir.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/arta-lab/Qwen4-35B-A3B-Broad-V2-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo fusionado Q4 GGUF: https://huggingface.co/arta-lab/Qwen4-35B-A3B-Broad-V2-Q4-GGUF
- Base de entrenamiento (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Otros enlaces (papers, blogs, demos): no disponibles
