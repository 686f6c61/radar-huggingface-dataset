# mradermacher/UI-UG-7B-GGUF

## Resumen

UI-UG-7B es un modelo multimodal de lenguaje (MLLM) de 7.615.616.512 parámetros (~7,6 B) orientado a tareas de interfaz de usuario (UI), desarrollado por el equipo afx-team. La versión analizada aquí es una cuantización en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas derivadas. El modelo está etiquetado con el identificador arXiv 2509.24361, que apunta a la publicación técnica asociada.

La relevancia de esta ficha radica en que ofrece un punto de entrada práctico a un MLLM especializado en UI con licencia Apache 2.0, disponible en un amplio abanico de cuantizaciones (desde Q2_K de 3,1 GB hasta f16 de 15,3 GB) y con soporte multimodal mediante ficheros mmproj. El modelo trabaja únicamente en inglés según los metadatos del Hub, y la información pública disponible sobre su arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLLM (modelo multimodal de lenguaje); arquitectura interna no disponible |
| Parámetros totales | 7.615.616.512 (~7,6 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en transformers |
| Tamaño del repositorio | 70,4 GB |
| Modelo base | afx-team/UI-UG-7B |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base afx-team/UI-UG-7B. Los metadatos indican que se trata de un MLLM (modelo multimodal de lenguaje) especializado en UI, con 7.615.616.512 parámetros y publicado bajo licencia Apache 2.0. El identificador arXiv 2509.24361 sugiere la existencia de un artículo técnico asociado, pero su contenido no está incluido en la información proporcionada.

Respecto al entrenamiento, no se dispone de datos sobre el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La versión GGUF distribuida por mradermacher es una cuantización estática del modelo base, con ficheros mmproj separados para el componente multimodal (Q8_0 de 1,0 GB y f16 de 1,5 GB).

## Capacidades

- Procesamiento multimodal: el modelo incluye ficheros mmproj, lo que indica capacidad de entrada visual junto con texto.
- Especialización en UI: las etiquetas UI y UI-UG sugieren entrenamiento o ajuste orientado a tareas de interfaz de usuario (comprensión de capturas, elementos de interfaz, etc.).
- Generación de texto conversacional: etiquetado como conversational y endpoints_compatible.
- Idiomas: únicamente inglés según los metadatos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Comprensión de capturas de pantalla de aplicaciones: el modelo puede recibir una imagen de interfaz junto con una pregunta en inglés y devolver una descripción o respuesta sobre los elementos visibles, aprovechando su naturaleza MLLM y su especialización en UI.
- Automatización de pruebas de interfaz asistida por IA: integrado en pipelines de QA, el modelo puede analizar capturas de pantalla para detectar elementos mal renderizados o describir el estado de la UI antes y después de una acción.
- Generación de descripciones accesibles: a partir de una captura de pantalla, el modelo puede producir texto alternativo en inglés para componentes de interfaz, útil en auditorías de accesibilidad.
- Asistencia a desarrolladores frontend: consultas en inglés sobre una captura de pantalla para identificar patrones de diseño, componentes o posibles problemas de maquetación.
- Extracción de información estructurada de interfaces: el modelo puede responder preguntas concretas sobre campos, botones o etiquetas presentes en una imagen de UI, como paso previo a la generación de selectores o scripts de automatización.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF desde 3,1 GB (Q2_K) hasta 8,2 GB (Q8_0), el modelo puede ejecutarse en equipos con GPU de consumo mediante llama.cpp u Ollama para prototipado y pruebas sin depender de la nube.
- Clasificación y enrutado de incidencias visuales: en un sistema de soporte, el modelo puede analizar capturas enviadas por usuarios y responder en inglés sobre el problema visible, como primer filtro antes de escalar a un humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni el componente mmproj):
  - Q2_K: ~3,1 GB
  - Q3_K_S: ~3,6 GB
  - Q3_K_M: ~3,9 GB
  - Q3_K_L: ~4,2 GB
  - IQ4_XS: ~4,4 GB
  - Q4_K_S: ~4,6 GB
  - Q4_K_M: ~4,8 GB
  - Q5_K_S: ~5,4 GB
  - Q5_K_M: ~5,5 GB
  - Q6_K: ~6,4 GB
  - Q8_0: ~8,2 GB
  - f16: ~15,3 GB
- Componente multimodal adicional: mmproj-Q8_0 (~1,0 GB) o mmproj-f16 (~1,5 GB).
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible. Por tamaño, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo con 8 GB o más de VRAM; Q8_0 requiere alrededor de 10 GB o más; f16 requiere GPUs de 16 GB o superiores (por ejemplo, RTX 4080/4090 o A100/H100 para mayor margen).
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q6_K con GPUs de 6-8 GB o superiores; Q8_0 en GPUs de 10-12 GB o más.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF; el modelo base está en formato transformers. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, se puede comparar con otros MLLM de ~7 B en formato GGUF:

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| UI-UG-7B (esta ficha) | ~7,6 B | No disponible | Apache 2.0 | Sí | Especializado en UI, solo inglés |
| Alternativas MLLM ~7 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones; como todo MLLM de ~7 B, cabe esperar alucinaciones en descripciones de imágenes y respuestas factuales, por lo que conviene validar en producción.
- Limitaciones de idioma: el modelo está etiquetado únicamente como inglés (en); no hay evidencia de soporte para castellano u otros idiomas.
- Longitud de contexto: no disponible; no se puede garantizar el manejo de conversaciones o imágenes con contexto extenso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base afx-team/UI-UG-7B debe verificarse por si añade términos adicionales.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K_M están marcadas por el cuantizador como de menor calidad; se recomienda Q4_K_M o superior para uso real. El repositorio ocupa 70,4 GB, por lo que conviene descargar solo el fichero de cuantización necesario y su mmproj correspondiente.
- La información pública sobre arquitectura, entrenamiento y rendimiento es escasa; antes de adoptarlo en producción conviene consultar el artículo arXiv 2509.24361 y la model card del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/UI-UG-7B-GGUF
- Modelo base: https://huggingface.co/afx-team/UI-UG-7B
- Cuantizaciones con imatrix (weighted): https://huggingface.co/mradermacher/UI-UG-7B-i1-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#UI-UG-7B-GGUF
- Artículo asociado (arXiv): https://arxiv.org/abs/2509.24361
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
