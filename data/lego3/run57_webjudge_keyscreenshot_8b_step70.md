# lego3/run57_webjudge_keyscreenshot_8b_step70

## Resumen

`lego3/run57_webjudge_keyscreenshot_8b_step70` es un modelo multimodal de tipo imagen-texto a texto, especializado en tareas de agente web y agente GUI. Deriva mediante ajuste fino de `OpenWebRL/OpenWebRL-8B-SFT`, un modelo de la familia Qwen 3 VL orientado a la interaccion con navegadores y entornos graficos. El checkpoint corresponde al paso 70 de un experimento de aprendizaje por refuerzo (GRPO) con evaluacion basada en capturas de pantalla, segun indican las etiquetas del repositorio.

El modelo resuelve el problema de interpretar capturas de pantalla de interfaces web o de escritorio y producir acciones o juicios sobre ellas, algo necesario en pipelines de automatizacion de navegadores, agentes GUI y evaluacion automatica de trayectorias. Es relevante ahora porque los agentes basados en vision para entornos web estan pasando de prototipos a despliegues operativos, y este tipo de checkpoints intermedios de RL permiten analizar el efecto del entrenamiento por refuerzo frente al modelo SFT de partida.

Los pesos ocupan 8.767.123.696 parametros y el repositorio 17,5 GB en formato safetensors. El acceso al repositorio es restringido (gated) y requiere aceptar las condiciones en Hugging Face. No hay informacion publica sobre el conjunto de datos de entrenamiento, la longitud de contexto ni los idiomas soportados, por lo que esos apartados se recogen como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal, vision-lenguaje), segun la etiqueta `qwen3_vl` |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; no se publican checkpoints GGUF o cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura indicada por la etiqueta `qwen3_vl`, es decir, un transformer multimodal de la familia Qwen 3 VL con codificador visual y decodificador de lenguaje, configurado para la tarea `image-text-to-text`. El checkpoint tiene 8.767.123.696 parametros y se distribuye con pesos en safetensors para la libreria transformers.

El entrenamiento parte de `OpenWebRL/OpenWebRL-8B-SFT` y se ha continuado con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization), segun las etiquetas `reinforcement-learning` y `grpo`. El nombre del checkpoint (`webjudge_keyscreenshot`, `step70`) sugiere un rol de evaluacion o juicio sobre capturas de pantalla con observacion de pulsaciones de teclado, aunque no se publican detalles del dataset, la funcion de recompensa ni el numero de pasos totales del entrenamiento. No consta informacion sobre datos de preentrenamiento, composicion del corpus, RLHF o DPO, ni sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto condicionada a imagen, con entrada de tipo imagen-texto y salida textual.
- Interpretacion de capturas de pantalla de interfaces web y de escritorio, orientada a tareas de agente GUI y agente web.
- Juicio o evaluacion de trayectorias de navegacion (`webjudge`), segun la nomenclatura del checkpoint.
- Ajuste fino con aprendizaje por refuerzo GRPO sobre un modelo SFT, lo que implica un entrenamiento orientado a recompensas en tareas especificas de interaccion web.
- Capacidades conversacionales basicas segun la etiqueta `conversational`.
- Compatibilidad con endpoints, segun la etiqueta `endpoints_compatible`.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso autonomos, modo thinking, audio ni idiomas concretos.

## Casos de uso

- Evaluacion automatica de trayectorias de agentes web: el checkpoint puede puntuar capturas de pantalla intermedias de una tarea de navegacion, lo que encaja con el nombre `webjudge` y permite construir un juez automatico para datos de RL o para control de calidad de agentes.
- Automatizacion de navegador con entrada visual: el modelo puede recibir una captura de una interfaz y generar texto descriptivo o acciones sobre los elementos visibles, integrandose en un controlador de navegador tipo Playwright o Selenium.
- Pruebas de regresion de interfaz: a partir de capturas de una aplicacion web, el modelo puede generar informes textuales sobre el estado de la pagina, util en pipelines de CI que comparan capturas antes y despues de un despliegue.
- Investigacion en aprendizaje por refuerzo aplicado a agentes GUI: al ser un checkpoint intermedio (`step70`) de un entrenamiento GRPO, sirve para estudiar la evolucion del modelo respecto a `OpenWebRL-8B-SFT` con experimentos controlados.
- Generacion de datos sinteticos de interaccion: el modelo puede producir descripciones o juicios sobre capturas para ampliar conjuntos de datos de entrenamiento de agentes web.
- Asistencia a usuarios sobre interfaces graficas: dado un recorte de pantalla, el modelo puede explicar que muestra y donde debe hacer clic o escribir el usuario, como base de un asistente de soporte visual.
- Validacion offline de entornos de escritorio simulados: integrado en un bucle de evaluacion que suministra capturas por paso y recibe una valoracion textual, sin necesidad de exponer el sistema real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 17,5 GB solo para pesos, mas activaciones y memoria del codificador visual; en la practica, del orden de 20 a 24 GB en GPU.
- Cuantizacion a 8 bits: en torno a 9 a 10 GB de peso, con pico total estimado de 12 a 14 GB; a 4 bits, en torno a 5 GB de peso, con pico de 7 a 9 GB. Son estimaciones teoricas a partir del numero de parametros, no valores verificados por el autor.
- GPU recomendadas para precision completa: A100 40/80 GB, H100 80 GB, L40S 48 GB. El modelo cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090) en bf16 con margen ajustado, y en tarjetas de 16 GB solo con cuantizacion.
- Opciones de despliegue: el repositorio declara compatibilidad con transformers y con endpoints; no se documenta compatibilidad verificada con vLLM, llama.cpp, Ollama o TGI. Para cuantizacion habria que generar los pesos GGUF o AWQ a partir de los safetensors, dado que no se distribuyen checkpoints cuantizados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lego3/run57_webjudge_keyscreenshot_8b_step70 | 8.767.123.696 | no disponible | Vision-lenguaje para agente web, RL GRPO | Apache 2.0 | Gated en Hugging Face |
| OpenWebRL/OpenWebRL-8B-SFT | no disponible | no disponible | Vision-lenguaje SFT para agente web | no disponible | Modelo base declarado |
| Modelos de la familia Qwen 3 VL de 8B | no disponible | no disponible | Vision-lenguaje generalista | no disponible | Hugging Face |

No se dispone de datos publicos de rendimiento para establecer una comparativa cuantitativa con alternativas del mismo tamano; los valores de contexto y licencia de los modelos comparados no constan en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso al repositorio es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, y la licencia Apache 2.0 no elimina ese requisito operativo.
- No se documentan idiomas soportados; el comportamiento multilingue no puede asumirse.
- No se documenta la longitud de contexto, lo que impide planificar tareas que requieran historiales largos de capturas o conversaciones extensas.
- Es un checkpoint intermedio de un experimento de investigacion (`step70`), con 0 descargas y 0 likes publicos: no hay evidencia de validacion en produccion ni de estabilidad tras el ajuste GRPO.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad visual, deteccion de elementos de interfaz ni tasas de error.
- Sesgos no documentados: al no publicarse la composicion del dataset de SFT ni del entrenamiento RL, no se conocen sesgos por tipo de interfaz, idioma o dominio.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated y la ausencia de documentacion sobre los datos base impiden confirmar todas las condiciones derivadas del modelo original Qwen 3 VL.
- La compatibilidad declarada se limita a transformers y endpoints; otras herramientas de despliegue no estan verificadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lego3/run57_webjudge_keyscreenshot_8b_step70
- Modelo base SFT: https://huggingface.co/OpenWebRL/OpenWebRL-8B-SFT
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
