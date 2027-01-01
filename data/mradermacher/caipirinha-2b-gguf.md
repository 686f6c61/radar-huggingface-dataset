# mradermacher/caipirinha-2B-GGUF

## Resumen

caipirinha-2B-GGUF es la version cuantizada en formato GGUF del modelo caipirinha-2B, publicado por mradermacher a partir del modelo base marinarosa/caipirinha-2B. Se trata de un modelo de lenguaje de aproximadamente 2.516 millones de parametros orientado a un nicho muy especifico: la emulacion con estado de sesiones de shell Linux con fines de deception, es decir, su uso como motor de un honeypot SSH que simule un sistema real ante atacantes.

El modelo parte de una base MiniCPM (segun las etiquetas de la model card) y ha sido ajustado con tecnicas de RLVR (reinforcement learning con recompensas verificables), mezcla de recompensas ("rewarded soups") e interpolacion de pesos. Su relevancia radica en que ofrece un modelo pequeno, con licencia Apache 2.0 y en formatos GGUF listos para ejecutar en CPU o GPU modestas, lo que permite desplegar honeypots conversacionales de bajo coste sin depender de APIs externas.

Al estar cuantizado por mradermacher, el repositorio incluye 12 variantes GGUF (desde Q2_K de 1,1 GB hasta f16 de 5,1 GB), lo que facilita su integracion en herramientas de inferencia local como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en MiniCPM (según etiquetas de la model card) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer derivada de MiniCPM, con 2.516.756.480 parametros totales. La model card etiqueta el proceso de entrenamiento con terminos como RLVR (aprendizaje por refuerzo con recompensas verificables), "rewarded soups" e interpolacion de pesos, lo que sugiere un ajuste fino orientado a comportamiento especifico (emulacion de shell con estado) combinado con fusion de pesos de multiples checkpoints.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO clasicas. Las etiquetas indican que el modelo esta especializado en "stateful emulation" de shell Linux y en comportamiento de deception, lo que implica que el ajuste se centro en mantener coherencia de estado entre comandos y respuestas, no en capacidades generales.

## Capacidades

- Generacion de texto conversacional orientada a sesiones de shell Linux.
- Emulacion con estado (stateful emulation) de un entorno Linux simulado: mantiene coherencia entre comandos y respuestas a lo largo de la conversacion.
- Comportamiento de deception disenado para honeypots SSH: respuestas verosimiles que simulan un sistema real.
- Tareas de ciberseguridad defensiva: interaccion con atacantes, registro de comandos y mantenimiento de la ilusion de un host.
- Capacidad conversacional multi-turno (etiqueta `conversational`).
- Idiomas: unicamente ingles.
- Tool calling / function calling: no disponible en la informacion.
- Modo de razonamiento (thinking mode): no disponible en la informacion.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Honeypot SSH interactivo: desplegar el modelo como backend de un servidor SSH falso que responda a los comandos del atacante con salidas plausibles, manteniendo estado de ficheros y directorios simulados. Su tamano de ~2,5B permite ejecutarlo en hardware modesto junto al resto del honeypot.
- Investigacion en deception y seguridad defensiva: analizar como los atacantes adaptan sus tecnicas cuando interactuan con un sistema simulado, gracias a la emulacion con estado del modelo.
- Recoleccion de inteligencia sobre tacticas de ataque: registrar sesiones completas generadas por el modelo para estudiar comandos, payloads y patrones de reconocimiento.
- Simulacion de entornos Linux para formacion en seguridad: usar el modelo para generar sesiones interactivas de shell que entrenen a analistas SOC en deteccion de intrusiones.
- Pruebas de sistemas de deteccion en entornos controlados: generar trafico de shell realista que alimente pipelines de deteccion y alerta sin exponer maquinas reales.
- Despliegue en entornos aislados o air-gapped: al ser GGUF con licencia Apache 2.0 y no requerir APIs externas, puede ejecutarse en infraestructura propia de un SOC o laboratorio de seguridad.
- Evaluacion de modelos pequenos en tareas de emulacion: servir como referencia para comparar tecnicas de RLVR e interpolacion de pesos frente a modelos base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,1 GB; Q4_K_S ~1,6 GB; Q4_K_M ~1,7 GB; Q8_0 ~2,8 GB; f16 ~5,1 GB (tamanos de fichero del repo).
- Con Q4_K_M (~1,7 GB de pesos), el modelo cabe comodamente en GPUs consumer de 4 GB o mas (GTX 1650, RTX 3050, RTX 4060) y en GPUs integradas con suficiente memoria compartida, ademas de ejecucion en CPU.
- GPU recomendadas para mayor throughput: RTX 4090, L4, A10G; para entornos de servidor, A100 o H100 sobran ampliamente pero no son necesarias para un modelo de ~2,5B.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; el modelo base puede cargarse con transformers/vLLM, aunque el repo proporcionado es GGUF.
- Latencia y throughput estimados: no disponible. En CPU con Q4_K_M es esperable un rendimiento de decenas de tokens por segundo, pero no hay datos publicados que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caipirinha-2B-GGUF | 2.516.756.480 | No disponible | Honeypot SSH / emulacion de shell | Apache 2.0 | GGUF en Hugging Face |
| MiniCPM-2B (base arquitectonica) | ~2,4B | No disponible | Modelo generalista | No disponible | Hugging Face |
| Modelos honeypot basados en reglas (p. ej. Cowrie) | No aplica (no es un LLM) | No aplica | Emulacion determinista | Diversas (open source) | Repositorios publicos |

No se dispone de datos de rendimiento ni de contexto para comparar cuantitativamente con alternativas; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta entrenado para deception: su proposito es enganar a atacantes en un honeypot, por lo que sus salidas no deben usarse como fuente de verdad ni como asistente general.
- Especializacion muy estrecha: puede degradarse en tareas generales de texto, codigo o matematicas distintas de la emulacion de shell.
- Idioma: solo ingles; no hay soporte declarado de castellano u otros idiomas.
- Longitud de contexto no disponible: no se puede garantizar el mantenimiento de estado en sesiones muy largas.
- Riesgo de alucinacion en salidas de comandos: el modelo genera respuestas plausibles, no ejecuciones reales, lo que puede producir inconsistencias de estado con el tiempo.
- Sesgos: no hay informacion sobre sesgos; al estar ajustado con recompensas, puede reforzar patrones de respuesta estereotipados frente a tecnicas de ataque inusuales.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero debe revisarse el modelo base marinarosa/caipirinha-2B para confirmar compatibilidad de terminos.
- Uso etico y legal: el despliegue de honeypots y tecnicas de deception debe cumplir la legislacion aplicable en materia de interceptacion y tratamiento de datos.
- Cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/caipirinha-2B-GGUF
- Modelo base: https://huggingface.co/marinarosa/caipirinha-2B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#caipirinha-2B-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
