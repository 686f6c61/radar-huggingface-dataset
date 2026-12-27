# hell0ks/Muse-Glimmer-1.5-30B-uncensored-AutoRound-ko

## Resumen

Muse-Glimmer-1.5-30B-uncensored-AutoRound-ko es un checkpoint cuantizado en 4 bits del modelo multimodal spellbreak/Muse-Glimmer-1.5-30B-uncensored, publicado por el usuario hell0ks en Hugging Face. Se trata de una variante "abliterated" (sin mecanismos de rechazo) orientada a coreano, generada con la herramienta AutoRound de Intel usando un esquema W4A16 y un conjunto de datos de calibracion mixto en ingles, coreano y codigo.

El modelo cubre la tarea image-text-to-text (entrada de imagen y texto, salida de texto) con una pipeline conversacional, y esta pensado para despliegue eficiente en infraestructura con vLLM. Su relevancia radica en que ofrece una version cuantizada de un modelo de nombre comercial de 30B que ocupa unicamente 7.979.531.264 parametros en pesos (debido a la cuantizacion 4 bits) y 22,3 GB de repositorio, lo que reduce los requisitos de memoria frente al checkpoint original.

La ficha tecnica disponible es muy limitada: el autor no documenta arquitectura, longitud de contexto, benchmarks ni detalles de entrenamiento mas alla del proceso de cuantizacion. Todos los datos ausentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de pipeline: image-text-to-text; nombre de arquitectura en metadatos: muse_glimmer) |
| Parametros totales | no disponible (el nombre indica 30B, pero los metadatos del Hub registran 7.979.531.264 parametros en pesos tras cuantizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esquema W4A16, formato auto_round); capas de vision excluidas de la cuantizacion (`--ignore_layers "vision"`) |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato auto_round) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de que es multimodal (pipeline image-text-to-text) y que incluye capas de vision, segun el comando de cuantizacion que las excluye explicitamente. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion post-entrenamiento con AutoRound: se parte de spellbreak/Muse-Glimmer-1.5-30B-uncensored, se aplica un esquema W4A16 con formato auto_round y se calibra con tres conjuntos de datos: HuggingFaceH4/ultrachat_200k (50 %, chat general en ingles), ChuGyouk/HFH4_ultrachat_200k_ko (25 %, chat general en coreano) y nvidia/OpenCodeInstruct (25 %, codigo). El modelo base es ademas una version "abliterated", es decir, con los mecanismos de rechazo del modelo original suprimidos. El autor indica compatibilidad con vLLM upstream.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y coreano.
- Comprension de imagenes combinada con texto (image-text-to-text).
- Generacion y asistencia de codigo, segun el dataset de calibracion empleado (nvidia/OpenCodeInstruct), aunque no hay evaluacion publicada que lo confirme.
- Nivel de censura reducido (checkpoint abliterated), lo que permite responder sobre temas que el modelo original rechazaria.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido ("thinking"), audio ni agentes multi-paso.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede mantener conversaciones multi-turno en coreano e ingles; la calibracion con un 25 % de datos de chat coreanos busca preservar calidad en ese idioma tras la cuantizacion.
- Descripcion y analisis de imagenes en produccion: al conservar las capas de vision sin cuantizar, es adecuado para tareas de captioning o extraccion de informacion de imagenes en aplicaciones de bajo presupuesto de VRAM.
- Asistencia de programacion en entornos con memoria limitada: la calibracion con OpenCodeInstruct sugiere capacidad para generar codigo; el formato W4A16 reduce el peso a ~22 GB de repositorio, permitiendo desplegarlo en una unica GPU de 24 GB.
- Investigacion sobre seguridad y censura de modelos: al ser un checkpoint abliterated, sirve como objeto de estudio para medir el efecto de la ablacion de mecanismos de rechazo.
- Despliegue con vLLM en servidores de inferencia: el autor declara compatibilidad con vLLM upstream, lo que facilita integrarlo en infraestructuras estandar de serving.
- Prototipado multimodal bilingue (ingles-coreano): util para demos o experimentos que requieran un VLM conversacional en ambos idiomas sin las restricciones de un modelo alineado.
- Evaluacion comparativa de tecnicas de cuantizacion: el modelo permite comparar el rendimiento de AutoRound W4A16 con calibracion mixta frente al checkpoint original en tareas de chat y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-20 GB en pesos 4 bits (7.979.531.264 parametros x 4 bits ~ 4 GB de pesos mas overhead, aunque el tamano del repositorio de 22,3 GB sugiere pesos adicionales o metadatos; el checkpoint completo en bf16 de un modelo de 30B rondaria los 60 GB).
- GPU recomendadas: no disponibles en la documentacion; por tamano, una GPU de 24 GB (RTX 4090, L4, A10G) deberia ser suficiente para el checkpoint cuantizado.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) y en GPUs de 24 GB o superiores, aunque el autor no lo confirma.
- Opciones de despliegue: vLLM upstream (declarado por el autor). No se confirma soporte de llama.cpp, Ollama ni TGI para el formato auto_round.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| hell0ks/Muse-Glimmer-1.5-30B-uncensored-AutoRound-ko | 7.979.531.264 (pesos en 4 bits; nombre comercial 30B) | no disponible | 4 bits W4A16 (auto_round) | apache-2.0 | Variante coreana abliterated, 42 descargas, 0 likes |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | no disponible (modelo base) | no disponible | bf16 presumiblemente | no disponible | Checkpoint base del que deriva esta variante |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para establecer comparativas fiables |

## Limitaciones y advertencias

- El checkpoint es "abliterated": se han suprimido los mecanismos de rechazo, por lo que puede generar contenido nocivo, sesgado o inapropiado sin filtrar. El propio autor advierte de usarlo con responsabilidad.
- La cuantizacion W4A16 puede degradar la precision en tareas sensibles (matematicas, razonamiento largo) frente al modelo original; no hay evaluaciones publicadas que cuantifiquen la perdida.
- Solo se documentan ingles y coreano como idiomas soportados; el castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos conversacionales sin datos de evaluacion publicados.
- No hay informacion sobre la longitud de contexto maxima, lo que impide planificar aplicaciones con prompts largos.
- La licencia apache-2.0 permite uso comercial, pero la procedencia del modelo base (spellbreak) y sus posibles restricciones no estan documentadas en esta ficha.
- El modelo tiene un historial de uso minimo (42 descargas, 0 likes) y fue creado el 24 de diciembre de 2026; no cuenta con validacion de la comunidad ni mantenimiento conocido.
- El soporte de despliegue se limita a vLLM upstream segun el autor; otros motores no estan verificados.

## Enlaces

- Hugging Face: https://huggingface.co/hell0ks/Muse-Glimmer-1.5-30B-uncensored-AutoRound-ko
- Modelo base: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Dataset de calibracion (chat en ingles): https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibracion (chat en coreano): https://huggingface.co/datasets/ChuGyouk/HFH4_ultrachat_200k_ko
- Dataset de calibracion (codigo): https://huggingface.co/datasets/nvidia/OpenCodeInstruct
