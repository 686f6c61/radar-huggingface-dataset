# mradermacher/GUI-Drag-7B-GGUF

## Resumen

GUI-Drag-7B-GGUF es la version cuantizada en formato GGUF del modelo GUI-Drag-7B, desarrollado originalmente por el laboratorio OSUNLP (Ohio State University NLP) y cuantizado por mradermacher. El modelo base es un modelo de vision-lenguaje de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) construido sobre la arquitectura Qwen2.5-VL, disenado especificamente para tareas de "GUI grounding" y "text dragging": localizar elementos de interfaz grafica a partir de instrucciones en lenguaje natural y arrastrar texto entre regiones de una pantalla.

El modelo resuelve un problema concreto en el ambito de los agentes de interfaz grafica: dado un texto o instruccion, identificar las coordenadas o regiones de la pantalla donde debe realizarse una accion de arrastre (drag-and-drop). Es relevante porque los agentes GUI necesitan capacidades de grounding preciso para automatizar flujos de trabajo en escritorio y navegador, y las versiones GGUF permiten ejecutar estos modelos en hardware de consumo mediante llama.cpp y herramientas compatibles.

Esta ficha describe la distribucion cuantizada de mradermacher, que ofrece 13 variantes GGUF (desde Q2_K de 3,1 GB hasta f16 de 15,3 GB) mas dos ficheros mmproj para el componente multimodal. La licencia es Apache 2.0 y el idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen2.5-VL (transformer multimodal) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; componente multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj separados para el proyector multimodal) |

## Arquitectura y entrenamiento

El modelo base osunlp/GUI-Drag-7B se construye sobre Qwen2.5-VL, un transformer multimodal de vision-lenguaje. La arquitectura combina un codificador visual con un modelo de lenguaje para procesar capturas de pantalla junto con instrucciones textuales, produciendo como salida coordenadas o regiones para operaciones de arrastre de texto sobre interfaces graficas. Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La distribucion de mradermacher es una cuantizacion estatica del modelo base, generada con el pipeline de conversion de Hugging Face a GGUF. Incluye ficheros mmproj separados (Q8_0 de 1,0 GB y f16 de 1,5 GB) que contienen el proyector multimodal necesario para el procesamiento de imagenes. El autor indica que las cuantizaciones con imatrix (weighted) no estaban disponibles en el momento de la publicacion.

## Capacidades

- GUI grounding: localizacion de elementos de interfaz a partir de instrucciones en lenguaje natural.
- Text dragging: identificacion de regiones de origen y destino para operaciones de arrastre de texto en pantalla.
- Procesamiento de vision-lenguaje: entrada de imagenes (capturas de pantalla) junto con texto.
- Generacion de texto conversacional (etiqueta conversational en metadatos).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades de razonamiento multi-paso para tareas de agente GUI: no disponible de forma explicita en la informacion.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Automatizacion de escritorio: el modelo puede recibir una captura de pantalla y una instruccion como "arrastra el archivo X a la carpeta Y", devolviendo las coordenadas de origen y destino para que un agente RPA ejecute la accion. Su especializacion en text dragging lo hace adecuado para este tipo de tareas frente a modelos generalistas.
- Agentes de navegador: integrado en un pipeline de automatizacion web, el modelo localiza campos de texto y zonas de arrastre en paginas renderizadas, permitiendo rellenar formularios o reorganizar elementos mediante drag-and-drop.
- Pruebas de interfaz automatizadas: en pipelines de QA, el modelo puede generar las coordenadas necesarias para simular interacciones de arrastre sobre elementos de UI, reduciendo la dependencia de selectores fragiles.
- Asistentes de accesibilidad: un asistente que traduce instrucciones verbales o escritas en acciones concretas de arrastre sobre la pantalla, apoyandose en la capacidad de grounding visual del modelo.
- Entrenamiento de agentes GUI: como componente de un bucle de refuerzo o de generacion de datos sinteticos, el modelo puede anotar trayectorias de arrastre sobre capturas para entrenar politicas de agente.
- Despliegue en hardware de consumo: gracias a las cuantizaciones GGUF (Q4_K_M de 4,8 GB), el modelo puede ejecutarse en portatiles con GPU consumer para prototipos de agentes GUI sin infraestructura en la nube.
- Procesamiento por lotes de capturas: analisis offline de conjuntos de capturas de pantalla para extraer regiones de arrastre o validar anotaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje): aproximadamente 3,1 GB con Q2_K, 4,6-4,8 GB con Q4_K_S/Q4_K_M, 6,4 GB con Q6_K, 8,2 GB con Q8_0 y 15,3 GB con f16. A esto hay que sumar el fichero mmproj (1,0-1,5 GB) y el coste de procesar la imagen de entrada.
- VRAM total recomendada: alrededor de 6-8 GB para Q4_K_M con mmproj-Q8_0 y margen para el contexto y la imagen; 10-12 GB para Q8_0; 18-20 GB para f16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 para f16 o despliegues de alto throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para cuantizaciones Q4_K_M y superiores; Q2_K/Q3_K pueden caber en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF y ficheros mmproj (llava.cpp, llama-cpp-python). El modelo base tambien puede servirse con transformers/vLLM en su formato original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| GUI-Drag-7B-GGUF (este) | 7,6B | no disponible | GUI grounding y text dragging | Apache 2.0 | Si |
| osunlp/GUI-Drag-7B (base) | 7,6B | no disponible | GUI grounding y text dragging | Apache 2.0 | No (formato original) |
| Qwen2.5-VL-7B | 7B | no disponible | Vision-lenguaje general | Apache 2.0 | Si (distribuciones de terceros) |
| GUI grounding generalistas (p. ej. modelos tipo SeeClick/UGround) | variable | no disponible | GUI grounding | variable | parcial |

La comparativa se limita a los datos disponibles; no se dispone de cifras de rendimiento para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializacion estrecha: esta disenado para GUI grounding y text dragging; su uso como modelo conversacional general o para otras tareas de vision-lenguaje puede degradarse frente a modelos generalistas.
- Riesgo de alucinacion: como modelo de vision-lenguaje, puede devolver coordenadas o regiones incorrectas sobre capturas ambiguas o interfaces no vistas durante el entrenamiento.
- Longitud de contexto no disponible: no se puede garantizar el manejo de capturas de alta resolucion o conversaciones largas sin validacion previa.
- Cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la precision del grounding; el autor recomienda Q4_K_S/Q4_K_M como equilibrio rapido y de calidad.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la model card del modelo base osunlp/GUI-Drag-7B para condiciones adicionales.
- Los ficheros mmproj son obligatorios para el procesamiento de imagenes; omitirlos deshabilita la parte multimodal.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real debe validarse en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/GUI-Drag-7B-GGUF
- Modelo base: https://huggingface.co/osunlp/GUI-Drag-7B
- Pagina de descarga y vision general de cuantizaciones: https://hf.tst.eu/model#GUI-Drag-7B-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
