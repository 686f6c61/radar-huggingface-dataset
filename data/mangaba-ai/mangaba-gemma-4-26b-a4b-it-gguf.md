# mangaba-ai/Mangaba-Gemma-4-26B-A4B-it-GGUF

## Resumen
Mangaba-Gemma-4-26B-A4B-it-GGUF es una cuantización en formato GGUF del modelo google/gemma-4-26B-A4B-it, publicada por mangaba-ai dentro de su colección de modelos GGUF orientados a inferencia local. Se trata de la variante instruct (it) del Gemma 4 de 26B parámetros totales con arquitectura MoE de aproximadamente 4B parámetros activos (según la nomenclatura A4B del identificador), empaquetada para su ejecución con llama.cpp, LM Studio, Ollama y el gateway propio de Mangaba.

El propósito de esta pieza no es un modelo nuevo, sino una redistribución cuantizada y curada del base de Google, orientada a desarrolladores que necesitan ejecutar un modelo de ~26B en CPU o Apple Silicon sin depender de GPUs de datacenter. Incluye técnicas de cuantización con imatrix, que preservan mejor la calidad en cuantizaciones agresivas, y añade una capa de branding y soporte en portugués de Brasil.

Es relevante ahora porque los GGUF cuantizados del Gemma 4 MoE permiten desplegar modelos de calidad comparable a densos mucho mayores con una huella de memoria notablemente inferior, algo clave para despliegues on-premise y en mercados donde la soberanía de datos es un requisito, como el brasileño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura A4B; detalles exactos no disponibles) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (inferido del sufijo A4B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos como Q4_K_M, Q5_K_M, etc. no disponibles) |
| Idiomas soportados | pt (portugués de Brasil), en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base google/gemma-4-26B-A4B-it emplea una arquitectura transformer con mezcla de expertos (MoE), con aproximadamente 26B parámetros totales y del orden de 4B activos por token, según indica la nomenclatura del identificador. La familia Gemma 4 de Google se ofrece en variantes densas y MoE; esta es la variante instruct.

La model card de esta cuantización no aporta información sobre datos de entrenamiento (número de tokens, composición del dataset) ni sobre métodos de alineación como RLHF o DPO. La única información técnica adicional explícita es que la cuantización ha sido derivada de trabajo previo de la equipo Unsloth, con atribución mantenida, y que se ha utilizado imatrix (importance matrix) para mejorar la fidelidad de los pesos cuantizados. No se detallan innovaciones técnicas específicas del modelo base.

## Capacidades
- Generación de texto conversacional (pipeline: text-generation).
- Razonamiento y matemáticas según las capacidades del base Gemma 4 (no verificables en esta ficha por ausencia de benchmarks).
- Generación de código (capacidad heredada del base; no confirmada explícitamente en la documentación proporcionada).
- Multilingüe limitado a portugués (pt-BR) e inglés (en), según los metadatos de idioma.
- Compatible con endpoints (tag endpoints_compatible), lo que permite servir el modelo con gateways estándar.
- Soporte de tool calling, function calling, agentes y modo "thinking": no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Inferencia local en CPU o Apple Silicon: la cuantización GGUF permite ejecutar un modelo de ~26B parámetros con llama.cpp o LM Studio en un portátil moderno con 16-32 GB de RAM unificada, sin GPU dedicada, usando aproximadamente 4B parámetros activos por token.
- Atención al cliente en portugués de Brasil: al estar etiquetado como pt-BR, el modelo puede gestionar conversaciones multi-turno con usuarios brasileños en un despliegue on-premise, útil en empresas con requisitos de residencia de datos.
- Chatbot interno en empresas con soberanía de datos: Mangaba lo presenta expresamente para despliegues en datacenters brasileños con infraestructura propia; el modelo se serviría tras un gateway compatible con endpoints (Mangaba Gateway, LM Studio o llama.cpp server).
- Generación de documentación técnica bilingüe (pt/en): porque el modelo cubre ambos idiomas, es apropiado para traducir o redactar manuales y documentación entre portugués de Brasil e inglés en entornos de ingeniería.
- Asistente embebido en herramientas de escritorio: al caber en GGUF y ser compatible con llama-cpp-python y Ollama, puede integrarse en aplicaciones locales sin dependencia de la nube.
- Sacar modelos a producción con presupuesto reducido: la naturaleza MoE (~4B activos) permite mayor throughput por GPU que un denso de 26B, lo que lo hace adecuado para servir respuestas en tiempo real con hardware modesto (por ejemplo, A10G, L4 o dos RTX 4090).
- Prototipado e investigación en entornos sin red: al ser un GGUF autocontenido, los equipos pueden descargarlo una vez y ejecutarlo offline en máquinas de desarrollo, útil para entornos de laboratorio o con restricciones de salida a internet.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: no se indica tamaño por cuantización en la model card, pero el repo completo (con todas las cuantizaciones) ocupa 17,0 GB; una cuantización Q4_K_M típica de un MoE de ~26B suele rondar los 15-16 GB en disco, por lo que en memoria se necesitan aproximadamente 14-18 GB durante la inferencia con contexto moderado.
- GPU recomendadas: no disponibles de forma específica. Por tamaño, un modelo MoE de ~26B con ~4B activos puede cabe en una RTX 4090 (24 GB) en cuantizaciones de 4-6 bits; en A10G (24 GB), L4 (24 GB) o H100 (80 GB) para contextos más largos o mayor paralelismo.
- Consumer GPU: sí, cabe en RTX 4090 y RTX 3090 en cuantizaciones bajas; en Apple Silicon con 16 GB o más de memoria unificada puede ejecutarse, aunque el margen es ajustado según nivel de cuantización y contexto.
- Opciones de despliegue: llama.cpp (recomendado por el autor), LM Studio, Ollama y Mangaba Gateway; en general cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la documentación proporcionada. Con ~4B parámetros activos se espera un throughput sustancialmente mayor que un denso de 26B, pero no se aportan cifras concretas.

## Comparativa con modelos similares
No hay datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas. A título orientativo por categoría:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Gemma-4-26B-A4B-it-GGUF | ~25,2B | ~4B (A4B) | no disponible | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it (base) | ~25,2B | ~4B | no disponible | Apache-2.0 | Hugging Face (pesos originales) |
| Otros GGUF de la colección Mangaba AI | no disponible | no disponible | no disponible | Apache-2.0 (según modelo) | Hugging Face (colección) |
| Alternativas MoE ~25-30B con GGUF | no disponible | no disponible | no disponible | varía | Hugging Face |

No se dispone de datos de rendimiento comparable (MMLU, HumanEval, GSM8K) para ningún modelo de la tabla en la información aportada.

## Limitaciones y advertencias
- Idiomas limitados: solo portugués de Brasil e inglés están declarados; el rendimiento en castellano u otros idiomas no está garantizado.
- Datos del modelo base insuficientes: no se documenta la longitud de contexto, ni la composición de entrenamiento, ni los métodos de alineación (RLHF, DPO); los evaluadores deben consultar la model card de google/gemma-4-26B-A4B-it para ello.
- Riesgo de alucinación: no mitigado ni cuantificado en la información disponible; aplicable el riesgo habitual de modelos instruct.
- Cuantización: el formato GGUF introduce pérdida de precisión respecto al modelo base; el uso de imatrix atenúa pero no elimina esa pérdida. No se especifican niveles concretos de cuantización, por lo que el usuario debe elegir el archivo adecuado según su hardware.
- Licencia: Apache-2.0 permite uso comercial según la propia model card, pero el titular del copyright del modelo base es Google; conviene revisar los términos del base de forma independiente.
- Propiedad intelectual y branding: la model card declara la cuantización y el card como propiedad intelectual de Mangaba AI, con titularidad registrada a nombre del fundador y futura cesión a la empresa; esto no afecta al uso del modelo, pero sí a la reutilización del contenido del card.
- Atribución a Unsloth: la cuantización deriva de trabajo de Unsloth y se mantiene la atribución; debe conservarse dicha atribución al redistribuir.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan validar el modelo antes de elegir entre esta cuantización y otras alternativas; se recomienda evaluar con un conjunto propio antes de producción.
- Repositorio con 0 likes y ~1.400 descargas en el momento de la consulta: comunidad reducida, menor probabilidad de encontrar problemas o guías resueltos públicamente.

## Enlaces
- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección GGUF de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Organización Mangaba AI: https://huggingface.co/mangaba-ai
- Web corporativa: https://www.mangaba.ia.br
- Banner del proyecto: https://huggingface.co/spaces/mangaba-ai/README/resolve/main/faixa-gguf.png
