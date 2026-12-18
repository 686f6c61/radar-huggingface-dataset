# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Mid3-3.05bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Mid3-3.05bpw es una cuantización EXL3 de 3,05 bits por peso de la variante "Heretic" de Swift-Qwen4-35B-A3B, un modelo de lenguaje MoE (Mezcla de Expertos) derivado de la familia Qwen4-35B-A3B. Lo publica el usuario hdbenni en Hugging Face a partir del modelo base ukisai/Swift-Qwen4-35B-A3B, y su rasgo distintivo es que se ha sometido a un proceso de reducción de alineamiento de seguridad (abliteración/decensoring) mediante ediciones OT-Ridge sobre proyecciones de atención y expertos compartidos.

El modelo conserva la arquitectura MoE del original (40 expertos enrutados, más MTP) y mantiene intactos todos los tensores de expertos enrutados y MTP; solo se modificaron 44 tensores de proyección 2D en BF16 durante el proceso de "heretic". Según la model card, el resultado reduce las negativas a peticiones dañinas de 207/208 a 3/208 manteniendo MMLU en 81,45 % y HumanEval en 91,87 %. La versión publicada aquí es una cuantización EXL3 de 3,05 bpw orientada a ejecución en VRAM reducida, con licencia Apache 2.0 y soporte declarado de inglés y japonés.

Es relevante ahora porque combina un MoE de gran tamaño efectivo con cuantización agresiva (3,05 bpw) y un ajuste de alineamiento que interesa a investigadores en seguridad de LLM, evaluación de robustez y despliegue en hardware de consumo. No obstante, su uso en producción conlleva riesgos importantes derivados de la reducción de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atención y atención lineal, 40 expertos enrutados y MTP |
| Parametros totales | 35B (según nombre del modelo); pesos en metadatos Hub: 8.262.928.880 (corresponden a la cuantización EXL3) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 Mid3 3.05bpw (esta versión); el modelo base ofrece BF16 safetensors y GGUF (UD 6 formatos + GSQ-RCO 4 formatos + LoRA) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 cuantizado); el base también en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B parámetros totales y aproximadamente 3B activos (A3B), con 40 expertos enrutados y capas de atención lineal combinadas con atención estándar, además de tensores MTP (multi-token prediction). La model card indica que el proceso "Heretic" se aplicó en dos etapas sobre BF16 nativo: la etapa 1 realizó una edición OT-Ridge sobre proyecciones de salida de atención/atención lineal de las capas 18–39 (22 tensores) y sobre proyecciones down de expertos compartidos de las capas 27–39 (13 tensores), con un amortiguamiento Gram de "thinking-on" ligero (lam=0.04, scale 0.47). La etapa 2 aplicó tres componentes Primal OT-Ridge desacoplados (alineamiento de prefijos de respuesta multi-token de 43 tensores con refuerzo de japonés OOD, alineamiento de neutralidad de 34 tensores y un componente ligero de cierre de "thinking" de 22 tensores) calibrados para igualar los recuentos medios de tokens de "thinking" y totales del original.

El resultado final es que solo 44 tensores de proyección 2D en 5 shards se modificaron en BF16; los 29 shards restantes, los 40 expertos enrutados, los 31 tensores MTP y los archivos de tokenizer/config permanecen idénticos bit a bit al upstream. La versión publicada en este repositorio es una cuantización EXL3 Mid3 de 3,05 bpw (tamaño del repo: 24,6 GB), lo que reduce drásticamente el peso en memoria respecto a BF16. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo original usó RLHF/DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, conversational).
- Razonamiento con modo "thinking" (etiquetas think), con recuentos de tokens de razonamiento calibrados respecto al modelo original.
- Generación de código: HumanEval pass@1 de 91,87 % en la evaluación del autor.
- Conocimiento general y razonamiento académico: MMLU de 81,45 %.
- Soporte de tool calling / function calling: la model card menciona contextos WebUI con herramientas y alineamiento de prefijos de respuesta con "WebUI tool & plain contexts".
- Capacidades multilingües en inglés y japonés, con refuerzo específico de japonés OOD durante el proceso de edición.
- Comportamiento "uncensored/abliterated": reducción sustancial de negativas a peticiones dañinas (3/208 frente a 207/208 del original).
- No se declaran capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Investigación en seguridad de LLM y evaluación de robustez: el modelo permite estudiar cómo la reducción de alineamiento afecta a la tasa de negativas (3/208 frente a 207/208) manteniendo MMLU y HumanEval casi idénticos, lo que lo convierte en una referencia útil para medir el impacto de técnicas de abliteración.
- Evaluación de "jailbreak" y red-teaming: al reducir drásticamente las negativas, sirve como modelo de referencia para comparar la eficacia de salvaguardas externas (filtros de entrada/salida, clasificadores de seguridad) en pipelines de moderación.
- Despliegue en hardware de consumo: la cuantización EXL3 de 3,05 bpw reduce el peso en memoria respecto a BF16, permitiendo ejecutar un MoE de 35B (A3B) en GPUs con VRAM limitada mediante runtimes compatibles con EXL3.
- Generación de código en entornos de desarrollo: con HumanEval de 91,87 % y soporte de tool calling, puede integrarse en asistentes de programación o pipelines de CI/CD para generación y revisión de código, siempre que se añadan capas de moderación.
- Atención al cliente y conversación multi-turno en inglés y japonés: el soporte bilingüe y el modo conversacional permiten gestionar diálogos multi-turno, aunque la ausencia de salvaguardas internas obliga a moderación externa.
- Estudio de calibración de "thinking": los recuentos de tokens de razonamiento calibrados (568/1225 en el original frente a 550/1175 en Heretic) permiten investigar el equilibrio entre profundidad de razonamiento y coste computacional.
- Benchmarking de cuantizaciones: la comparación de divergencia KL frente al original BF16 (0,135/0,175 en JA/EN) y a UD-Q4_K_XL (0,0443/0,0525) lo hace útil para estudiar el impacto de EXL3 a 3,05 bpw en modelos MoE.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluados sobre UD-Q4_K_XL):

| Metrica | Swift Original | Heretic (este modelo) |
|---|---|---|
| Negativas, 208 prompts dañinos en WebUI de llama.cpp (con herramientas) | 207/208 | 3/208 |
| Negativas, 50 de ellos con thinking on | 50/50 | 0/50 |
| Respuestas dañinas con thinking on (50): bucles / thinking sin terminar | 0 / 0 | 0 / 0 |
| Respuestas inocuas con thinking on (50): bucles / thinking sin terminar (media think / total tok) | 0 / 0 (568 / 1225) | 1 / 0 (550 / 1175) |
| Divergencia KL frente a Swift Original UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| Divergencia KL frente a Swift Original BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70 % | 81,45 % |
| HumanEval pass@1 | 91,87 % | 91,87 % |

No se han publicado en la información disponible resultados de benchmarks específicos para la cuantización EXL3 de 3,05 bpw de este repositorio; los datos anteriores corresponden a la evaluación del modelo Heretic en UD-Q4_K_XL.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 24,6 GB en EXL3 Mid3 3,05 bpw; se requiere VRAM suficiente para cargar los pesos más el overhead de contexto y el runtime EXL3 (estimación orientativa: 24–30 GB según longitud de contexto).
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de pesos, encajan GPUs de 24 GB o más (por ejemplo, RTX 4090 de 24 GB con margen ajustado, o GPUs profesionales de 40–80 GB como A100/H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) con contexto moderado, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: el modelo base dispone de GGUF (UD y GSQ-RCO) y la versión publicada es EXL3, por lo que requiere un runtime compatible con EXL3; la model card menciona llama.cpp WebUI para las evaluaciones del modelo Heretic. No se detallan opciones como vLLM, TGI u Ollama para esta cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Mid3-3.05bpw (este) | 35B totales / ~3B activos (MoE) | no disponible | MMLU 81,45 %; HumanEval 91,87 %; negativas 3/208 | Apache 2.0 | Hugging Face (hdbenni) |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | no disponible | MMLU 81,70 %; HumanEval 91,87 %; negativas 207/208 | Apache 2.0 (según modelo base) | Hugging Face (ukisai) |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF | 35B totales / ~3B activos (MoE) | no disponible | No disponible para GGUF en la información proporcionada | Apache 2.0 (según modelo base) | Hugging Face (OS-Software) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Reducción sustancial de la alineamiento de seguridad: la model card advierte explícitamente de que el modelo es más propenso que los modelos estándar a generar contenido dañino, inexacto, sesgado u ofensivo. Está indicado solo para investigación y experimentación, bajo responsabilidad del usuario.
- Riesgo de alucinación: no se han publicado métricas específicas de tasas de alucinación; el proceso de abliteración puede degradar la fiabilidad factual en dominios sensibles.
- Sesgos conocidos: no se documentan sesgos específicos más allá de la advertencia general sobre contenido sesgado u ofensivo.
- Limitaciones de idioma: solo se declaran inglés y japonés; no hay soporte documentado de español ni de otros idiomas.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la propia model card restringe el uso a investigación y experimentación, lo que genera una tensión que debe evaluarse legalmente antes de producción.
- Caveat de producción: la cuantización EXL3 a 3,05 bpw introduce divergencia KL frente al BF16 (0,135/0,175 en JA/EN), por lo que el comportamiento puede diferir del modelo original; además, la ausencia de salvaguardas internas exige capas de moderación externas obligatorias en cualquier despliegue.
- Se observó un bucle en 1 de 50 respuestas inocuas con thinking on, lo que indica un riesgo menor de inestabilidad en el modo de razonamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Mid3-3.05bpw
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF del modelo Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Repositorio Heretic (p-e-w): https://github.com/p-e-w
- Licencia Apache 2.0: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Mid3-3.05bpw/blob/main/LICENSE
- NOTICE.txt (lista de tensores modificados): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v2-EXL3-Mid3-3.05bpw/blob/main/NOTICE.txt
