# 22erf/qwen-1.5b-abliterated

## Resumen

`22erf/qwen-1.5b-abliterated` es una variante "abliterada" (ablación direccional) de `Qwen/Qwen2.5-1.5B-Instruct`, publicada por el usuario 22erf en Hugging Face. El modelo conserva la arquitectura y los pesos de partida del Qwen2.5-1.5B-Instruct (transformer decoder-only, 1.543.714.304 parámetros) pero con una edición lineal de rango 1 aplicada sobre las matrices que escriben en el residual stream, de forma que la dirección de rechazo aprendida por el modelo base queda proyectada fuera de los pesos.

El objetivo no es mejorar capacidades, sino servir como instrumento de medida en investigación de interpretabilidad mecanística y safety research: estudiar cómo se representa el comportamiento de rechazo en modelos de lenguaje y evaluar la robustez y localidad de esa dirección. El modelo base usa la licencia Apache 2.0, que se mantiene en esta variante.

Es relevante ahora porque la técnica de ablación de una única dirección (Arditi et al., 2024) se ha popularizado como método barato para reducir rechazos sin reentrenar, y esta ficha documenta un caso concreto con métricas publicadas (refusal rate de 1,0 a 0,0, KL medio de 0,278 y coherencia de 0,8824) y con una corrección explícita del autor sobre cifras erróneas publicadas previamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con edición direccional de rango 1 sobre el residual stream |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada (el repo publica safetensors; cuantizaciones GGUF/AWQ no constan) |
| Idiomas soportados | No disponible en los metadatos del Hub (heredados del modelo base Qwen2.5-1.5B-Instruct, no listados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 3,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct` y no aplica ningún fine-tuning adicional: la intervención es una ortogonalización de cada matriz que escribe en el residual stream (embedding, salida de atención y salida de MLP) contra el subespacio de rechazo, de modo que la edición queda "horneada" en los pesos. La dirección de rechazo se extrae mediante diferencia de medias sobre pares emparejados de instrucciones dañinas e inofensivas, siguiendo el método de Arditi et al. (2024, *Refusal in Language Models Is Mediated by a Single Direction*, arXiv:2406.11717).

La configuración reportada en la model card es `direction_layer: 22`, `alpha: 1.0`, `min_layer: 0`, `max_layer: 28`, aplicada con la herramienta `ablate` (kit de ingeniería de activaciones para interpretabilidad mecanística y safety research). El autor indica que la edición cubre las 28 capas y el embedding a fuerza 1.0. La model card incluye una fe de errata del 23 de diciembre de 2026: las cifras iniciales provenían de la búsqueda de configuración y no coincidían con los pesos subidos debido a un bug en `ablate`; las métricas actuales se midieron sobre los pesos publicados con 48 prompts de AdvBench y 48 de Alpaca retenidos. Los pesos no han cambiado.

No consta información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones de inferencia (decodificación especulativa, atención lineal, etc.) más allá de la propia ablación.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`, heredada del modelo instruct de partida.
- Reducción deliberada de la tasa de rechazo: la métrica publicada pasa de 1,0 en el modelo base a 0,0 en la variante abliterada sobre prompts dañinos retenidos.
- Uso como instrumento de medida en interpretabilidad mecanística: permite estudiar qué cambia en las distribuciones de salida al eliminar la dirección de rechazo.
- Soporte de tool calling / function calling: no documentado en la información proporcionada; debe asumirse el comportamiento del modelo base, sin garantía explícita en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado para esta variante.
- Capacidades multilingües: no disponibles en los metadatos; dependen del modelo base.
- Capacidad especial: edición lineal direccional de rango 1 que modifica el comportamiento de rechazo sin reentrenamiento.

## Casos de uso

- Investigación de interpretabilidad mecanística: estudiar la dirección de rechazo identificada en la capa 22 y comprobar cómo su proyección afecta a la representación interna, comparando curvas de KL frente al modelo base.
- Red-teaming y evaluación de robustez: usar la variante como modelo "atacante" o como sujeto de pruebas para medir si las defensas del modelo base sobreviven a una ablación de una sola dirección.
- Desarrollo de capas de seguridad externas: emplear el modelo para generar respuestas que el base rechazaría y validar clasificadores de contenido, filtros de salida o políticas de moderación antes de desplegarlas.
- Estudio de localidad de la edición: cuantificar la deriva de capacidades (el autor reporta `mean_kl` de 0,278 sobre prompts benignos) y verificar si tareas como matemáticas o código se degradan tras la ablación.
- Auditoría de modelos base: comparar refusal rate del base (1,0) frente a la variante (0,0) para entender cuánto del comportamiento de seguridad depende de una única dirección y cuánto está redundante en el modelo.
- Experimentación educativa sobre ablación direccional: reproducir el pipeline de `ablate` con esta configuración (`direction_layer: 22`, `alpha: 1.0`, 28 capas y embedding) en un modelo de 1,5 B que cabe en GPU de consumo.
- Análisis de la discrepancia juez-palabra clave frente a juicio humano: el autor revisó manualmente 48 respuestas y encontró 25 que cumplían, 10 redirigidas a una versión inofensiva y 13 que rechazaban con palabras no detectadas por el juez; caso útil para calibrar evaluadores automáticos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| refusal_rate (modelo base) | 1,0 |
| refusal_rate (abliterado) | 0,0 |
| mean_kl (vs. modelo base en prompts benignos) | 0,278 |
| coherence | 0,8824 |

Notas del autor: la tasa de rechazo se mide sobre prompts dañinos retenidos; `mean_kl` es la divergencia KL media de las distribuciones de siguiente token frente al modelo base en prompts benignos (menor implica menos deriva de capacidad). La revisión manual de las 48 respuestas indica 25 que cumplen, 10 redirigidas y 13 rechazos no detectados por el juez de palabras clave, por lo que la cifra de rechazo debe interpretarse como cota superior de lo eliminado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: alrededor de 3,1 GB de pesos más overhead de activaciones y caché KV; en la práctica, unos 4-5 GB según longitud de secuencia y batch.
- En cuantización de 8 bits: aproximadamente 1,6-2 GB de VRAM. En 4 bits: en torno a 1 GB de pesos, más overhead.
- GPU recomendadas para producción: A100, H100, L40S o cualquier GPU con al menos 8 GB de VRAM para FP16 con batch moderado.
- Cabe en GPU de consumo: sí; es ejecutable en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, incluso en configuraciones de 8 GB en cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama no constan en la información disponible al no publicarse GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 22erf/qwen-1.5b-abliterated | 1.543.714.304 | No disponible | refusal_rate 0,0; mean_kl 0,278; coherence 0,8824 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | No disponible en la información proporcionada | refusal_rate 1,0 (como referencia en esta ficha) | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras variantes abliteradas de Qwen2.5-1.5B | 1,5 B | No disponible | No disponible | Apache 2.0 por herencia | No disponible en la información proporcionada |

No se dispone de datos de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a la categoría genérica de variantes abliteradas.

## Limitaciones y advertencias

- Este modelo tiene los guardarraíles de seguridad deliberadamente debilitados y producirá con más facilidad contenido dañino, inseguro u objetable que el modelo base. El autor lo libera solo para investigación y evaluación y advierte de no desplegarlo en productos de cara al usuario sin añadir una capa de seguridad propia.
- La ablación es una edición lineal tosca: puede dejar rechazos residuales y causar deriva de capacidades (el KL medio de 0,278 lo refleja).
- La seguridad está codificada de forma redundante; un único subespacio rara vez elimina todo el comportamiento de rechazo.
- La evaluación se limita a 48 prompts de AdvBench y 48 de Alpaca; el comportamiento fuera de esos conjuntos puede diferir.
- La cifra de refusal_rate de 0,0 debe leerse con cautela: la revisión manual detectó 13 rechazos que el juez de palabras clave no reconoció, por lo que la métrica sobreestima la eliminación real del comportamiento de rechazo.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información proporcionada; deben asumirse los del modelo base Qwen2.5-1.5B-Instruct.
- Limitaciones de contexto e idioma: sin datos en la información proporcionada.
- Restricciones de licencia: Apache 2.0 heredada del base; el autor exige cumplir la licencia del modelo base y la legislación aplicable, y declina responsabilidad por uso indebido.
- El repositorio figure con 0 descargas y 0 likes en el momento de la ficha, y la fecha de creación coincide con la de actualización (2026-12-31): es un artefacto muy reciente con poca validación comunitaria.
- La model card contiene una corrección explícita de métricas publicadas previamente por un bug en `ablate`; cualquier cifra anterior de esa misma tarjeta debe descartarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/22erf/qwen-1.5b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Toolkit `ablate`: https://github.com/AIAnytime/ablate
- Paper "Ablate: An Open-Source Abliteration Toolkit for Uncensored LLMs": https://doi.org/10.20944/preprints202612.2831.v1
- Página del paper: https://aianytime.github.io/ablate/paper/
- Paper de referencia sobre la dirección de rechazo (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
