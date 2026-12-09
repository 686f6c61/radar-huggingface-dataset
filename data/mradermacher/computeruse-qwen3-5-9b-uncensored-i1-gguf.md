# mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF es la versión cuantizada en formato GGUF del modelo ComputerUse-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six y cuantizado por mradermacher. Se trata de un modelo multimodal de aproximadamente 8.950 millones de parámetros (8,95 B) orientado específicamente a tareas de computer use y GUI grounding, es decir, la capacidad de interpretar capturas de pantalla y generar acciones sobre interfaces gráficas. Deriva de la familia Qwen3.5, según indican los tags del repositorio.

El modelo incorpora varias técnicas de modificación sobre la base: abliteration y "spectral-heretic" para eliminar los rechazos del modelo original (de ahí la etiqueta "uncensored"), y se asocia a los tags nsp-moe y geocoord-loss, que sugieren innovaciones en el entrenamiento para coordinación espacial en pantalla. El repositorio i1-GGUF contiene únicamente pesos cuantizados con imatrix, con un rango de cuantizaciones que va desde IQ1_S (3,0 GB) hasta Q6_K, lo que lo hace desplegable en hardware de consumo.

Es relevante porque combina un tamaño moderado (9 B) con capacidades multimodales y de agente GUI, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial e integración en pipelines de automatización de escritorio. El repositorio acumula más de 6.500 descargas, lo que indica un interés práctico en la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5); tags nsp-moe y geocoord-loss |
| Parámetros totales | 8.953.803.264 (8,95 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix); safetensors en el modelo base |
| Tamaño del repositorio | 112,0 GB |
| Modelo base | master-is-six/ComputerUse-Qwen3.5-9B-Uncensored |
| Librería | transformers |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su pertenencia a la familia Qwen3.5 y su naturaleza multimodal (visión-lenguaje). Los tags del repositorio incluyen nsp-moe, que podría indicar una variante de mezcla de expertos, y geocoord-loss, que apunta a una función de pérdida especializada en la predicción de coordenadas espaciales sobre pantalla, coherente con las tareas de GUI grounding (screenspot-v2). También se mencionan los tags cli-anything y computer-use, que sugieren entrenamiento específico para interacción con terminales y entornos de escritorio.

El modelo base fue sometido a un proceso de "abliteration" y "spectral-heretic" para eliminar comportamientos de rechazo, dando lugar a la variante Uncensored. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La cuantización i1-GGUF fue realizada por mradermacher usando ficheros imatrix para preservar la calidad en cuantizaciones bajas.

## Capacidades

- Generación de texto y razonamiento general, heredados de la base Qwen3.5.
- Comprensión de imágenes y capturas de pantalla (modelo multimodal con visión).
- GUI grounding: localización de elementos de interfaz y predicción de coordenadas en pantalla (tag screenspot-v2, geocoord-loss).
- Computer use: generación de acciones sobre entornos de escritorio y aplicaciones.
- Interacción con línea de comandos (tag cli-anything).
- Soporte multilingüe limitado a inglés y chino.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base rechazaría.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible.

## Casos de uso

- Automatización de escritorio (RPA con IA): el modelo puede interpretar capturas de pantalla y generar clics o entradas de teclado sobre coordenadas concretas, sustituyendo scripts frágiles por un agente visual.
- Testing de interfaces gráficas: dado que predice coordenadas de elementos (GUI grounding), puede usarse para validar que los componentes de una UI están donde deben y son accionables.
- Agentes de navegación web: combinado con un navegador headless, puede localizar botones y campos de formulario en capturas para completar tareas multi-paso.
- Asistentes de soporte técnico guiado: el modelo puede describir y ejecutar pasos en la pantalla del usuario, útil en herramientas de soporte remoto.
- Automatización de terminales y CLI: gracias al tag cli-anything, puede emplearse para generar y ejecutar comandos en entornos de línea de comandos a partir de instrucciones en lenguaje natural.
- Despliegue en hardware de consumo: con cuantizaciones de 4-6 GB (Q4_K_M, Q5_K_S), puede ejecutarse en portátiles con GPU modesta para prototipado de agentes de computer use sin infraestructura cloud.
- Investigación en seguridad y robustez: al ser una variante uncensored, sirve para estudiar comportamientos del modelo sin filtros en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): IQ1_S ~3,0 GB; IQ2_M ~3,8 GB; IQ3_M ~4,6 GB; IQ4_XS ~5,4 GB; Q4_K_M ~5,8 GB; Q5_K_S ~6,4 GB; Q6_K no disponible en el fragmento, pero superior a 6,4 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones medias y altas; A100/H100 solo necesarias para el modelo sin cuantizar o para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, desde cuantizaciones IQ1/IQ2 en GPUs de 4-6 GB hasta Q5/Q6 en GPUs de 8-12 GB. Los ficheros mmproj (para la parte de visión) están en el repositorio estático, no en el i1.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa (requerirían el modelo base en safetensors).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored (i1-GGUF) | 8,95 B | no disponible | Texto + visión (GUI) | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B base (referencia) | ~9 B | no disponible | Texto | Apache 2.0 | HF |
| Alternativas de computer use (p. ej. modelos GUI especializados) | no disponible | no disponible | Visión + GUI | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el castellano no está declarado como soportado, por lo que el rendimiento en español puede degradarse.
- Al ser una variante "uncensored"/abliterated, puede generar contenido que el modelo original rechazaría; requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de 9 B, especialmente en tareas de razonamiento complejo o coordenadas ambiguas.
- No se han publicado benchmarks que permitan validar su calidad frente a alternativas; la evaluación debe hacerse por cuenta propia.
- La longitud de contexto no está documentada, lo que dificulta planificar tareas con historiales largos de pantalla.
- La parte de visión requiere ficheros mmproj del repositorio estático; el i1-GGUF no los incluye.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets de entrenamiento antes de uso comercial.
- El repositorio tiene 112 GB por la multitud de cuantizaciones; descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
