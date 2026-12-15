# mradermacher/GUI-Drag-3B-GGUF

## Resumen

GUI-Drag-3B-GGUF es la version cuantizada en formato GGUF del modelo osunlp/GUI-Drag-3B, un modelo multimodal de 3.397.103.616 parametros (aproximadamente 3,4 mil millones) desarrollado originalmente por el grupo OSUNLP y convertido a GGUF por mradermacher. El modelo esta orientado a tareas de interaccion con interfaces graficas de usuario (GUI), lo que incluye la localizacion de elementos en pantalla y la generacion de acciones de arrastre o clic sobre ellos.

La ficha se centra en la distribucion GGUF, que facilita la ejecucion local del modelo mediante llama.cpp y herramientas compatibles, con cuantizaciones que van desde Q2_K (1,5 GB) hasta f16 (6,9 GB), ademas de dos ficheros mmproj para el componente multimodal (vision). El modelo base esta publicado bajo licencia Apache 2.0 y soporta unicamente el idioma ingles segun los metadatos disponibles.

Su relevancia actual radica en que permite desplegar un modelo de agentes GUI de tamano reducido en hardware de consumo, algo poco habitual en el ambito de los modelos de comprension de pantalla, que suelen requerir modelos de mayor tamano o APIs externas. La cuantizacion GGUF amplia el acceso a este tipo de capacidades en entornos locales y sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de tipo vision-language; arquitectura interna no detallada en la informacion) |
| Parametros totales | 3.397.103.616 (aproximadamente 3,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 para el componente multimodal |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj separados para el proyector multimodal) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base osunlp/GUI-Drag-3B. Los metadatos indican que se trata de un modelo multimodal (vision-language) con un proyector multimodal separado, lo que se refleja en la existencia de ficheros mmproj en la distribucion GGUF. El tamano de 3.397.103.616 parametros corresponde al conjunto de pesos completos registrados en el Hub.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf), y el autor indica que no tiene previsto generar cuantizaciones ponderadas o con imatrix en el momento de la publicacion.

## Capacidades

- Comprension de interfaces graficas: el modelo esta orientado a tareas de GUI, incluyendo la localizacion de elementos y la generacion de acciones como arrastre o clic.
- Procesamiento multimodal: incluye componente de vision mediante ficheros mmproj, lo que permite introducir capturas de pantalla como entrada.
- Generacion de texto conversacional: los metadatos lo etiquetan como conversational y compatible con endpoints.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales: no se documentan modos de razonamiento extendido, audio ni otras modalidades.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede recibir una captura de pantalla y localizar el elemento sobre el que actuar, lo que permite construir agentes que ejecuten acciones de arrastre o clic en aplicaciones de escritorio. Su tamano de 3,4 mil millones de parametros lo hace viable en equipos locales.
- Pruebas automatizadas de interfaz: en pipelines de QA, el modelo puede identificar controles en capturas de pantalla para generar acciones de interaccion, reduciendo la dependencia de selectores fragiles en pruebas de UI.
- Asistentes de accesibilidad: integrado en herramientas que interpreten la pantalla y guien al usuario mediante acciones sobre elementos visibles, aprovechando la capacidad de vision y la salida estructurada de acciones.
- Automatizacion RPA ligera: en flujos donde las APIs no estan disponibles, el modelo puede operar sobre la interfaz grafica local sin enviar capturas a servicios en la nube, gracias a su despliegue en GGUF.
- Prototipado de agentes GUI en investigacion: su tamano reducido y su licencia Apache 2.0 facilitan experimentos academicos con modelos de interaccion grafica sin costes de API.
- Despliegue en entornos sin conexion: la cuantizacion Q4_K_M (2,2 GB) permite ejecutar el modelo en portatiles con GPU de consumo, util en entornos aislados donde no se permite conexion externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB (Q2_K) y 6,9 GB (f16) para los pesos; a esto hay que sumar el fichero mmproj (0,9 GB en Q8_0 o 1,4 GB en f16) y el espacio para la cache KV, que depende de la longitud de contexto no documentada.
- GPU recomendadas: no disponible en la informacion. Por tamano, el modelo es apto para GPU de consumo como RTX 3060 (12 GB), RTX 4070 o superiores con cuantizaciones Q4_K_M o Q5_K_M; en Q8_0 o f16 conviene disponer de al menos 8-10 GB de VRAM.
- Cabe en GPU de consumo: si, en la mayoria de GPU con 6 GB o mas usando cuantizaciones Q4_K_S, Q4_K_M o superiores en calidad.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, koboldcpp); los metadatos indican compatibilidad con endpoints y la libreria transformers para el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo base osunlp/GUI-Drag-3B pertenece a la categoria de modelos vision-language orientados a GUI de aproximadamente 3-4 mil millones de parametros, pero no se han facilitado metricas que permitan una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como modelo de 3,4 mil millones de parametros orientado a localizacion de elementos, puede producir coordenadas o acciones incorrectas en interfaces complejas.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar la licencia del modelo base osunlp/GUI-Drag-3B, que es la misma.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la precision en tareas de localizacion visual; se recomienda Q4_K_M o superior. Los ficheros mmproj son necesarios para el funcionamiento multimodal y deben descargarse junto con los pesos. El autor no garantiza cuantizaciones ponderadas o imatrix.
- El repositorio tiene un tamano de 32,8 GB por incluir todas las cuantizaciones; en despliegue solo se descarga el fichero deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/GUI-Drag-3B-GGUF
- Modelo base: https://huggingface.co/osunlp/GUI-Drag-3B
- Pagina de descargas del autor: https://hf.tst.eu/model#GUI-Drag-3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
