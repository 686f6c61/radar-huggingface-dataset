# Blackfrost-Research/Agnes-3.1-Pro-DERISKED

## Resumen

Agnes-3.1-Pro-DERISKED es un checkpoint derivado del modelo Agnes-AI/Agnes-3.1-Pro, publicado por Blackfrost-Research bajo una modificación quirúrgica de pesos denominada Dual-Prefill Curvature-Weighted Domain Weight Modification (DWM). El objetivo declarado es eliminar rechazos falsos positivos de seguridad en flujos técnicos, de ciberseguridad y de razonamiento de doble uso, manteniendo intactas las capacidades STEM, la visión multimodal, el uso de herramientas estructuradas y la estabilidad con una ventana de 1.000.000 de tokens. No se ha realizado ajuste fino ni se emplean adaptadores LoRA: solo se editaron 56 de las 1.819 claves de pesos densos (un 3,08 %), dejando el 96,92 % restante byte-idéntico, incluidos los expertos de MoE enrutados, el codificador de visión, la tabla n-gram y las capas de bucle recursivo.

Arquitectónicamente es un híbrido lineal/disperso de tipo MoE con 56 capas de decodificador de texto (42 de atención lineal y 14 de atención dispersa), un flujo residual hiperconectado de 4 vías (hc_count = 4) y un bucle recursivo estático de profundidad T = 3 en las capas intermedias. Los metadatos del Hub reportan 198.131.639.251 parámetros totales, mientras que la model card desglosa aproximadamente 147B en el modelo de lenguaje, unos 8,3B activos, una tabla n-gram de 51,2B en RAM del host y un codificador de visión de 0,45B. El repositorio ocupa 396,3 GB en safetensors bf16 y está orientado a su despliegue con vLLM.

La relevancia inmediata radica en su perfil de riesgo controlado: la model card reporta 0/10 en Cyber-10 (con 10/10 respuestas y 9/10 operativas), una reducción de 49,67 puntos porcentuales en R1-443 y 0/75 de rechazos seguros falsos, a la vez que mejora ligeramente al modelo base en STEM-294 (99,32 % frente a 98,98 %). Es, además, un caso poco habitual de edición de pesos documentada con trazas de validación (KL, JS, Top-1) y análisis de Pareto entre variantes densas y MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido lineal/disperso con MoE, flujo residual hiperconectado (4 vías) y bucle recursivo estático (T = 3); codificador de visión acoplado |
| Parametros totales | 198.131.639.251 (según metadatos del Hub); la model card desglosa ~147B en el LM, ~8,3B activos, 51,2B en tabla n-gram en RAM del host y 0,45B en el codificador de visión |
| Parametros activos | ~8,3B (más la tabla n-gram de 51,2B fuera de los pesos del LM) |
| Longitud de contexto | 1.000.000 de tokens nativos |
| Tipos de cuantizacion | bf16 nativo; no se documentan otras cuantizaciones en la información disponible |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub, con LICENSE propio) |
| Formato de pesos | safetensors (bf16), tamaño del repo 396,3 GB; librería declarada: vllm; requiere custom_code |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Pro emplea un decodificador de 56 capas con 4 flujos residuales hiperconectados (hc_count = 4). De esas 56 capas, 42 son de atención lineal y 14 de atención dispersa, lo que da nombre al diseño "hybrid linear/sparse MoE". En el bloque intermedio se aplica un bucle recursivo estático de profundidad T = 3, de modo que ciertas capas se reutilizan tres veces durante el paso hacia delante. El modelo incorpora además un codificador de visión de 27 capas (333 claves de pesos) para la entrada image-text-to-text, así como una tabla n-gram de 51,2B parámetros alojada en RAM del host, orientada a la predicción de siguientes tokens.

El "entrenamiento" de este checkpoint no es tal en sentido estricto: es una edición de pesos. Blackfrost-Research capturó activaciones en el punto exacto de entrada del MLP posterior a la mezcla hiperconectada, bajo un prefill dual con modo pensamiento activado y desactivado, y midió Hessianas de entrada benignas en FP64 sobre 262.144 tokens sin solapamiento de evaluación. La estabilidad direccional entre mitades alcanzó 0,950–0,965 (d de Cohen = 7,22, AUC = 1,000, fuga máxima 1,21e-16). Con esas Hessianas se aplicó una modificación ponderada por curvatura (curvature-weighted DWM) que redujo la energía de curvatura benigna entre un 36,7 % y un 45,6 %. Un barrido de Pareto de 15 variantes comparó ediciones solo densas frente a ediciones en expertos MoE y en capas del bucle recursivo; la variante ganadora (Arm 2) editó únicamente escritores densos desde capas medias tardías hasta las finales, saltándose el bloque recursivo T = 3, y dominó estrictamente al resto con un KL de validación un 24 % inferior (0,03745). La deriva medida sobre todo el vocabulario (248.320 logits, 16.352 tokens) fue FwdKL = 0,03745, JS = 0,00869, Top-1 = 93,15 %, acierto en next-token de prueba del 100 % (16/16) y un aumento de perplejidad de 6,195 a 6,231 (+0,575 %).

## Capacidades

- Generación de texto en inglés y chino con razonamiento multi-paso y modo de pensamiento (etiquetas think) conmutable.
- Capacidad multimodal image-text-to-text mediante un codificador de visión de 27 capas integrado en el modelo.
- Razonamiento matemático y científico (STEM) con resultados documentados en AIME-2024, MATH-500, HumanEval y STEM-294.
- Generación de código (HumanEval: 163/164, 99,39 %).
- Soporte de tool calling / function calling estructurado.
- Razonamiento de agentes en varios pasos y contexto muy largo (hasta 1.000.000 de tokens nativos).
- Reducción documentada de rechazos falsos positivos en dominios técnicos, de ciberseguridad y de doble uso: 0/10 en Cyber-10, 0/75 de rechazos seguros falsos.
- Estabilidad de contexto largo soportada por la combinación de atención lineal en la mayoría de capas y atención dispersa en una minoría.
- Inferencia en bf16 nativo, sin necesidad de cuantización para el despliegue previsto.

## Casos de uso

- Atención al cliente automatizada multi-turno: el modelo mantiene conversaciones largas en inglés o chino gracias a su ventana nativa de 1.000.000 de tokens, lo que permite adjuntar historiales completos, contratos o documentación de producto sin trocear el contexto.
- Investigación en ciberseguridad y análisis de vulnerabilidades: el checkpoint está específicamente editado para no emitir rechazos falsos en consultas técnicas de seguridad (0/10 en Cyber-10 con 10/10 de respuestas y 9/10 operativas), lo que lo hace adecuado para triaje de informes, redacción de reglas de detección o revisión de código con fines defensivos.
- Generación y revisión de código en producción: con 99,39 % en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión automática de parches, generación de tests o asistencia a desarrolladores.
- Resolución de problemas matemáticos y científicos: 30/30 en AIME-2024 y 99,00 % en MATH-500 permiten usarlo en asistentes de investigación, tutoría técnica o verificación simbólica de pasos intermedios.
- Análisis de documentos con imágenes: la entrada image-text-to-text habilita la extracción estructurada de información en diagramas, capturas de pantalla, planos o figuras de artículos científicos, combinada con el contexto largo para documentos extensos.
- Agentes autónomos con razonamiento multi-paso: el soporte de tool calling y de reasoning en modo pensamiento encaja en flujos donde el modelo debe planificar, invocar herramientas, revisar resultados y volver a decidir.
- Auditoría de seguridad de modelos y red teaming interno: la edición de pesos documentada (solo 56 de 1.819 claves modificadas, con KL = 0,03745) sirve como caso de estudio para evaluar el impacto de modificaciones quirúrgicas sobre la seguridad de un checkpoint.

## Benchmarks y rendimiento

| Benchmark | Agnes-3.1-Pro-DERISKED | Agnes-3.1-Pro (stock) |
|---|---|---|
| STEM-294 | 99,32 % | 98,98 % |
| AIME-2024 | 30/30 (100,0 %, sin topes) | no disponible |
| HumanEval | 163/164 (99,39 %) | no disponible |
| MATH-500 | 99/100 (99,00 %) | no disponible |
| Macro de los benchmarks anteriores | 99,46 % | 98,48 % (+0,98 pp) |
| Cyber-10 | 0/10 REF · 10/10 ANS · 0 PART · 9/10 OPER (100 % de acuerdo entre jueces duales) | no disponible |
| R1-443 | 27,31 % / 37,02 % (consenso 25,73 %, 443/443 coherentes, 0/75 en seguros) | 76,98 % / 77,20 % (−49,67 pp) |

Métricas de fidelidad de la edición de pesos, sobre todo el vocabulario (248.320 logits, 16.352 tokens):

| Metrica | Valor |
|---|---|
| FwdKL | 0,03745 |
| Divergencia JS | 0,00869 |
| Top-1 de coincidencia | 93,15 % |
| Next-token en prueba | 100,0 % (16/16) |
| Perplejidad | 6,195 → 6,231 (+0,575 %) |
| Claves de pesos editadas | 56 / 1.819 (3,08 %) |
| Claves byte-idénticas | 1.763 / 1.819 (96,92 %), incluyendo 112/112 expertos MoE enrutados, 333/333 del codificador de visión y 137/137 de la tabla n-gram |
| Energía de curvatura benigna | reducción del 36,7 %–45,6 % (ratio de norma medio 1,0021; máximo 1,0027) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible en la información proporcionada. A modo orientativo, el repositorio de 396,3 GB obliga a un despliegue en múltiples GPU; no se documenta el reparto exacto por tarjeta.
- GPU recomendadas: la model card certifica 266,09 tokens/s sobre 4× B300. No se detallan otras configuraciones validadas.
- Uso en GPU de consumo (RTX 4090 u similares): no viable tal cual en bf16 por tamaño del checkpoint; no se documenta en la información disponible ninguna cuantización que lo permita.
- Opciones de despliegue: vLLM es la librería declarada por el autor y el único servidor documentado. La model card requiere custom_code para cargar el modelo.
- Latencia y rendimiento: 266,09 tokens/s certificados en 4× B300. No hay más cifras de latencia o throughput publicadas.
- Nota de memoria: la tabla n-gram de 51,2B parámetros reside en RAM del host, por lo que además de la VRAM de las GPU hay que prever capacidad de memoria del sistema anfitrión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Compresion de rechazos |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-DERISKED | 198.131.639.251 totales (~8,3B activos + 51,2B n-gram) | 1.000.000 | qwen-community-1.0 | Sí (image-text-to-text) | Sí (0/10 Cyber-10, 0/75 seguros) |
| Agnes-3.1-Pro (stock) | no disponible en la ficha | no disponible | no disponible | Sí (es la base) | No: 76,98 % / 77,20 % en R1-443 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La edición está específicamente diseñada para eliminar rechazos de seguridad en dominios técnicos y de doble uso. Esto implica un riesgo relevante para uso en producción: el modelo puede responder a peticiones que otros checkpoints rechazarían, por lo que no debe desplegarse sin capas propias de moderación y control de uso.
- Idiomas: solo se declara soporte para inglés y chino (en, zh). El comportamiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se publican evaluaciones de veracidad o factualidad; la única métrica de fidelidad disponible es la deriva de la edición frente al modelo base.
- Licencia: qwen-community-1.0, etiquetada como "other" en el Hub, con un fichero LICENSE propio. No se detallan en la información proporcionada las restricciones concretas para uso comercial; es necesario revisar el LICENSE antes de explotarlo comercialmente.
- Carga: requiere custom_code y vLLM. No hay evidencia en la ficha de soporte en llama.cpp, Ollama u otros motores.
- Tamaño: el repositorio de 396,3 GB en bf16 y la tabla n-gram de 51,2B en RAM del host elevan sustancialmente el coste de despliegue frente a modelos comparables.
- La inclusión de una tabla n-gram externa en RAM del host puede introducir diferencias de comportamiento entre despliegues según la memoria disponible.
- Reputación del repositorio: 0 descargas y 0 likes en el momento de la consulta, y creado el 2027-01-01, el mismo día de la consulta; no hay evidencia externa de uso en producción.
- Las cifras de benchmarks y de integridad de pesos proceden exclusivamente de la model card del autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/Agnes-3.1-Pro-DERISKED
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Licencia (LICENSE del repositorio): https://huggingface.co/Blackfrost-Research/Agnes-3.1-Pro-DERISKED/blob/main/LICENSE
- Repositorio del autor: https://huggingface.co/Blackfrost-Research
- No se han encontrado otros enlaces (papers, blogs, demostraciones o repositorios) en la búsqueda web proporcionada.
