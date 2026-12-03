# mradermacher/Lumine2-i1-GGUF

## Resumen

Lumine2 es un modelo multimodal de 9.197 millones de parametros (aproximadamente 9,2 mil millones) disenado especificamente como agente generalista para entornos interactivos en tiempo real. Desarrollado por LumineResearch, el modelo esta orientado a tareas de control de videojuegos mediante teclado y raton, combinando percepcion visual con generacion de acciones en un bucle de decision de baja latencia. La version aqui descrita es la cuantizacion GGUF con imatrix realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo.

El modelo se distribuye bajo licencia Apache 2.0 y soporta ingles y chino. Su relevancia actual radica en la creciente demanda de agentes capaces de operar en entornos graficos dinamicos, donde los LLM tradicionales de texto no bastan: se requiere procesar frames de video, mantener estado de la partida y emitir comandos de teclado y raton de forma coherente. Lumine2 aborda este problema con un transformer multimodal entrenado sobre el dataset Lumine2-data.

La cuantizacion i1-GGUF emplea calibracion con imatrix para preservar la calidad en precisiones bajas, ofreciendo un rango de cuantizaciones desde Q2_K (4,1 GB) hasta Q6_K (7,7 GB), lo que facilita el despliegue en GPUs de consumo y estaciones de trabajo sin necesidad de hardware de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) para agentes; detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien disponibles cuantizaciones estaticas en el repo Lumine2-GGUF |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

Lumine2 es un transformer multimodal que integra un codificador visual con un modelo de lenguaje para procesar observaciones del entorno (frames de pantalla) y emitir acciones de teclado y raton. Los detalles especificos sobre el numero de capas, dimensiones ocultas, mecanismo de atencion o estrategia de fusion multimodal no estan disponibles en la informacion proporcionada. El modelo base LumineResearch/Lumine2 contiene 9.197.093.888 parametros en safetensors.

El entrenamiento se realizo sobre el dataset LumineResearch/Lumine2-data, orientado a interacciones de agente en videojuegos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del cuantizador no incluye detalles sobre innovaciones arquitectonicas como decodificacion especulativa o atencion lineal. La cuantizacion i1 utiliza calibracion imatrix, que estima la importancia de cada peso a partir de datos de calibracion para minimizar la perdida de calidad en precisiones bajas.

## Capacidades

- Percepcion visual multimodal: procesa imagenes o frames de pantalla para interpretar el estado del entorno.
- Control de teclado y raton: genera secuencias de acciones de entrada para agentes en videojuegos.
- Agente generalista en tiempo real: disenado para bucles de decision de baja latencia en entornos interactivos.
- Razonamiento multi-paso: capacidad de planificar acciones secuenciales dentro de una partida o tarea.
- Soporte bilingue: ingles y chino.
- Conversacional: etiquetado como modelo conversacional en Hugging Face.
- Compatibilidad con endpoints: marcado como endpoints_compatible, lo que sugiere integracion con infraestructuras de inferencia estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Agentes de juego automatizados: Lumine2 puede controlar personajes en videojuegos mediante teclado y raton, procesando frames de pantalla en tiempo real para decidir la siguiente accion. Es adecuado por su entrenamiento especifico en entornos de juego y su naturaleza multimodal.
- Testing automatizado de videojuegos: integrado en pipelines de QA, el modelo puede jugar niveles de forma autonoma para detectar bugs, bloqueos o comportamientos anomalos, reduciendo la necesidad de testers humanos en fases de regresion.
- Investigacion en agentes generalistas: sirve como base para estudiar la transferencia entre tareas visuales y control motor, gracias a su arquitectura multimodal y su licencia permisiva.
- Demos interactivas y prototipos: con cuantizaciones Q4_K_M de 5,9 GB, puede desplegarse en una RTX 4090 o similar para demostraciones en vivo de agentes que juegan en tiempo real.
- Entrenamiento por imitacion y generacion de datos: el modelo puede generar trayectorias de acciones sobre grabaciones de partidas, utiles para crear datasets de aprendizaje por refuerzo o imitacion.
- Asistencia a jugadores: en un escenario de copiloto, el modelo observa la pantalla y sugiere acciones o rutas, aprovechando su capacidad de interpretar el estado visual y generar comandos concretos.
- Automatizacion de tareas GUI: aunque entrenado en juegos, su combinacion de vision y control de raton/teclado puede adaptarse a automatizacion de interfaces graficas en escritorio, con la debida validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto ni mmproj):
  - Q2_K: aproximadamente 4,1 GB
  - IQ3_S: aproximadamente 4,6 GB
  - Q4_K_M: aproximadamente 5,9 GB
  - Q5_K_M: aproximadamente 6,8 GB
  - Q6_K: aproximadamente 7,7 GB
- Los archivos mmproj (proyeccion multimodal) se encuentran en el repositorio estatico Lumine2-GGUF y anaden VRAM adicional no cuantificada en la informacion disponible.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 4090 24 GB para cuantizaciones Q4 a Q6 con margen para contexto y mmproj.
  - Workstation/datacenter: A100 40/80 GB, H100 80 GB para precisiones mayores o lotes grandes.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6-8 GB (ajustado) hasta Q6_K en GPUs de 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers. Para servidores, vLLM o TGI requeririan los pesos originales en safetensors, no la version GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un modelo orientado a tiempo real, se espera que el autor haya optimizado el bucle de inferencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2 (este) | 9,2 B | No disponible | Agente multimodal para juegos (teclado/raton) | Apache 2.0 | GGUF (i1 y estatico) + safetensors |
| Modelos VLM generalistas de ~7-9 B (p. ej. familia Qwen2-VL, LLaVA) | 7-9 B | 32k-128k tipicamente | Vision-lenguaje general | Apache 2.0 / MIT en varios | Multiples formatos |
| Agentes GUI especializados (p. ej. familias tipo CogAgent) | 18 B aprox. | No disponible | Automatizacion de GUI | Variable | Pesos originales |

Nota: no se dispone de datos de benchmarks de Lumine2 que permitan una comparacion cuantitativa con estas alternativas; la comparativa es estructural. Los modelos VLM generalistas no estan especializados en control de teclado y raton en tiempo real, mientras que Lumine2 si esta disenado para ese bucle de accion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse en un dataset de juegos, puede heredar sesgos de las grabaciones o entornos utilizados.
- Riesgo de alucinacion: como todo modelo generativo, puede emitir acciones incoherentes o interpretar erroneamente el estado visual, especialmente en cuantizaciones muy bajas (Q2_K, IQ2).
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado. La longitud de contexto no se especifica, lo que dificulta planificar tareas de largo horizonte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener terminos adicionales no reflejados en la model card del cuantizador; conviene revisar el repositorio original.
- Caveat de produccion: las cuantizaciones i1 con imatrix requieren verificar la calidad en la tarea concreta; las etiquetas de recomendacion del autor (por ejemplo, "IQ3_XXS probably better") son orientativas.
- Dependencia del mmproj: al ser un modelo de vision, el archivo de proyeccion multimodal debe obtenerse del repositorio estatico; sin el, la capacidad visual no funciona.
- Entorno de entrenamiento acotado: su especializacion en juegos puede limitar la generalizacion a otras tareas de agente sin ajuste fino adicional.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/mradermacher/Lumine2-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Lumine2-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Dataset de entrenamiento: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Lumine2-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
