# mradermacher/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B es un modelo vision-language de 8.950 millones de parametros disenado especificamente como agente de interfaz grafica (GUI agent), orientado a la automatizacion de interacciones en entornos moviles, principalmente Android. Desarrollado originalmente por Microsoft, el modelo combina comprension visual de capturas de pantalla con generacion de acciones estructuradas (toques, deslizamientos, entradas de texto), lo que permite controlar aplicaciones de forma autonoma a partir de instrucciones en lenguaje natural.

Esta ficha cubre la version cuantizada en formato GGUF publicada por mradermacher, que facilita la ejecucion local del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio incluye 13 variantes de cuantizacion estatica (desde Q2_K hasta f16) mas dos ficheros mmproj para el codificador visual, con tamanos que van de 4,0 GB a 18,0 GB.

La relevancia actual del modelo radica en su enfoque especializado: frente a modelos generalistas, Sico-GUI-9B esta optimizado para la tarea concreta de computer-use y mobile-agent, un nicho en crecimiento para pipelines de automatizacion de pruebas, accesibilidad y agentes autonomos. La licencia MIT del modelo base facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (detalles completos no disponibles; modelo base microsoft/Sico-GUI-9B) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (incluye mmproj para el componente multimodal) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Sico-GUI-9B, un vision-language model de aproximadamente 9.000 millones de parametros orientado a tareas de agente GUI. La informacion disponible no detalla la arquitectura interna (tipo de vision encoder, mecanismo de atencion, etc.), el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se especifica si se aplicaron fases de RLHF, DPO o fine-tuning supervisado especifico para acciones GUI.

La version aqui descrita es una cuantizacion estatica realizada por mradermacher mediante conversion a formato GGUF (convert_type: hf, quantize_version 2, output_tensor_quantised 1). Se ofrecen tanto cuantizaciones estaticas como, en un repositorio separado (i1-GGUF), cuantizaciones ponderadas con imatrix. El componente visual se distribuye por separado como fichero mmproj, lo que permite cargar el codificador de imagen junto al modelo de lenguaje en llama.cpp.

## Capacidades

- Comprension visual de capturas de pantalla de interfaces moviles (Android) y generacion de acciones sobre ellas.
- Generacion de acciones estructuradas de GUI: toques, deslizamientos, pulsaciones y entradas de texto.
- Ejecucion de tareas de computer-use a partir de instrucciones en lenguaje natural.
- Razonamiento multi-paso orientado a la resolucion de tareas de agente.
- Capacidad multimodal vision-lenguaje (requiere cargar el fichero mmproj correspondiente).
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Idioma: ingles.

## Casos de uso

- Automatizacion de pruebas de UI en Android: el modelo puede interpretar capturas de pantalla de la aplicacion bajo prueba y generar secuencias de acciones para recorrer flujos de usuario, reduciendo la escritura manual de scripts de test.
- Agentes de accesibilidad: asistencia a usuarios con dificultades motoras traduciendo instrucciones verbales o textuales en acciones concretas sobre la pantalla del dispositivo.
- Automatizacion de tareas repetitivas en movil: ejecucion de flujos como rellenar formularios, navegar menus o configurar ajustes a partir de una descripcion en lenguaje natural.
- Asistente de soporte remoto: guiar o ejecutar pasos de resolucion de incidencias sobre la interfaz del usuario, interpretando el estado visual de la pantalla en cada paso.
- Investigacion en agentes GUI: banco de pruebas para experimentar con politicas de accion, planificacion multi-paso y evaluacion de agentes de computer-use en local con cuantizaciones ligeras (Q4_K_M, ~5,8 GB).
- Prototipado en hardware de consumo: gracias a las cuantizaciones GGUF, es posible desplegar el agente en estaciones de trabajo con GPU consumer para iterar sobre prompts y flujos antes de pasar a produccion.
- Extraccion de informacion de pantallas: interpretar el contenido visual de una app para generar resumenes o transcripciones estructuradas de lo mostrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y mmproj):
  - Q2_K (~4,0 GB) + mmproj Q8_0 (~0,7 GB): en torno a 6-7 GB.
  - Q4_K_M (~5,8 GB) + mmproj Q8_0 (~0,7 GB): en torno a 8-9 GB.
  - Q6_K (~7,5 GB) + mmproj f16 (~1,0 GB): en torno a 10-11 GB.
  - Q8_0 (~9,6 GB) + mmproj f16 (~1,0 GB): en torno a 12-13 GB.
  - f16 (~18,0 GB) + mmproj f16 (~1,0 GB): en torno a 20-21 GB.
- GPU recomendadas: para cuantizaciones Q4/Q5, GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super); para Q6/Q8, RTX 4080/4090 o superiores; para f16, A100 40 GB, H100 o RTX 4090 con offload parcial.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q5_K_M con GPUs de 8-16 GB; Q6_K y Q8_0 requieren 12 GB o mas.
- Opciones de despliegue: llama.cpp (con soporte mmproj para multimodal), Ollama, LM Studio, y servidores compatibles con GGUF. El tag endpoints_compatible sugiere integracion con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Cualitativamente, Sico-GUI-9B se posiciona en la categoria de modelos vision-language especializados en GUI agents, un nicho con pocos modelos publicos de este tamano y con licencia permisiva (MIT).

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Sico-GUI-9B (esta ficha) | 8,95 B | no disponible | MIT | GUI agent / mobile-agent |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo entrenado y evaluado principalmente para interfaces Android; su rendimiento en otros sistemas (iOS, escritorio, web) no esta documentado.
- Idioma limitado al ingles; no se garantiza comportamiento correcto con instrucciones en castellano u otros idiomas.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de acciones: puede proponer toques o entradas sobre elementos inexistentes o mal identificados.
- No se han publicado datos de sesgos; al ser un modelo de Microsoft con licencia MIT, se desconoce la composicion exacta del dataset y los sesgos asociados.
- La licencia MIT permite uso comercial, pero debe verificarse la licencia del modelo base (microsoft/Sico-GUI-9B) y de cualquier componente de terceros incluido en el pipeline.
- La cuantizacion introduce perdida de calidad respecto al modelo original; las variantes Q2_K y Q3_K_S pueden degradar notablemente la precision en tareas de agente.
- Requiere cargar el fichero mmproj junto al modelo de lenguaje para conservar la capacidad multimodal; sin el, el modelo no procesa imagenes.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de tareas de agente con historiales largos.
- Fecha de creacion del repositorio (2026-12-05) posterior a la fecha de esta ficha; verificar disponibilidad y estado del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Sico-GUI-9B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Sico-GUI-9B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
