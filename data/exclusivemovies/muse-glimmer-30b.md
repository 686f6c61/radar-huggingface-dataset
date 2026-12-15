# ExclusiveMovies/Muse-Glimmer-30B

## Resumen

Muse Glimmer-30B es un modelo de lenguaje causal denso de unos 29,6 mil millones de parámetros con un codificador de percepción visual dedicado (~1,8B, ViT-G/14), desarrollado por Meta Superintelligence Lab y publicado en agosto de 2026 bajo licencia Apache 2.0. El modelo se presenta como un destilado de Muse Spark, orientado específicamente a tareas agénticas autónomas ejecutadas en hardware de consumo, sin requerir infraestructura en la nube ni acceso a red.

Su propuesta diferencial es integrar en un único modelo razonamiento multi-paso, uso fiable de herramientas, comprensión multimodal (texto e imagen intercalados) y recuperación ante fallos de llamadas a herramientas. Emplea una arquitectura de atención con patrón repetido [Local, Local, Local, Global] con ventana deslizante de 2048 tokens, atención con compuertas (gated attention) y GQA con ratio 16:1, con una longitud de contexto de 131.072 tokens o más.

Es relevante ahora porque combina una ventana de contexto muy amplia, capacidad multimodal y soporte agéntico en un tamaño que cabe en GPUs de consumo de 24-32 GB mediante cuantización de 4 bits, con decodificación especulativa basada en un modelo borrador DFlash que acelera la generación entre 1,5x y 3,1x según el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual de ~1,8B); 29.776.626.688 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | K-Quant-Dynamic (objetivo 32 GB VRAM), K-Quant-17GB (objetivo 24 GB VRAM); pesos completos en precisión completa para 64 GB VRAM |
| Idiomas soportados | Entrenado con datos de más de 100 idiomas (lista detallada no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales de arquitectura: dimensión oculta 6656, 52 capas, ventana deslizante 2048, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), máximo de 4.096 tokens visuales por imagen, corte de conocimiento el 4 de enero de 2026.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con un patrón de atención que alterna tres capas locales y una global, ventana deslizante de 2048 tokens, atención con compuertas y GQA con ratio 16:1. El codificador de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y tamaño de parche 14, que permite entrada de texto e imagen intercalados con salida exclusivamente textual. El modelo se describe como destilado de Muse Spark.

Los datos de entrenamiento son multimodales, procedentes de fuentes públicas, de terceros y de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. No se especifica el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovación técnica destacada es la decodificación especulativa mediante un borrador DFlash: un modelo de difusión por bloques que predice bloques de 16 tokens en un único forward pass (5 capas de borrador, atención deslizante de 2048 en todas las capas, 32 cabezas de consulta y 8 de clave/valor, longitud de secuencia 131.072, capas de características ocultas uniformes sobre las capas {1, 13, 25, 37, 49} de 52), que el modelo principal verifica en paralelo. Se ofrecen versiones cuantizadas del borrador para reducir el consumo de memoria.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extensos.
- Comprensión multimodal de entrada: texto e imagen intercalados (capturas de pantalla, gráficos, documentos) mediante el codificador de percepción.
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos extendidos.
- Recuperación ante fallos: diagnóstico de errores en llamadas a herramientas y reintento en lugar de detención.
- Compatibilidad con andamiajes agénticos como OpenClaw y Hermes Agent, y otros patrones de orquestación.
- Esfuerzo de razonamiento controlable: distintos niveles de intensidad para equilibrar calidad y velocidad.
- Multilingüe: entrenado con datos de más de 100 idiomas.
- Capacidad de finalización de tareas agénticas de extremo a extremo, evaluada en benchmarks como DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench.

## Casos de uso

- Agentes de desarrollo de software: el modelo puede escribir, depurar y corregir código dentro de andamiajes agénticos, con recuperación ante fallos de herramientas y contexto de 131.072 tokens para manejar repositorios y sesiones largas.
- Automatización de atención al cliente multi-turno: gestiona conversaciones extensas con memoria de contexto amplia y puede invocar herramientas de consulta de pedidos o sistemas internos mediante function calling.
- Análisis de documentos y capturas de pantalla: gracias al codificador visual puede interpretar gráficos, tablas e interfaces junto con el texto de la conversación, útil para extracción de datos o soporte técnico.
- Búsqueda profunda y respuesta a preguntas: su evaluación en DeepSearch QA indica aptitud para tareas de investigación multi-paso con uso de herramientas de búsqueda.
- Ejecución local de agentes en portátil o estación de trabajo: con la cuantización K-Quant-17GB cabe en 24 GB de VRAM, permitiendo agentes autónomos sin conexión a red ni costes de API.
- Orquestación de flujos MCP: soporta esquemas de herramientas precisos y patrones de orquestación como OpenClaw o Hermes Agent, adecuado para integrar servidores MCP en pipelines internos.
- Asistentes de análisis con razonamiento controlable: el ajuste de esfuerzo de razonamiento permite elegir entre respuestas rápidas para consultas simples y razonamiento profundo para tareas complejas.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona evaluación en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no incluye las puntuaciones.

Sí se publican datos de degradación por cuantización y de velocidad de generación:

| Configuracion | Degradacion media* | Hardware objetivo |
|---|---|---|
| Precisión completa | — | 64 GB VRAM |
| K-Quant-Dynamic | 0,2% | 32 GB VRAM |
| K-Quant-17GB | 1,0% | 24 GB VRAM |

*Media de métricas de precisión en 15 benchmarks comunes.

| GPU | Sin especulación (tok/s) | Con DFlash (tok/s) | Aceleración |
|---|---|---|---|
| Nvidia RTX 5090 | 74,9 | 233,4 | 3,1x |
| Apple M4 Max | 23,7 | 37,8 | 1,5x |
| Apple M5 Max | 26,6 | 50,2 | 1,8x |

Mediciones con tamaño de lote 1 y decodificación greedy sobre un conjunto diverso de prompts.

## Requisitos de hardware

- VRAM estimada: 64 GB en precisión completa; 32 GB con K-Quant-Dynamic; 24 GB con K-Quant-17GB (deja margen para caché KV, codificador visual y borrador de decodificación especulativa).
- GPU recomendadas: RTX 5090 (233,4 tok/s con DFlash), Apple M4 Max (37,8 tok/s) y M5 Max (50,2 tok/s). No se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o 32 GB con las cuantizaciones indicadas.
- Opciones de despliegue: librería transformers; el Hub indica compatibilidad con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: los valores de la tabla anterior (batch 1, greedy) sirven de referencia; el modelo se describe como suficientemente rápido para conversación fluida e interacción agéntica en tiempo real.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros, ni contexto, ni rendimiento de alternativas). No disponible.

## Limitaciones y advertencias

- Riesgo de alucinación: no se documenta en la model card; como modelo generativo de 30B, requiere verificación en tareas factuales.
- Sesgos conocidos: no se detallan; los datos de entrenamiento incluyen productos y servicios de Meta y proveedores externos, lo que puede introducir sesgos no documentados.
- Idiomas: se indica entrenamiento en más de 100 idiomas, pero no se publica lista ni evaluación por idioma; el rendimiento fuera de los idiomas principales puede degradarse.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se indican restricciones adicionales en la información disponible.
- La degradación por cuantización se mide como media en 15 benchmarks; tareas concretas pueden sufrir más de lo que indica el 1,0% de K-Quant-17GB.
- La fecha de corte de conocimiento es el 4 de enero de 2026; hechos posteriores no están cubiertos sin herramientas externas.
- El modelo solo genera texto; la salida multimodal (imagen, audio) no está soportada.
- Los datos de velocidad publicados son con lote 1 y decodificación greedy; el rendimiento en producción con lotes mayores puede diferir.
- El repositorio tiene 8 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/Muse-Glimmer-30B
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper de DFlash (decodificación especulativa): https://arxiv.org/abs/2602.06036
- Referencia adicional citada en los tags: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
