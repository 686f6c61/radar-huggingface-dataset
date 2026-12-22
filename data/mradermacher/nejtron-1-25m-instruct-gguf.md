# mradermacher/Nejtron-1-25M-Instruct-GGUF

## Resumen

Nejtron-1-25M-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Nejtron-1-25M-Instruct, desarrollado originalmente por Jadro-ML y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje extremadamente pequeno, con 24.648.192 parametros de pesos completos, disenado para tareas de chat e instruccion en ingles. Su nombre y las etiquetas de la model card lo vinculan con el dataset TinyStories, lo que sugiere un entrenamiento orientado a generar texto sencillo y coherente en contextos muy acotados.

La relevancia de este modelo radica en su tamano minimo: con menos de 25 millones de parametros, puede ejecutarse en practicamente cualquier dispositivo, incluidos moviles, Raspberry Pi o CPUs sin GPU. El repositorio GGUF ocupa apenas 0,2 GB e incluye 12 variantes de cuantizacion que van desde Q2_K hasta f16, todas por debajo de 0,1 GB. Esto lo convierte en una opcion interesante para experimentacion educativa, pruebas de concepto de pipelines de inferencia local y despliegues en entornos con recursos extremadamente limitados.

El modelo esta publicado bajo licencia Apache 2.0 y solo soporta ingles. Al ser una cuantizacion estatica del modelo base, no anade capacidades nuevas respecto al original; su valor esta en facilitar la ejecucion con llama.cpp y herramientas compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como llama en los tags) |
| Parametros totales | 24.648.192 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas del modelo base en transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los tags de la model card incluyen "llama", lo que sugiere una arquitectura basada en transformer con atencion causal, pero no se especifican numero de capas, dimensiones de atencion, cabezas ni funcion de activacion. Tampoco se documenta la longitud de contexto soportada.

Respecto al entrenamiento, la presencia de la etiqueta "tinystories" indica que el modelo se entreno o ajusto con el dataset TinyStories, un corpus de historias cortas y simples generadas para investigar el aprendizaje de lenguaje en modelos pequenos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada (SFT). El sufijo "Instruct" sugiere que se realizo algun tipo de ajuste por instrucciones, pero no hay detalles publicados en la informacion proporcionada.

Esta version concreta es una cuantizacion estatica generada por mradermacher mediante herramientas de conversion a GGUF. La model card indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles, orientada a respuestas conversacionales sencillas.
- Modo chat/instruct: el modelo esta etiquetado como "chat" e "instruct", por lo que acepta prompts con formato conversacional.
- Generacion de historias cortas y texto simple, coherente con su entrenamiento sobre TinyStories.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- No se documenta capacidad multimodal (vision, audio).
- Capacidad multilingue limitada al ingles segun los metadatos del Hub.

## Casos de uso

- Experimentacion educativa con modelos de lenguaje: por su tamano minimo (menos de 25M de parametros) y su licencia Apache 2.0, es adecuado para que estudiantes comprendan el ciclo completo de cuantizacion, carga y ejecucion de un LLM en local sin necesidad de hardware especializado.
- Pruebas de concepto de pipelines GGUF: sirve para validar integraciones con llama.cpp, Ollama u otras herramientas compatibles antes de migrar a modelos mayores, reduciendo tiempos de descarga y pruebas.
- Inferencia en dispositivos embebidos: con cuantizaciones de 0,1 GB, puede ejecutarse en Raspberry Pi, moviles o CPUs sin GPU para tareas de generacion de texto muy acotadas y no criticas.
- Generacion de historias cortas simples: dado su entrenamiento sobre TinyStories, puede producir microrelatos o textos infantiles en ingles para demos y prototipos.
- Benchmarking de cuantizaciones: el repositorio ofrece 12 variantes (Q2_K a f16), lo que permite comparar calidad frente a tamano en un modelo pequeno y controlado, util para investigar el impacto de la cuantizacion.
- Educacion en seguridad y evaluacion de modelos: al ser un modelo pequeno y abierto, es util para ensenar tecnicas de evaluacion de sesgos, alucinacion y calidad de respuestas sin costes elevados.
- Prototipado de chatbots de juguete: para validar interfaces conversacionales o flujos de chat en entornos de desarrollo antes de conectar un modelo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en todas las cuantizaciones; en la practica, el modelo cabe en memoria RAM de cualquier dispositivo moderno.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU. Cualquier GPU consumer (incluso integradas) es mas que suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU, incluida GTX 1050, RTX 3050 o inferiores, y tambien en CPUs y dispositivos embebidos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La model card menciona que es compatible con endpoints (tag "endpoints_compatible") y con la libreria transformers para el modelo base.
- Latencia y throughput estimados: no disponibles. Dado el tamano minimo, se espera una latencia muy baja en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nejtron-1-25M-Instruct-GGUF | 24,6M | no disponible | Apache 2.0 | GGUF | Cuantizacion estatica de un modelo TinyStories en ingles |
| Modelos TinyStories tipicos (p. ej. variantes de 1M-33M) | 1M-33M | variable | variable | safetensors/GGUF | Entrenados sobre TinyStories; orientados a investigacion |
| Modelos instruct pequenos (p. ej. SmolLM-135M) | 135M | 2K-8K | Apache 2.0 | safetensors/GGUF | Mayor tamano y capacidades generales, pero mas exigentes en recursos |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. La comparativa se basa en caracteristicas publicas de categoria y no en mediciones directas.

## Limitaciones y advertencias

- Tamano extremadamente reducido: con 24,6M de parametros, la calidad de generacion sera muy limitada; no es adecuado para tareas de produccion que requieran razonamiento complejo, codigo o conocimiento factual.
- Entrenamiento sobre TinyStories: el modelo probablemente genera textos muy simples y puede degradarse rapidamente fuera de ese dominio.
- Solo ingles: no soporta castellano ni otros idiomas.
- Riesgo de alucinacion: alto en cualquier tarea fuera de su distribucion de entrenamiento; no debe usarse como fuente de informacion factual.
- Sesgos: no se documentan evaluaciones de sesgo; los modelos entrenados con datasets sinteticos o limitados pueden reproducir patrones estereotipados.
- Contexto desconocido: no se especifica la longitud de contexto, lo que dificulta planificar conversaciones multi-turno largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no documentadas aqui.
- Cuantizaciones estaticas: la model card indica que no hay cuantizaciones ponderadas/imatrix; las variantes Q2_K y Q3 pueden degradar notablemente la calidad.
- Caveat de produccion: no hay benchmarks publicados ni evaluaciones de robustez; no se recomienda su uso en sistemas criticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nejtron-1-25M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Pagina de resumen del modelo (mradermacher): https://hf.tst.eu/model#Nejtron-1-25M-Instruct-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora (nethype GmbH): https://www.nethype.de/
