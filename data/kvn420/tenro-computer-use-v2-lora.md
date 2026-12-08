# kvn420/tenro-computer-use-v2-lora

## Resumen

tenro-computer-use-v2-lora es un adaptador LoRA publicado por el usuario kvn420 sobre el modelo base Qwen/Qwen2.5-VL-3B-Instruct, un modelo vision-lenguaje de 3.754.622.976 parametros desarrollado originalmente por Alibaba Qwen. El adaptador esta orientado, segun su nombre, al uso de computadora por parte de agentes (computer use), es decir, a que el modelo interprete capturas de pantalla e interactue con interfaces graficas mediante acciones. Se distribuye como repositorio PEFT con pesos en safetensors y una variante en GGUF, y su licencia declarada es apache-2.0.

El modelo base Qwen2.5-VL-3B-Instruct es un transformer multimodal que acepta imagen y texto y genera texto, con capacidades de razonamiento visual, lectura de documentos, deteccion de objetos y comprension de video. Sobre esa base, el adaptador anade un ajuste especifico para tareas de automatizacion de escritorio, lo que lo hace relevante para quienes construyen agentes que operan navegadores o aplicaciones nativas sin depender de APIs propietarias.

La ficha del autor no aporta informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto: la model card es una plantilla sin rellenar. Por tanto, gran parte de las especificaciones tecnicas de esta ficha se heredan del modelo base y se marcan como no disponibles cuando dependen del adaptador. El repositorio acumula 326 descargas y 2 likes, y ocupa 69,3 GB, un tamano desproporcionado para un adaptador LoRA que sugiere la presencia de multiples checkpoints o conversiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen2.5-VL-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3.754.622.976 (pesos del modelo base reportados en safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-VL-3B-Instruct soporta contexto largo, pero el valor exacto no se detalla aqui) |
| Tipos de cuantizacion | 4-bit (bitsandbytes); pesos GGUF incluidos en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF |
| Libreria | peft (compatible con transformers y text-generation-inference) |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Tamano del repositorio | 69,3 GB |
| Version de PEFT | 0.20.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa imagenes y texto en un unico espacio de tokens y genera texto autorregresivamente. El modelo base incorpora un codificador visual y un decodificador de lenguaje, y esta disenado para tareas de image-text-to-text: descripcion de imagenes, respuesta a preguntas visuales, extraccion de informacion de documentos y comprension de video. El adaptador LoRA modifica un subconjunto de matrices de pesos del modelo base mediante descomposicion de bajo rango, lo que permite ajustar el comportamiento sin reentrenar los 3.750 millones de parametros.

No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, la composicion de los datos, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan hiperparametros de entrenamiento (rango del LoRA, alpha, tasa de aprendizaje, regimen de precision). El nombre del modelo sugiere un ajuste sobre trayectorias de interaccion con interfaces graficas, pero esta afirmacion no esta respaldada por la model card. La unica referencia tecnica del repositorio es la cita generica al calculador de impacto medioambiental de Lacoste et al. (2019), que no aporta datos sobre el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal: al heredar Qwen2.5-VL-3B-Instruct, el modelo acepta imagenes y texto y produce respuestas en lenguaje natural.
- Comprension de capturas de pantalla e interfaces: el ajuste esta orientado, por su denominacion, a interpretar el estado de una pantalla y proponer acciones de raton y teclado, aunque no hay documentacion que lo confirme.
- Lectura de documentos y extraccion de informacion visual: capacidad propia del modelo base para OCR y comprension de tablas y formularios.
- Deteccion y localizacion de objetos en imagenes: funcionalidad del modelo base Qwen2.5-VL.
- Comprension de video: capacidad declarada del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador; el modelo base Qwen2.5-VL incluye soporte de agentes, pero no se detalla aqui.
- Razonamiento multi-paso y uso de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de escritorio: un agente podria capturar la pantalla, enviar la imagen al modelo y recibir una accion (clic, escritura, desplazamiento) para ejecutarla en un entorno controlado. El tamano de 3B permite ejecutarlo en una GPU de consumo, lo que abarata la experimentacion.
- Pruebas de regresion de interfaces graficas: el modelo puede inspeccionar capturas de una aplicacion tras un despliegue y verificar que los elementos esperados aparecen en pantalla, integrandose en pipelines de CI/CD como comprobacion visual semantica.
- Asistencia a usuarios en soporte tecnico: dado un problema descrito en texto y una captura del escritorio del usuario, el modelo puede generar instrucciones paso a paso o identificar el elemento de la interfaz relevante.
- Extraccion de datos de formularios y documentos escaneados: la base Qwen2.5-VL esta entrenada para leer documentos; el adaptador podria reutilizarse para tareas de digitalizacion si el ajuste no ha degradado esa capacidad, algo que no esta verificado.
- Prototipado de agentes de navegacion web: con un contexto multimodal, el modelo puede razonar sobre el DOM renderizado en una captura y proponer la siguiente accion en un flujo de compra o reserva, util para demos y pruebas de concepto.
- Investigacion en computer use: al ser un adaptador pequeno y de licencia permisiva, sirve como punto de partida para estudiar como se comporta un modelo de 3B en tareas de control de interfaz frente a modelos mayores, y para hacer fine-tuning adicional con datos propios.
- Generacion de descripciones accesibles: a partir de una captura de aplicacion, el modelo puede producir texto alternativo o descripciones para lectores de pantalla, aprovechando su capacidad de image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del adaptador no incluye seccion de evaluacion cumplimentada, y no se han encontrado metricas propias del ajuste (tasas de exito en tareas de computer use, MMLU, HumanEval, GSM8K u otras). Tampoco se dispone de comparaciones con otros adaptadores de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en bf16: aproximadamente 7,5 GB solo para los pesos (3.754 millones de parametros), mas el coste del codificador visual y la cache KV, lo que situa el minimo practico en torno a 10-12 GB.
- VRAM estimada en 4-bit (bitsandbytes, configuracion declarada en el repositorio): en torno a 2,5-3 GB para los pesos, con un consumo total que depende de la longitud de contexto y del procesamiento de imagenes.
- GPU de consumo: cabe en tarjetas con 12 GB o mas, como RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090; en 4-bit podria funcionar en GPUs de 8 GB con contexto reducido.
- GPU de datacenter: A100, H100 y L40S son adecuadas para servir el modelo con mayor throughput y contextos mas largos.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, llama.cpp u Ollama para la variante GGUF, y text-generation-inference (el repositorio incluye la etiqueta endpoints_compatible). vLLM es compatible con el modelo base, aunque no se documenta soporte explicito del adaptador en la informacion disponible.
- Latencia y throughput: no disponibles. No se han publicado mediciones para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tenro-computer-use-v2-lora (este) | 3,75 B (base) + LoRA | no disponible | Computer use sobre Qwen2.5-VL-3B | apache-2.0 | Hugging Face, 326 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct | 3,75 B | no disponible en esta ficha | Vision-lenguaje general | apache-2.0 | Hugging Face, ampliamente utilizado |
| Qwen/Qwen2.5-VL-7B-Instruct | 7 B | no disponible en esta ficha | Vision-lenguaje general | apache-2.0 | Hugging Face |
| Adaptadores comunitarios de computer use sobre modelos 3B-7B | variable | variable | Control de interfaz | variable | Hugging Face |

La comparacion con alternativas especificas de computer use no esta disponible: no se han identificado en la informacion proporcionada adaptadores equivalentes con los que contrastar parametros, contexto o rendimiento. El modelo base Qwen2.5-VL-3B-Instruct es la referencia natural, y el adaptador anade un ajuste de dominio cuyo beneficio real no puede cuantificarse sin evaluaciones publicadas.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no documenta datos de entrenamiento, uso previsto, evaluacion ni limitaciones. Cualquier despliegue en produccion parte de una base documental muy debil.
- No hay evidencia publicada de que el adaptador mejore realmente las tareas de computer use respecto al modelo base; el nombre del modelo no constituye una validacion.
- Riesgo de alucinacion: como todo modelo generativo de 3B, puede inventar elementos de interfaz, coordenadas o pasos de un procedimiento. En automatizacion de escritorio, un clic erroneo puede tener consecuencias reales, por lo que se recomienda supervision humana y entornos aislados.
- Sesgos: no documentados. Al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento, que tampoco se detallan en esta informacion.
- Limitaciones de contexto e idioma: no disponibles. No se especifica que idiomas cubre el adaptador ni si el ajuste ha degradado el multilingueismo del modelo base.
- Licencia apache-2.0 declarada, lo que en principio permite uso comercial, pero el autor no aporta terminos adicionales ni aclara la procedencia de los datos de ajuste; conviene verificar la licencia del modelo base y la de cualquier dataset utilizado.
- El repositorio ocupa 69,3 GB, un tamano muy superior al de un adaptador LoRA tipico para un modelo de 3B; es probable que contenga multiples checkpoints o conversiones, lo que complica la seleccion del artefacto correcto.
- El autor (kvn420) no es el desarrollador del modelo base; no hay garantias de mantenimiento, soporte ni correccion de errores.
- El uso de modelos para controlar interfaces puede entrar en conflicto con los terminos de servicio de las aplicaciones automatizadas; conviene revisarlos antes de desplegar agentes.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/kvn420/tenro-computer-use-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculador de impacto medioambiental: https://mlco2.github.io/impact
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales especificos de este adaptador.
