# exalandru/Muse-Glimmer-30B-assistant-MLX-6bit

## Resumen

Muse-Glimmer-30B-assistant-MLX-6bit es la conversión a formato MLX del "drafter" DFlash de Meta para el modelo Muse Glimmer 30B, cuantizada a 6 bits afines con tamaño de grupo 64 (1,9 GB). No es un modelo autónomo de generación: se trata de un modelo auxiliar de decodificación especulativa que propone bloques de tokens que el modelo objetivo verifica en paralelo, de modo que la salida final es idéntica a la del modelo objetivo ejecutado en solitario. La precisión del drafter solo afecta a la tasa de aceptación de propuestas, es decir, a la velocidad.

El modelo base, Muse Glimmer 30B, es un transformer causal denso de aproximadamente 29,6B parámetros con un encoder de percepción dedicado (ViT-G/14 de unos 1,8B parámetros), desarrollado por Meta Superintelligence Lab y publicado en agosto de 2026 bajo licencia Apache 2.0. Está diseñado para tareas agénticas autónomas en hardware de consumo, con soporte de razonamiento multi-paso, uso fiable de herramientas, comprensión multimodal y recuperación ante fallos.

La relevancia de esta ficha concreta reside en que permite acelerar la inferencia de Muse Glimmer 30B en Apple Silicon mediante MLX: según el autor, con DFlash activado en oMLX, el modelo DarkGlimmer-30B decodifica unas 1,5 veces más rápido que sin especulación en peticiones individuales. El repositorio tiene 153 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash (difusión de bloques) para decodificación especulativa; el modelo objetivo es un transformer causal denso con encoder de percepción |
| Parametros totales | No disponible para el drafter; el modelo objetivo Muse Glimmer 30B tiene ~29,6B (incluye encoder de visión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el drafter; el modelo objetivo soporta 131.072+ tokens |
| Tipos de cuantizacion | Afín 6 bits, group size 64 (36 capas lineales); pesos RMSNorm en BF16 |
| Idiomas soportados | No disponible para el drafter; el modelo objetivo se entrenó con datos de más de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter DFlash es un modelo de difusión de bloques que predice bloques completos de 16 tokens en un único forward pass. El modelo objetivo verifica estas propuestas en paralelo, aceptando los tokens correctos y corrigiendo los erróneos, lo que permite generar texto más rápido que la generación token a token estándar manteniendo idéntica calidad de salida. La cuantización afecta a las 36 capas lineales (encoder.fc, atención q/k/v/o y MLP gate/up/down); los pesos de RMSNorm se conservan en BF16. Frente al drafter original en BF16, la fidelidad medida en estados ocultos de borrador sobre entradas sintéticas es de similitud coseno 0,9986 y error relativo del 5,3%.

El modelo objetivo Muse Glimmer 30B emplea un transformer causal denso de 52 capas, dimensión oculta 6656, patrón de atención [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atención con puerta (gated attention), GQA con ratio 16:1 (32 cabezas Q / 2 KV), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968 y RoPE (θ = 500.000) solo en capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales) y el encoder de percepción es un ViT-G/14 de 50 capas, anchura 1536 y patch size 14, con hasta 4.096 tokens visuales por imagen. El corte de conocimiento es el 4 de enero de 2026. No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extendidos.
- Uso fiable de herramientas: maneja un rango amplio de function calls con esquemas precisos a lo largo de flujos prolongados.
- Recuperación ante fallos: cuando una llamada a herramienta falla o devuelve un resultado inesperado, diagnostica el error y reintenta en lugar de detenerse.
- Comprensión multimodal de entrada: acepta texto e imágenes intercalados mediante el encoder de percepción (capturas de pantalla, gráficos, documentos).
- Compatibilidad con scaffolds agénticos como OpenClaw, Hermes Agent y otros patrones de orquestación.
- Esfuerzo controlable: soporta distintos niveles de razonamiento para equilibrar calidad y velocidad.
- Multilingüe: entrenado con datos de más de 100 idiomas.
- Decodificación especulativa acelerada mediante DFlash (bloques de 16 tokens verificados en paralelo).

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: usar este drafter junto a un objetivo Muse Glimmer 30B en oMLX con DFlash activado permite decodificar aproximadamente 1,5 veces más rápido en peticiones individuales, manteniendo salida idéntica.
- Agentes autónomos de escritorio: el modelo objetivo puede interpretar capturas de pantalla e interactuar con herramientas locales sin conexión a la nube, y el drafter reduce la latencia percibida en cada turno.
- Automatización de resolución de incidencias (SWE-Bench): el modelo objetivo escribe y depura código dentro de scaffolds, y la aceleración por especulación mejora el throughput en bucles de iteración largos.
- Búsqueda profunda y QA multi-turno (DeepSearch QA, MCP-Atlas): el contexto de 131.072+ tokens permite mantener conversaciones y documentos extensos en memoria, con menor latencia gracias al drafter.
- Asistentes con uso intensivo de herramientas: flujos con múltiples function calls encadenadas se benefician de la recuperación ante fallos del modelo objetivo y de la aceleración de la generación.
- Procesamiento de documentos con gráficos: el encoder de percepción permite interpretar tablas, diagramas y capturas junto con texto, útil en pipelines de extracción y análisis.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona que el modelo objetivo se evalúa en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no incluye cifras. El único dato de rendimiento concreto es la aceleración de ~1,5x con DFlash en oMLX sobre Apple Silicon (petición única). La fidelidad del drafter cuantizado frente al BF16 es de similitud coseno 0,9986 y error relativo del 5,3%.

## Requisitos de hardware

- El drafter ocupa 1,9 GB en disco (repo de 2,1 GB) y debe residir junto al modelo objetivo; no se ejecuta de forma independiente.
- Requiere el modelo objetivo Muse Glimmer 30B (52 capas, hidden 6656), disponible en variantes cuantizadas como DarkGlimmer-30B-oQ4e, oQ6e y oQ8e.
- Entorno de ejecución: oMLX sobre Apple Silicon (MLX). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- VRAM/unified memory estimada para el objetivo: no disponible en la información proporcionada; la model card indica que Meta comprime los pesos a aproximadamente 4 bits para caber en dispositivos de consumo.
- Latencia y throughput: ~1,5x de aceleración en decodificación con DFlash activado respecto a la ejecución sin especulación, en petición única.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-assistant-MLX-6bit (este) | No disponible (drafter) | No disponible | Apache 2.0 | Hugging Face, MLX | Drafter de especulación, 6 bits, 1,9 GB |
| Muse Glimmer 30B (objetivo) | ~29,6B | 131.072+ | Apache 2.0 | Hugging Face | Transformer denso con encoder de percepción |
| DarkGlimmer-30B (fine-tune) | ~29,6B (no confirmado) | No disponible | No disponible | Hugging Face (exa-quants) | Fine-tune de Muse Glimmer; aceptación del drafter puede ser menor |

No se dispone de datos de benchmarks ni de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como compañero de decodificación especulativa de un objetivo Muse Glimmer 30B; no genera respuestas por sí mismo.
- La tasa de aceptación puede ser inferior a las cifras de Meta cuando se usa con fine-tunes como DarkGlimmer, ya que el drafter se entrenó sobre el modelo original.
- La cuantización a 6 bits introduce un error relativo del 5,3% en los estados ocultos del borrador, lo que puede reducir la tasa de aceptación y, por tanto, la aceleración efectiva.
- La información sobre sesgos, alucinación y limitaciones idiomáticas del modelo objetivo no está detallada en la model card; se indica únicamente que se entrenó con más de 100 idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y de los fine-tunes asociados.
- Dependencia de ecosistema: la ejecución está ligada a oMLX y Apple Silicon; no se documentan alternativas de despliegue.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño o la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Muse-Glimmer-30B-assistant-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Variante oQ4e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ4e
- Variante oQ6e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ6e
- Variante oQ8e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ8e
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Referencias adicionales citadas en los tags: arxiv:2602.06036, arxiv:2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
