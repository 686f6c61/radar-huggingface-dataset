# 1bit-MONSTER/DeepSeek-Coder-V2-Lite-Instruct-GGUF

## Resumen

DeepSeek-Coder-V2-Lite-Instruct-GGUF es una distribución en formato GGUF del modelo DeepSeek-Coder-V2-Lite-Instruct, un modelo de lenguaje especializado en código desarrollado por DeepSeek. Esta versión concreta la publica el usuario 1bit-MONSTER, que re-aloja sin modificaciones los bytes cuantizados por bartowski en Q4_K_M (4 bits, variante K-quants con mezcla de tamaños de bloque). El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 15.700 millones de parámetros totales y unos 2.400 millones activos por token, diseñado para tareas de generación y comprensión de código, razonamiento matemático y conversación técnica.

La relevancia de esta ficha radica en que permite ejecutar un MoE de código de ~16B en hardware de consumo gracias a la cuantización a 4 bits, con un tamaño de fichero de alrededor de 10 GB. No obstante, el propio autor de la distribución advierte que la calidad de esta cuantización concreta queda por debajo de su umbral interno: mide un 89,2 % de coincidencia top-1 (KLD media de 0,0526) frente al GGUF de precisión completa del vendor, cuando su criterio para una cuantización publicitada es del 95 %. Para uso en producción con requisitos de calidad, recomienda Q8_0 o superior.

Se trata, por tanto, de una ficha útil para evaluar el modelo base y entender las implicaciones de desplegarlo en 4 bits, más que una recomendación de esta cuantización específica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parámetros totales | 15.706.484.224 (~15,7B) |
| Parámetros activos | ~2,4B (dato del modelo base, no verificado en esta distribución) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M (esta distribución); el modelo base admite otras (Q8_0, etc. vía bartowski) |
| Idiomas soportados | no disponibles |
| Licencia | DeepSeek License Agreement (licencia "other", con restricciones de uso) |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 10,4 GB |
| Fichero incluido | DeepSeek-Coder-V2-Lite-Instruct-Q4_K_M.gguf |
| Modelo base | deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct |
| Cuantizador original | bartowski (revisión 8f248fa) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), con ~15,7B parámetros totales de los que se activan aproximadamente 2,4B por token. Esta configuración permite un coste computacional por token propio de un modelo mucho menor, manteniendo la capacidad de representación de un modelo de mayor tamaño. Está especializado en código, con soporte para múltiples lenguajes de programación, y se distribuye en variante Instruct, es decir, ajustada para seguir instrucciones y mantener conversación.

La información disponible sobre esta distribución no incluye detalles del entrenamiento del modelo base: no se especifican el número de tokens de preentrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de la propia arquitectura MoE. La model card de esta distribución se limita a describir el proceso de cuantización y las mediciones de rendimiento, no el entrenamiento.

La cuantización Q4_K_M aplicada por bartowski reduce los pesos a 4 bits con un esquema de bloques K-quants. Según la medición del re-alojador, esta cuantización concreta degrada la fidelidad respecto al GGUF de precisión completa del vendor hasta un 89,2 % de coincidencia top-1, con una divergencia KL media de 0,0526, medida sobre 16 fragmentos de 512 tokens de wikitext-2 en CPU. Es un dato relevante: indica pérdida de calidad medible frente al original.

## Capacidades

- Generación y comprensión de código en múltiples lenguajes de programación, incluyendo completado, explicación y refactorización.
- Razonamiento matemático y resolución de problemas de programación.
- Conversación multi-turno en modo Instruct.
- Formato conversacional (tag "conversational" en los metadatos del repositorio).
- Compatible con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en un IDE o editor para autocompletado y explicación de código, ejecutándose en una GPU de consumo gracias a los ~10 GB del fichero Q4_K_M. Adecuado para entornos sin conexión o con requisitos de privacidad.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede proponer casos de prueba; su especialización en código lo hace apropiado para esta tarea, aunque conviene validar la salida.
- Revisión de código automatizada en CI: puede emplearse para señalar problemas de estilo o posibles errores en pull requests, siempre que se acepte la latencia de un modelo de ~16B en 4 bits.
- Chat técnico de soporte a desarrolladores: conversaciones multi-turno sobre APIs, errores de compilación o dudas de lenguajes, aprovechando el formato Instruct.
- Prototipado rápido en entornos con GPU modesta: al ser un MoE con ~2,4B activos, el coste por token es menor que el de un modelo denso de tamaño equivalente, lo que facilita su uso interactivo en hardware limitado.
- Evaluación y experimentación con cuantizaciones: este repositorio sirve como referencia para comparar la calidad de Q4_K_M frente a Q8_0 o al original, útil para equipos que calibran su pipeline de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización y de velocidad de inferencia:

| Métrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs. GGUF de precisión completa | 89,2 % | 16 × 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD media vs. GGUF de precisión completa | 0,0526 | mismas condiciones |
| Prompt processing (pp512) | 2002 tok/s | Strix Halo, backend Vulkan, 2026-09 |
| Generación (tg128) | 99,5 tok/s | Strix Halo, backend Vulkan, 2026-09 |

Nota: las cifras de velocidad se midieron con un backend Vulkan ya retirado del motor del autor; las mediciones sobre la ruta HRX están pendientes de repetir.

## Requisitos de hardware

- VRAM estimada: ~10-11 GB para el fichero Q4_K_M en inferencia, más overhead de contexto y caché KV.
- GPU recomendadas: tarjetas con 12 GB o más de VRAM para uso cómodo (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100). En GPUs de 8 GB no cabe el modelo completo sin offloading parcial.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más; en 8 GB requeriría descarga parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF; el autor documenta su propio motor 1bit con ruta HRX. vLLM y TGI no están confirmados para este fichero en la información disponible.
- Latencia y throughput: 2002 tok/s de prompt processing y 99,5 tok/s de generación en Strix Halo con Vulkan (medición del autor, backend ya retirado). No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| DeepSeek-Coder-V2-Lite-Instruct (esta ficha, Q4_K_M) | ~15,7B totales / ~2,4B activos | no disponible | DeepSeek License | GGUF |
| DeepSeek-Coder-V2-Lite-Instruct (bartowski, otras cuantizaciones) | ~15,7B totales / ~2,4B activos | no disponible | DeepSeek License | GGUF |
| DeepSeek-Coder-V2-Lite-Instruct (original, vendor) | ~15,7B totales / ~2,4B activos | no disponible | DeepSeek License | safetensors / GGUF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: 89,2 % de coincidencia top-1 y KLD media de 0,0526 frente al original; el autor recomienda Q8_0 o superior para uso en calidad.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación para esta distribución.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Licencia DeepSeek License Agreement: aunque permite uso comercial, incluye restricciones de uso (prevención de abusos) y no es una licencia puramente permisiva como Apache o MIT; conviene revisar el texto antes de desplegar en producción.
- Distribución no oficial: el re-alojador no cuantizó ni modificó los bytes, pero no es el vendor; la trazabilidad depende de la revisión de bartowski indicada.
- Métricas de velocidad obsoletas: las cifras de Strix Halo corresponden a un backend Vulkan retirado; no deben tomarse como referencia actual de rendimiento.

## Enlaces

- Repositorio de esta distribución: https://huggingface.co/1bit-MONSTER/DeepSeek-Coder-V2-Lite-Instruct-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct
- Cuantizaciones originales de bartowski: https://huggingface.co/bartowski/DeepSeek-Coder-V2-Lite-Instruct-GGUF
- Motor del autor: https://github.com/1bit-MONSTER/engine
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
