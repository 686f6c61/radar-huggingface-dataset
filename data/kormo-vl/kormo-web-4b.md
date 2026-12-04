# KORMo-VL/KORMo-Web-4B

## Resumen

KORMo-Web-4B es un agente web multimodal de 4B (5.174.964.736 parámetros reales en safetensors) desarrollado por KORMo-VL, un fine-tune del modelo base Qwen/Qwen3.5-4B. Su función es ejecutar tareas reales en navegador a partir únicamente de capturas de pantalla: recibe una petición en coreano o inglés y planifica, hace clic, escribe y navega entre sitios y pestañas hasta completar la tarea. No necesita DOM ni árbol de accesibilidad; actúa sobre lo que ve en pantalla, como una persona, y verifica el resultado de cada acción en la siguiente captura.

El modelo se apoya en un preentrenamiento a gran escala de comprensión web (más de 10 millones de muestras atómicas en coreano e inglés) que le enseña qué es cada elemento de interfaz, dónde está y qué hace, y en más de 100.000 trayectorias de interacción bilingües que convierten esa comprensión en acciones multi-paso. En la evaluación live-web de 612 tareas reales (300 en inglés, 312 en coreano) alcanza un 42,3% de éxito en ambos idiomas en Online-Mind2Web, frente al 20,0% en inglés y 13,5% en coreano del Qwen3.5-4B base.

Es relevante ahora porque la automatización de navegador con agentes de pesos abiertos está pasando de prototipo a herramienta utilizable, y este modelo publica pesos, datos de preentrenamiento web, trayectorias de interacción y benchmarks bajo licencia Apache-2.0, además de un arnés de navegador de referencia y una extensión de Chrome. La combinación de contexto multimodal, razonamiento previo a cada acción y soporte bilingüe coreano-inglés lo sitúa como una opción práctica para investigación reproducible en agentes web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), fine-tune de Qwen/Qwen3.5-4B |
| Parametros totales | 5.174.964.736 (aprox. 5,17B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (variante `KORMo-Web-4B-mlx-4bit`) y bf16 (pesos completos); soporte de cuantización adicional no disponible |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); variante MLX para Apple silicon |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de entrada imagen-texto, y se especializa mediante un pipeline de dos fases descrito en la model card. La primera fase es un preentrenamiento de comprensión web con más de 10 millones de muestras atómicas en coreano e inglés, orientado a que el modelo identifique elementos de interfaz por texto, localización, apariencia, disposición, función y estado. La segunda fase utiliza más de 100.000 trayectorias de interacción de navegador bilingües para aprender a traducir esa comprensión en acciones multi-paso reales.

La innovación principal es el enfoque screenshot-only: el modelo no consume DOM ni árbol de accesibilidad, sino que razona sobre la imagen de la pantalla y comprueba el efecto de cada acción en la captura siguiente. Antes de cada acción genera un paso breve de razonamiento, lo que hace su comportamiento inspeccionable y depurable. El autor publica además el arnés de navegador de referencia, el esquema de herramientas y los ajustes exactos de inferencia. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de acciones de navegador a partir de capturas de pantalla: clics, escritura, scroll y navegación entre sitios y pestañas.
- Razonamiento previo a la acción: cada paso incluye un breve razonamiento que permite auditar y depurar el comportamiento del agente.
- Flujos multi-sitio y multi-pestaña: puede buscar en un sitio, verificar en otro y escribir el resultado en un tercero, gestionando las pestañas de forma autónoma.
- Comprensión de interfaz a nivel atómico: identifica qué es cada elemento, dónde está y qué función cumple.
- Soporte bilingüe coreano-inglés, tanto en peticiones cortas como en instrucciones largas y conversacionales.
- Verificación del resultado de cada acción mediante la captura de pantalla posterior.
- Integración con un arnés de navegador de referencia y una extensión de Chrome con panel lateral.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de visión general (más allá de GUI), audio o modo thinking extendido: no disponible.

## Casos de uso

- Automatización de tareas de navegador en producción: el agente recibe una instrucción en lenguaje natural y ejecuta la secuencia de clics y escritura sobre la interfaz real, sin necesidad de selectores DOM ni mantenimiento de scripts de scraping frágiles.
- Asistencia a usuarios en coreano: al ser uno de los dos idiomas nativos, permite desplegar asistentes que operan portales y servicios coreanos donde los agentes entrenados solo en inglés rinden mucho peor (13,5% del base frente al 42,3% del modelo).
- Investigación reproducible en agentes web: el autor publica pesos, datos de preentrenamiento, trayectorias y benchmarks, lo que permite reproducir experimentos y comparar metodologías con una base común.
- Pruebas de regresión de aplicaciones web: el agente puede recorrer flujos de usuario definidos (registro, compra, búsqueda) y verificar visualmente el resultado, útil en pipelines de QA.
- Extracción de información multi-sitio: buscar un dato en un portal, contrastarlo en otro y consolidarlo en una hoja o formulario, aprovechando la gestión autónoma de pestañas.
- Despliegue local en equipos de desarrollo: con la variante 4-bit MLX (2,8 GB de pesos, unos 3,8 GB en uso) puede ejecutarse en un Mac de 16 GB o más, lo que facilita prototipado sin infraestructura GPU dedicada.
- Automatización de back-office con formularios web: rellenar solicitudes, consultar estados y descargar documentos en sistemas internos accesibles solo por navegador.

## Benchmarks y rendimiento

Evaluación live-web sobre 612 tareas reales (300 en inglés, 312 en coreano), cada una con su propio prompt y formato de acción, puntuadas por el mismo juez LLM. Tasa de éxito en porcentaje; el denominador es siempre el total de tareas, por lo que las ejecuciones fallidas o vacías cuentan como fallo.

| Modelo | Tamaño | Online-Mind2Web EN | Online-Mind2Web KO |
|---|---:|---:|---:|
| Qwen3.5-4B (base, sin fine-tuning) | 4B | 20,0 | 13,5 |
| Fara-1.5-4B | 4B | 20,7 | 7,7 |
| UI-TARS-1.5-7B | 7B | 22,3 | 20,2 |
| OpenWebRL-4B | 4B | 32,7 | 15,4 |
| KORMo-Web-4B | 4B | 42,3 | 42,3 |
| KORMo-Web-9B | 9B | 51,0 | 48,1 |

El modelo supera al Qwen3.5-4B base en +22,3 puntos en inglés y +28,8 en coreano, y al mejor agente abierto comparable de la tabla por +9,6 puntos en inglés y +22,1 en coreano. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante 4-bit MLX ocupa 2,8 GB de pesos y unos 3,8 GB en uso; la versión bf16 ocupa 9,6 GB de pesos y unos 9,5 GB en uso. La caché KV añade aproximadamente 1 GB por cada 30.000 tokens en episodios largos.
- Memoria recomendada en Mac: 16 GB o más para la variante 4-bit; 24 GB o más para bf16; 48 GB o más para KORMo-Web-9B (32 GB es ajustado).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el autor menciona servir el modelo en Mac o en una GPU NVIDIA.
- Cabe en GPU de consumo: sí, la variante 4-bit (unos 3,8 GB en uso) es compatible con GPUs consumer con suficiente memoria; no se detallan modelos concretos.
- Opciones de despliegue: `vllm-mlx` 0.6.0 o superior en Apple silicon; servidor compatible con transformers; extensión de Chrome con arnés de referencia para ejecutar tareas. Soporte explícito de vLLM, llama.cpp, Ollama o TGI no confirmado en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Online-Mind2Web EN | Online-Mind2Web KO | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| KORMo-Web-4B | 4B | no disponible | 42,3 | 42,3 | Apache-2.0 | Pesos abiertos en Hugging Face |
| OpenWebRL-4B | 4B | no disponible | 32,7 | 15,4 | no disponible | Pesos abiertos |
| UI-TARS-1.5-7B | 7B | no disponible | 22,3 | 20,2 | no disponible | Pesos abiertos |
| Fara-1.5-4B | 4B | no disponible | 20,7 | 7,7 | no disponible | Pesos abiertos |

KORMo-Web-4B iguala o supera a alternativas de mayor tamaño en la evaluación live-web, con la ventaja adicional de un rendimiento equilibrado entre inglés y coreano y una licencia Apache-2.0 permisiva. La comparación de contexto no puede completarse porque los datos de longitud de contexto no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo coreano e inglés de forma nativa; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será inferior.
- Dependencia de la captura de pantalla: sin DOM ni árbol de accesibilidad, la precisión depende de la calidad y resolución de la imagen; interfaces muy densas o con texto pequeño pueden degradar el rendimiento.
- Riesgo de alucinación de acciones: como todo agente que razona sobre imágenes, puede interpretar mal un elemento o dar por completada una tarea que no lo está; la verificación en la captura siguiente mitiga pero no elimina el problema.
- Tasa de éxito del 42,3%: aunque líder en su categoría, implica que más de la mitad de las tareas de la evaluación live-web no se completan, por lo que no es adecuado para flujos críticos sin supervisión humana.
- Contexto: la longitud de contexto no está publicada; los episodios largos incrementan la caché KV (aproximadamente 1 GB por 30.000 tokens) y pueden agotar la memoria en equipos ajustados.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en dominios no evaluados; conviene revisar los términos de los sitios web automatizados y las políticas de uso aceptable de los servicios de destino.
- Datos de entrenamiento: la composición exacta del dataset y la posible presencia de sesgos en los datos web coreanos e ingleses no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KORMo-VL/KORMo-Web-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Extensión de Chrome (repositorio): https://github.com/MLP-Lab/KORMo-Web-Extension
- Vídeo de demostración: https://huggingface.co/KORMo-VL/KORMo-Web-4B/resolve/main/assets/gui_final_demo_masked.mp4
- Guía de instalación en vídeo: https://huggingface.co/KORMo-VL/KORMo-Web-4B/resolve/main/assets/setup_guide.mp4
- Paper, blog o demo adicionales: no disponible
