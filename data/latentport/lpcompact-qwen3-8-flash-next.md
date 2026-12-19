# latentport/LPCompact-Qwen3.8-Flash-Next

## Resumen

LPCompact-Qwen3.8-Flash-Next es un selector de compactación de memoria de atención entrenado por LatentPort (Simon P. Villani) para el modelo base Qwen/Qwen3.8-Flash-Next. No es un modelo de lenguaje independiente: es un artefacto auxiliar que se expone a través de la API `state.compact()` de la librería LatentPort y que decide qué entradas de la caché KV conservar cuando el contexto supera un umbral físico definido (65.536 posiciones por defecto).

El selector puntúa los valores de atención en las capas 3, 15 y 31 y retiene bloques completos de atención dispersa de cuatro tokens, junto con sus claves de indexador y posiciones originales, preservando además el estado recurrente, la convolución, el historial de n-gramas y el reloj lógico de continuación. No resume texto ni reproduce tokens históricos: opera directamente sobre tensores de estado, lo que permite reducir el almacenamiento KV en un factor de 8× (configurable a 4×) manteniendo la calidad de recuperación en tareas de contexto largo.

Su relevancia actual radica en que aborda el cuello de botella de memoria en inferencia de contexto largo (65K–128K tokens) sin modificar los pesos del modelo base, con licencia Apache-2.0 y compatibilidad declarada con backends BF16, NF4 y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención sobre Qwen3.8-Flash-Next (puntuación en capas 3, 15 y 31) |
| Parametros totales | 196.865 (metadatos del Hub para los pesos del selector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Activación normal a partir de 65.536 posiciones físicas; evaluado hasta 131.072 tokens |
| Tipos de cuantizacion | BF16 (ruta cualificada), NF4-compatible, GGUF-compatible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); los pesos base de Qwen retienen su licencia upstream |
| Formato de pesos | safetensors (`model.safetensors` contiene el selector; los pesos base son separados) |

## Arquitectura y entrenamiento

El selector es un módulo aprendido que puntúa valores de atención en tres capas concretas (3, 15 y 31) del modelo base Qwen3.8-Flash-Next. La política de compactación retiene bloques de atención dispersa de cuatro tokens completos, sus claves de indexador y sus posiciones originales, y preserva el estado recurrente, la convolución, el historial de n-gramas y el reloj lógico de continuación. La política conserva las primeras y últimas 512 posiciones con un suelo de 1.024 posiciones. El resultado compactado soporta append, save/load y fork.

El entrenamiento se realizó sobre el modelo base congelado en BF16, que proporcionó todas las características y la supervisión derivada de la atención. Una fase de warm-up con etiquetas de registro usó 16 historias independientes de 16K y 256 actualizaciones AdamW. El entrenamiento de utilidad empleó 32 historias adicionales de 16K, 32K, 64K y 128K, con 32 preguntas de estudio disjuntas por historia y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada histórica. El selector desplegado consume únicamente tensores de estado.

## Capacidades

- Compactación de caché KV en contexto largo con ratio configurable (por defecto 8×, configurable a 4× para retener más memoria).
- Preservación de bloques de atención dispersa de cuatro tokens con sus claves de indexador y posiciones originales.
- Mantenimiento del estado recurrente, la convolución, el historial de n-gramas y el reloj lógico de continuación.
- Soporte de append, save/load y fork sobre el estado compactado.
- Integración con la librería LatentPort (versión 0.4.4 o superior, Python 3.11+, PyTorch CUDA, backend BF16).
- Compatibilidad declarada con backends BF16, NF4 y GGUF.
- No realiza resumen de texto ni reproducción de tokens históricos.

## Casos de uso

- Recuperación de funciones en repositorios de código: con historiales de 65K–128K tokens, el selector mantiene la capacidad de localizar funciones concretas (32/32 en la evaluación) reduciendo el almacenamiento KV en 8×, lo que permite servir repositorios grandes en GPU con memoria limitada.
- Consulta de decisiones recientes en sesiones largas: en conversaciones o sesiones de agente con historial extenso, la política preserva las últimas 512 posiciones, manteniendo el acceso a la decisión más reciente (31/32 en evaluación) sin cargar todo el contexto.
- Búsqueda de registros estructurados: para tareas de lookup sobre registros estructurados embebidos en contextos largos, el selector conserva la información relevante (32/32 en evaluación) con una fracción del coste de memoria.
- Recuperación de documentos con dos saltos (two-hop): en pipelines RAG que requieren encadenar dos referencias documentales dentro de un contexto de 128K, el selector mantiene la capacidad de resolución (32/32 en evaluación) mientras reduce la huella de la caché KV.
- Servicio de inferencia de contexto largo en producción: al reducir el almacenamiento KV en 8×, permite atender peticiones de 65K–128K tokens en GPUs donde el modelo base en BF16 no cabría con caché completa, usando vLLM como runtime declarado en los tags.
- Sesiones de agente con fork y persistencia: el soporte de save/load y fork sobre el estado compactado permite ramificar sesiones de agente largas sin duplicar el coste completo de la caché KV.
- Evaluación de políticas de memoria en investigación: el selector sirve como referencia para estudiar el compromiso entre retención de memoria y calidad en tareas sintéticas de recuperación a longitudes de 65K y 128K.

## Benchmarks y rendimiento

Evaluación rápida con selector congelado y modelo BF16 sin comprimir, ocho sondas sobre ocho historias independientes por longitud, predicción greedy con tokens de respuesta canónicos y token de parada válido.

| Tokens de historial | Memoria completa | Compactación 8× | Respuestas retenidas de memoria completa |
| ---: | ---: | ---: | ---: |
| 65.536 | 64/64 | 63/64 | 63/64 |
| 131.072 | 63/64 | 64/64 | 63/63 |

| Tarea (ambas longitudes combinadas) | Memoria completa | Compactación 8× | Perdidas tras compactar | Ganadas tras compactar |
| --- | ---: | ---: | ---: | ---: |
| Búsqueda de función en repositorio | 32/32 | 32/32 | 0 | 0 |
| Última decisión | 32/32 | 31/32 | 1 | 0 |
| Búsqueda de registro estructurado | 32/32 | 32/32 | 0 | 0 |
| Búsqueda de documento en dos saltos | 31/32 | 32/32 | 0 | 1 |

Los resultados proceden de una única semilla de entrenamiento y de tareas sintéticas de recuperación. Las respuestas exactas dependen del modelo base y del historial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el selector reduce el almacenamiento KV en 8× (o 4× con `ratio=4`), pero no reduce los pesos del modelo base ni toda la memoria de trabajo pico.
- GPU recomendadas: no disponible; la ruta cualificada exige CUDA PyTorch con backend BF16.
- Cabe en GPU consumer: no disponible; depende del modelo base Qwen3.8-Flash-Next y de la longitud de contexto.
- Opciones de despliegue: LatentPort 0.4.4+ (Python 3.11+, CUDA PyTorch, backend BF16); los tags declaran compatibilidad con vLLM, NF4 y GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos o selectores alternativos en la información disponible. El artefacto es un selector de compactación específico para Qwen/Qwen3.8-Flash-Next, por lo que no existe una categoría directa de comparación con modelos de lenguaje del mismo tamaño.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCompact-Qwen3.8-Flash-Next | 196.865 (selector) | 65.536–131.072 (evaluado) | 63/64 y 64/64 en compactación 8× | Apache-2.0 | Hugging Face (143 descargas) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La compactación es con pérdida y depende de la tarea; en la evaluación se perdió una respuesta de "última decisión" tras compactar.
- Reduce el almacenamiento KV de atención, no los pesos del modelo base ni toda la memoria de trabajo pico.
- Un origen compactado no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro.
- Los resultados proceden de una única semilla de entrenamiento y de tareas sintéticas de recuperación.
- La ruta cualificada es inferencia de texto BF16 con batch uno y checkpoint base fijado; no se declaran resultados para otros backends o configuraciones.
- Los idiomas soportados no están disponibles en los metadatos.
- La licencia Apache-2.0 cubre el selector y el código LatentPort; los pesos base de Qwen y las dependencias del runtime retienen sus licencias upstream, que deben revisarse para uso comercial.
- El tamaño del repositorio es de 0,0 GB y los pesos base son separados, por lo que el despliegue requiere descargar el modelo base además del selector.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3.8-Flash-Next
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
