# empiriolabsai/Muse-Glimmer-30B

## Resumen

Muse Glimmer-30B es un modelo de lenguaje causal de aproximadamente 29,6 mil millones de parámetros con un codificador de percepción dedicado, desarrollado por Meta Superintelligence Lab y publicado en agosto de 2026 bajo licencia Apache 2.0. Está destilado a partir de Muse Spark y diseñado específicamente para tareas agénticas autónomas en hardware de consumo, integrando razonamiento multi-paso, uso fiable de herramientas, comprensión multimodal y recuperación ante fallos en un único modelo que funciona localmente sin infraestructura en la nube.

El repositorio de Hugging Face analizado (`empiriolabsai/Muse-Glimmer-30B`) es un espejo sin modificaciones del original `meta-models/Muse-Glimmer-30B`, con archivos idénticos en nombre, tamaño y SHA-256. El modelo emplea una arquitectura transformer causal densa con atención local/global intercalada, ventana deslizante de 2048 tokens y un contexto máximo superior a 131.072 tokens. Incorpora un codificador visual ViT-G/14 de ~1,8B parámetros, lo que permite entrada intercalada de texto e imagen.

Su relevancia actual radica en que demuestra que un modelo agéntico multimodal de 30B puede ejecutarse en GPUs de consumo de 24-32 GB mediante cuantización a 4 bits, con degradación mínima (0,2-1,0% en 15 benchmarks) y aceleración por decodificación especulativa con un modelo borrador basado en DFlash.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parámetros totales | ~29,6B (29.776.626.688 según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantización | Full precision, K-Quant-Dynamic (32 GB VRAM), K-Quant-17GB (24 GB VRAM) |
| Idiomas soportados | Más de 100 idiomas (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimensión oculta de 6656, patrón de atención [Local, Local, Local, Global] repetido, ventana deslizante de 2048 tokens y atención con compuertas (gated attention). Usa GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1), dimensión de cabeza 128, FFN de tipo SwiGLU con dimensión intermedia de 19.968 y codificación posicional RoPE (θ = 500.000) solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales). El codificador de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y patch size 14, con hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento provienen de contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 4 de enero de 2026. La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF/DPO. Como innovaciones técnicas destacan la decodificación especulativa mediante un modelo borrador DFlash (5 capas, bloque de 16 tokens, atención deslizante de 2048 en todas las capas, 32 cabezas Q / 8 KV, capas de características en las posiciones 1, 13, 25, 37 y 49 de las 52 del modelo principal) y la compatibilidad con scaffolds agénticos como OpenClaw y Hermes Agent.

## Capacidades

- Generación de texto y razonamiento multi-paso con cadenas de razonamiento sobre horizontes largos.
- Comprensión multimodal de entrada: texto e imágenes intercaladas (capturas de pantalla, gráficos, documentos) mediante el codificador de percepción.
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos extendidos.
- Recuperación ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Compatibilidad con scaffolds de orquestación agéntica (OpenClaw, Hermes Agent y otros patrones).
- Esfuerzo de razonamiento controlable: distintas intensidades para equilibrar calidad y velocidad.
- Capacidades multilingües entrenadas en más de 100 idiomas.
- Finalización de tareas agénticas de extremo a extremo evaluada en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench.

## Casos de uso

- Agentes autónomos de resolución de incidencias de software: el modelo puede escribir, depurar y corregir código dentro de un scaffold (evaluado en SWE-Bench), con recuperación ante fallos de herramientas y contexto de 131k tokens para mantener el estado del repositorio.
- Automatización de flujos con herramientas externas: gracias al function calling con esquemas precisos y a MCP-Atlas, puede orquestar llamadas a APIs y servicios en pipelines multi-paso.
- Análisis de documentos y capturas de pantalla: el codificador ViT-G/14 permite interpretar gráficos, tablas e interfaces junto al texto de la conversación, útil para agentes de soporte que leen pantallas de usuario.
- Búsqueda profunda y síntesis de información: entrenado en DeepSearch QA, puede encadenar consultas, leer resultados y sintetizar respuestas con razonamiento multi-paso.
- Despliegue local en estación de trabajo: con cuantización K-Quant-17GB cabe en 24 GB de VRAM (por ejemplo, RTX 4090) manteniendo tareas agénticas con degradación del 1,0%, sin depender de la nube.
- Asistencia multilingüe en atención al cliente: con más de 100 idiomas de entrenamiento y contexto largo, gestiona conversaciones multi-turno con historial extenso.
- Prototipado de agentes en portátiles Apple Silicon: la model card menciona mediciones de velocidad en MacBook M4-Max y M5-Max con el drafter cuantizado.

## Benchmarks y rendimiento

La model card menciona evaluación en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no publica cifras numéricas de resultados en la información disponible. Sí se publican métricas de degradación por cuantización:

| Configuración | Degradación media (15 benchmarks) | Hardware objetivo |
|---|---|---|
| Full precision | — | 64 GB VRAM |
| K-Quant-Dynamic | 0,2% | 32 GB VRAM |
| K-Quant-17GB | 1,0% | 24 GB VRAM |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 64 GB en precisión completa; 32 GB con K-Quant-Dynamic; 24 GB con K-Quant-17GB (pesos del LM por debajo de 20 GB, dejando margen para KV cache, codificador de percepción y drafter).
- GPU recomendadas: A100/H100 de 80 GB para precisión completa; GPUs de 32 GB (p. ej. RTX 5090 o A100 de 40 GB) para K-Quant-Dynamic; GPUs de 24 GB (RTX 4090) para K-Quant-17GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con K-Quant-17GB y en GPUs de 32 GB con K-Quant-Dynamic.
- Despliegue: librería transformers con safetensors; la model card menciona compatibilidad con endpoints; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: la model card anuncia aceleración mediante decodificación especulativa DFlash (bloques de 16 tokens por pasada) y mediciones en MacBook M4-Max y M5-Max, pero las cifras concretas no están disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada que permitan una comparación rigurosa. Como referencia estructural, se indica lo conocido de este modelo frente a la categoría:

| Modelo | Parámetros | Contexto | Modalidad | Licencia |
|---|---|---|---|---|
| Muse Glimmer-30B | ~29,6B | 131.072+ | Texto + imagen | Apache 2.0 |
| Alternativas de ~30B densas | no disponible | no disponible | no disponible | no disponible |

No disponible para una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no documenta tasas específicas.
- Sesgos conocidos: no documentados en la información disponible; los datos de entrenamiento incluyen contenido de productos de Meta y proveedores externos, lo que puede introducir sesgos no caracterizados.
- El repositorio analizado es un espejo no oficial de terceros (`empiriolabsai`); para producción conviene verificar contra el repositorio original `meta-models/Muse-Glimmer-30B` y el commit referenciado.
- La cuantización K-Quant-17GB introduce una degradación media del 1,0% en 15 benchmarks; aceptable para muchas tareas pero a validar en el caso de uso concreto.
- El corte de conocimiento es el 4 de enero de 2026; no hay información sobre actualizaciones posteriores.
- Aunque la licencia es Apache 2.0, la model card no detalla restricciones adicionales de uso comercial; conviene revisar los términos del repositorio original.
- No se detallan limitaciones específicas de idioma dentro de los más de 100 soportados, ni el rendimiento relativo por idioma.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/empiriolabsai/Muse-Glimmer-30B
- Repositorio original: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper de DFlash (decodificación especulativa por difusión de bloques): https://arxiv.org/abs/2602.06036
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
