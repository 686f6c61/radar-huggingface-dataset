# justacoderwhocodes/Qwen-3.5-2B-GRAFT

## Resumen

Qwen-3.5-2B-GRAFT es un artefacto GGUF experimental publicado por el usuario justacoderwhocodes sobre el modelo base Qwen/Qwen3.5-2B (en su variante Q5_K_M de Unsloth). El modelo conserva íntegramente los pesos autorregresivos originales de Qwen para generación de texto y traducción, y añade un único tensor nuevo, `cls.output.weight` (255 × 2048 en F32), que actúa como cabezal de lectura de opciones (option-slot readout) entrenado con la tecnología Fastino GLiDE. El resultado es un modelo híbrido que mantiene las capacidades generativas del backbone y añade una capacidad de decisión/clasificación sobre un espacio de 255 opciones.

El interés del artefacto es metodológico: demuestra que es posible injertar un cabezal de decisión entrenado sobre un GGUF cuantizado sin modificar ni un byte de los 320 descriptores de tensor originales, el tokenizador, los embeddings ni los pesos de generación. El autor reporta 196/200 aciertos (98 %) en una ronda de confirmación independiente, frente a 195/200 (97,5 %) del modelo original, con el cabezal congelado antes de la evaluación.

Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a experimentación con control de decisiones (decision gating) y no a uso general en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (backbone Qwen3.5-2B): ancho 2048, 24 bloques, más cabezal de lectura de opciones `cls.output.weight` (255 × 2048 F32) |
| Parametros totales | 1.882.347.328 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF) |
| Idiomas soportados | No disponibles (el autor menciona una traducción corta al francés como check de regresión) |
| Licencia | Fastino Community License (etiquetada como `other`); componentes Qwen bajo Apache-2.0 |
| Formato de pesos | GGUF (`Qwen-3.5-2B-GRAFT.gguf`, 1.437.327.680 bytes) |

## Arquitectura y entrenamiento

El backbone es el Qwen3.5-2B cuantizado en Q5_K_M por Unsloth, con ancho 2048 y 24 bloques transformer. Sobre él se añade un tensor de lectura de opciones de 255 × 2048 en F32, que proyecta el estado oculto final sobre 255 ranuras de decisión. Los 320 descriptores de tensor originales, los metadatos, el tokenizador, los embeddings, la normalización final y los pesos de generación permanecen sin cambios; el autor publica un `verification.json` y hashes SHA-256 para el fichero completo y para el cabezal congelado.

El entrenamiento del cabezal se realizó con Fastino GLiDE. Las etiquetas y descripciones de entrenamiento derivan del QNX SDP 8.0 Utilities Reference (copyright BlackBerry Limited); no se redistribuye ningún dataset de prompts ni software licenciado de QNX. El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La evaluación reportada incluye un conjunto de desarrollo ampliado de 1700/1700 (datos de ajuste, no evidencia de test independiente) y una ronda de confirmación fresca de 196/200 (98 %) frente a 195/200 (97,5 %) del original, con peticiones, etiquetas y orden de candidatos idénticos.

## Capacidades

- Generación de texto autorregresiva con los pesos originales de Qwen3.5-2B.
- Traducción (el autor cita una traducción corta al francés completada en 13 tokens sin truncamiento, como check de regresión, no como benchmark).
- Decisión sobre un espacio de 255 opciones mediante el cabezal `cls.output.weight`.
- Rechazo de contexto acotado (bounded-context rejection) y cancelación/join, verificados en Apple Silicon y QNX.
- Regresiones de decisión/generación mixtas: seis decisiones de desarrollo conocidas antes y después de generar, con deriva de probabilidad cero.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional (tag `conversational`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Control de decisiones en sistemas embebidos: el cabezal de 255 ranuras permite mapear comandos o estados de un sistema QNX a una opción discreta, con rechazo de contexto acotado y cancelación/join ya verificados en QNX.
- Enrutado de peticiones en pipelines de inferencia: usar la salida del cabezal para clasificar una consulta en una de 255 categorías antes de delegar la generación al backbone, sin coste adicional de un segundo modelo.
- Traducción de textos cortos: el backbone conserva los pesos de generación y traducción originales, adecuado para cadenas cortas (el autor valida una traducción de 13 tokens al francés).
- Experimentación académica con injertos de cabezales: el artefacto sirve como referencia reproducible de cómo añadir un tensor de lectura a un GGUF cuantizado sin alterar el backbone, con hashes y `verification.json` adjuntos.
- Validación de cuantizaciones: comparar el comportamiento del cabezal sobre Q5_K_M frente al modelo original en tareas de decisión con etiquetas idénticas.
- Pruebas de regresión en Apple Silicon: el autor verificó decisiones y generación en esta plataforma, por lo que es un caso realista para desarrollo local en Mac.
- Filtrado o gating en atención al cliente: clasificar la intención del usuario en un conjunto cerrado de opciones y solo generar respuesta cuando el cabezal acepta la decisión.

## Benchmarks y rendimiento

| Cohorte | Qwen graft | Original | Interpretacion |
|---|---:|---:|---|
| Conjunto de desarrollo ampliado | 1700/1700 | No es una evaluacion de desarrollo emparejada | Datos de ajuste, no evidencia de test independiente |
| Ronda de confirmacion fresca | 196/200 (98 %) | 195/200 (97,5 %) | Peticiones, etiquetas y orden de candidatos identicos; cabezal congelado antes de evaluar |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q5_K_M ocupa 1,4 GB; con overhead de contexto y KV cache, el consumo típico se sitúa en torno a 2-3 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por tamaño (1,4 GB de pesos), aunque no se especifican modelos concretos.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y derivados (Ollama, etc.); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor solo reporta que una traducción corta se completó en 13 tokens sin truncamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-3.5-2B-GRAFT | 1.882.347.328 | No disponible | Fastino Community License + Apache-2.0 (Qwen) | Hugging Face, 0 descargas | Cabezal de 255 opciones añadido sobre Qwen3.5-2B Q5_K_M |
| Qwen/Qwen3.5-2B (original) | No disponible en la informacion | No disponible | Apache-2.0 | Hugging Face | Modelo base sin cabezal de decisión; 195/200 en la ronda de confirmación |
| unsloth/Qwen3.5-2B-GGUF | No disponible en la informacion | No disponible | Apache-2.0 (Qwen) | Hugging Face | Cuantizaciones GGUF del original; origen del backbone Q5_K_M |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El resultado de 1700/1700 en el conjunto de desarrollo ampliado son datos de ajuste, no evidencia de test independiente; solo la ronda de confirmación de 196/200 es una evaluación fresca.
- La ventaja sobre el original en la ronda de confirmación es de un único acierto (196 frente a 195 sobre 200), por lo que la mejora es marginal y no estadísticamente concluyente.
- La licencia Fastino Community License exige atribución comercial y un acuerdo comercial separado para uso comercial en producción por entidades con ingresos anuales superiores a 10 millones de dólares; el artefacto no es solo Apache-2.0.
- Los componentes Qwen conservan Apache-2.0 (copyright 2026 Alibaba Cloud), pero el cabezal derivado queda sujeto a la licencia Fastino.
- Las etiquetas de entrenamiento derivan del QNX SDP 8.0 Utilities Reference (copyright BlackBerry Limited); el uso del modelo en dominios ajenos a QNX no está validado.
- No se documentan idiomas soportados ni longitud de contexto; la única evidencia multilingüe es una traducción corta al francés.
- No hay benchmarks estándar publicados, por lo que no se puede evaluar el rendimiento en razonamiento, código o matemáticas.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Es un artefacto experimental con 0 descargas y 0 likes; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/justacoderwhocodes/Qwen-3.5-2B-GRAFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantización de origen: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
