# kabe0515/memt-Qwen3.8-27b-nf4-gguf

## Resumen

MemT para Qwen3.8-27B es una distribución GGUF de un mecanismo de memoria persistente para modelos de lenguaje locales, desarrollado por el autor de Hugging Face kabe0515 (kabedayo). El paquete combina el modelo base Qwen/Qwen3.8-27B (27.000 millones de parámetros, licencia Apache-2.0) con un módulo de memoria entrenado de 41,7 millones de parámetros que se carga como fichero auxiliar (sidecar) independiente. El problema que resuelve es la ausencia de memoria entre sesiones en los LLM servidos localmente: en lugar de reenviar el historial completo de la conversación en cada turno, MemT escribe los hechos relevantes en un fichero de estado de unos 17 MB que persiste entre reinicios del servidor.

El módulo no modifica los pesos del modelo base, que permanece congelado; el entrenamiento se aplicó únicamente sobre los bloques de memoria. La distribución incluye binarios parcheados de llama.cpp para Linux y Windows con soporte CUDA, porque la versión estándar de llama.cpp carga los GGUF como un Qwen3.8-27B convencional y no activa la memoria en absoluto. Es un detalle crítico para evaluar el modelo: sin el binario parcheado, el resultado es un Qwen3.8-27B sin ninguna capacidad adicional.

El interés actual del paquete es práctico: demuestra una vía para dotar de memoria persistente y portable a modelos de 27B ejecutados en hardware de consumo o en GPUs de 16 a 32 GB, con un coste de almacenamiento muy reducido (160 MB de pesos de memoria y 17 MB por estado) frente a las alternativas basadas en ampliar la ventana de contexto o en bases de datos vectoriales externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B) más módulo de bloques de memoria MemT v2 como sidecar |
| Parámetros totales | 27.000 millones (modelo base) + 41,7 millones (módulo MemT) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuración verificada (`-c 4096`); no se especifica el máximo del modelo base |
| Tipos de cuantización | Q8_0 (base), Q4_K_M (base, 16,8 GB); otras cuantizaciones no verificadas |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache-2.0 (modelo base © equipo Qwen; pesos MemT del autor del repositorio) |
| Formato de pesos | GGUF (llama.cpp); existen variantes en safetensors en repositorios relacionados |

## Arquitectura y entrenamiento

El modelo base es un transformer Qwen3.8-27B de 27.000 millones de parámetros, distribuido sin modificaciones en formato GGUF (Q8_0 y Q4_K_M). Sobre él se añade MemT v2, un conjunto de bloques de memoria aprendidos de 41,7 millones de parámetros (~160 MB en `memt.gguf`) entrenados con el modelo base congelado. El mecanismo escribe los hechos de cada turno de conversación en un fichero de estado de aproximadamente 17 MB, que se guarda automáticamente en cada confirmación (`commit`) y se recarga al arrancar el servidor. El estado es portable: puede guardarse, moverse y cargarse en otra instalación.

No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable no está en la arquitectura del transformer, sino en el desacoplamiento de la memoria del contexto: la recuperación de hechos no requiere reenviar el historial, lo que reduce el coste en tokens por turno. La integración depende de un fork de llama.cpp que interpreta la opción `--memt` y sirve una interfaz de chat en `/memt`.

## Capacidades

- Generación de texto y conversación multi-turno con el modelo base Qwen3.8-27B.
- Memoria persistente entre sesiones: los hechos se escriben en un fichero de estado y se recuperan tras reiniciar el servidor, sin reenviar el historial.
- Memoria portable: el estado (`state.gguf`) se puede guardar, trasladar y cargar en otra máquina.
- Actualización de hechos memorizados (categoría "overwrite" en la evaluación interna, con 97,8% de acierto).
- Procesamiento de imagen y texto según el pipeline declarado (`image-text-to-text`); la model card no detalla las capacidades de visión.
- Soporte de japonés e inglés como idiomas declarados.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Asistentes personales locales con memoria de usuario: el modelo recuerda preferencias y datos concretos entre sesiones cargando `state.gguf` al arrancar, sin necesidad de reenviar el historial completo en cada petición.
- Chat de soporte con continuidad entre reinicios: al persistir el estado en disco en cada turno, una caída o reinicio del servidor no borra el contexto acumulado del cliente.
- Despliegue en GPUs de 16 GB: la variante Q4_K_M (16,8 GB) permite probar el mecanismo en tarjetas de gama consumer, con una pérdida de recall medida de 15/20 frente a 16/20 en Q8_0 en la comprobación spot-20.
- Migración de sesiones entre máquinas: al ser el estado un fichero portable, se puede trasladar una conversación de un equipo a otro conservando los hechos memorizados.
- Prototipado e investigación sobre memoria en LLM: el paquete incluye un estado de ejemplo (`sample_state_gon.gguf`) y binarios listos para usar, lo que permite reproducir el comportamiento en minutos.
- Evaluación de mecanismos de memoria frente a alternativas basadas en contexto largo o RAG: el estado de 17 MB y los 160 MB de pesos ofrecen una referencia de coste muy baja para comparaciones.
- Aplicaciones en japonés e inglés: son los dos idiomas declarados, adecuados para asistentes bilingües en esos mercados.

## Benchmarks y rendimiento

Datos de evaluación interna publicados en la model card (no son benchmarks estándar como MMLU o HumanEval):

| Prueba | Configuración | Resultado |
|---|---|---|
| Recall en dev-200 (generación), global | Q8_0, Tesla V100 32 GB | 81,5% |
| Recall — categoría basic | Q8_0 | 76,7% |
| Recall — categoría overwrite | Q8_0 | 97,8% |
| Recall — categoría mixed (multi-hecho) | Q8_0 | 60,0% |
| Recall — categoría unrelated | Q8_0 | 100% |
| Recall — categoría empty | Q8_0 | 80,0% |
| Comprobación spot-20 | Q8_0 | 16/20 |
| Comprobación spot-20 | Q4_K_M | 15/20 |
| Comprobación spot-20 | Referencia de entrenamiento NF4 | 16/20 |

En Q4_K_M, el fallo adicional respecto a Q8_0 fue un dígito omitido en una respuesta numérica (276 respondido como 27); el resto de respuestas se comportó de forma idéntica a la referencia. Los episodios con múltiples hechos mezclados son el punto débil conocido del mecanismo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante Q8_0 requiere espacio para un modelo de 27B a 8 bits; la Q4_K_M ocupa 16,8 GB y está pensada para GPUs de clase 16 GB. El módulo MemT añade unos 160 MB y el estado unos 17 MB.
- GPU verificadas: Tesla V100 de 32 GB (configuración de referencia para Q8_0 y Q4_K_M).
- GPUs de 16-24 GB: la Q4_K_M está pensada para esta clase, pero el autor indica que no están verificadas.
- GPUs consumer: no se confirma compatibilidad con RTX 4090 u otras tarjetas consumer; solo se documenta la verificación en V100.
- Despliegue: exclusivamente mediante el llama.cpp parcheado (`llama-server` con `--memt`), con binarios CUDA incluidos para Linux y Windows o compilación desde el repositorio `kabedayo/llama.cpp-memt`. No se documenta soporte para vLLM, Ollama ni TGI.
- Ejemplo de arranque verificado: `llama-server -m Qwen3.8-27B-Q8_0.gguf --memt memt.gguf --memt-state-file state.gguf -ngl 99 -c 4096 --port 8080`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria persistente | Licencia | Formato |
|---|---|---|---|---|---|
| MemT Qwen3.8-27B (este paquete) | 27B + 41,7M | 4096 en config. verificada | Sí, estado portable de ~17 MB | Apache-2.0 | GGUF |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No | Apache-2.0 | Safetensors y GGUF |
| memt-Qwen3.8-27b-nf4 (safetensors) | 27B + 41,7M | No disponible | Sí | Apache-2.0 | Safetensors |
| memt-Qwen3.8-27b-nf4-allinone (safetensors) | 27B + 41,7M | No disponible | Sí | Apache-2.0 | Safetensors |

No se dispone de datos de rendimiento comparativo con otras familias de modelos de 27B en la información proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente el llama.cpp parcheado: con la versión estándar el modelo se carga como un Qwen3.8-27B sin memoria, sin ningún aviso adicional.
- Solo se han verificado las cuantizaciones Q8_0 y Q4_K_M; el resto no está verificado.
- El recall en episodios con múltiples hechos mezclados es bajo (60,0%), lo que limita su uso en conversaciones con muchos datos entrelazados.
- La cuantización Q4_K_M introduce degradación medible: 15/20 frente a 16/20 en spot-20, con un caso de dígito omitido en una respuesta numérica.
- Idiomas declarados limitados a japonés e inglés.
- Contexto de 4096 tokens en la configuración verificada; no se especifica el máximo del modelo base.
- No se documentan capacidades de tool calling ni de agentes, lo que restringe su uso en pipelines automatizados.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad.
- Compatibilidad con GPUs consumer no verificada; el autor solo confirma V100 de 32 GB.
- Licencia Apache-2.0 permite uso comercial, pero el mantenimiento del fork de llama.cpp corre a cargo de un único autor, lo que supone un riesgo de soporte en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabe0515/memt-Qwen3.8-27b-nf4-gguf
- Safetensors (ligero): https://huggingface.co/kabe0515/memt-Qwen3.8-27b-nf4
- Safetensors (all-in-one): https://huggingface.co/kabe0515/memt-Qwen3.8-27b-nf4-allinone
- Fork de llama.cpp con soporte MemT: https://github.com/kabedayo/llama.cpp-memt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
