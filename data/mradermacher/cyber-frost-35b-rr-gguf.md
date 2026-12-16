# mradermacher/Cyber-Frost-35B-RR-GGUF

## Resumen

Cyber-Frost-35B-RR-GGUF es la colección de cuantizaciones en formato GGUF del modelo Cyber-Frost-35B-RR, un modelo de lenguaje de arquitectura MoE (mixture of experts) orientado a ciberseguridad, publicado por el usuario firelzrd y cuantizado por mradermacher. El modelo base se etiqueta como perteneciente a la familia Qwen4 y está marcado como "uncensored", con soporte de modo de razonamiento (etiquetas think) y un ajuste específico para mitigar problemas de repetición y bucles de pensamiento ("repetition", "thinking-loops").

El interés de esta ficha radica en que ofrece el modelo en un rango amplio de cuantizaciones (desde Q2_K hasta Q8_0, además de cuantizaciones con imatrix en un repositorio hermano), lo que permite desplegarlo en hardware muy distinto, desde GPUs de consumo hasta servidores. Con 56.376.690.560 parámetros totales en los metadatos del Hub y una licencia Apache 2.0, es un candidato relevante para equipos que necesitan un modelo especializado en tareas de seguridad informática ejecutado de forma local o en infraestructura propia.

La información pública disponible es escasa: no hay datos de contexto, benchmarks ni detalles de entrenamiento en la model card, por lo que varias especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4, transformer |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); cuantizaciones ponderadas/imatrix en repositorio separado |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), etiquetado como Qwen4 en el repositorio. Los metadatos del Hub indican 56.376.690.560 parámetros de pesos completos, aunque el nombre comercial del modelo ("35B") sugiere que el número de parámetros activos por token es sustancialmente menor; no se han publicado los parámetros activos exactos. La model card incluye archivos mmproj (Q8_0 y f16), lo que indica soporte multimodal en el modelo base, aunque no se especifica qué modalidades adicionales cubre.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas "cybersecurity", "uncensored", "repetition" y "thinking-loops" sugieren un ajuste orientado a seguridad informática, con un modo de razonamiento explícito (etiquetas think) y correcciones para evitar repeticiones y bucles de razonamiento. El cuantizador indica que esta es una versión "RR" del modelo, presumiblemente relacionada con dichas correcciones, pero no se detalla la metodología.

## Capacidades

- Generación de texto conversacional en inglés.
- Modo de razonamiento con etiquetas think (thinking mode).
- Especialización declarada en ciberseguridad.
- Comportamiento "uncensored": el autor indica que el modelo no aplica filtros de contenido restrictivos.
- Soporte multimodal en el modelo base (archivos mmproj incluidos en el repositorio).
- Capacidad de conversación multi-turno (tag "conversational").
- No se documenta soporte de tool calling, function calling ni uso como agente.

## Casos de uso

- Análisis de vulnerabilidades y revisión de código de seguridad: el modelo puede usarse localmente para revisar fragmentos de código en busca de patrones inseguros, gracias a su especialización declarada en ciberseguridad y a su despliegue en GGUF con llama.cpp u Ollama.
- Formación y concienciación en seguridad: al ser "uncensored", puede explicar técnicas de ataque y defensa sin rechazos, lo que resulta útil en entornos académicos o de pentesting controlado.
- Asistente de operaciones SOC: puede resumir alertas, explicar indicadores de compromiso y redactar borradores de informes técnicos en inglés, siempre con supervisión humana.
- Investigación de malware en laboratorio aislado: el modelo puede analizar descripciones de comportamiento malicioso y proponer hipótesis de análisis, ejecutándose en hardware local sin enviar datos sensibles a la nube.
- Generación de documentación técnica de seguridad: redacción de guías de hardening, políticas y procedimientos en inglés, aprovechando su ventana de conversación y el modo de razonamiento.
- Evaluación comparativa de modelos en investigación: la disponibilidad de cuantizaciones desde Q2_K hasta Q8_0 permite estudiar el impacto de la cuantización en tareas de seguridad y razonamiento.
- Despliegue en entornos con requisitos de soberanía del dato: al ser Apache 2.0 y ejecutable en local, encaja en organizaciones que no pueden usar APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según el archivo GGUF elegido: Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,6 GB; Q3_K_L ~31,0 GB; IQ4_XS ~31,8 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_S ~40,8 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Añadir ~0,7-1,0 GB si se usa el mmproj multimodal.
- GPU recomendadas: para Q4_K_M (~36,7 GB) se necesita una GPU de 48 GB (A6000, L40S) o dos GPUs de 24 GB (RTX 4090, RTX 3090). Para Q8_0 (~60,4 GB) se recomienda A100 80 GB o H100 80 GB.
- En GPU de consumo: las cuantizaciones Q2_K a Q3_K_L (~25,7-31,0 GB) pueden caber en configuraciones de 32 GB (RTX 5090) o en dos RTX 4090 de 24 GB; Q4_K_S y Q4_K_M requieren al menos 36-40 GB efectivos, por lo que necesitan dos GPUs de 24 GB o una de 48 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo TGI/vLLM para el modelo base, aunque vLLM no consume GGUF directamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyber-Frost-35B-RR-GGUF | 56,4 B totales (MoE) | no disponible | Apache 2.0 | GGUF en HF |
| Modelo base firelzrd/Cyber-Frost-35B-RR | 56,4 B totales (MoE) | no disponible | Apache 2.0 | safetensors en HF |
| Qwen2.5-32B-Instruct | 32 B densos | 128 K (según documentación pública de Qwen) | Apache 2.0 | HF |
| DeepSeek-R1-Distill-Qwen-32B | 32 B densos | 128 K (según documentación pública) | MIT | HF |

La comparativa con modelos de la familia Qwen y destilados de DeepSeek es aproximada: no hay benchmarks publicados para Cyber-Frost-35B-RR que permitan una comparación cuantitativa. La principal diferencia es su especialización declarada en ciberseguridad y el comportamiento "uncensored", frente a modelos generalistas con filtros de seguridad.

## Limitaciones y advertencias

- No hay benchmarks ni evaluación independiente publicada; el rendimiento real es desconocido.
- El modelo está marcado como "uncensored": puede generar contenido sensible o peligroso en materia de seguridad, lo que exige controles de uso y supervisión en producción.
- Solo se declara soporte de inglés; el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada.
- Los parámetros activos de la arquitectura MoE no se han publicado, lo que dificulta estimar el coste real de inferencia.
- Las cuantizaciones Q2_K y Q3_K tienen pérdida de calidad notable; para producción se recomienda Q4_K_M o superior.
- El repositorio ocupa 413 GB por incluir todas las cuantizaciones; hay que descargar solo el archivo necesario.
- Aunque la licencia es Apache 2.0, el modelo base podría heredar restricciones de la familia Qwen4; conviene verificar la licencia del modelo base antes de uso comercial.
- Riesgo de alucinación no evaluado; en tareas de seguridad, cualquier salida debe validarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyber-Frost-35B-RR-GGUF
- Modelo base: https://huggingface.co/firelzrd/Cyber-Frost-35B-RR
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Cyber-Frost-35B-RR-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Cyber-Frost-35B-RR-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
