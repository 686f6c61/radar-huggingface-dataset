# empiriolabsai/Muse-Glimmer-30B-assistant

## Resumen

Muse Glimmer 30B es un modelo de lenguaje causal denso de aproximadamente 29.600 millones de parametros, desarrollado por Meta Superintelligence Lab y publicado en agosto de 2026 bajo licencia Apache 2.0. El repositorio analizado (`empiriolabsai/Muse-Glimmer-30B-assistant`) es un espejo sin modificaciones del original `meta-models/Muse-Glimmer-30B-assistant`, con identico contenido fichero a fichero y SHA-256. El modelo esta disenado especificamente para tareas agenticas autonomadas ejecutables en hardware de consumo, combinando razonamiento multi-paso, uso fiable de herramientas, comprension multimodal y recuperacion ante fallos en un unico modelo local sin dependencia de la nube.

La arquitectura es un transformer causal denso con atencion hibrida local/global (patron [Local, Local, Local, Global] repetido), ventana deslizante de 2048 tokens, atencion con compuertas y GQA con ratio 16:1 (32 cabezas de consulta, 2 de clave-valor). Incorpora un encoder de percepcion ViT-G/14 de aproximadamente 1.800 millones de parametros para entrada de imagenes intercaladas con texto. La longitud de contexto declarada supera los 131.072 tokens.

Su rasgo diferencial es la decodificacion especulativa mediante un modelo "drafter" basado en DFlash, que predice bloques completos de 16 tokens en una sola pasada directa y permite al modelo principal verificarlos en paralelo, acelerando la generacion sin alterar la calidad de salida. Ademas, esta optimizado para cuantizacion agresiva (4 bits) con degradacion minima, lo que permite ejecutarlo en GPUs de 24 GB o 32 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion ViT-G/14 |
| Parametros totales | ~29,6B (incluye encoder de vision) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | Full precision, K-Quant-Dynamic (~32 GB), K-Quant-17GB (~24 GB) |
| Idiomas soportados | Mas de 100 idiomas (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido, ventana deslizante 2048 |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA ratio 16:1) |
| Dimension de cabeza | 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen; salida: texto |
| Fecha de corte de conocimiento | 4 de enero de 2026 |
| Tamano del repo | 5,1 GB |

## Arquitectura y entrenamiento

El modelo emplea un transformer causal denso de 52 capas con dimension oculta de 6656 y FFN SwiGLU de dimension intermedia 19.968. La atencion sigue un patron hibrido que alterna tres capas locales con ventana deslizante de 2048 tokens por cada capa global, lo que reduce el coste computacional en contextos largos manteniendo acceso global periodico. Usa atencion con compuertas y GQA con ratio 16:1, y RoPE con theta de 500.000 aplicado unicamente en las capas locales. El encoder de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y patch de 14 pixeles, con aproximadamente 1.800 millones de parametros, que admite hasta 4.096 tokens visuales por imagen.

El modelo se presenta como destilado de Muse Spark y entrenado sobre contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curado por redes de proveedores externos y personal de Meta. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni especifica si se aplicaron fases de RLHF o DPO. La innovacion tecnica mas destacada es el drafter DFlash: un modelo auxiliar de difusion por bloques que propone bloques de 16 tokens en una sola pasada directa, verificados en paralelo por el modelo principal, lo que acelera la decodificacion manteniendo la misma calidad de salida. El modelo tambien soporta niveles de esfuerzo de razonamiento configurables para equilibrar calidad y velocidad.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extendidos.
- Uso fiable de herramientas (tool calling / function calling) con esquemas precisos a lo largo de flujos prolongados.
- Ejecucion de tareas agenticas de extremo a extremo, incluida escritura y depuracion de codigo dentro de scaffolds.
- Recuperacion ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Entrada multimodal intercalada de texto e imagenes (capturas de pantalla, graficos, documentos) mediante encoder de percepcion dedicado.
- Compatibilidad con patrones de orquestacion agentica como OpenClaw y Hermes Agent.
- Esfuerzo de razonamiento controlable para ajustar la relacion calidad/velocidad.
- Capacidades multilingues en mas de 100 idiomas.
- Decodificacion especulativa integrada mediante drafter DFlash para generacion acelerada.

## Casos de uso

- Agentes autonomos de resolucion de tareas de software: el modelo puede operar dentro de scaffolds tipo SWE-Bench, escribir parches, ejecutar pruebas y depurar errores de forma iterativa, apoyandose en su ventana de 131.072 tokens para mantener el estado del repositorio y el historial de intentos.
- Automatizacion de flujos con herramientas externas: gracias al tool calling con esquemas precisos y a la recuperacion ante fallos, puede encadenar llamadas a APIs, reintentar ante respuestas inesperadas y completar flujos multi-turno sin intervencion humana.
- Asistencia en escritorio local sin conexion: al ejecutarse en GPUs de 24-32 GB con cuantizacion de 4 bits, es adecuado para agentes que interpretan capturas de pantalla y documentos del usuario en entornos sin acceso a red.
- Analisis de documentos y graficos: el encoder de percepcion permite procesar hasta 4.096 tokens visuales por imagen, habilitando la extraccion de datos de tablas, diagramas y PDFs escaneados combinados con razonamiento textual.
- Atencion al cliente multi-turno: su contexto largo y su capacidad de mantener planes coherentes permiten gestionar conversaciones extensas con historial completo y derivacion a herramientas internas de consulta.
- Generacion y revision de codigo en pipelines de CI/CD: puede integrarse como agente de revision que lee diffs, ejecuta pruebas mediante tool calling y propone correcciones, con el drafter DFlash reduciendo la latencia en produccion.
- Investigacion y busqueda profunda (DeepSearch QA): capaz de planificar busquedas multi-paso, sintetizar hallazgos y mantener trazabilidad de fuentes a lo largo de contextos extensos.

## Benchmarks y rendimiento

La model card menciona evaluaciones en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero no proporciona cifras numericas concretas en la informacion disponible. Los unicos datos cuantitativos publicados son las tasas de degradacion por cuantizacion:

| Configuracion | Precision completa | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| Degradacion (% sobre 15 benchmarks) | - | 0,2% | 1,0% |
| Hardware objetivo | 64 GB VRAM | 32 GB VRAM | 24 GB VRAM |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~64 GB en precision completa; ~32 GB con K-Quant-Dynamic; ~24 GB con K-Quant-17GB (deja espacio para KV cache, encoder de vision y drafter).
- GPU recomendadas: A100 80 GB o H100 para precision completa; RTX 4090 (24 GB), RTX 5090 o GPUs de 32 GB para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con K-Quant-17GB y en GPUs de 32 GB con K-Quant-Dynamic.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras concretas; la decodificacion especulativa DFlash acelera la generacion respecto a la decodificacion token a token manteniendo la calidad.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numerico de este modelo ni de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A modo estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 30B | ~29,6B (denso) | 131.072+ | Apache 2.0 | Hugging Face (original y espejo) |
| Alternativas de ~30B denso con vision | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio analizado es un espejo no oficial; la fuente autoritativa es `meta-models/Muse-Glimmer-30B-assistant`.
- No se detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos.
- Riesgo de alucinacion inherente a modelos de lenguaje; la model card no documenta mitigaciones especificas.
- La cuantizacion a 4 bits introduce una degradacion de hasta el 1,0% en 15 benchmarks, aceptable pero no nula.
- El corte de conocimiento es el 4 de enero de 2026; informacion posterior no esta cubierta.
- Aunque declara soporte de mas de 100 idiomas, no se publican evaluaciones por idioma; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datos de entrenamiento de terceros mencionados en la model card.
- El pipeline declarado es `image-text-to-text` y la salida es solo texto; no soporta generacion de imagenes ni audio.

## Enlaces

- Repositorio espejo: https://huggingface.co/empiriolabsai/Muse-Glimmer-30B-assistant
- Repositorio original: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
