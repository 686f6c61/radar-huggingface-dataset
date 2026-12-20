# 1bit-MONSTER/Llama-3.2-1B-Instruct-GGUF

## Resumen

Repositorio espejo (mirror) del archivo GGUF cuantizado en Q4_K_M de `meta-llama/Llama-3.2-1B-Instruct`, publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de una cuantización propia: los bytes del GGUF de bartowski se re-alojan sin modificar en la revisión `067b946cf014b7c697f3654f621d577a3e3afd1c`, y se acompanan de mediciones de rendimiento realizadas con el motor 1bit sobre un equipo Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S).

El modelo base es Llama 3.2 1B Instruct, un transformer decoder-only denso de 1.235.814.432 parámetros con 128K tokens de contexto nominal (según la documentación de Meta para la familia Llama 3.2). Este repositorio concreto sirve como punto de descarga con métricas verificadas para el motor 1bit y como referencia de calidad de la cuantización Q4_K_M, que el propio autor advierte que queda por debajo de su umbral interno del 95 % de fidelidad.

Su relevancia es práctica: permite ejecutar un modelo conversacional de ~1,2B parámetros en hardware de consumo o en iGPU de gran ancho de banda (Strix Halo), con un archivo de 0,8 GB y velocidades de generación de 230 tok/s medidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parámetros totales | 1.235.814.432 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (la familia Llama 3.2 declara 128K en la documentación de Meta) |
| Tipos de cuantización | Q4_K_M (único archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 0,8 GB |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct |
| Cuantización original | bartowski/Llama-3.2-1B-Instruct-GGUF (revisión 067b946cf014b7c697f3654f621d577a3e3afd1c) |
| Método de cuantización | imatrix (según tags del Hub) |
| Descargas / likes | 442 / 0 |
| Fecha de creación / actualización | 2026-09-26 / 2026-12-19 |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 1B Instruct, un transformer decoder-only denso con atención por cabezas agrupadas (GQA) y RoPE, entrenado por Meta. La model card de este repositorio no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (SFT, RLHF o DPO); esa información corresponde a la documentación oficial de Meta para Llama 3.2 y no está reproducida aquí.

La innovación técnica relevante de este repositorio no está en la arquitectura, sino en el proceso de cuantización y su verificación. El archivo Q4_K_M fue generado por bartowski con calibración imatrix y re-alojado sin cambios. El autor publica una medición de fidelidad frente al BF16 original: 90,2 % de coincidencia en top-1 y KLD media de 0,0337, evaluado sobre 16 ventanas de 512 tokens de wikitext-2 en CPU el 2026-11-29. El propio autor marca este resultado como por debajo de su umbral de calidad del 95 % para cuantizaciones publicitadas, lo que constituye una advertencia explícita sobre el archivo.

## Capacidades

- Generación de texto conversacional en formato instruct (etiquetas de rol de Llama 3).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 1,2B parámetros.
- Generación de código y matemáticas elementales; sin datos de benchmarks publicados en este repositorio.
- Soporte de conversaciones multi-turno mediante plantilla de chat instruct.
- Capacidad multilingüe: no declarada en la model card; debe consultarse la documentación de Meta para Llama 3.2.
- No se declara soporte de tool calling, function calling, modo thinking, visión ni audio en la información disponible.
- Ejecución en el motor 1bit mediante la ruta llama.cpp GGUF sobre dispositivo HRX.

## Casos de uso

- Asistente conversacional local en iGPU o CPU: el archivo Q4_K_M de 0,8 GB cabe en memoria unificada de equipos como Strix Halo y permite respuestas interactivas con 230 tok/s de generación, adecuado para prototipos de chat sin GPU dedicada.
- Clasificación y etiquetado de texto en pipelines por lotes: con 11.412 tok/s de prefill medidos, es viable procesar grandes volúmenes de documentos cortos para tareas de categorización o extracción simple.
- Generación de texto en dispositivos con recursos muy limitados: el tamaño reducido del GGUF permite desplegar el modelo en portátiles, mini-PC o entornos embebidos con llama.cpp u Ollama.
- Evaluación de cuantizaciones: este repositorio incluye métricas de fidelidad (top-1 y KLD) que lo convierten en referencia para comparar Q4_K_M frente a Q8_0 u otras variantes del mismo modelo base.
- Base para fine-tuning ligero o destilación: el modelo de 1,2B parámetros sirve como punto de partida económico para ajustes con LoRA en tareas específicas antes de cuantizar a GGUF.
- Pruebas de integración del motor 1bit: el repositorio documenta el comando `1bit serve -m Llama-3.2-1B-Instruct-Q4_K_M.gguf --device hrx`, útil como caso de prueba reproducible de la ruta llama.cpp sobre HRX.
- Filtrado y resumen de textos cortos en aplicaciones de bajo coste: la ventana de contexto y el tamaño permiten resumir correos, titulares o descripciones breves en entornos sin servidor GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de fidelidad de cuantización y de rendimiento de inferencia:

| Métrica | Valor | Contexto de medición |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 90,2 % | 16 × 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,0337 | misma evaluación |
| Umbral de calidad del autor | 95 % | el archivo Q4_K_M queda por debajo |
| Prefill (pp512) | 11.412 ± 263 tok/s | Strix Halo, HRX, llama-bench -p 512 -n 128 -r 3 |
| Generación (tg128) | 230 ± 1,8 tok/s | misma medición, 2026-11-27 |
| Prefill con backend Vulkan (retirado) | 8.052 tok/s | medición anterior, 2026-09 |
| Generación con backend Vulkan (retirado) | 223 tok/s | medición anterior, 2026-09 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~0,8 GB para el archivo Q4_K_M, más overhead de contexto KV; cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) o iGPU con memoria unificada; las mediciones publicadas corresponden a AMD Ryzen AI Max+ 395 (Radeon 8060S) con el motor 1bit.
- Cabe en GPU consumer: sí, sin restricciones prácticas de memoria en modelos de 4 GB o superiores.
- Opciones de despliegue: motor 1bit (`1bit serve --device hrx`), llama.cpp (build 5776842df usado en las mediciones), y por compatibilidad de formato GGUF, Ollama o cualquier runtime que soporte GGUF.
- Latencia y throughput: 230 tok/s de generación y 11.412 tok/s de prefill en Strix Halo con HRX; en CPU o GPU consumer los valores variarán según el hardware y no se han publicado datos adicionales.
- Nota: el backend Vulkan del motor 1bit fue retirado; las cifras actuales usan la ruta HRX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repositorio (Llama-3.2-1B-Instruct Q4_K_M, mirror) | 1,24B | no disponible aquí (128K según Meta) | Llama 3.2 Community | GGUF, 0,8 GB | Mirror de bartowski con métricas de fidelidad y throughput |
| bartowski/Llama-3.2-1B-Instruct-GGUF | 1,24B | 128K | Llama 3.2 Community | GGUF, múltiples cuantizaciones (Q2 a Q8, F16) | Fuente original de los bytes; ofrece Q8_0 recomendado por el autor |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128K | Llama 3.2 Community | safetensors (BF16) | Modelo de referencia; requiere ~2,5 GB en BF16 |
| TinyLlama-1.1B-Chat | 1,1B | 2K | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar con licencia permisiva y contexto mucho menor |

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: 90,2 % de coincidencia top-1 y KLD 0,0337 frente a BF16; se recomienda Q8_0 o superior para uso sensible a la calidad.
- Riesgo de alucinación elevado por el tamaño de 1,2B parámetros; no es adecuado para tareas que exijan precisión factual alta sin verificación.
- La model card no declara idiomas soportados; el comportamiento multilingüe debe validarse empíricamente.
- Restricciones de licencia: Llama 3.2 Community License exige atribución "Built with Llama" y una licencia separada si el producto o servicio supera 700 millones de usuarios activos mensuales; además aplica la Acceptable Use Policy de Meta, no incluida en el repositorio.
- El repositorio es un mirror sin modificación de bytes; no hay garantía de mantenimiento ni de actualizaciones más allá de la revisión fijada.
- Las métricas de rendimiento proceden de una única ventana de medición en un equipo compartido (Strix Halo) y no son extrapolables a otros hardware.
- No se declara soporte de tool calling, agentes ni modos de razonamiento extendido; no debe asumirse en producción.
- El backend Vulkan del motor 1bit fue retirado, por lo que las instrucciones de ejecución dependen de la ruta HRX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Llama-3.2-1B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Cuantización original (bartowski): https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/blob/main/LICENSE.txt
- Acceptable Use Policy de Meta: https://www.llama.com/llama3-2/use-policy/
