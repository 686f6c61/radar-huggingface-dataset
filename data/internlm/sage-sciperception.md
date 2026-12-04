# internlm/Sage-SciPerception

## Resumen

Sage-SciPerception (书生·元征) es una coleccion de proyectores cientificos desarrollada por InternLM que conecta representaciones de datos cientificos con el espacio de entrada de modelos de lenguaje. No es un modelo generativo autonomo, sino un conjunto de modulos que transforman estructuras cristalinas, espectros, secuencias biologicas y biosenales en tokens comprensibles para un LLM, permitiendo analisis en lenguaje natural y respuestas cientificas estructuradas.

El repositorio acompana al informe tecnico Sage S2.1 Flash y se organiza por modalidad, tarea y version del modelo de lenguaje asociado. Cada checkpoint incluye en su `config.json` el modelo de lenguaje compatible y la representacion de entrada esperada. Las tareas cubiertas incluyen prediccion de propiedades de materiales, etiquetado de secuencias biomoleculares, identificacion de estructura molecular a partir de espectros y clasificacion de senales fisiologicas.

El proyecto se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y un tamano de repositorio de aproximadamente 0,2 GB, lo que refleja que los proyectores son modulos ligeros acoplados a un LLM externo. La documentacion indica que se iran anadiendo modalidades, tareas y versiones de modelos compatibles de forma continua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyectores multimodales acoplados a un LLM (no se especifica la arquitectura interna del proyector) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `config.json` por checkpoint) |

## Arquitectura y entrenamiento

Sage-SciPerception se compone de proyectores entrenados que mapean representaciones cientificas al espacio de entrada de un modelo de lenguaje. Cada proyector esta asociado a una modalidad concreta (estructura cristalina en formato CIF, espectros IR/Raman/UV-Vis, secuencias de proteinas, senales ECG) y a una tarea especifica. El diseno modular permite sustituir o ampliar proyectores sin reentrenar el LLM subyacente, y los checkpoints publicados estan vinculados a la version glm-5.3-flash del modelo de lenguaje segun las rutas del repositorio.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Se enlaza un dataset de entrenamiento (`internlm/Sage-SciPerception-Training`) y un informe tecnico (arXiv:2611.21072), pero la informacion proporcionada no incluye esos detalles. No se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades

- Percepcion de estructuras cristalinas: prediccion de energia de formacion a partir de geometrias atomicas en formato CIF.
- Identificacion de estructura molecular a partir de espectros combinados (IR, Raman, UV-Vis).
- Etiquetado de sitios de interfaz proteina-proteina a nivel de residuo.
- Clasificacion de biosenales, incluyendo senales ECG.
- Analisis de secuencias biologicas y anotaciones a nivel de residuo.
- Salidas en lenguaje natural y respuestas cientificas estructuradas a traves del LLM acoplado.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Prediccion de propiedades de materiales: dado un archivo CIF de una estructura cristalina, el proyector la mapea al espacio del LLM para estimar energia de formacion, util en cribado de candidatos en descubrimiento de materiales.
- Identificacion de moleculas por espectroscopia: a partir de espectros IR, Raman y UV-Vis combinados, el sistema sugiere estructuras moleculares, aplicable en laboratorios de quimica analitica.
- Anotacion de interfaces proteina-proteina: el proyector de secuencias permite localizar residuos implicados en interfaces, util en biologia estructural y diseno de farmacos.
- Clasificacion de ECG: integracion de senales fisiologicas en un flujo con LLM para clasificar patrones electrocardiograficos y generar informes en lenguaje natural.
- Asistencia en investigacion documental cientifica: combinar la percepcion de datos experimentales con la capacidad conversacional del LLM para explicar resultados a investigadores.
- Prototipado de interfaces cientifico-LLM: usar los proyectores publicados como base para experimentar con nuevas modalidades o tareas antes de entrenar proyectores propios.

## Benchmarks y rendimiento

| Tarea / benchmark | Metrica | Resultado |
|---|---|---|
| JARVIS-DFT (energia de formacion) | MAD/MAE | 15,03 |
| MPBind (sitios de interfaz PPI) | F1 por proteina (%) | 61,12 |
| QM9S (identificacion de estructura molecular) | Acc@1 (%) | 49,75 |
| SciTS PHU01 (clasificacion ECG) | Macro-F1 (%) | 71,53 |
| GUE splice | no disponible (entrada truncada) | no disponible |

No se proporcionan comparaciones con modelos alternativos en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa aproximadamente 0,2 GB, por lo que los pesos de los proyectores son ligeros y caben holgadamente en cualquier GPU consumer.
- El requisito dominante es el modelo de lenguaje acoplado (glm-5.3-flash), cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU recomendadas: no disponible de forma especifica; depende del LLM asociado.
- Cabe en GPU consumer: los proyectores si; el LLM depende de su tamano y cuantizacion, no especificados.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Sage-SciPerception es un conjunto de proyectores cientificos, una categoria poco comun, y la model card no incluye comparaciones con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sage-SciPerception | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un LLM compatible (glm-5.3-flash segun los checkpoints publicados) para funcionar.
- Cobertura limitada a ingles y chino; no se documenta soporte de castellano.
- Solo se publican proyectores para un subconjunto de modalidades y tareas; el resto esta pendiente.
- Riesgo de alucinacion heredado del LLM acoplado en las respuestas en lenguaje natural.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de los benchmarks listados.
- Los resultados de benchmarks son especificos de cada tarea y no deben extrapolarse a dominios no evaluados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del LLM subyacente, que puede tener su propia licencia.
- No se detallan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-SciPerception
- Documentacion: https://internlm.github.io/Sage-SciPerception/
- Dataset de entrenamiento: https://huggingface.co/datasets/internlm/Sage-SciPerception-Training
- GitHub: https://github.com/InternLM/Sage-SciPerception
- Informe tecnico (arXiv): https://huggingface.co/papers/2611.21072
- Pagina del proyecto Sage-S2.1-Flash: https://internlm.github.io/Sage-S2.1-Flash/
- README en chino: https://huggingface.co/internlm/Sage-SciPerception/blob/main/README_zh.md
