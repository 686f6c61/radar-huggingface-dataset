# mradermacher/Argus-12B-i1-GGUF

## Resumen

Argus-12B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Argus-12B, desarrollado por rrchat y cuantizado por mradermacher. Se trata de un modelo multimodal (visión-lenguaje) de aproximadamente 11,9 mil millones de parámetros construido sobre la familia Gemma 4 de Google (etiquetado como gemma-4-12b-it), orientado a casos de uso de agente, tool calling, function calling y protocolo MCP, con énfasis declarado en baja latencia y respuestas directas.

El modelo es bilingüe inglés-ruso y está pensado para despliegue local o en entornos con recursos limitados: la cuantización GGUF con imatrix permite ejecutarlo desde unos 3,1 GB (IQ1_S) hasta unos 9,9 GB (Q6_K), lo que lo hace viable en GPU de consumo. La relevancia actual radica en que combina capacidades de visión y de agente en un tamaño de 12B con licencia Apache 2.0, un perfil poco común en modelos de esa escala.

La ficha se basa en los metadatos del repositorio de cuantización y en la model card del autor; no se dispone de información detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), base Gemma 4 (gemma-4-12b-it); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantización i1 con imatrix); el modelo base está en formato transformers/HF |

## Arquitectura y entrenamiento

Argus-12B se presenta como un modelo multimodal de visión y lenguaje derivado de Gemma 4 (etiqueta gemma-4-12b-it), con 11,9 mil millones de parámetros. La model card del repositorio de cuantización no detalla la arquitectura interna (número de capas, cabezas de atención, tipo de atención, componente de visión), por lo que esos datos no están disponibles. El etiquetado incluye términos como "multimodal", "vision", "vlm", "agent", "tool-use", "function-calling", "mcp" y "router", lo que sugiere un modelo ajustado para flujos de agente y enrutamiento, aunque no se especifica cómo se implementan esas capacidades.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. El repositorio cuantizado emplea cuantización i1 con fichero imatrix (generado con llama.cpp), una técnica que calibra la cuantización con estadísticas de activaciones para mejorar la calidad en bits bajos. Los ficheros mmproj (proyección multimodal para visión) no están en este repositorio, sino en el repositorio de cuantizaciones estáticas del mismo autor.

## Capacidades

- Generación de texto conversacional e instrucciones (instruction-following).
- Razonamiento, código y matemáticas (etiquetas code y math en el repositorio).
- Capacidades de visión: el modelo es multimodal y requiere ficheros mmproj para procesar imágenes.
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso (etiquetas agent, router).
- Compatibilidad con el protocolo MCP (Model Context Protocol) según las etiquetas del repositorio.
- Bilingüe inglés y ruso (en, ru).
- Orientado a baja latencia y respuestas directas (low-latency, direct-response).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés o ruso con soporte de function calling para consultar sistemas internos (pedidos, tickets) mediante herramientas expuestas por MCP.
- Agente de escritorio o asistente local con visión: al cargar los ficheros mmproj, puede analizar capturas de pantalla o imágenes y ejecutar acciones encadenadas mediante tool calling, con latencia baja en GPU de consumo.
- Generación y revisión de código en pipelines de CI/CD: las etiquetas code y tool-use permiten integrarlo como revisor automático o generador de parches invocando herramientas del repositorio.
- Enrutamiento de consultas (router): la etiqueta router sugiere su uso como clasificador o enrutador de peticiones hacia modelos más grandes o herramientas específicas en una arquitectura multi-modelo.
- Procesamiento de documentos con imágenes en ruso: extracción y resumen de información de facturas, formularios o capturas en un contexto bilingüe en/ru.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3_S (5,6 GB) o Q4_K_M (7,5 GB) permiten ejecutar un modelo multimodal de 12B en una GPU de 8-12 GB de VRAM con llama.cpp u Ollama.
- Asistente de desarrollo con MCP: integración en clientes compatibles con MCP para consultar documentación, ejecutar comandos y razonar sobre resultados en varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni mmproj): desde ~3,1 GB (IQ1_S) hasta ~9,9 GB (Q6_K); las cuantizaciones recomendadas Q4_K_M (~7,5 GB) e IQ4_XS (~6,7 GB) son las más equilibradas.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones altas con contexto largo; RTX 3090/4080 (16-24 GB) para Q5/Q6; RTX 4070/4060 Ti (12-16 GB) para Q4_K_M o Q5_K_S.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB con cuantizaciones IQ3_S o Q4_K_S (7,1 GB), y en GPUs de 6 GB solo con cuantizaciones IQ2/IQ1 de menor calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj para visión están en el repositorio estático del autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argus-12B-i1-GGUF | 11,9B | no disponible | Sí (visión) | Apache 2.0 | GGUF (i1) en HF |
| Gemma 4 12B IT (base) | ~12B | no disponible | Sí (según etiqueta gemma-4-12b-it) | no disponible en esta ficha | Pesos HF/transformers |
| Alternativas GGUF de 12B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la única referencia directa es el modelo base rrchat/Argus-12B y su ascendencia Gemma 4.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4, hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no cuantificado; como todo modelo de 12B, puede generar contenido plausible pero incorrecto, especialmente en tareas de agente con herramientas.
- Limitaciones de contexto e idioma: solo se declaran inglés y ruso; el español no está soportado oficialmente. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (Gemma 4) y del modelo original rrchat/Argus-12B, ya que la licencia del cuantizador no anula las del upstream.
- Las cuantizaciones IQ1/IQ2 tienen calidad degradada (el propio autor las marca como "for the desperate" o "very low quality"); para producción se recomienda Q4_K_M o superior.
- Los ficheros mmproj para visión no están en este repositorio; sin ellos el modelo no procesa imágenes.
- El repositorio ocupa 140,4 GB por incluir todas las cuantizaciones; la descarga debe hacerse fichero a fichero.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Argus-12B-i1-GGUF
- Modelo base: https://huggingface.co/rrchat/Argus-12B
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Argus-12B-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Argus-12B-i1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafo de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
