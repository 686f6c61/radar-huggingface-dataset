# exalandru/Muse-Glimmer-30B-assistant-MLX-4bit

## Resumen

Muse-Glimmer-30B-assistant-MLX-4bit es una conversión a formato MLX del "drafter" DFlash de Meta para el modelo Muse Glimmer 30B, cuantizada a 4 bits afín con tamaño de grupo 64. No es un modelo generativo autónomo, sino un componente auxiliar de decodificación especulativa: propone bloques de tokens que el modelo objetivo (Muse Glimmer 30B) verifica en paralelo, de modo que la salida final es idéntica a la del modelo objetivo ejecutado en solitario. Su precisión solo afecta a la tasa de aceptación de propuestas, es decir, a la velocidad.

El modelo base, Muse Glimmer 30B, es un transformer causal denso de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Lab (publicado en agosto de 2026), con un encoder de percepción ViT-G/14 de unos 1,8 mil millones de parámetros, contexto de 131.072 tokens o más y entrenamiento en más de 100 idiomas. Está diseñado para tareas agénticas autónomas en hardware de consumo, con soporte de tool calling, razonamiento multi-paso y recuperación de fallos.

Este repositorio concreto, publicado por exalandru, contiene únicamente el drafter cuantizado (1,4 GB de tamaño de repo, 2.555.985.152 parámetros según safetensors), empaquetado para su uso con la librería MLX y el runtime oMLX en Apple Silicon. Es relevante porque permite acelerar la inferencia del modelo objetivo en aproximadamente 1,5 veces en equipos Mac sin alterar la calidad de la salida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash (block-diffusion drafter) para decodificación especulativa; 36 capas lineales |
| Parametros totales | 2.555.985.152 (drafter); modelo objetivo Muse Glimmer 30B: ~29,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el drafter; modelo objetivo: 131.072+ tokens |
| Tipos de cuantizacion | Afín 4-bit, group size 64 (capas lineales); RMSNorm en BF16 |
| Idiomas soportados | no disponible (el modelo objetivo soporta más de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter se basa en DFlash, un modelo de difusión por bloques que predice bloques completos de 16 tokens en un único forward pass. El modelo objetivo verifica estas propuestas en paralelo, aceptando los tokens correctos y corrigiendo los erróneos, lo que acelera la generación sin cambiar la distribución de salida. La conversión cuantiza las 36 capas lineales (encoder.fc, atención q/k/v/o y MLP gate/up/down) a 4 bits afín con grupo 64, manteniendo los pesos de RMSNorm en BF16. La fidelidad frente al drafter original en BF16, medida sobre estados ocultos con entradas sintéticas, es de similitud coseno 0,9813 y error relativo del 19,3 %.

El modelo objetivo Muse Glimmer 30B es un transformer causal denso con 52 capas, dimensión oculta 6656, atención con patrón [Local, Local, Local, Global], ventana deslizante de 2048, atención con compuertas, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968 y RoPE (θ = 500.000) solo en capas locales. Incluye un encoder de percepción ViT-G/14 de 50 capas, anchura 1536 y parche 14, con hasta 4096 tokens visuales por imagen. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales) y el corte de conocimiento es el 4 de enero de 2026. Los datos de entrenamiento son multimodales de fuentes públicas, de terceros y de productos de Meta.

## Capacidades

- Generación de texto con razonamiento multi-paso y cadenas de razonamiento sobre horizontes largos (capacidad del modelo objetivo).
- Tool calling y function calling con esquemas precisos a lo largo de flujos extendidos.
- Ejecución de tareas agénticas de extremo a extremo, incluyendo escritura y depuración de código.
- Recuperación de fallos: diagnostica errores en llamadas a herramientas y reintenta en lugar de detenerse.
- Entrada multimodal de texto e imágenes intercaladas (capturas de pantalla, gráficos, documentos) mediante el encoder de percepción.
- Compatibilidad con scaffolds agénticos como OpenClaw y Hermes Agent.
- Esfuerzo de razonamiento controlable para equilibrar calidad y velocidad.
- Multilingüe: entrenado con datos de más de 100 idiomas.
- Aceleración de decodificación especulativa: el drafter propone bloques de 16 tokens que el objetivo verifica, con salida idéntica.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: integrar el drafter en oMLX junto a un objetivo Muse Glimmer 30B (por ejemplo DarkGlimmer-30B-oQ4e) para obtener aproximadamente 1,5 veces más velocidad de decodificación en una sola petición, manteniendo la salida idéntica.
- Asistentes de código en el portátil: usar el modelo objetivo con DFlash para autocompletar y depurar código en un Mac, aprovechando el tool calling y la ventana de contexto de 131.072 tokens para proyectos medianos.
- Agentes autónomos de escritorio: ejecutar flujos multi-paso con OpenClaw o Hermes Agent sobre hardware de consumo, donde la aceleración del drafter reduce la latencia percibida en tareas largas.
- Análisis de documentos y capturas: el encoder de percepción del objetivo permite interpretar gráficos y pantallas en conversaciones intercaladas, útil para soporte técnico asistido.
- Automatización de tareas con herramientas externas: pipelines que invocan APIs mediante function calling con esquemas estrictos y reintentos ante fallos, adecuados para integraciones de CI/CD o gestión de incidencias.
- Atención al cliente multilingüe: conversaciones multi-turno en más de 100 idiomas con contexto largo, desplegadas localmente sin dependencia de la nube.
- Prototipado e investigación en decodificación especulativa: usar el drafter cuantizado como referencia para medir tasas de aceptación y ganancias de velocidad en distintos objetivos y fine-tunes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del drafter solo reporta fidelidad frente al BF16 (similitud coseno 0,9813, error relativo 19,3 %) y una ganancia de velocidad de aproximadamente 1,5 veces con DFlash en oMLX sobre Apple Silicon para DarkGlimmer-30B en una sola petición. El modelo objetivo menciona evaluación en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero sin cifras en la información proporcionada.

## Requisitos de hardware

- VRAM o memoria unificada para el drafter: aproximadamente 1,3-1,4 GB en 4 bits.
- El modelo objetivo Muse Glimmer 30B requiere memoria adicional; en cuantización de 4 bits se estima en torno a 16-18 GB, aunque no se proporciona una cifra oficial en la información disponible.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para el objetivo (el drafter está empaquetado para MLX); para el objetivo en otras plataformas, se requieren GPUs con al menos 24 GB de VRAM en 4 bits, como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: el drafter sí; el objetivo de 30B en 4 bits es ajustado en tarjetas de 24 GB y depende de la cuantización elegida.
- Opciones de despliegue: oMLX con DFlash activado (draft quantization desactivada, ya que el checkpoint está cuantizado); el modelo objetivo puede servirse con vLLM, llama.cpp, Ollama o TGI según el formato disponible, aunque la información no detalla estas integraciones.
- Latencia y throughput: aproximadamente 1,5 veces más rápido que sin especulación en una sola petición con oMLX en Apple Silicon; no se proporcionan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-assistant-MLX-4bit (este) | 2,56B (drafter) | no disponible | Decodificación especulativa DFlash | Apache 2.0 | Hugging Face, MLX |
| Muse Glimmer 30B (objetivo) | ~29,6B | 131.072+ | Generación multimodal y agéntica | Apache 2.0 | Hugging Face |
| DarkGlimmer-30B-oQ4e | ~30B (fine-tune) | no disponible | Objetivo cuantizado compatible | no disponible | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento relativo con otras alternativas de decodificación especulativa en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere un objetivo Muse Glimmer 30B compatible y un runtime con soporte DFlash (oMLX).
- La cuantización a 4 bits reduce la fidelidad del drafter (error relativo del 19,3 %), lo que puede disminuir la tasa de aceptación y, por tanto, la ganancia de velocidad.
- En fine-tunes como DarkGlimmer, la aceptación puede ser inferior a las cifras de Meta, ya que el drafter se entrenó sobre el modelo original.
- Riesgo de alucinación heredado del modelo objetivo; el drafter no lo corrige, solo acelera.
- Idiomas soportados no especificados para el drafter; las capacidades multilingües dependen del objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo objetivo y de los fine-tunes asociados.
- Requiere hardware Apple Silicon para el flujo MLX descrito; en otras plataformas la integración no está documentada.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que su validación comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Muse-Glimmer-30B-assistant-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Objetivo cuantizado oQ4e: https://huggingface.co/exalandru/DarkGlimmer-30B-oQ4e
- Objetivo cuantizado oQ6e: https://huggingface.co/exalandru/DarkGlimmer-30B-oQ6e
- Objetivo cuantizado oQ8e: https://huggingface.co/exalandru/DarkGlimmer-30B-oQ8e
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Referencias adicionales citadas en los tags: arxiv:2602.06036, arxiv:2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
