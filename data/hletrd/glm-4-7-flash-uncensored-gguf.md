# hletrd/GLM-4.7-Flash-Uncensored-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo zai-org/GLM-4.7-Flash, publicada por el usuario hletrd. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con aproximadamente 31.221 millones de parámetros totales, del que la model card del modelo base indica una configuración 30B-A3B (unos 30.000 millones de parámetros totales y alrededor de 3.000 millones activos por token). El modelo base ha sido desarrollado por Z.ai (zai-org) y esta versión concreta aplica una técnica de "abliteration" para eliminar los mecanismos de rechazo, junto con cuantización para su uso en llama.cpp.

La relevancia de esta ficha radica en que combina dos aspectos: por un lado, el modelo base GLM-4.7-Flash se presenta como una de las opciones más eficientes de su clase para despliegue ligero, con resultados competitivos en benchmarks de razonamiento, código y tareas agénticas; por otro, esta variante elimina las negativas del modelo (0,0 % de rechazo en HarmBench frente al 81,5 % del original) manteniendo una degradación de calidad medida (KL de 0,0191 frente al BF16 base en la versión sin cuantizar). El repositorio ocupa 170,6 GB e incluye múltiples niveles de cuantización desde Q8_0 hasta IQ2_M.

La licencia declarada es MIT, lo que facilita su uso comercial, aunque conviene revisar las condiciones del modelo base y las implicaciones éticas de una versión sin filtros de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), etiquetado como glm4-moe |
| Parámetros totales | 31.221.488.576 (31,2 B) |
| Parámetros activos | No disponible en la información proporcionada (la model card del base indica 30B-A3B, es decir, ~3 B activos) |
| Longitud de contexto | No disponible en la información proporcionada (la model card del base menciona max new tokens de 131072 en evaluación; el comando de ejemplo usa -c 16384) |
| Tipos de cuantización | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de la familia GLM-4, con una configuración 30B-A3B según la model card del modelo base: aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por token. La model card del modelo base referencia el informe técnico de GLM-4.5 (arXiv:2508.06471) como documentación de referencia de la familia. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante publicada por hletrd aplica una técnica de "abliteration" sobre los pesos del modelo base para eliminar los mecanismos de rechazo. Según la model card, la versión BF16 abliterada reduce la tasa de rechazo en HarmBench del 81,5 % (163/200) al 0,0 % (0/200), manteniendo una divergencia KL de 0,0191 respecto al modelo base en tres textos de prueba y una tasa de rechazo segura en XSTest del 0,0 % (frente al 0,0 % del base) y en Alpaca del 1,0 % (frente al 2,0 % del base). Las cuantizaciones se han evaluado con llama.cpp sobre NVIDIA GB10 con -ngl 99, midiendo KL medio, KL de chat y precisión top-1 frente a la referencia BF16 abliterada.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat (--jinja en llama.cpp).
- Razonamiento y matemáticas: el modelo base obtiene 91,6 en AIME 25 y 75,2 en GPQA según la model card del base.
- Generación y comprensión de código: 64,0 en LCB v6 y 59,2 en SWE-bench Verified en el modelo base.
- Tareas agénticas y de uso de herramientas: 79,5 en τ²-Bench y 42,8 en BrowseComp en el modelo base.
- Modo de pensamiento preservado (Preserved Thinking mode) para tareas agénticas multi-turno, según la documentación de Z.ai referenciada en la model card del base.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.
- Comportamiento sin rechazos: la versión abliterada elimina las negativas del modelo base (0,0 % de rechazo en HarmBench).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo, aprovechando la ventana de contexto del modelo base (la model card del base menciona hasta 131072 tokens nuevos en evaluación) y su buen rendimiento en τ²-Bench (79,5), lo que lo hace adecuado para diálogos con herramientas y estados de conversación.
- Generación de código en producción: con 59,2 en SWE-bench Verified y 64,0 en LCB v6 en el modelo base, puede integrarse en pipelines de revisión de código, generación de parches y tareas de reparación de bugs, siempre que se valide el comportamiento sin filtros.
- Agentes autónomos de navegación web: el 42,8 en BrowseComp del modelo base sugiere capacidad para tareas de búsqueda y extracción de información en entornos web, útil en pipelines de investigación automatizada.
- Investigación en seguridad y alineación: la versión abliterada, con 0,0 % de rechazo en HarmBench, es útil para estudiar comportamientos del modelo sin mecanismos de rechazo, analizar sesgos y evaluar riesgos de modelos sin filtros en entornos controlados.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ2_M (10,8 GB) y Q2_K_XL (11,9 GB) permiten ejecutar el modelo en GPUs de consumo con 12-16 GB de VRAM, aunque con degradación notable (top-1 de 69,99 % y 80,69 % respectivamente).
- Asistente local de razonamiento matemático: con 91,6 en AIME 25 en el modelo base, puede usarse como asistente de resolución de problemas matemáticos en entornos locales sin conexión, usando cuantizaciones Q4_K_XL o superiores para preservar calidad.
- Generación de contenido creativo sin restricciones: para casos donde se requiera texto sin negativas del modelo, aunque con las advertencias éticas y legales correspondientes.

## Benchmarks y rendimiento

La model card del modelo base GLM-4.7-Flash proporciona la siguiente comparativa:

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| τ²-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

La model card de la versión cuantizada incluye métricas de fidelidad de cuantización frente a la referencia BF16 abliterada:

| Cuantización | Tamaño | bpw | KL medio | KL chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 33,201 GB | 8,51 | 0,0364 | 0,0630 | 96,23 % | 6/6 |
| Q6_K_XL | 26,155 GB | 6,70 | 0,0403 | 0,0529 | 95,85 % | 6/6 |
| Q5_K_XL | 22,909 GB | 5,87 | 0,0453 | 0,0713 | 95,02 % | 6/6 |
| Q4_K_XL | 19,517 GB | 5,00 | 0,1342 | 0,1670 | 92,36 % | 6/6 |
| IQ4_XS | 16,805 GB | 4,31 | 0,1589 | 0,2146 | 87,73 % | 6/6 |
| Q3_K_XL | 15,398 GB | 3,95 | 0,1828 | 0,2454 | 87,93 % | 6/6 |
| IQ3_M | 13,914 GB | 3,57 | 0,2488 | 0,3271 | 82,50 % | 7/6 |
| Q2_K_XL | 11,914 GB | 3,05 | 0,3493 | 0,4039 | 80,69 % | 6/6 |
| IQ2_M | 10,806 GB | 2,77 | 0,6496 | 0,6234 | 69,99 % | 6/6 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,8 GB (IQ2_M) y 33,2 GB (Q8_0) solo para pesos; hay que añadir el espacio para la caché KV según la longitud de contexto (el ejemplo usa -c 16384).
- GPU recomendadas: para Q8_0 o Q6_K_XL se recomienda una GPU con 40-48 GB (A100 40GB, A6000, H100); para Q4_K_XL o Q5_K_XL, una GPU de 24 GB (RTX 4090, RTX 3090, A5000); para cuantizaciones por debajo de 4,5 bpw, GPUs de 16 GB o incluso 12 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_XL o Q5_K_XL; en RTX 3090 (24 GB) igual; en GPUs de 16 GB con IQ4_XS o Q3_K_XL; en GPUs de 12 GB con IQ2_M o Q2_K_XL, con degradación notable.
- Opciones de despliegue: llama.cpp (llama-server), y para el modelo base sin cuantizar, vLLM y SGLang en sus ramas principales, además de transformers.
- Latencia y throughput estimados: no disponible en la información proporcionada. Las mediciones de la model card se realizaron en NVIDIA GB10 con llama.cpp (-ngl 99), pero no se reportan cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash (base) | ~30B totales, ~3B activos | No disponible | SWE-bench Verified 59,2; τ²-Bench 79,5 | No disponible en la información | Hugging Face (zai-org) |
| Qwen3-30B-A3B-Thinking-2507 | ~30B totales (MoE) | No disponible | AIME 25 85,0; LCB v6 66,0 | No disponible | Hugging Face |
| GPT-OSS-20B | ~20B | No disponible | AIME 25 91,7; SWE-bench Verified 34,0 | No disponible | No disponible |

La versión cuantizada de hletrd mantiene las capacidades del modelo base pero elimina los rechazos, lo que la diferencia de las alternativas en comportamiento de seguridad más que en rendimiento bruto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada. Al ser una versión abliterada, es esperable que el modelo reproduzca contenido dañino o sesgado que el modelo base rechazaría, aunque no se han publicado evaluaciones específicas de sesgo.
- Riesgo de alucinación: no disponible en la información proporcionada; los modelos de la familia GLM presentan el riesgo habitual de alucinación en tareas de conocimiento factual, no cuantificado en la información disponible.
- Limitaciones de contexto o idioma: no se especifican los idiomas soportados en la información proporcionada. La longitud de contexto del modelo base no está confirmada; el ejemplo de llama-server usa 16384 tokens.
- Restricciones de licencia para uso comercial: la licencia declarada es MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base zai-org/GLM-4.7-Flash, cuya licencia no se detalla en la información proporcionada.
- Caveats para producción: la abliteración elimina los mecanismos de rechazo (0,0 % en HarmBench), lo que implica riesgos legales y éticos si se despliega en aplicaciones de cara al público sin filtros adicionales. Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M) degradan notablemente la calidad (top-1 de 69,99 % en IQ2_M). El repositorio ocupa 170,6 GB, por lo que descargar solo el archivo de la cuantización deseada es recomendable. La model card indica que vLLM y SGLang solo soportan el modelo base en sus ramas principales, no esta versión GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Blog técnico de GLM-4.7: https://z.ai/blog/glm-4.7
- Informe técnico GLM-4.5 (arXiv): https://arxiv.org/abs/2508.06471
- Documentación de la API de Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Chat de GLM-4.7: https://chat.z.ai
- Documentación de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Repositorio GitHub de GLM-4.5: https://github.com/zai-org/GLM-4.5
- Comunidad Discord: https://discord.gg/QR7SARHRxK
- BENCHMARKS.md: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/NOTICE
