# exalandru/Muse-Glimmer-30B-assistant-MLX-4bit

## Resumen

Muse-Glimmer-30B-assistant-MLX-4bit es la conversión a MLX del "drafter" DFlash de Meta para el modelo Muse Glimmer 30B, cuantizada a 4 bits afines con grupo de tamaño 64. No es un modelo generativo autónomo, sino un modelo auxiliar de decodificación especulativa: propone bloques de tokens que el modelo objetivo verifica en paralelo, de modo que la salida final es idéntica a la del modelo principal y la precisión del drafter solo afecta a la tasa de aceptación (es decir, a la velocidad). Lo publica el usuario exalandru sobre el modelo base meta-models/Muse-Glimmer-30B-assistant.

El modelo objetivo, Muse Glimmer 30B, es un transformer causal denso de aproximadamente 29.600 millones de parámetros con un encoder de percepción dedicado, desarrollado por Meta Superintelligence Lab y publicado en agosto de 2026 bajo licencia Apache 2.0. Está diseñado para tareas agénticas autónomas en hardware de consumo, con soporte de razonamiento multi-paso, uso fiable de herramientas, recuperación ante fallos y entrada multimodal de texto e imagen.

La relevancia de esta ficha concreta reside en que permite acelerar la inferencia de Muse Glimmer 30B en Apple Silicon mediante MLX y DFlash, con una mejora de velocidad de aproximadamente 1,5x en decodificación de una sola petición, manteniendo la calidad de salida del modelo objetivo. El repositorio ocupa 1,4 GB y contiene únicamente los pesos del drafter cuantizados, no el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash block-diffusion (drafter de decodificación especulativa); modelo objetivo: transformer causal denso con encoder de percepción |
| Parámetros totales | No disponible para el drafter; modelo objetivo: ~29,6B (incluye encoder de visión) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072+ tokens (modelo objetivo) |
| Tipos de cuantización | Affine 4-bit, grupo 64; pesos de RMSNorm en BF16 |
| Idiomas soportados | Más de 100 idiomas (modelo objetivo); no disponible para el drafter |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter emplea DFlash, un modelo de difusión de bloques que predice bloques completos de 16 tokens en un único forward pass. El modelo objetivo verifica estas propuestas en paralelo, aceptando los tokens correctos y corrigiendo los erróneos, lo que permite generar texto más rápido que la generación token a token estándar sin alterar la calidad de la salida. La cuantización afecta a las 36 capas lineales del drafter (encoder.fc, atención q/k/v/o y MLP gate/up/down), mientras que los pesos de RMSNorm se conservan en BF16. La fidelidad frente al drafter en BF16, medida sobre estados ocultos con entradas sintéticas, es de similitud coseno 0,9813 con un error relativo del 19,3%.

El modelo objetivo Muse Glimmer 30B es un transformer causal denso de 52 capas con dimensión oculta 6656, patrón de atención [Local, Local, Local, Global] repetido, ventana deslizante de 2048 tokens, atención con gating, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, RoPE con theta 500.000 solo en capas locales y vocabulario de 202.048 tokens (200.000 BPE más 2.048 especiales). El encoder de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y patch size 14, con hasta 4.096 tokens visuales por imagen. El corte de conocimiento es el 4 de enero de 2026. Los datos de entrenamiento son multimodales, procedentes de fuentes públicas, terceros y productos de Meta, curados por redes de proveedores externos y personal de Meta. No se detalla en la información disponible si hubo RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extendidos (modelo objetivo).
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos prolongados.
- Recuperación ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Entrada multimodal de texto e imagen intercalados mediante el encoder de percepción (capturas de pantalla, gráficos y documentos).
- Compatibilidad con scaffolds agénticos como OpenClaw y Hermes Agent.
- Esfuerzo de razonamiento controlable para equilibrar calidad y velocidad.
- Capacidades multilingües en más de 100 idiomas.
- El drafter en sí no genera respuestas de forma autónoma: solo propone tokens para acelerar al modelo objetivo.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: cargar este drafter junto a un objetivo Muse Glimmer 30B en oMLX y activar DFlash para obtener aproximadamente 1,5x de velocidad en decodificación de una sola petición, manteniendo la salida idéntica.
- Despliegue de agentes autónomos en portátiles y equipos de sobremesa con chip Apple: el modelo objetivo resuelve tareas de extremo a extremo sin infraestructura de nube ni acceso a red, y el drafter reduce la latencia percibida.
- Automatización de flujos con herramientas: el objetivo encadena llamadas a funciones con esquemas estrictos y el drafter acelera la generación de los planes y argumentos intermedios.
- Análisis de documentos y capturas: el encoder de percepción del objetivo procesa hasta 4.096 tokens visuales por imagen, útil para agentes que interpretan pantallas o gráficos, con el drafter acelerando las respuestas textuales.
- Depuración de código en pipelines de CI/CD: el objetivo aborda SWE-Bench y tareas de escritura y depuración de código, y el drafter acelera las iteraciones en local antes de integrar.
- Evaluación comparativa de cuantizaciones: usar el drafter con objetivos en oQ4e, oQ6e u oQ8e para medir tasas de aceptación y velocidad relativa en distintos niveles de cuantización del modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card del modelo objetivo menciona evaluación en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero sin cifras. El único dato de rendimiento concreto es la aceleración de aproximadamente 1,5x en decodificación de una sola petición con DFlash en oMLX sobre Apple Silicon, usando DarkGlimmer-30B como objetivo.

## Requisitos de hardware

- El repositorio del drafter ocupa 1,4 GB (1,3 GB de pesos cuantizados a 4 bits); el requisito dominante es el modelo objetivo de ~29,6B parámetros.
- El modelo objetivo cuantizado a ~4 bits requiere del orden de 15-18 GB de memoria unificada o VRAM, estimación orientativa no confirmada en la información disponible.
- Diseñado para Apple Silicon con MLX y oMLX; no se documentan requisitos para GPU NVIDIA en esta ficha.
- Opciones de despliegue: oMLX con DFlash activado y el drafter como modelo de borrador; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este drafter.
- Latencia y throughput: aproximadamente 1,5x más rápido que sin especulación en decodificación de una sola petición; no se aportan tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-assistant-MLX-4bit (este) | No disponible (drafter); objetivo ~29,6B | 131.072+ (objetivo) | Decodificación especulativa DFlash | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-30B-assistant (base) | ~29,6B | 131.072+ | Modelo generativo multimodal | Apache 2.0 | Hugging Face |
| DarkGlimmer-30B-oQ4e / oQ6e / oQ8e | ~29,6B | 131.072+ | Fine-tune objetivo cuantizado | No disponible | Hugging Face |

No se dispone de información sobre otros drafters DFlash comparables ni sobre alternativas de decodificación especulativa para MLX en la información proporcionada.

## Limitaciones y advertencias

- El drafter no produce respuestas por sí mismo; requiere un objetivo Muse Glimmer 30B compatible en oMLX.
- La tasa de aceptación puede ser menor en fine-tunes como DarkGlimmer que en el modelo original de Meta, ya que el drafter se entrenó sobre Muse Glimmer.
- La cuantización a 4 bits introduce un error relativo del 19,3% en los estados ocultos del drafter, lo que reduce la tasa de aceptación pero no altera la calidad de la salida final.
- El modelo objetivo puede alucinar y presenta sesgos derivados de sus datos de entrenamiento multimodales; no se detallan sesgos concretos en la información disponible.
- El corte de conocimiento es el 4 de enero de 2026; hechos posteriores no están cubiertos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y de los fine-tunes empleados.
- No se documentan idiomas específicos del drafter ni limitaciones de contexto propias más allá de las del objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Muse-Glimmer-30B-assistant-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Objetivo DarkGlimmer oQ4e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ4e
- Objetivo DarkGlimmer oQ6e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ6e
- Objetivo DarkGlimmer oQ8e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ8e
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Referencias adicionales citadas en los tags: arxiv:2602.06036, arxiv:2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
