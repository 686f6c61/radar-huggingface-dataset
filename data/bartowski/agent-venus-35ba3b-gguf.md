# bartowski/Agent-Venus-35BA3B-GGUF

## Resumen

Agent-Venus-35BA3B es un modelo multimodal de tipo mixtura de expertos (MoE) desarrollado por inclusionAI, orientado a tareas agénticas: uso de herramientas, manejo de ficheros, navegadores y aplicaciones de escritorio. Está afinado a partir de Qwen4-35B-A3B e incorpora entrenamiento específico en razonamiento y computer-use, con el objetivo de completar tareas agénticas de varios pasos sin salirse del alcance de la petición del usuario.

La ficha que nos ocupa es la cuantización en formato GGUF publicada por bartowski, generada con llama.cpp (release b13560) y con calibración imatrix. Esto permite ejecutar el modelo en entornos con llama.cpp y herramientas compatibles, con opciones que van desde bf16 completo (112,81 GB) hasta cuantizaciones Q2_K de 26,32 GB, pasando por la recomendada Q4_K_M de 36,13 GB.

Es relevante ahora porque combina tres elementos poco habituales en un mismo checkpoint abierto: arquitectura MoE de gran tamaño, entrada de imagen (mediante fichero mmproj) y decodificación especulativa con MTP, todo bajo licencia Apache 2.0. El modelo base declara 57B de parámetros, con 35B/A3B en su denominación (35B activos sobre variantes MoE), y soporte de inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE), multimodal texto-imagen |
| Parametros totales | 57B (checkpoint original); 56.376.690.560 según metadatos del Hub |
| Parametros activos | No disponible (denominación 35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, IQ4_XS, Q4_0, Q3_K_L, IQ3_M, Q3_K_M, Q3_K_S, IQ3_XS, IQ3_XXS, Q2_K |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para entrada de imagen) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos multimodal derivada de Qwen4-35B-A3B. La model card indica que el checkpoint de origen cuenta con 57B parámetros, entrada de texto e imagen (esta última a través de un fichero mmproj separado) y soporte de decodificación especulativa mediante MTP. La cuantización se ha realizado con llama.cpp b13560 usando una matriz de importancia (imatrix), lo que mejora la preservación de la calidad en cuantizaciones bajas respecto a una cuantización sin calibración.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se indica que el afinado se centra en razonamiento, uso de declaraciones de herramientas (tool calling), uso de ordenador y seguridad, además de mantener las tareas agénticas dentro del alcance de la petición del usuario. El modelo base está descrito en la model card como un modelo agéntico multimodal de mixtura de expertos para trabajar con herramientas, ficheros, navegadores y aplicaciones de escritorio.

## Capacidades

- Generación de texto e imagen-texto (entrada multimodal con fichero mmproj).
- Razonamiento de varios pasos y planificación de tareas agénticas.
- Uso de herramientas y function calling.
- Computer-use y automatización de interfaz gráfica (GUI).
- Manejo de ficheros y navegadores.
- Entrenamiento específico en seguridad para mantener acciones dentro del alcance pedido.
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- Decodificación especulativa (MTP) para acelerar la generación.

## Casos de uso

- Automatización de tareas de escritorio: el modelo puede ejecutar secuencias de acciones sobre aplicaciones de escritorio y GUI, encajando en productos de agentes de escritorio que requieren computer-use con control de alcance.
- Orquestación de herramientas en pipelines internos: con soporte de function calling y de varios pasos, sirve para encadenar consultas a APIs, lectura de ficheros y generación de artefactos en flujos de trabajo automatizados.
- Asistencia en navegación web: permite agente de navegador para extracción de datos o completado de formularios, apoyado en entrada de imagen cuando se requiera interpretar la interfaz renderizada.
- Análisis de documentos y capturas: la combinación de texto e imagen permite resumir pantallazos, extraer información de interfaces o revisar documentos combinados con texto.
- Tareas de programación asistida en entornos locales: con variantes GGUF pequeñas (Q4_K_M de 36,13 GB) se puede desplegar en estaciones con GPUs de consumo o servidores modestos para revisión de código y generación de scripts.
- Investigación en agentes seguros: el entrenamiento en seguridad y el ajuste al alcance de la petición permite usar el modelo como base para estudios de alineamiento y control de agents.
- Prototipado educativo de modelos MoE multimodales: las múltiples cuantizaciones permiten estudiar el impacto de la precisión en tareas agénticas y multimodales.
- Despliegue en infraestructura de baja latencia con decodificación especulativa: los MTP y las variantes cuantizadas ayudan a reducir el coste por token en servicios de asistencia conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM según cuantización: bf16 completo ~112,81 GB; Q8_0 ~60,31 GB; Q6_K ~53,66 GB; Q5_K_M ~41,77 GB; Q4_K_M ~36,13 GB (recomendada); Q4_K_L ~36,83 GB; IQ4_XS ~32,23 GB; Q3_K_M ~29,28 GB; Q2_K ~26,32 GB. Hay que sumar el fichero mmproj para tareas de imagen.
- GPU recomendadas: A100 80GB o H100 80GB para variantes altas (Q8_0 hasta Q6_K); dos A100 40GB o una RTX 4090 de 48 GB para Q4_K_M con offload de capas; GPUs de 24 GB (RTX 4090, RTX 3090) solo con variantes Q2/Q3 y offload agresivo a RAM.
- En consumer GPU: está en el límite; las variantes Q2_K y Q3 necesitan alrededor de 26-30 GB, por lo que requieren configuraciones de doble GPU o mucha memoria de sistema para offload. Las variantes Q3/K4 son más viables con offload parcial usando llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints (etiqueta endpoints_compatible). No hay indicación de soporte directo de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP puede mejorar el throughput, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (inclusionAI) | 57B (35B/A3B en nombre) | No disponible | Multimodal, agent, tool use, computer-use | Apache 2.0 | GGUF en Hugging Face (bartowski) y modelos base |
| Qwen4-35B-A3B (base) | 35B/A3B | No disponible | Multimodal, agent, tool use | No disponible | Hugging Face (base de este modelo) |
| Alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks para una comparativa de rendimiento; la tabla se limita a parámetros y licencia.

## Limitaciones y advertencias

- Idiomas: soporte únicamente de inglés y chino; para el resto de idiomas no hay garantía.
- Contexto: no se publica la longitud de contexto, por lo que no es posible planificar tareas que requieran ventanas largas sin validación previa.
- Riesgo de alucinación: como modelo generativo, puede inventar acciones, parámetros de herramienta o resultados en tareas agénticas; requiere validación y permisos estrictos en entornos reales.
- Sesgos: no se documentan sesgos conocidos, pero no se ha publicado evaluación al respecto.
- Licencia: Apache 2.0 permite uso comercial y modificación; es necesario mantener los avisos y el texto de licencia.
- Uso en producción: las cuantizaciones bajas (Q2_K, IQ3_XXS) degradan la calidad; la model card recomienda Q4_K_M o Q6_K para un equilibrio razonable. No hay datos de latencia ni de fiabilidad en tareas agénticas de larga duración.
- Input de imagen: requiere descargar y usar el fichero mmproj; sin él, la entrada se limita a texto.
- Tamaño del repositorio: 923,1 GB en total, lo que exige planificación de almacenamiento y ancho de banda.
- La model card indica que no se encuentra el formato de prompt en la ficha; hay que consultar la página del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Agent-Venus-35BA3B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- llama.cpp release b13560: https://github.com/ggml-org/llama.cpp/releases/tag/b13560
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp/
- Cuantización recomendada Q4_K_M: https://huggingface.co/bartowski/Agent-Venus-35BA3B-GGUF/blob/main/Agent-Venus-35BA3B-Q4_K_M.gguf
