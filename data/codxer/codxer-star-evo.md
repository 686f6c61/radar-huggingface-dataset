# codxer/CodXER-Star-EVO

## Resumen
CodXER-Star-EVO (identificador del servicio: `codxer-star-evo`) es el miembro híbrido de la familia CodXER Star, un servicio de chat gestionado y multilingüe operado por CodXER. Se presenta como un enrutador que distribuye las peticiones de CodXER Chat entre varios modelos, utilizando inferencia alojada fuera de Hugging Face. El repositorio de Hugging Face no contiene pesos, sino documentación, material gráfico y resultados de evaluación.

El modelo declara inglés y rumano como idiomas principales, con soporte adicional de otros idiomas mediante modelos multilingües de terceros. La ficha incluye resultados de un piloto independiente ejecutado el 27 de diciembre de 2026 sobre un host de CPU con llama.cpp (build b13735), usando un modelo de terceros con pesos publicados y sin ajuste fino adicional por parte de CodXER.

Es relevante porque documenta de forma transparente una configuración de inferencia concreta (un slot, cuatro hilos de generación, temperatura 0, semilla 42), incluyendo latencias, velocidad de decodificación y pruebas de recuperación de contexto, aunque con muestras muy pequeñas y autoinformadas. El repositorio tiene 0 descargas y el tamaño del repo es de 0.0 GB, lo que confirma que no se distribuyen artefactos de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (servicio híbrido de enrutamiento sobre modelos de terceros; el piloto usa llama.cpp) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (la prueba de recuperación de contexto usa un prompt de 853 tokens) |
| Tipos de cuantización | No disponible (el motor de referencia es llama.cpp, sin cuantización especificada) |
| Idiomas soportados | Inglés y rumano principales; multilingüe con cobertura y calidad variables según el idioma y el modelo seleccionado |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio solo contiene documentación, gráficos y resultados; los pesos no se distribuyen) |

## Arquitectura y entrenamiento
No se dispone de detalles de arquitectura del modelo. CodXER-Star-EVO se describe como el miembro híbrido de la familia Star, que en CodXER Chat puede enrutar peticiones entre varios modelos bajo el identificador de servicio `codxer-star-evo`. El piloto evaluado emplea un modelo de terceros con pesos publicados, sin fine-tuning posterior por parte de CodXER, y ejecuta la inferencia en local con llama.cpp, gestionando streaming, límites de petición y medición de uso.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas del modelo. CodXER mantiene privados el código fuente y los artefactos de servicio. Tampoco se dispone de datos sobre la arquitectura subyacente del modelo de terceros utilizado en el piloto.

## Capacidades
- Generación de texto en streaming y respuestas en formato JSON, alternadas en la evaluación piloto (23 streams y 22 respuestas JSON).
- Enrutamiento de peticiones entre múltiples modelos dentro de CodXER Chat (capacidad del servicio híbrido, no del piloto).
- Capacidades multilingües en inglés y rumano como idiomas principales, con cobertura adicional mediante modelos multilingües.
- Generación larga: dos completions alcanzaron 128 tokens en las pruebas.
- Recuperación de contexto en prompts largos (caso evaluado con 853 tokens).
- Cálculo aritmético básico sobre HTTPS: dos comprobaciones (una en streaming y otra en JSON) devolvieron los números esperados e información de uso.
- Capacidades de evaluación y monitorización de uso: límites de petición, medición de uso y telemetría en el servidor.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning ni visión o audio.

## Casos de uso
- Chat conversacional alojado: el servicio puede gestionar conversaciones multiusuario con streaming de respuestas y respuestas JSON para clientes programáticos, dado que el piloto demuestra finalización del 100% de 45 peticiones secuenciales.
- Enrutamiento de solicitudes a múltiples modelos: al ser el miembro híbrido de la familia, resulta adecuado para escenarios donde el cliente quiere despachar tareas distintas a modelos distintos bajo un único identificador de servicio (`codxer-star-evo`).
- Evaluación comparativa de motores de inferencia: el repositorio incluye datos por petición en `benchmarks.csv` y una metodología reproducible (llama.cpp build b13735, temperatura 0, semilla 42), útil como referencia para validar configuraciones de despliegue en CPU.
- Integración de respuestas estructuradas: con 22 de 45 peticiones en formato JSON, el servicio puede utilizarse para generar salidas estructuradas en aplicaciones cliente que requieran parseo determinista.
- Atención en rumano e inglés: para negocios que operen en esos dos idiomas, las pruebas cortas de respuesta en rumano (7/10 exactas) ofrecen una señal de viabilidad, siempre que se valide con más datos.
- Servicio con límites de uso y medición: el piloto documenta gestión de streaming, límites de petición y medición de uso, lo que resulta aplicable a gateways con cuotas por cliente.
- Pruebas de recuperación de contexto: el caso evaluado con un prompt de 853 tokens sugiere utilidad para tareas de consulta sobre documentos de tamaño moderado, aunque no hay datos de ventana de contexto confirmados.

## Benchmarks y rendimiento
Los resultados de abajo corresponden a un piloto separado con 45 peticiones secuenciales en un host de CPU, el 27 de diciembre de 2026, y describen solo esa configuración del motor.

| Tarea | Resultado | Metodología |
|---|---:|---|
| ARC-Challenge (subconjunto) | 29/32 (90,625%) | Primeros 32 ítems de test en orden original, etiqueta exacta |
| Tareas en rumano | 7/10 (70%) | Diez tareas cortas originales, coincidencia exacta |
| Recuperación de contexto | 1/1 | Valor correcto en un prompt de 853 tokens |
| Generación larga | 2/2 | Ambas completions alcanzaron 128 tokens |

| Métrica de rendimiento | Mediana | Percentil 95 |
|---|---:|---:|
| Tiempo hasta primer texto (23 streams) | 1,995 s | 3,110 s |
| Duración total (45 peticiones) | 2,154 s | 12,900 s |

La velocidad mediana de decodificación fue de 10,7245 tokens/s, excluyendo el procesamiento del prompt. Las dos ejecuciones de 128 tokens tardaron 12,900 y 12,951 segundos de extremo a extremo. En la prueba de recuperación, el primer texto llegó tras 18,250 segundos. La configuración fue llama.cpp build b13735, un slot, cuatro hilos de generación y cinco hilos de batch, temperatura 0 y semilla 42; los límites de salida fueron de ocho tokens para ARC y dieciséis para las tareas en rumano. La evaluación se limitó a 32 ítems y no incluyó concurrencia sostenida ni disponibilidad.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el piloto se ejecutó en un host de CPU sin GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; los datos publicados corresponden a una única máquina de CPU.
- Opciones de despliegue: el piloto emplea llama.cpp (build b13735) con un slot y configuración de hilos explícita. No se documentan despliegues con vLLM, Ollama, TGI ni otros motores.
- Latencia y throughput observados: mediana de 1,995 s hasta el primer texto en streams y 10,7245 tokens/s de decodificación en CPU; percentil 95 de 3,110 s hasta primer texto y de 12,900 s de duración total.
- Concurrencia: la evaluación fue secuencial (un slot) y no hay datos de concurrencia sostenida.

## Comparativa con modelos similares
No hay datos publicados en la información disponible para comparar CodXER-Star-EVO con otros modelos en parámetros, contexto o rendimiento.

| Aspecto | CodXER-Star-EVO | Alternativas |
|---|---|---|
| Parámetros | No disponible | No disponible |
| Contexto | No disponible (prueba con 853 tokens) | No disponible |
| Rendimiento ARC (subconjunto de 32) | 29/32 (90,625%) | No disponible |
| Licencia | No disponible | No disponible |
| Distribución de pesos | No se distribuyen pesos en Hugging Face | No disponible |

## Limitaciones y advertencias
- No hay pesos en el repositorio: solo contiene documentación, gráficos y resultados; el tamaño del repo es de 0.0 GB. La inferencia ocurre fuera de Hugging Face.
- Las métricas son autoinformadas y de muestra muy pequeña: 32 ítems de ARC-Challenge, 10 tareas en rumano, 1 prueba de contexto y 2 generaciones largas.
- Los resultados miden solo la configuración del piloto en CPU, no el servicio de chat híbrido ni el modelo nativo Star 1.0.
- Ausencia de datos de concurrencia sostenida, disponibilidad y pruebas sobre los límites de tasa del gateway público.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución de artefactos.
- La cobertura y la calidad multilingües varían según el idioma y el modelo seleccionado para cada petición; la evaluación solo cubre inglés y rumano.
- Riesgo de alucinación y sesgos: no disponibles, ya que no se publican análisis al respecto.
- Longitud máxima de contexto no especificada; no se debe asumir una ventana mayor que la evidenciada en las pruebas (853 tokens).
- La API pública de catálogo (`api.codxer.com/v1/models`) describe un endpoint alojado separado, sujeto a las condiciones de servicio y privacidad de CodXER.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/codxer/CodXER-Star-EVO
- Datos de evaluación: https://huggingface.co/codxer/CodXER-Star-EVO/blob/main/benchmarks.csv
- CodXER Chat: https://codxer.com/chat/
- Star 1.0: https://huggingface.co/codxer/CodXER-Star-1.0
- Catálogo de modelos (endpoint alojado): https://api.codxer.com/v1/models?format=openrouter&schema=2.4
- Sitio de CodXER: https://codxer.com/
- Política de privacidad: https://codxer.com/legal/privacy.html
- Dataset ARC-Challenge: https://huggingface.co/datasets/allenai/ai2_arc
