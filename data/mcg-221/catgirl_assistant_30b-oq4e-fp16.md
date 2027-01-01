# McG-221/Catgirl_Assistant_30B-oQ4e-fp16

## Resumen
Catgirl_Assistant_30B-oQ4e-fp16 es una version cuantizada del modelo SicariusSicariiStuff/Catgirl_Assistant_30B, convertida al formato MLX de Apple para ejecutarse en chips de Apple Silicon. La publica el usuario McG-221 como un repositorio derivado con cuantizacion de 4 bits en el esquema oQ4e, pensado para su uso con la libreria mlx-vlm. El proyecto resuelve un problema de despliegue: permite ejecutar un modelo de aproximadamente 30 000 millones de parametros en hardware Apple con memoria unificada, algo inviable en precision completa.

Se trata de una adaptacion comunitaria, sin model card tecnica detallada, sin datos de entrenamiento ni de evaluacion publicados en la informacion disponible. El repositorio ocupa 5,0 GB y se distribuye en formato MLX, por lo que su uso queda restringido al ecosistema de Apple (librerias mlx y mlx-vlm), no siendo directamente compatible con vLLM, llama.cpp u otros motores habituales. La relevancia actual es limitada y de nicho: resulta util para quien quiera probar un asistente de 30B en un Mac con memoria unificada suficientemente amplia, pero no existe informacion sobre calidad, licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de SicariusSicariiStuff/Catgirl_Assistant_30B; arquitectura del modelo base no disponible) |
| Parametros totales | aproximadamente 30 000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, esquema oQ4e (MLX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (quantized, oQ4e) |

## Arquitectura y entrenamiento
No hay informacion publicada sobre la arquitectura concreta del modelo base (tipo de transformer, atencion, uso de MoE, etc.) ni sobre el proceso de entrenamiento, el volumen de datos, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica disponible es que se trata de una conversion a MLX del modelo SicariusSicariiStuff/Catgirl_Assistant_30B con cuantizacion oQ4e de 4 bits, compatible con mlx-vlm.

La innovacion respecto al modelo base es exclusivamente de despliegue: la cuantizacion oQ4e reduce el peso del modelo a un repositorio de 5,0 GB, lo que permite cargarlo en memoria unificada de Apple Silicon. No se documentan mejoras de calidad ni ajustes adicionales por parte del autor de esta conversion.

## Capacidades
- Generacion de texto en formato conversacional (el nombre y el modelo base sugieren un asistente de chat, aunque no se documenta).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles; el README menciona compatibilidad con mlx-vlm, pero no se detalla si el modelo tiene capacidades de vision.

## Casos de uso
- Pruebas locales de un asistente conversacional de 30B en un Mac con Apple Silicon y suficiente memoria unificada: el formato MLX con oQ4e permite cargar el modelo en 5,0 GB de pesos, reduciendo la barrera de memoria frente a la version en fp16.
- Experimentacion e investigacion en entornos sin GPU dedicada: un investigador puede ejecutar el modelo en un portatil o Mac Studio para explorar respuestas conversacionales sin depender de infraestructura en la nube.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como punto de referencia para medir el efecto de oQ4e frente a otras cuantizaciones del mismo modelo base en tareas de chat.
- Prototipado rapido de interfaces de chat con mlx-vlm: al integrarse en esa libreria, se puede usar en scripts de prueba de concepto de asistente conversacional en local.
- Analisis de sensibilidad a la cuantizacion: util para estudiar como afecta la cuantizacion de 4 bits a un modelo de 30B en tareas cualitativas de generacion de texto.
- Uso educativo: demostrar el flujo de conversion y ejecucion de un modelo grande en MLX para entender el ecosistema de inferencia en Apple Silicon.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: los pesos ocupan 5,0 GB en oQ4e de 4 bits; el requisito real de memoria unificada sera mayor por las cachés de atencion y el overhead de ejecucion, pero no se dispone de cifras oficiales.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con la memoria unificada suficiente; no es compatible con GPU NVIDIA o AMD por el formato MLX.
- Compatibilidad con consumer GPU: no, en el sentido de GPU de consumo x86; si cabe en Macs de consumo con memoria unificada amplia, aunque no se especifica el minimo.
- Opciones de despliegue: mlx y mlx-vlm sobre macOS. No hay soporte nativo documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible: no se dispone de informacion sobre modelos comparables en el mismo formato ni de datos de rendimiento del modelo base que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| McG-221/Catgirl_Assistant_30B-oQ4e-fp16 | ~30B | no disponible | no disponible | MLX oQ4e | Hugging Face |
| SicariusSicariiStuff/Catgirl_Assistant_30B (modelo base) | ~30B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No hay informacion sobre sesgos del modelo base ni sobre la evaluacion de la cuantizacion.
- Riesgo de alucinacion: no evaluado; en modelos conversacionales cuantizados a 4 bits la degradacion puede aumentar el riesgo de respuestas incorrectas.
- Limitaciones de contexto e idioma: no documentadas; la ausencia de licencia e idiomas declarados supone un riesgo para produccion.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar que el uso comercial sea permisible; debe verificarse en el repositorio del modelo base antes de cualquier uso profesional.
- Compatibilidad restringida: el formato MLX solo funciona en Apple Silicon con macOS; no se puede desplegar en servidores GPU convencionales sin conversion adicional.
- Repositorio con 0 descargas y 0 likes: se trata de una conversion reciente y sin validacion por la comunidad.
- No debe asumirse ninguna capacidad de vision pese a la mencion de mlx-vlm en el README; esa libreria puede usarse tambien para modelos solo de texto.

## Enlaces
- [Hugging Face: McG-221/Catgirl_Assistant_30B-oQ4e-fp16](https://huggingface.co/McG-221/Catgirl_Assistant_30B-oQ4e-fp16)
- [Modelo base: SicariusSicariiStuff/Catgirl_Assistant_30B](https://huggingface.co/SicariusSicariiStuff/Catgirl_Assistant_30B)
