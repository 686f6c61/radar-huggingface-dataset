# markjiang1/ChronoEmbryo-Oganesson

## Resumen

ChronoEmbryo-Oganesson es un conjunto de modelos de vision por computador desarrollado por el usuario markjiang1, orientado a la clasificacion y el analisis de grabaciones time-lapse de embriones en microscopia. El modelo convierte secuencias de imagenes de embriones en lineas temporales de desarrollo, predicciones de estados futuros y reconstrucciones de planos focales intermedios. Cubre 16 etapas de desarrollo embrionario, desde tPB2 hasta tHB, y se distribuye como un paquete de varios componentes (Iridium, Platinum, Neon, Xenon y Carbon) con recetas y adaptadores especializados.

La relevancia del modelo reside en su aplicacion a la embriologia asistida y la investigacion reproductiva: permite automatizar la anotacion de etapas de desarrollo, predecir la evolucion futura de un embrion a partir de observaciones parciales y reconstruir planos focales no medidos, lo que reduce la necesidad de adquisiciones opticas adicionales. El repositorio ocupa 13,6 GB y esta implementado en PyTorch, con pipeline de image-classification y licencia no disponible.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (al tratarse de un modelo de vision, no aplica en el sentido de LLM) ni los detalles completos de la arquitectura interna mas alla de lo descrito en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para clasificacion de imagenes y reconstruccion; componentes Iridium, Platinum, Neon, Xenon y Carbon) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision; procesa secuencias de frames, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (libreria pytorch; repo de 13,6 GB) |

## Arquitectura y entrenamiento

La model card describe un sistema compuesto por varios modulos especializados. Iridium y Platinum anotan grabaciones completas de embriones y producen lineas temporales de desarrollo; sus adaptadores Focus trabajan a partir de un unico plano central medido. Neon y Xenon realizan previsiones a partir de frames observados. Carbon reconstruye los planos focales intermedios entre vistas focales registradas. El modelo cubre 16 etapas de desarrollo (tPB2 a tHB) y se entrena sobre grabaciones de microscopia time-lapse.

Los datos de entrenamiento incluyen 649 grabaciones elegibles para el ajuste con todos los datos, y los adaptadores Focus se ajustan sobre 12.980 adquisiciones opticas emparejadas por adaptador a traves de 649 grabaciones. La evaluacion se realiza sobre el benchmark held-out de Nantes (89 grabaciones de 73 grupos de portaobjetos) y sobre cinco folds de desarrollo con portaobjetos retenidos (560 grabaciones, 6.155 transiciones anotadas). No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo).

## Capacidades

- Clasificacion de imagenes de embriones en 16 etapas de desarrollo (tPB2 a tHB).
- Generacion de lineas temporales de desarrollo a partir de grabaciones time-lapse.
- Anotacion de eventos de desarrollo con precision temporal (86,0% receta Iridium, 86,9% receta Platinum en el benchmark held-out).
- Prevision de estados futuros a partir de frames observados (componente Xenon).
- Reconstruccion de planos focales intermedios entre vistas medidas (componente Carbon).
- Trabajo a partir de un unico plano central medido mediante adaptadores Focus (Iridium Focus, Platinum Focus).
- Procesamiento de secuencias de imagenes de microscopia con multiples frames.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de texto o audio.

## Casos de uso

- Anotacion automatizada de etapas de desarrollo embrionario: el modelo clasifica frames de grabaciones time-lapse en una de las 16 etapas, lo que permite sustituir la anotacion manual en laboratorios de embriologia y reducir el tiempo de analisis.
- Monitorizacion de ciclos de desarrollo en clinicas de reproduccion asistida: a partir de una grabacion time-lapse, el modelo genera una linea temporal con las transiciones de etapa, util para documentar la evolucion de cada embrion.
- Prediccion de la evolucion futura de un embrion: el componente Xenon utiliza los ultimos frames observados para estimar estados futuros, lo que puede apoyar decisiones de seleccion embrionaria.
- Reconstruccion de planos focales no medidos: Carbon predice las vistas intermedias entre planos focales registrados (MAE normalizado 0,00968 frente a 0,01586 de la interpolacion lineal), lo que reduce la necesidad de adquisiciones opticas adicionales y el tiempo de microscopia.
- Investigacion en biologia del desarrollo: el modelo permite procesar grandes volumenes de grabaciones (649 grabaciones elegibles) de forma automatizada para estudios poblacionales de timing de desarrollo.
- Control de calidad en pipelines de microscopia: la comparacion entre planos medidos y reconstruidos por Carbon puede usarse para detectar desviaciones en la adquisicion optica.
- Generacion de material divulgativo o docente: los renders de etapas de segmentacion (dos, tres, cuatro, cinco, seis y ocho celulas) permiten ilustrar el desarrollo embrionario a partir de reconstrucciones tridimensionales.

## Benchmarks y rendimiento

| Receta / componente | Metrica | Resultado | Referencia |
|---|---|---:|---|
| Iridium | Precision de timing de eventos (95% CI) | 86,0% (83,0–89,0) | Benchmark held-out Nantes |
| Platinum | Precision de timing de eventos (95% CI) | 86,9% (83,8–89,8) | Benchmark held-out Nantes |
| Iridium | Precision de frame (95% CI) | 82,9% (79,9–85,6) | Benchmark held-out Nantes |
| Platinum | Precision de frame (95% CI) | 83,5% (80,4–86,3) | Benchmark held-out Nantes |
| Iridium Focus | Timing dentro de tolerancia | 85,15% (+0,89 puntos; 95% CI 0,45–1,32) | 84,26% plano central repetido; 5 folds, 560 grabaciones |
| Xenon | NLL futuro group-held-out | 1,2704 (diferencia −0,0876; 95% CI −0,0936 a −0,0818) | 1,3581 modelos opticos calibrados; 163.853 ventanas |
| Xenon | NLL futuro ensemble desplegado | 1,2390 | 1.357 ventanas de validacion reutilizadas |
| Carbon | MAE de imagen normalizado | 0,00968 (39,0% menor) | 0,01586 interpolacion lineal; 4.032 imagenes de plano retenidas |
| Carbon | PSNR de imagen | 35,51 dB | 30,71 dB interpolacion lineal |
| Carbon | MAE de transferencia congelada | 0,02791 | 0,04100 interpolacion lineal; 833 puntos temporales |
| Carbon | PSNR de transferencia congelada | 25,27 dB | 22,39 dB interpolacion lineal |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 13,6 GB, lo que da una referencia del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (la libreria es PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo de vision).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (clasificacion de embriones en time-lapse de microscopia) en la informacion proporcionada. La model card no incluye comparaciones con otros modelos publicos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChronoEmbryo-Oganesson | no disponible | no aplica (vision) | 86,0–86,9% timing; 82,9–83,5% frame | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no se puede confirmar si se permite el uso comercial; es necesario contactar con el autor antes de un despliegue en produccion.
- El modelo solo soporta ingles segun los metadatos, aunque al ser un modelo de vision el idioma tiene relevancia limitada.
- Los resultados de benchmarks se basan en el benchmark held-out de Nantes y en folds con portaobjetos retenidos; el rendimiento en otras adquisiciones o equipos de microscopia no esta garantizado (la evaluacion de transferencia congelada de Carbon muestra una caida de rendimiento respecto a la evaluacion interna).
- No se documentan sesgos conocidos, pero al tratarse de datos de embriones de una unica procedencia (Nantes) puede existir sesgo de dominio ante otras poblaciones o protocolos de adquisicion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea de etapas o de reconstrucciones inexactas en planos focales.
- No se dispone de informacion sobre parametros, arquitectura interna detallada ni requisitos de hardware, lo que dificulta la planificacion de despliegues.
- El modelo tiene 0 likes y 121 descargas, lo que sugiere una validacion externa limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/markjiang1/ChronoEmbryo-Oganesson
- Benchmark table: results/benchmark.csv (referenciado en la model card)
- Reported Source Estimates: results/selected_results.json (referenciado en la model card)
- Evaluation and demo provenance: results/provenance.json (referenciado en la model card)
- Demo de planos focales Carbon: carbon/README.md (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
