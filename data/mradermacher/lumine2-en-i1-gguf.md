# mradermacher/Lumine2-EN-i1-GGUF

## Resumen

Lumine2-EN-i1-GGUF es la version cuantizada en formato GGUF del modelo Lumine2-EN, desarrollado por LumineResearch y cuantizado por mradermacher. Se trata de un modelo multimodal de 9.197 millones de parametros orientado a la actuacion como agente en videojuegos y entornos interactivos, con capacidad de controlar teclado y raton a partir de observaciones visuales en tiempo real. La cuantizacion permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF.

El modelo base Lumine2-EN esta disenado especificamente para tareas de agente generalista: interpretar el estado visual de una interfaz o juego y emitir acciones discretas de teclado y raton. Soporta los idiomas ingles y chino, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de investigacion. Esta version i1 incorpora cuantizaciones con imatrix, que mejoran la calidad respecto a las cuantizaciones estaticas equivalentes.

La relevancia actual de esta ficha reside en que ofrece una via practica para desplegar un agente multimodal de ~9B en GPUs de consumo, algo poco habitual en modelos de agente visual. Al estar disponible en multiples niveles de cuantizacion (desde Q2_K hasta Q6_K), permite ajustar el equilibrio entre calidad, velocidad y VRAM en funcion del escenario de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con soporte de vision y control de teclado/raton) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (i1): Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; estaticas en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. El modelo base Lumine2-EN se presenta como un modelo multimodal de 9.197 millones de parametros con etiquetas que indican soporte de vision, control de teclado y raton, y operacion en tiempo real. La libreria declarada es transformers, lo que sugiere una implementacion compatible con el ecosistema Hugging Face.

El dataset de entrenamiento referenciado es LumineResearch/Lumine2-data, aunque no se especifica su composicion, numero de tokens ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si la arquitectura es un transformer denso convencional o alguna variante hibrida. La cuantizacion i1 de mradermacher emplea ficheros imatrix para preservar la calidad en niveles bajos de bits, lo que indica que el autor considero relevante mantener la fidelidad de las activaciones durante la cuantizacion.

## Capacidades

- Actuacion como agente en videojuegos: interpreta el estado visual del juego y emite acciones de teclado y raton.
- Agente generalista multimodal: combina entrada visual con razonamiento para decidir la siguiente accion.
- Control de teclado y raton: genera eventos de entrada discretos y continuos orientados a la interaccion con interfaces.
- Operacion en tiempo real: el modelo esta etiquetado como apto para escenarios de baja latencia.
- Soporte multilingue limitado a ingles y chino.
- Capacidad conversacional (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

No se documentan en la informacion disponible capacidades de tool calling, function calling, modo thinking explicito ni soporte de audio.

## Casos de uso

- Agentes de juego automatizados: el modelo puede controlar personajes en videojuegos 2D y 3D interpretando el frame actual y emitiendo las pulsaciones de teclado y movimientos de raton necesarios, gracias a su entrenamiento especifico en control de entrada.
- Testing automatizado de interfaces graficas: se puede emplear para recorrer flujos de UI en aplicaciones de escritorio, detectando elementos visuales y generando clics y entradas de teclado de forma autonoma.
- Investigacion en agentes visuales: sirve como base para experimentos de aprendizaje por refuerzo o imitacion en entornos simulados, al ofrecer un agente multimodal preentrenado de ~9B con licencia permisiva.
- Automatizacion de tareas repetitivas en escritorio: el modelo puede encadenar acciones sobre aplicaciones legacy que no exponen API, usando vision y control de entrada como unica interfaz.
- Demos interactivas y prototipos: al caber en GPUs de consumo en cuantizaciones Q4, permite montar demostraciones locales de agentes que juegan o navegan sin depender de infraestructura cloud.
- Evaluacion comparativa de agentes: su licencia Apache 2.0 y su formato GGUF facilitan reproducir experimentos y comparar con otros agentes visuales en entornos controlados.
- Asistencia a usuarios en entornos graficos: puede guiar a un usuario paso a paso resaltando o ejecutando acciones sobre una interfaz, combinando comprension visual y generacion de eventos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~4,1 GB (i1-Q2_K) y ~7,7 GB (i1-Q6_K) solo para los pesos; hay que sumar el consumo del proyector multimodal (mmproj) y del contexto KV.
- Cuantizaciones recomendadas: i1-Q4_K_M (~5,9 GB) como equilibrio calidad/velocidad; i1-Q5_K_M (~6,8 GB) si hay margen de VRAM; i1-Q6_K (~7,7 GB) para maxima fidelidad.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 en todas las cuantizaciones; en GPUs de 8 GB conviene usar Q3 o Q4 con contexto moderado.
- GPU profesionales: A100, H100 y L40S pueden ejecutar la version sin cuantizar o las cuantizaciones mas altas con contextos largos y mayor throughput.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; los ficheros mmproj necesarios para vision estan en el repositorio estatico (Lumine2-EN-GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo orientado a tiempo real, se espera que las cuantizaciones Q4 ofrezcan latencias aptas para interaccion, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros agentes visuales en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos de juego e interaccion, puede heredar sesgos de los entornos y datasets utilizados.
- Riesgo de alucinacion: como modelo generativo multimodal, puede producir acciones o interpretaciones erroneas del estado visual, especialmente en entornos no vistos durante el entrenamiento.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta especificada, lo que impide planificar tareas de larga duracion con garantias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento (Lumine2-data) por si imponen restricciones adicionales.
- Caveat de produccion: al ser una cuantizacion, puede haber una degradacion de calidad respecto al modelo original, especialmente en cuantizaciones por debajo de Q4; se recomienda validar en el entorno objetivo antes de desplegar.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lumine2-EN-i1-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Lumine2-EN-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Pagina de conveniencia del cuantizador: https://hf.tst.eu/model#Lumine2-EN-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
