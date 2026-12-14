# gong0907/Qwen4-35B-A3B-SeqPreference-LoRA

## Resumen

Qwen4-35B-A3B-SeqPreference-LoRA es un adaptador LoRA experimental publicado por el usuario gong0907 sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos según la nomenclatura del identificador. El adaptador se ha entrenado con preferencias de continuación completa (DPO) sobre 35 pares, congelando el backbone original en BF16 y actualizando únicamente una capa de salida de rango 16 con alpha 32.

El interés de esta ficha no reside en el rendimiento del adaptador, sino en su valor como artefacto de investigación reproducible: el autor documenta el proceso de entrenamiento, el hardware empleado (una GPU MetaX C550 de 64 GB) y una evaluación local de 32 problemas nuevos de aritmética racional y probabilidad hipergeométrica. El adaptador tiene cobertura muy limitada y está pensado exclusivamente para fines de estudio, no para uso en producción ni como mejora general del modelo base.

La relevancia actual es metodológica: muestra un flujo completo de ajuste por preferencias sobre un modelo MoE grande con recursos de un solo nodo, incluyendo la separación entre adaptadores SFT y DPO entrenados de forma independiente y la publicación de métricas de optimización y predicciones por pregunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE Qwen4-35B-A3B; solo se entrena la capa de salida |
| Parametros totales | 35B en el modelo base (no disponible el número exacto de parámetros entrenables del adaptador) |
| Parametros activos | Aproximadamente 3B en el modelo base (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó con backbone en BF16) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Modelo base | Qwen/Qwen4-35B-A3B (revisión c93e56b88723044caa5fb44d752795e41f7a0cc8) |
| Libreria | peft |
| Tamano del repo | 0.0 GB (adaptador de pequeño tamaño) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen4-35B-A3B, un modelo base de tipo Mixture of Experts con 35B parámetros totales y alrededor de 3B activos por token. El backbone permanece congelado en BF16 y solo se actualiza la capa de salida mediante un adaptador LoRA de rango 16 y alpha 32. El entrenamiento se realizó en una única GPU MetaX C550 de 64 GB.

El ajuste por preferencias (DPO) utiliza 35 pares de continuaciones completas, con suma de log-probabilidades sobre ambas continuaciones, beta 0.1, una época y batch de tamaño 1. La referencia para el DPO es la cabeza original congelada en BF16. Existe además un adaptador SFT entrenado de forma independiente con 101 identificadores de tabla adicionales; ambos adaptadores se guardan por separado y no se acumulan. El autor advierte que los números de pregunta del conjunto de datos se solapan con archivos ya publicados, por lo que el recuento de esta ronda no debe interpretarse como datos nuevos recolectados.

No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La contribución principal es la reproducibilidad del pipeline de preferencias sobre un MoE grande con hardware de un solo nodo.

## Capacidades

- Generación de texto en chino como idioma principal declarado.
- Razonamiento aritmético limitado a fracciones racionales y probabilidades hipergeométricas, según la evaluación local del autor.
- Salida estructurada en JSON en el formato evaluado (objeto plano con cadena de fracción reducida).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara modo de pensamiento (thinking) activo; la evaluación se realizó con thinking desactivado.
- No se declara capacidad multimodal (visión, audio) en la información disponible.
- Capacidad multilingüe: solo chino declarado.

## Casos de uso

- Estudio de ajuste por preferencias sobre MoE: el adaptador sirve como ejemplo reproducible de DPO con LoRA de rango 16 sobre un modelo de 35B, útil para investigadores que quieran replicar el pipeline en un solo nodo.
- Evaluación de extracción de respuestas JSON: el autor publica métricas de exactitud, extracción, validez JSON y truncamiento por longitud, lo que permite analizar el comportamiento de la cabeza de salida bajo restricciones de formato.
- Análisis de aritmética racional: los 16 problemas de fracciones con referencia exacta permiten estudiar si el adaptador mejora la representación de fracciones reducidas frente al base.
- Análisis de probabilidad hipergeométrica: los 16 problemas de muestreo sin reemplazo sirven para comparar la precisión del adaptador frente al modelo base en un dominio matemático acotado.
- Comparación de adaptadores SFT frente a DPO: al publicarse ambos por separado, se pueden contrastar sus predicciones por pregunta en el mismo conjunto de evaluación.
- Reproducción de experimentos de alineación: el repositorio de GitHub asociado (Qwen4-RepairLab) permite reproducir el estudio de continuación y verificar los registros de pérdida y las generaciones por pregunta.
- Docencia y formación: como ejemplo didáctico de cómo se estructura un adaptador PEFT con metadatos de revisión del modelo base y advertencias de cobertura limitada.

## Benchmarks y rendimiento

El autor publica una evaluación local de 32 problemas nuevos (16 de aritmética racional y 16 de probabilidad hipergeométrica), con decodificación greedy, thinking desactivado, máximo de 512 tokens de salida y semilla 731230. Se compara el modelo base con dos brazos adicionales (reserve y dpo):

| Brazo | Exacto / 32 | Extraido / 32 | JSON / 32 | Longitud / 32 |
|---|---:|---:|---:|---:|
| base | 0 | 23 | 3 | 2 |
| reserve | 0 | 22 | 5 | 2 |
| dpo | 0 | 24 | 3 | 1 |

Ningún brazo alcanza una coincidencia exacta con la referencia; la columna "Extraido" mide la extracción del último objeto de respuesta plano tras una parada normal, y "Longitud" cuenta las salidas truncadas por el límite de tokens. El autor advierte explícitamente que esta evaluación local de pequeño tamaño no representa benchmarks matemáticos públicos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; el entrenamiento se realizó con una GPU MetaX C550 de 64 GB y el backbone en BF16.
- GPU recomendadas: no disponible; el autor solo menciona MetaX C550 de 64 GB para el entrenamiento.
- Cabe en GPU de consumo: no disponible; un modelo base de 35B en BF16 requiere aproximadamente 70 GB de VRAM, por lo que no cabe en GPU de consumo sin cuantización.
- Opciones de despliegue: carga mediante PEFT contra la revisión fijada del modelo base; el autor indica explícitamente no fusionar el adaptador antes de realizar pruebas independientes. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-SeqPreference-LoRA (este) | Adaptador LoRA sobre 35B MoE | No disponible | Apache 2.0 | Hugging Face y ModelScope |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | No disponible en la información proporcionada | Hugging Face |
| Adaptador SFT del mismo autor | LoRA sobre el mismo base | No disponible | Apache 2.0 | No disponible como repositorio separado en la información proporcionada |

No se dispone de datos de rendimiento comparativo con otros adaptadores o modelos de la misma categoría más allá de los brazos base, reserve y dpo de la evaluación local.

## Limitaciones y advertencias

- Cobertura muy limitada: entrenado con solo 35 pares de preferencias completas; el propio autor recomienda inspeccionar las predicciones por pregunta antes de elegirlo.
- No garantiza mejora de capacidades generales; está declarado como uso de investigación.
- Evaluación local de 32 problemas, no representativa de benchmarks públicos; ningún brazo logra coincidencia exacta.
- Solapamiento de datos: los números de pregunta del conjunto de entrenamiento se solapan con archivos ya publicados, por lo que el recuento no refleja datos nuevos.
- Idioma: solo chino declarado; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador no está validado para producción.
- No fusionar el adaptador antes de pruebas independientes, según indicación del autor.
- No se documentan sesgos específicos ni tasas de alucinación medidas.
- No se documenta longitud de contexto del modelo base en la información disponible.
- El adaptador SFT y el DPO se entrenaron de forma independiente y no se acumulan; mezclarlos no está soportado por la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/gong0907/Qwen4-35B-A3B-SeqPreference-LoRA
- Repositorio GitHub del estudio: https://github.com/VanGong1999/Qwen4-RepairLab/tree/main/studies/continuation
- ModelScope: https://modelscope.cn/models/gongfan990/Qwen4-35B-A3B-SeqPreference-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
