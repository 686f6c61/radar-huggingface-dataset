# mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF es una cuantizacion GGUF con imatrix del modelo multimodal ComputerUse-Qwen3.5-9B-Uncensored, desarrollado originalmente por el usuario master-is-six y cuantizado por mradermacher. Se trata de un modelo de vision-lenguaje (VLM) de aproximadamente 8.950 millones de parametros, construido sobre una base de la familia Qwen3.5 y especializado en tareas de computer use y GUI grounding, es decir, la capacidad de interpretar capturas de pantalla e interactuar con interfaces graficas mediante coordenadas y acciones.

El modelo ha sido sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) que da lugar a un comportamiento "uncensored" o de rechazo cero, con un modo dual de respuesta. Esta orientado a escenarios donde se requiere que el modelo no decline peticiones por motivos de seguridad, lo que lo hace relevante para investigacion sobre alineacion, red teaming y automatizacion de escritorio sin restricciones conversacionales.

La ficha se centra en la version cuantizada publicada por mradermacher, que ofrece un amplio abanico de cuantizaciones (desde IQ1_S de 3,0 GB hasta Q6_K) generadas con weighted/imatrix, pensadas para ejecucion local en hardware de consumo mediante llama.cpp y ecosistemas compatibles. El modelo base declara licencia Apache 2.0 y soporte de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5; detalles exactos no disponibles |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, entre otras |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal de vision-lenguaje de la familia Qwen3.5, con 8,95 mil millones de parametros. El modelo base ha sido post-entrenado (post-trained) y especializado en computer use y GUI grounding, con mencion explicita al dataset ScreenSpot-v2 en las etiquetas del repositorio, lo que sugiere entrenamiento o evaluacion en tareas de localizacion de elementos de interfaz a partir de capturas de pantalla.

El proceso de abliteration aplicado por el autor original elimina las direcciones de activacion asociadas al rechazo, dando como resultado un modelo "zero-refusal" con un modo dual de respuesta sin censura. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las cuantizaciones de esta ficha se generaron con weighted/imatrix, un metodo que calibra la cuantizacion usando estadisticas de activacion para preservar mejor la calidad en tasas de bits bajas.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y capturas de pantalla (modelo de vision-lenguaje).
- GUI grounding: localizacion de elementos de interfaz y generacion de coordenadas para interaccion.
- Computer use: interpretacion de pantallas para automatizacion de tareas de escritorio.
- Comportamiento uncensored con modo dual de respuesta y rechazo cero (abliterated).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado explicitamente.
- Capacidades multilingues limitadas a ingles y chino segun la model card.

## Casos de uso

- Automatizacion de escritorio (RPA): el modelo puede interpretar capturas de pantalla y devolver coordenadas de elementos para que un agente ejecute clics y escritura, sustituyendo scripts fragiles por comprension visual de la interfaz.
- Testing de interfaces graficas: dado su entrenamiento en GUI grounding y ScreenSpot-v2, puede usarse para validar que elementos de una UI son localizables y accesibles en pruebas automatizadas.
- Investigacion sobre alineacion y seguridad: su naturaleza abliterated y zero-refusal lo hace util para estudiar comportamientos sin rechazo y para red teaming controlado en entornos aislados.
- Asistentes de accesibilidad: interpretacion de pantallas para describir o guiar la interaccion de usuarios con dificultades motoras o visuales.
- Extraccion de informacion de capturas: lectura de datos estructurados en imagenes de aplicaciones o dashboards para su volcado a sistemas.
- Despliegue local en hardware de consumo: las cuantizaciones IQ2 a Q4 permiten ejecutar el modelo en equipos con GPU de gama media o incluso CPU, util para prototipado offline sin dependencia de la nube.
- Agentes de navegacion web: comprension de paginas renderizadas para decidir acciones de navegacion, siempre que se valide el soporte de tool calling en la practica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 3,0-4,0 GB para IQ1/IQ2, 4,1-5,1 GB para IQ3/Q3, 5,4-5,9 GB para IQ4/Q4, 6,4 GB o mas para Q5, y en torno a 7-8 GB para Q6_K (el tamano del fichero es una cota inferior; sumar overhead de contexto y del proyector visual).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 para cuantizaciones altas; A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6-8 GB o mas usando cuantizaciones IQ3/IQ4; las IQ1/IQ2 permiten incluso GPUs de 4 GB con perdida de calidad.
- Opciones de despliegue: llama.cpp y sus frontends (Ollama, LM Studio, KoboldCpp); los ficheros mmproj para la parte visual estan en el repositorio estatico enlazado en la model card. Para vLLM o TGI seria preferible partir del modelo base en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored (esta ficha, GGUF i1) | 8,95 B | no disponible | VLM + computer use, uncensored | Apache 2.0 | GGUF en HF |
| ComputerUse-Qwen3.5-9B-Uncensored (base, safetensors) | 8,95 B | no disponible | VLM + computer use, uncensored | Apache 2.0 | safetensors en HF |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 B (MoE, ~3 B activos) | no disponible | Texto abliterated | no disponible | GGUF en HF |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y zero-refusal: no aplica filtros de seguridad convencionales, por lo que puede generar contenido sensible; requiere supervision y uso en entornos controlados.
- Riesgo de alucinacion en la localizacion de elementos de interfaz: las coordenadas generadas pueden ser incorrectas, especialmente en cuantizaciones bajas (IQ1/IQ2), lo que puede provocar acciones erroneas en automatizacion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada; no debe asumirse una ventana larga para tareas de agente con historial extenso.
- Las cuantizaciones de 1-2 bits degradan notablemente la calidad; para produccion se recomienda IQ4_XS o superior.
- La parte visual requiere el fichero mmproj del repositorio estatico; sin el, el modelo funciona solo como texto.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base y del proceso de abliteration antes de uso comercial.
- No hay evidencia publicada de soporte de tool calling ni de evaluacion en benchmarks estandar; validar antes de integrar en pipelines.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- Perfil de mradermacher en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub de mradermacher: https://github.com/mradermacher
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
