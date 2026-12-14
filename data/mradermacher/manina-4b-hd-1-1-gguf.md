# mradermacher/Manina-4B-HD-1.1-GGUF

## Resumen

Manina-4B-HD-1.1 es un modelo de lenguaje y visión de 4.326 millones de parámetros (aproximadamente 4,3 mil millones) especializado en GUI grounding y agentes móviles, es decir, en la localización de elementos de interfaz en capturas de pantalla y la interacción automatizada con entornos de escritorio y dispositivos móviles. El modelo original lo desarrolla manina-ai y esta ficha describe la cuantización GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y formatos derivados. La relevancia actual del modelo reside en su enfoque específico hacia tareas de computer-use y mobile-agent, un nicho en el que los modelos generalistas suelen rendir por debajo de lo necesario para automatización fiable de interfaces.

El modelo se construye sobre una base identificada en las etiquetas como qwen3.5, lo que sugiere una arquitectura transformer de la familia Qwen con capacidades multimodales (visión-lenguaje). La cuantización incluye un componente multimodal separado (mmproj) en versiones Q8_0 y f16, necesario para el procesamiento de imágenes. El repositorio GGUF ocupa 41,3 GB en total debido a la multiplicidad de cuantizaciones disponibles, desde Q2_K hasta f16.

La licencia es manina-research-1.0, una licencia de investigación propietaria que restringe el uso comercial, lo que limita su adopción en producción sin acuerdo previo con el titular de los derechos. El modelo está etiquetado únicamente para inglés y su fecha de creación (diciembre de 2026) lo sitúa como un lanzamiento reciente dentro del ecosistema de agentes visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), base Qwen3.5 según etiquetas |
| Parametros totales | 4.326.350.848 (≈4,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | manina-research-1.0 (other, uso restringido a investigación) |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas, que apuntan a una base Qwen3.5 y a un diseño vision-language con un proyector multimodal (mmproj) que se distribuye como archivo separado en las cuantizaciones GGUF. El modelo está orientado a tareas de grounding visual: dada una captura de pantalla y una instrucción en lenguaje natural, el modelo debe localizar el elemento de interfaz correspondiente (coordenadas o región) y, en el contexto de agentes móviles, planificar acciones sobre la UI. Las etiquetas incluyen screenspot-v2, un benchmark estándar de grounding de elementos en capturas de pantalla, lo que sugiere que el entrenamiento o la evaluación se apoyan en ese conjunto de datos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El paper referenciado en las etiquetas (arxiv:2612.00985) es la fuente técnica principal, pero su contenido no está incluido en la información proporcionada.

## Capacidades

- GUI grounding: localización de elementos de interfaz en capturas de pantalla a partir de instrucciones en lenguaje natural.
- Agentes móviles y computer-use: planificación y ejecución de acciones sobre interfaces de dispositivos móviles y escritorio.
- Comprensión visión-lenguaje: procesamiento conjunto de imágenes (capturas de pantalla) y texto.
- Generación de texto conversacional (etiqueta conversational).
- Razonamiento multi-paso orientado a la interacción con entornos gráficos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking / etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatización de pruebas de interfaz móvil: el modelo puede recibir una captura de pantalla de una app y localizar el botón o campo objetivo para generar acciones de test automatizadas, gracias a su entrenamiento específico en grounding (screenspot-v2).
- Agentes de computer-use en escritorio: integrado en un bucle de agente que captura la pantalla, decide la siguiente acción y la ejecuta, el modelo sirve para automatizar flujos de trabajo repetitivos en aplicaciones de escritorio.
- Asistencia a usuarios con discapacidad visual: descripción y localización de elementos de la interfaz para guiar la interacción mediante voz, aprovechando la comprensión visión-lenguaje.
- Extracción estructurada de información de capturas: identificación de campos, etiquetas y valores en pantallas de aplicaciones para poblar bases de datos o sistemas de RPA.
- Automatización de tareas en apps móviles: agentes que navegan menús, rellenan formularios o activan funciones siguiendo instrucciones en inglés, adecuado para entornos de investigación y prototipado.
- Evaluación y benchmarking de agentes visuales: como modelo de referencia para medir la calidad de grounding en pipelines de investigación, dado su enfoque específico y su disponibilidad en GGUF para experimentación local.
- Prototipado rápido en hardware de consumo: la cuantización Q4_K_M (2,9 GB) permite desplegar el modelo en portátiles con GPU modesta para validar ideas de agentes visuales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las etiquetas mencionan screenspot-v2 como benchmark de referencia, pero no se incluyen cifras de rendimiento en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para Q4_K_M (2,9 GB de pesos más overhead), unos 2,5 GB para Q3_K_M, alrededor de 5 GB para Q8_0 y unos 9 GB para f16. El proyector multimodal añade 0,5 GB (Q8_0) o 0,8 GB (f16).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4 y Q5; para Q8_0 se recomienda 8 GB o más; f16 requiere 12 GB o más. Para throughput alto en producción, GPU de datacenter como A100 o H100, aunque la licencia restringe el uso comercial.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090, e incluso en equipos con 6 GB para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF como llama-cpp-python. El modelo base en safetensors puede servirse con transformers y, potencialmente, vLLM o TGI si soportan la arquitectura Qwen3.5 multimodal (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manina-4B-HD-1.1 (esta ficha) | ≈4,3 mil millones | no disponible | GUI grounding / mobile agent | manina-research-1.0 (investigación) | GGUF y safetensors en HF |
| Modelos generalistas vision-lenguaje de tamaño similar (p. ej., Qwen2.5-VL-3B, PaliGemma) | 3-4 mil millones | variable | visión-lenguaje general | licencias abiertas o permisivas | amplia |
| Modelos especializados en grounding (p. ej., SeeClick, OS-Atlas) | variable | variable | GUI grounding | variable | variable |

No se dispone de datos de rendimiento comparativos en la información proporcionada para establecer una comparación cuantitativa fiable. La comparativa anterior es orientativa según categoría y tamaño, no según benchmarks medidos.

## Limitaciones y advertencias

- Licencia restrictiva: manina-research-1.0 limita el uso a investigación; el uso comercial requiere autorización expresa del titular.
- Idioma: el modelo está etiquetado únicamente para inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como modelo generativo, puede producir coordenadas o descripciones incorrectas de elementos de interfaz, especialmente en pantallas no vistas durante el entrenamiento.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre capturas de pantalla puede heredar sesgos de las interfaces y aplicaciones presentes en el dataset (no disponible).
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar tareas que requieran historiales largos de capturas.
- Dependencia del proyector multimodal: el uso de imágenes requiere cargar el archivo mmproj junto con los pesos; omitirlo degrada las capacidades de visión.
- Fecha y madurez: modelo reciente (diciembre de 2026) con pocas descargas (947) y sin likes, lo que sugiere escasa validación comunitaria.
- Cuantizaciones bajas (Q2_K, Q3_K_M) pueden degradar notablemente la precisión en grounding, tarea sensible a errores de coordenadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Manina-4B-HD-1.1-GGUF
- Modelo base: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Manina-4B-HD-1.1-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Manina-4B-HD-1.1-GGUF
- Paper referenciado (etiqueta): arxiv:2612.00985
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
