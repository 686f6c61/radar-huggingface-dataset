# KRAFTON/Raon-1-mini-nvfp4

## Resumen

Raon-1 mini NVFP4 es la versión cuantizada a 4 bits en formato NVFP4 del modelo Raon-1 mini, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado desde cero por KRAFTON AI. El modelo base cuenta con 28,8 mil millones de parámetros totales y 4,3 mil millones de parámetros activos por token, y está diseñado específicamente para destacar en conversación en coreano y en tareas agénticas. Esta variante NVFP4 está pensada para su ejecución en vLLM sobre una única GPU.

La arquitectura es híbrida: combina 18 capas de Raon Delta Attention (RDA), una atención lineal de estado fijo, con 7 capas de Gated MLA que mantienen caché KV. Esta disposición reduce drásticamente el coste de memoria del contexto largo, permitiendo soportar de forma nativa hasta 262.144 tokens. La cuantización NVFP4 permite ejecutar el modelo con la ventana de contexto completa de 256K en aproximadamente 20 GiB de VRAM.

El modelo es relevante ahora porque ofrece un equilibrio poco habitual entre tamaño total, parámetros activos y eficiencia de memoria, con licencia Apache 2.0, soporte de decodificación especulativa mediante un modelo draft DFlash2 y seis niveles de esfuerzo de razonamiento configurables por petición. El repositorio tiene acceso restringido mediante solicitud (gated) y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (18 capas Raon Delta Attention + 7 capas Gated MLA), sin codificación posicional (NoPE) |
| Parametros totales | 28,8B (según model card); 15.084.118.242 parámetros en los safetensors del repo cuantizado |
| Parametros activos | 4,3B (6 expertos enrutados + 1 compartido de 128) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, formato modelopt_fp4, etiquetado como 8-bit en los tags); el modelo base también ofrece MXFP8 |
| Idiomas soportados | Coreano, inglés, japonés, chino, español, francés y tailandés (idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4) |

## Arquitectura y entrenamiento

Raon-1 mini emplea una arquitectura transformer híbrida de 25 capas con 2.560 de dimensión oculta, 40 cabezas de atención y un vocabulario de 259.840 tokens con LM head no atada. De las 25 capas, 18 son de Raon Delta Attention (RDA), una variante que desacopla las compuertas de borrado y escritura de Kimi Delta Attention para mejorar el rendimiento en contexto largo, y solo 7 son capas Gated MLA que mantienen caché KV (unos 8 KiB por token en BF16). La capa de alimentación directa del primer nivel tiene un tamaño intermedio de 12.032, mientras que cada experto tiene 1.088. La función de activación es SiTU-GLU y las conexiones residuales usan Raon-mHC con 4 flujos, una optimización computacional de las hyper-connections con restricción de variedad de DeepSeek. El modelo no usa codificación posicional (NoPE).

El modelo fue entrenado desde cero por KRAFTON AI, con datos multilingües en coreano, inglés, japonés, chino, español, francés y tailandés, con especial énfasis en coreano. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni especifica si se aplicaron fases de RLHF o DPO. Sí se documenta un modo de razonamiento integrado con seis niveles de esfuerzo (`none`, `low`, `medium`, `high`, `xhigh`, `max`) seleccionables por petición, y se proporciona un modelo draft DFlash2 para decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno, con especial rendimiento en coreano y capacidades sólidas en inglés.
- Razonamiento con modo de pensamiento integrado y seis niveles de esfuerzo configurables por petición.
- Razonamiento matemático y científico de alto nivel (resultados destacados en AIME 2026, HMMT Feb 2026 y GPQA Diamond).
- Ejecución de agentes y tool calling, con soporte declarado para Hermes Agent, Pi y OpenCode.
- Búsqueda y navegación multi-turno (benchmark BrowseComp Plus).
- Capacidades multilingües en siete idiomas: coreano, inglés, japonés, chino, español, francés y tailandés.
- Contexto largo nativo de hasta 262.144 tokens, viable en memoria gracias a la atención lineal híbrida.
- Decodificación especulativa acelerada mediante el draft model DFlash2.
- No se documentan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Atención al cliente en coreano: el modelo puede mantener conversaciones multi-turno extensas con contexto de hasta 262K tokens, lo que permite arrastrar historiales completos de cliente y documentación de producto sin truncar, con un rendimiento en coreano específicamente optimizado.
- Asistentes agénticos de automatización: gracias al soporte de tool calling y a la integración con Hermes Agent, Pi y OpenCode, se puede desplegar como núcleo de agentes que encadenan llamadas a herramientas en flujos de varios pasos.
- Razonamiento matemático y científico asistido: con los niveles de esfuerzo `high` o `max` y sus resultados en AIME y GPQA, es adecuado para tutores técnicos, verificación de cálculos y generación de explicaciones paso a paso.
- Análisis de documentos largos: la ventana de 262K tokens y la caché KV reducida permiten procesar contratos, informes o bases de código extensas en una sola pasada, con un coste de memoria contenido incluso en NVFP4.
- Búsqueda aumentada multi-turno: su rendimiento en BrowseComp Plus lo hace apto para pipelines de investigación que alternan consultas, lectura de fuentes y síntesis en varias rondas.
- Despliegue en una sola GPU con vLLM: la variante NVFP4 permite servir el modelo con contexto completo en aproximadamente 20 GiB de VRAM, lo que facilita entornos de producción con hardware limitado.
- Evaluación e investigación multilingüe: al cubrir siete idiomas y publicarse bajo Apache 2.0, sirve para experimentos comparativos de calidad lingüística entre coreano, inglés y lenguas europeas como el español.

## Benchmarks y rendimiento

| Benchmark | Raon-1 mini |
|---|---|
| AIME 2026 | 96,7 |
| HMMT Feb 2026 | 87,1 |
| GPQA Diamond | 86,0 |
| MultiChallenge | 64,9 |
| BrowseComp Plus | 55,9 |

La model card menciona comparaciones con Qwen3.6 35B-A3B, Gemma 4 26B-A4B, Flint (40B-A2.5B) e Inkling 2 Mini en los gráficos de highlights (AA-Omniscience, GPQA Diamond, IFBench, MultiChallenge, BrowseComp Plus, SWE-Verified, GDPVal y Chatbot Korean interno), pero los valores numéricos de esos modelos no están disponibles en la información proporcionada. Tampoco se detallan resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GiB para inferencia con la ventana completa de 256K tokens en NVFP4, según la model card.
- El tamaño del repositorio es de 17,6 GB, lo que orienta el requisito mínimo de memoria para cargar los pesos cuantizados.
- GPU recomendadas: no se especifican modelos concretos; la model card indica ejecución en una única GPU compatible con NVFP4 en vLLM.
- Encaje en GPU de consumo: no confirmado en la información disponible; 20 GiB de VRAM supera la capacidad de la mayoría de tarjetas de consumo actuales de 16 GB, por lo que encajaría en tarjetas de 24 GB o superiores solo si el soporte NVFP4 de vLLM lo permite.
- Opciones de despliegue: vLLM es el runtime documentado para esta variante NVFP4; el modelo base ofrece también MXFP8. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Aceleración: se proporciona un draft model DFlash2 para decodificación especulativa, que reduce la latencia de generación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1 mini (NVFP4) | 28,8B / 4,3B | 262.144 | Apache 2.0 | Hugging Face, acceso bajo solicitud |
| Qwen3.6 35B-A3B | 35B / 3B (según nomenclatura) | no disponible | no disponible | no disponible |
| Gemma 4 26B-A4B | 26B / 4B (según nomenclatura) | no disponible | no disponible | no disponible |
| Flint | 40B / 2,5B (según nomenclatura) | no disponible | no disponible | no disponible |
| Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables se citan en los gráficos de la model card, pero no se dispone de sus especificaciones detalladas ni de los valores numéricos de la comparación en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está sujeto a acceso restringido (gated): es necesario solicitar permiso y facilitar nombre, afiliación, puesto, país y uso previsto antes de descargar los pesos.
- La model card no documenta sesgos conocidos; al estar entrenado con énfasis en coreano, el comportamiento en otros idiomas puede ser desigual pese a cubrir siete lenguas.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad más allá de AA-Omniscience en los gráficos comparativos.
- Los benchmarks de razonamiento (AIME, HMMT, GPQA) se obtuvieron presumiblemente con el nivel de esfuerzo máximo, por lo que el rendimiento en modos `none` o `low` será inferior; no se detallan por nivel.
- La cuantización NVFP4 puede introducir degradación de calidad frente al modelo base en BF16 o MXFP8; no se han publicado métricas de esa pérdida.
- El soporte de NVFP4 depende de vLLM y de hardware compatible; no se garantiza su funcionamiento en otros runtimes.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del acceso gated y las obligaciones de atribución en uso comercial.
- No se dispone de información sobre el volumen ni la composición del dataset de entrenamiento, lo que limita la evaluación de riesgos de contaminación de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRAFTON/Raon-1-mini-nvfp4
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Página de KRAFTON AI: https://krafton.ai/en/
- Organización en Hugging Face: https://huggingface.co/KRAFTON
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- X de KRAFTON AI: https://x.com/Krafton_AI
- Discord de la comunidad: https://discord.gg/sDG7mmZPnc
- Playground de Raon-1 mini: https://raon-console.krafton.ai/playground/guest
- Web corporativa de KRAFTON: https://www.krafton.com/en/
