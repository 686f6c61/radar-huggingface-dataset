# mradermacher/Aurum-4B-Uncensored-i1-GGUF

## Resumen
Aurum-4B-Uncensored-i1-GGUF es un paquete de cuantizaciones GGUF generadas por mradermacher a partir del modelo 2Beyes/Aurum-4B-v1-Uncensored, una variante de 4,33 mil millones de parámetros derivada de la familia Qwen 3.5, con las capas de seguridad retiradas mediante técnicas de abliteration. El modelo original está etiquetado como "uncensored" y "abliterated" y declara soporte para tool calling, además de estar orientado a conversación en inglés.

Este repositorio no contiene los pesos originales en safetensors, sino 22 variantes cuantizadas en formato GGUF (desde i1-Q2_K de 2,1 GB hasta i1-Q6_K de 3,7 GB) calculadas con un fichero imatrix, lo que reduce la pérdida de calidad respecto a cuantizaciones estándar en niveles bajos de precisión. Es relevante ahora porque permite ejecutar un modelo de ~4B con capacidades de instrucciones, tool calling y sin filtros de contenido en hardware de consumo, usando llama.cpp o cualquier runner compatible con GGUF.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque la naturaleza abliterated y uncensored introduce consideraciones de seguridad que se detallan en las secciones finales. La model card indica además que el modelo base es un modelo de visión, por lo que los ficheros mmproj, si existen, se encuentran en el repositorio de cuantizaciones estáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5; etiqueta `qwen3.5` en la model card), con soporte de `mtp` según tags |
| Parametros totales | 4.326.350.848 (~4,33B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S/M/L, Q4_0, Q4_1, Q4_K_S/M, Q5_K_S/M, Q6_K, IQ1_S/M, IQ2_XXS/XS/S/M, IQ3_XXS/XS/S/M, IQ4_XS/NL (22 variantes i1/imatrix) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento
El modelo base es 2Beyes/Aurum-4B-v1-Uncensored, etiquetado con la familia `qwen3.5` y con los tags `uncensored`, `abliterated`, `tool-calling` y `mtp`. La etiqueta `mtp` suele asociarse a multi-token prediction, aunque la model card no ofrece detalles técnicos sobre cómo se implementa. Se trata de un transformer denso de ~4,33B parámetros; no se aclara si existe un módulo de visión efectivo en los ficheros cuantizados (la model card menciona que el modelo es de visión y que los mmproj están en el repositorio estático).

La cuantización realizada por mradermacher emplea un fichero imatrix (Aurum-4B-Uncensored.imatrix.gguf, ~0,1 GB) y produce cuantizaciones del tipo `i1`, que aplican el método i-quant con matriz de importancia para mejorar la calidad en niveles bajos. No se dispone de información sobre el corpus de entrenamiento, número de tokens, proceso de alineación (RLHF/DPO), ni sobre el método concreto de abliteration aplicado al modelo original. Tampoco hay información sobre innovaciones de decodificación especulativa, atención lineal u otras técnicas.

## Capacidades
- Generación de texto conversacional en inglés, con el modo "uncensored" que elimina las restricciones de contenido del modelo original.
- Tool calling y function calling, según los tags declarados por el autor.
- Multi-token prediction (`mtp`) como tag declarado, sin detalles de implementación.
- Capacidad multimodal potencial (la model card indica "this is a vision model") pero los ficheros mmproj no están en este repositorio, sino en la versión estática.
- Sin modo de razonamiento explícito verificado, aunque el modelo base pertenece a la familia Qwen 3.5, que en otras variantes incluye modos de pensamiento con etiquetas think.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso
- Asistente conversacional en inglés sin filtros: el modelo puede atender conversaciones multi-turno en inglés con respuestas sin censura, útil en entornos de investigación sobre comportamiento de modelos, siempre con las medidas de seguridad adecuadas.
- Generación de código y scripting con tool calling: al soportar function calling, puede integrarse en pipelines que generen código y llamen a herramientas definidas por el usuario, aunque para producción con código conviene validar calidad frente a modelos de mayor tamaño.
- Prototipado de agentes en local: con ~2,9 GB en Q4_K_M, puede desplegarse en un portátil con GPU de 4-6 GB para experimentar con flujos de agente de varios pasos en tareas de juguete o internas.
- Análisis de contenido sensible en investigación de seguridad: su naturaleza abliterated lo hace adecuado para estudios académicos sobre comportamiento de LLM ante prompts que otros modelos rechazan, en entorno aislado.
- Fine-tuning y destilación posterior: al ser un modelo de 4B accesible y permisivo, sirve como punto de partida para ajustes específicos de dominio con datos propios, aprovechando la licencia Apache 2.0.
- Despliegue en edge y entornos sin red: las cuantizaciones Q3 y Q4 permiten ejecutarlo en dispositivos con poca VRAM (Raspberry Pi 5 con 8 GB no recomenda
ble, pero sí Jetson Orin Nano o mini-PC con GPU integrada) para tareas de generación fuera de línea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en Q4_K_M (2,9 GB de pesos): ~3,5-4 GB incluyendo caché KV, suficiente para GPUs de 4 GB si el contexto es corto.
- VRAM estimada en Q6_K (3,7 GB): ~4,5-5 GB, cómodo en GPUs de 6 GB o superiores.
- VRAM estimada en Q2_K (2,1 GB): ~2,5-3 GB, viable en GPUs con 3 GB o incluso en CPU con 8-16 GB de RAM.
- GPUs recomendadas: cualquier GPU moderna con ≥6 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para Q4/Q5/Q6; en datacenter A100/H100 funcionan sin problema pero resultan sobredimensionadas para un modelo de 4B.
- Cabe en GPU de consumo: sí, en modelos como GTX 1660 6 GB, RTX 3050 8 GB, RTX 3060 12 GB, RTX 4060 8 GB y superiores; en Apple Silicon con 8 GB de memoria unificada también es viable en Q4.
- Opciones de despliegue: llama.cpp, Ollama (importando GGUF), LM Studio, Jan, text-generation-webui, KoboldCpp; vLLM/TGI requieren el modelo base en safetensors, no las cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles (no se han publicado medidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aurum-4B-Uncensored-i1-GGUF | 4,33B | no disponible | Apache 2.0 | GGUF (22 cuantizaciones) | Abliterated, tool calling, inglés |
| 2Beyes/Aurum-4B-v1-Uncensored (base) | 4,33B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Qwen 3 4B (referencia de familia) | ~4B | 32K+ (según versión de la familia, no confirmado aquí) | Apache 2.0 | safetensors, GGUF | Modelo oficial con alineamiento de seguridad |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Modelo oficial de Meta, inglés reforzado |

La comparación con Qwen 3 4B y Llama 3.2 3B es orientativa: no se dispone de datos de benchmark del Aurum-4B en la información proporcionada, y las cifras de contexto y calidad de los modelos de referencia provienen de conocimiento general, no de la ficha.

## Limitaciones y advertencias
- Modelo abliterated y uncensored: no dispone de filtros de seguridad, por lo que puede generar contenido dañino, ilegal o sesgado; requiere supervisión humana y políticas de uso adecuadas en cualquier despliegue real.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad; al ser un modelo de ~4B, es esperable mayor propensión a alucinaciones que modelos de 7B+.
- Solo inglés declarado: el rendimiento en otros idiomas (incluido español) no está garantizado y probablemente sea degradado.
- Longitud de contexto no disponible: no se indica la ventana máxima, lo que dificulta planificar aplicaciones que dependan de contexto largo.
- Cuantizaciones de baja precisión (IQ1, Q2, Q3) pueden degradar notablemente la calidad; el propio autor recomienda IQ4_XS o Q4_K_M como equilibrio tamaño/calidad.
- Licencia Apache 2.0 permite uso comercial, pero no exime de responsabilidad sobre el contenido generado ni de las obligaciones de transparencia aplicables a sistemas de IA en la UE.
- No se documenta el método de entrenamiento ni de abliteration, por lo que la reproducibilidad del proceso es limitada.
- Los ficheros mmproj (visión) no están en este repositorio: si se necesita capacidad multimodal, hay que acudir a la versión estática indicada por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/mradermacher/Aurum-4B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/2Beyes/Aurum-4B-v1-Uncensored
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Aurum-4B-Uncensored-GGUF
- Página de vista general de cuantizaciones: https://hf.tst.eu/model#Aurum-4B-Uncensored-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
