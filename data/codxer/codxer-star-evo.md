# codxer/CodXER-Star-EVO

## Resumen
CodXER Star EVO (2.0) es un producto de chat conversacional alojado operado por CodXER, con soporte para rumano e inglés. En el servicio CodXER Chat, Star EVO 2.0 actúa como miembro híbrido de la familia Star y enruta peticiones entre varios modelos; su identificador de servicio es `codxer-star-evo`. El repositorio de Hugging Face no contiene pesos: solo documentación, ilustraciones y resultados de evaluación.

Las mediciones publicadas corresponden a un piloto autoalojado independiente que ejecuta Qwen3.5-4B con la cuantización Q4_K_M de Unsloth sobre llama.cpp. El modelo base fue desarrollado por Qwen; CodXER opera la inferencia, la gestión de peticiones, el streaming y la medición de uso, sin fine-tune propio ni fallback a modelos externos. El piloto corrió 45 peticiones secuenciales en un host de CPU el 27 de diciembre de 2026, alternando 23 respuestas en streaming y 22 en JSON.

Su relevancia hoy es limitada como artefacto técnico: no se distribuyen pesos ni código, los benchmarks son muestras pequeñas autodeclaradas y la licencia no está especificada. Resulta útil únicamente como referencia de despliegue de un 4B cuantizado en CPU con llama.cpp y como evidencia de latencias y tasas de decodificación en ese escenario concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el piloto usa Qwen3.5-4B, de arquitectura no detallada en la información disponible) |
| Parametros totales | no disponible para Star EVO; el piloto emplea un modelo base de 4B (Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se documenta una prueba de recuperación con un prompt de 853 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF de Unsloth) en el piloto |
| Idiomas soportados | inglés (en), rumano (ro) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el piloto usa GGUF de Qwen3.5-4B; este repositorio no contiene pesos) |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura de CodXER Star EVO ni sobre su entrenamiento: el repositorio solo incluye documentación, ilustraciones y resultados, y CodXER mantiene privados el código fuente y los artefactos de servicio. En CodXER Chat, Star EVO 2.0 funciona como capa de enrutamiento entre múltiples modelos bajo el identificador `codxer-star-evo`.

El piloto autoalojado utiliza los pesos publicados de Qwen3.5-4B sin fine-tune de CodXER, cuantizados a Q4_K_M con los GGUF de Unsloth y servidos con llama.cpp build b13735. La configuración emplea un slot, cuatro hilos de generación y cinco hilos de batch, con temperatura 0 y semilla 42. No se documentan datos de entrenamiento, número de tokens ni etapas de RLHF o DPO.

## Capacidades
- Generación de texto conversacional en inglés y rumano.
- Respuestas en streaming y salida estructurada en JSON (el piloto alternó 23 streams y 22 respuestas JSON).
- Enrutamiento de peticiones entre varios modelos dentro de CodXER Chat (comportamiento del servicio, no de los pesos del piloto).
- Recuperación de información en prompts de contexto medio: el piloto acertó 1/1 en un prompt de 853 tokens.
- Generación larga: 2/2 completions alcanzaron 128 tokens.
- Aritmética básica verificada mediante dos comprobaciones HTTPS adicionales, una en streaming y otra en JSON, ambas con números y datos de uso correctos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Asistente conversacional bilingüe inglés-rumano: el piloto demuestra respuestas coherentes en ambos idiomas con un 70% de acierto en diez tareas cortas de rumano, suficiente para prototipos de atención en rumano con revisión humana.
- Despliegue en CPU sin GPU: el piloto ejecutó 45 peticiones en un único host de CPU con llama.cpp y Q4_K_M, lo que permite validar servicios de baja concurrencia en infraestructura sin acelerador.
- Respuestas estructuradas para integración con APIs: el soporte de salida JSON permite consumir resultados desde pipelines internos; las dos pruebas aritméticas devolvieron los números esperados junto con información de uso.
- Evaluación de latencia para dimensionar SLA: los datos de tiempo hasta el primer texto (mediana de 1,995 s; p95 de 3,110 s) sirven para fijar expectativas realistas en servicios conversacionales sobre CPU.
- Recuperación de datos en prompts de tamaño medio: la prueba con 853 tokens indica que el modelo puede extraer un valor concreto de un contexto acotado, útil en consultas sobre documentación breve.
- Generación de textos de hasta 128 tokens: los dos casos de generación larga completaron 128 tokens en torno a 12,9 s, adecuado para resúmenes y respuestas breves en entornos de pruebas.
- Enrutamiento multi-modelo en producción: el servicio CodXER Chat deriva peticiones a distintos modelos según el caso; sirve como ejemplo de pasarela con streaming y medición de uso, aunque el código es privado.

## Benchmarks y rendimiento
Resultados del piloto autoalojado (Qwen3.5-4B Q4_K_M, llama.cpp b13735, CPU, 45 peticiones secuenciales, temperatura 0, semilla 42):

| Tarea | Resultado | Criterio de puntuación |
|---|---:|---|
| Subconjunto ARC-Challenge | 29/32 (90,625%) | Primeros 32 ítems de test en orden de origen, etiqueta exacta |
| Tareas en rumano | 7/10 (70%) | Diez tareas originales de respuesta corta, coincidencia exacta |
| Recuperación en contexto | 1/1 | Valor correcto en un prompt de 853 tokens |
| Generación larga | 2/2 | Ambas completions alcanzaron 128 tokens |

| Métrica de rendimiento | Mediana | Percentil 95 |
|---|---:|---:|
| Tiempo hasta el primer texto (23 streams) | 1,995 s | 3,110 s |
| Duración total (45 peticiones) | 2,154 s | 12,900 s |

Velocidad de decodificación mediana: 10,7245 tokens/s, excluido el procesamiento del prompt. Las dos ejecuciones de 128 tokens tardaron 12,900 s y 12,951 s de extremo a extremo. En la prueba de recuperación, el primer texto llegó a los 18,250 s. Límites de salida: 8 tokens para ARC y 16 para las tareas en rumano.

Estos números corresponden al piloto con llama.cpp y no miden el servicio híbrido de chat ni el modelo nativo Star 1.0. No hay comparación publicada con otros modelos.

## Requisitos de hardware
- El piloto se ejecutó íntegramente en CPU: un host, un slot, cuatro hilos de generación y cinco de batch.
- VRAM: no aplica en el piloto (CPU); no se publican requisitos de GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el despliegue documentado es en CPU con Q4_K_M.
- Opciones de despliegue: llama.cpp (build b13735 en el piloto); el servicio alojado en CodXER Chat se opera fuera de Hugging Face con código privado.
- Rendimiento observado: mediana de 10,7245 tokens/s de decodificación, mediana de 1,995 s hasta el primer texto y p95 de 3,110 s en streams; duración total mediana de 2,154 s y p95 de 12,900 s por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| CodXER Star EVO 2.0 | no disponible (piloto con base de 4B) | no disponible | ARC-Challenge 29/32; rumano 7/10; 10,7245 tokens/s en CPU | no disponible | No se publican pesos; solo documentación y resultados |
| Qwen3.5-4B | 4B | no disponible | Base del piloto; sin puntuación propia en esta ficha | no disponible | Pesos publicados en Hugging Face |
| Qwen3.5-4B GGUF (Unsloth) | 4B | no disponible | Cuantización Q4_K_M usada en el piloto | no disponible | Pesos GGUF publicados |
| CodXER Star 1.0 | no disponible | no disponible | no disponible | no disponible | Repositorio citado por CodXER; contenido no detallado |

## Limitaciones y advertencias
- El repositorio no contiene pesos ni código: no es posible reproducir el servicio ni verificar el fine-tune o el enrutamiento del chat.
- La licencia no está especificada; no se puede confirmar el uso comercial de los artefactos de CodXER.
- Los resultados son muestras pequeñas autodeclaradas: ARC cubre 32 ítems, el rumano 10 tareas y la recuperación un único caso.
- No hay puntuación de suite completa, prueba de concurrencia sostenida ni garantía de disponibilidad; el benchmark no ejerció los límites de tasa de la pasarela pública.
- Los tiempos del piloto corresponden a CPU con un solo slot y no son extrapolables al servicio híbrido de chat.
- Cobertura lingüística limitada a inglés y rumano; riesgo de degradación fuera de esos idiomas.
- Riesgo de alucinación no evaluado; la exactitud medida es baja en tareas cortas de rumano (70%).
- La información de contexto es escasa: solo se prueba un prompt de 853 tokens, sin longitud máxima documentada.
- El rendimiento de decodificación en CPU (10,7245 tokens/s) limita el uso interactivo con respuestas largas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/codxer/CodXER-Star-EVO
- Datos de evaluación (benchmarks.csv): https://huggingface.co/codxer/CodXER-Star-EVO/blob/main/benchmarks.csv
- CodXER Chat: https://codxer.com/chat/
- CodXER: https://codxer.com/
- Política de privacidad: https://codxer.com/legal/privacy.html
- Catálogo del piloto: https://api.codxer.com/v1/models?format=openrouter&schema=2.4
- CodXER Star 1.0: https://huggingface.co/codxer/CodXER-Star-1.0
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantización GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Dataset ARC-Challenge: https://huggingface.co/datasets/allenai/ai2_arc
