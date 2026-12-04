# exalandru/Muse-Glimmer-30B-assistant-MLX-6bit

## Resumen

Muse-Glimmer-30B-assistant-MLX-6bit es una conversión a MLX del "drafter" DFlash de Meta para el modelo Muse Glimmer 30B, cuantizada a 6 bits afines con tamaño de grupo 64. No se trata de un modelo generativo autónomo, sino de un modelo auxiliar de decodificación especulativa: propone bloques de tokens que el modelo objetivo verifica en paralelo. El resultado es que la salida es idéntica a ejecutar el modelo objetivo por sí solo; la precisión del drafter únicamente afecta a la tasa de aceptación de propuestas, es decir, a la velocidad.

El modelo original, Muse Glimmer 30B, es un transformer causal denso de aproximadamente 29.600 millones de parámetros con un encoder de percepción dedicado de unos 1.800 millones de parámetros (ViT-G/14). Está diseñado por Meta Superintelligence Lab para tareas agénticas autónomas en hardware de consumo, con soporte de razonamiento multi-paso, uso fiable de herramientas, comprensión multimodal y recuperación ante fallos. La ventana de contexto supera los 131.072 tokens y el conocimiento llega hasta el 4 de enero de 2026.

Esta conversión concreta, publicada por el usuario exalandru, pesa 2,1 GB en el repositorio y contiene 2.555.985.152 parámetros reales según los safetensors. Es relevante para desarrolladores que ejecutan Muse Glimmer o sus fine-tunes (como la familia DarkGlimmer) en Apple Silicon mediante oMLX, ya que permite acelerar la decodificación aproximadamente 1,5 veces en peticiones individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash: modelo de difusión por bloques (drafter de decodificación especulativa) sobre transformer denso causal |
| Parametros totales | 2.555.985.152 (drafter); modelo objetivo Muse Glimmer 30B: ~29,6B (incluye encoder de visión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072+ tokens (modelo objetivo); no especificado para el drafter |
| Tipos de cuantizacion | Afín 6 bits, group size 64 (36 capas lineales); pesos RMSNorm en BF16 |
| Idiomas soportados | Más de 100 idiomas (modelo objetivo); no disponible para el drafter |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter DFlash es un modelo de difusión por bloques que predice bloques completos de 16 tokens en un único forward pass. El modelo objetivo verifica esas propuestas en paralelo, aceptando los tokens correctos y corrigiendo los incorrectos. Esta técnica permite generar texto de forma significativamente más rápida que la generación token a token estándar, manteniendo una calidad de salida idéntica. La cuantización de esta conversión afecta únicamente a las 36 capas lineales (encoder.fc, atención q/k/v/o y MLP gate/up/down), manteniendo las RMSNorm en BF16. La fidelidad frente al drafter BF16, medida como similitud coseno sobre estados ocultos con entradas sintéticas, es de 0,9986 con un error relativo del 5,3%.

El modelo objetivo Muse Glimmer 30B es un transformer causal denso con 52 capas, dimensión oculta 6656, atención con patrón [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atención con compuertas, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968 y RoPE con theta 500.000 aplicado solo en capas locales. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales). El encoder de percepción es un ViT-G/14 de 50 capas, anchura 1536 y patch size 14, con hasta 4.096 tokens visuales por imagen. Los datos de entrenamiento provienen de contenido multimodal de fuentes públicas, terceros y productos de Meta, curados por redes de proveedores externos y personal de Meta. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decodificación especulativa: propone bloques de 16 tokens verificados en paralelo por el modelo objetivo, acelerando la generación sin alterar la salida.
- Generación de texto y razonamiento multi-paso: el modelo objetivo encadena razonamiento sobre horizontes largos y mantiene planes coherentes en flujos extendidos.
- Uso fiable de herramientas: maneja llamadas a funciones con esquemas precisos a lo largo de flujos prolongados.
- Recuperación ante fallos: diagnostica errores de herramientas y reintenta en lugar de detenerse.
- Comprensión multimodal: entrada de texto e imágenes intercaladas mediante el encoder de percepción (capturas de pantalla, gráficos, documentos).
- Compatibilidad con scaffolds agénticos: funciona con OpenClaw, Hermes Agent y otros patrones de orquestación.
- Esfuerzo controlable: soporta distintos niveles de razonamiento para equilibrar calidad y velocidad.
- Multilingüe: entrenado con datos de más de 100 idiomas.
- Capacidades especiales del objetivo: modo de razonamiento configurable, entrada de imagen y salida de texto.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: configurar este drafter en oMLX junto a un objetivo Muse Glimmer 30B (por ejemplo DarkGlimmer-30B-oQ4e, oQ6e u oQ8e) para obtener aproximadamente 1,5 veces más velocidad de decodificación en peticiones individuales sin cambiar la salida.
- Despliegue de agentes autónomos en portátiles: usar el objetivo con este drafter para ejecutar tareas agénticas de extremo a extremo (DeepSearch QA, MCP-Atlas, τ3-Bench, SWE-Bench) en hardware de consumo sin infraestructura cloud.
- Automatización de soporte técnico con herramientas: el objetivo invoca funciones con esquemas precisos y, gracias a la recuperación ante fallos, reintenta llamadas fallidas en flujos multi-turno de atención al cliente.
- Análisis de documentos y capturas: el encoder de percepción del objetivo procesa hasta 4.096 tokens visuales por imagen, útil para interpretar gráficos, pantallas y documentos junto a la conversación.
- Asistentes de código en pipelines de CI/CD: el objetivo escribe y depura código dentro de scaffolds, y el drafter reduce la latencia percibida en la generación de parches o revisiones.
- Investigación en decodificación especulativa: este checkpoint sirve para estudiar tasas de aceptación y fidelidad de cuantización en drafters DFlash sobre fine-tunes, comparando la similitud coseno reportada (0,9986) con el comportamiento real.
- Prototipado multilingüe: el objetivo cubre más de 100 idiomas, adecuado para asistentes locales en entornos con requisitos de privacidad y sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card menciona que Muse Glimmer se evalúa en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no incluye cifras. El único dato de rendimiento concreto es la aceleración de aproximadamente 1,5 veces en decodificación con DFlash en oMLX sobre Apple Silicon para DarkGlimmer-30B en peticiones individuales.

| Metrica | Valor |
|---|---|
| Aceleracion de decodificacion (oMLX, Apple Silicon, peticion unica) | ~1,5x |
| Similitud coseno del drafter 6-bit vs BF16 | 0,9986 |
| Error relativo del drafter 6-bit vs BF16 | 5,3% |
| Benchmarks del modelo objetivo | No disponibles en la informacion proporcionada |

## Requisitos de hardware

- VRAM del drafter: el repositorio ocupa 2,1 GB en disco; en memoria, el checkpoint cuantizado a 6 bits requiere aproximadamente esa misma cantidad más overhead de MLX.
- VRAM del modelo objetivo: Muse Glimmer 30B con ~29,6B parámetros; a 4 bits se estima en torno a 16-18 GB, a 6 bits en torno a 24-26 GB y a 8 bits en torno a 30-32 GB (estimaciones según tamaño, no confirmadas en la información disponible).
- GPU recomendadas: el drafter está pensado para MLX en Apple Silicon (M-series con memoria unificada); el objetivo puede ejecutarse en A100, H100 o GPUs de consumo con suficiente VRAM, aunque esta conversión concreta es específica de MLX.
- Cabe en GPU de consumo: el drafter sí; el objetivo de 30B a 4 bits puede caber en GPUs con 24 GB o más (RTX 4090, por ejemplo), y en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: oMLX (con DFlash activado y cuantización del draft desactivada, ya que el checkpoint ya está cuantizado); para el objetivo, vLLM, llama.cpp, Ollama o TGI según el formato disponible.
- Latencia y throughput: ~1,5x de aceleración en decodificación con DFlash en oMLX; no se dispone de cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-assistant-MLX-6bit (este) | 2,56B (drafter) | No especificado | Drafter DFlash 6-bit MLX | Apache 2.0 | Hugging Face |
| Muse Glimmer 30B (objetivo) | ~29,6B | 131.072+ | Transformer denso multimodal | Apache 2.0 | Hugging Face |
| DarkGlimmer-30B-oQ4e / oQ6e / oQ8e | ~29,6B | 131.072+ | Fine-tune del objetivo, cuantizado | No disponible | Hugging Face |

No se dispone de información sobre otros drafters de decodificación especulativa comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere un modelo objetivo Muse Glimmer 30B para funcionar; por sí solo no produce texto útil.
- La tasa de aceptación puede ser menor en fine-tunes: el drafter se entrenó sobre el modelo original, y la model card advierte que la aceptación en fine-tunes como DarkGlimmer puede ser inferior a las cifras de Meta.
- La cuantización a 6 bits introduce un error relativo del 5,3% en los estados ocultos del drafter, lo que puede reducir la tasa de aceptación frente al drafter BF16.
- Riesgo de alucinación del modelo objetivo: no se documentan tasas concretas; como todo LLM, puede generar contenido incorrecto, especialmente en tareas de razonamiento largo.
- Sesgos: no se detallan sesgos conocidos en la información disponible; los datos de entrenamiento incluyen contenido de productos de Meta y terceros, con los sesgos potenciales asociados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo objetivo y de los fine-tunes utilizados.
- Dependencia de plataforma: esta conversión es específica de MLX y Apple Silicon; no es directamente portable a otros runtimes sin reconversión.
- Idiomas: aunque el objetivo cubre más de 100 idiomas, no se especifica el rendimiento por idioma ni la cobertura del drafter.
- Configuración delicada: en oMLX hay que dejar la cuantización del draft desactivada, ya que el checkpoint ya está cuantizado; una configuración incorrecta puede degradar la velocidad o el funcionamiento.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/exalandru/Muse-Glimmer-30B-assistant-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Fine-tune DarkGlimmer-30B-oQ4e: https://huggingface.co/exalandru/DarkGlimmer-30B-oQ4e
- Fine-tune DarkGlimmer-30B-oQ6e: https://huggingface.co/exalandru/DarkGlimmer-30B-oQ6e
- Fine-tune DarkGlimmer-30B-oQ8e: https://huggingface.co/exalandru/DarkGlimmer-30B-oQ8e
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv 2602.06036): https://arxiv.org/abs/2602.06036
- Paper referenciado (arXiv 2610.24628): https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
