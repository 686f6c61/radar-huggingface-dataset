# mradermacher/EryriLabs-Draig-Fach-0.6B-GGUF

## Resumen

EryriLabs-Draig-Fach-0.6B es un modelo de lenguaje conversacional de pequeno tamano (596 millones de parametros) desarrollado por EryriLabs y orientado al idioma gales (cymraeg), con soporte secundario de ingles. Su nombre ("Draig" = dragon en gales, "Fach" = pequeno) refleja su proposito: ofrecer un modelo ligero y desplegable en entornos de borde (edge-ai) que cubra las necesidades de generacion de texto y conversacion en gales, un idioma con muy poca representacion en los modelos fundacionales actuales.

Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que convierte los pesos originales del modelo base EryriLabs/EryriLabs-Draig-Fach-0.6B a una bateria de cuantizaciones (desde Q2_K hasta f16) para su uso con llama.cpp y herramientas compatibles. El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado con el benchmark CymraegBench, lo que indica una evaluacion especifica para el idioma gales.

Su relevancia actual radica en la combinacion de tres factores: un tamano muy reducido que permite inferencia en CPU o GPU de gama baja, una licencia permisiva para uso comercial y una especializacion linguistica en gales que los modelos multilingues generalistas de este tamano suelen cubrir de forma deficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 596.049.920 (aproximadamente 0,6 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | gales (cy) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Los metadatos indican que el modelo base es EryriLabs/EryriLabs-Draig-Fach-0.6B, con 596 millones de parametros, y que la version aqui documentada es una conversion a GGUF realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, con tensor de salida cuantizado).

Las cuantizaciones publicadas cubren un rango amplio de precision, desde Q2_K (0,4 GB) hasta f16 (1,3 GB). La model card de la cuantizacion senala que no se han publicado cuantizaciones ponderadas o con imatrix en el momento de la generacion de la ficha, y recomienda Q4_K_S y Q4_K_M como opciones rapidas y equilibradas. No se documentan innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto conversacional en gales e ingles, segun las etiquetas del modelo (conversational, cymraeg, welsh).
- Orientado a despliegue en entornos de borde (edge-ai) por su tamano reducido.
- Evaluado con CymraegBench, un benchmark especifico para el idioma gales.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento o etiquetas think: no disponible en la informacion.

## Casos de uso

- Asistentes conversacionales en gales para aplicaciones moviles o web: el modelo puede gestionar dialogos en cymraeg con un consumo de memoria inferior a 1 GB en cuantizacion Q4, lo que permite integrarlo en dispositivos con recursos limitados y ofrecer atencion en un idioma poco cubierto por modelos generalistas.
- Traduccion y asistencia linguistica gales-ingles: con soporte para ambos idiomas, puede emplearse en herramientas de apoyo a la redaccion o correccion en gales, aunque la calidad concreta no esta documentada.
- Educacion y aprendizaje del gales: un modelo ligero y desplegable localmente puede servir como tutor conversacional en escuelas o plataformas educativas galesas sin depender de servicios en la nube.
- Procesamiento de texto en entornos sin conexion: al caber en CPU y en GPU de gama baja, es adecuado para aplicaciones de campo o sistemas embebidos que necesiten generacion de texto en gales sin acceso a internet.
- Prototipado rapido de aplicaciones NLP en gales: investigadores y desarrolladores pueden usar las cuantizaciones GGUF con llama.cpp u Ollama para experimentar con generacion de texto en gales a bajo coste.
- Clasificacion y resumen de documentos en gales: el modelo puede utilizarse como base para tareas de resumen o extraccion de informacion en corpus galeses, siempre que se valide su calidad en la tarea concreta.
- Integracion en pipelines de CI/CD para pruebas de regresion linguistica: su bajo coste de inferencia permite ejecutar evaluaciones automatizadas de calidad en gales dentro de flujos de integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo esta etiquetado con CymraegBench, pero no se incluyen puntuaciones numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K) y 0,7 GB (Q8_0) para los pesos; con overhead de contexto, el consumo real sera ligeramente superior. La version f16 ocupa 1,3 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en placas integradas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion; por el tamano (0,6 B), se espera una generacion muy rapida en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos pequenos de la misma categoria, aunque sin datos de calidad:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EryriLabs-Draig-Fach-0.6B (GGUF) | 0,6 B | no disponible | cy, en | Apache 2.0 | GGUF |
| Qwen2.5-0.5B | 0,5 B | no disponible en esta ficha | multilingue | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | 0,36 B | no disponible en esta ficha | en (principalmente) | Apache 2.0 | safetensors, GGUF |

La comparativa de rendimiento real no esta disponible; la principal diferencia de Draig-Fach es su especializacion en gales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; al estar entrenado principalmente para gales e ingles, su cobertura de otros idiomas sera limitada.
- Riesgo de alucinacion: inherente a los modelos de 0,6 B parametros; la capacidad de razonamiento y el conocimiento factual seran limitados en comparacion con modelos mayores.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a gales e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad; se recomienda Q4_K_M o superior. No hay cuantizaciones ponderadas/imatrix disponibles segun la model card. La ausencia de benchmarks publicados obliga a validar el modelo en la tarea concreta antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EryriLabs-Draig-Fach-0.6B-GGUF
- Modelo base: https://huggingface.co/EryriLabs/EryriLabs-Draig-Fach-0.6B
- Lista de descargas y vision general: https://hf.tst.eu/model#EryriLabs-Draig-Fach-0.6B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
