# abacusai/gemma-4-31B-it-GGUF

## Resumen

`abacusai/gemma-4-31B-it-GGUF` es la conversión a formato GGUF de los pesos originales de `google/gemma-4-31B-it`, publicada por Abacus.AI para su uso en llama.cpp, Ollama y LM Studio. El modelo no ha sido modificado: el repositorio contiene únicamente cuantizaciones del modelo base de Google, generadas con llama.cpp b12969 y una matriz de importancia (imatrix) incluida en el propio repo. El modelo base cuenta con 30.697.345.596 parámetros de pesos según los metadatos del Hub.

La relevancia del repositorio es doble. Por un lado, ofrece los artefactos de inferencia local necesarios para desplegar un modelo de aproximadamente 31.000 millones de parámetros en cuantizaciones que van de 16,74 GB (IQ4_XS) a 32,64 GB (Q8_0), con un proyector multimodal opcional de 2,30 GB. Por otro, Abacus.AI lo publica como referencia para comparar el modelo base con sus variantes DIAL (Dynamic Inference-Time Activation Levels), que mantienen el mismo tamaño y velocidad pero con modificaciones de comportamiento.

El repositorio se actualizó el 1 de enero de 2027 y acumula 11.676 descargas. La licencia declarada es Apache 2.0, con la política de uso prohibido de Gemma que referencia el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 30.697.345.596 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (contexto de referencia usado en las mediciones de memoria del autor) |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más `imatrix.gguf` y proyector `mmproj-gemma-4-31B-it-F32.gguf`) |

Ficheros publicados:

| Fichero | Cuantización | Tamaño | Memoria GPU a 32K de contexto |
|---|---|---:|---:|
| `gemma-4-31B-it-IQ4_XS.gguf` | IQ4_XS | 16,74 GB | 20,0 GiB |
| `gemma-4-31B-it-Q4_K_M.gguf` | Q4_K_M | 18,69 GB | 21,8 GiB |
| `gemma-4-31B-it-Q5_K_M.gguf` | Q5_K_M | 21,85 GB | 24,7 GiB |
| `gemma-4-31B-it-Q6_K.gguf` | Q6_K | 25,20 GB | 27,9 GiB |
| `gemma-4-31B-it-Q8_0.gguf` | Q8_0 | 32,64 GB | 34,8 GiB |
| `imatrix.gguf` | matriz de importancia | 0,03 GB | - |
| `mmproj-gemma-4-31B-it-F32.gguf` | proyector multimodal | 2,30 GB | - |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura del modelo base `google/gemma-4-31B-it`, ni sobre el número de tokens de entrenamiento, la composición del corpus o si se aplicaron fases de RLHF o DPO. La información disponible únicamente indica el número de parámetros (30.697.345.596) y la presencia de un proyector multimodal (`mmproj-gemma-4-31B-it-F32.gguf`), lo que implica soporte de entrada de imagen en el modelo base.

La aportación técnica de este repositorio es la cuantización con matriz de importancia: los ficheros se convirtieron desde `google/gemma-4-31B-it` en la revisión `842da3794eaa0b77d5f08bae87a17459d91ff475` con llama.cpp b12969, usando `imatrix.gguf` para guiar la cuantización. El autor indica que cada fichero se cargó en llama-server y se validó con peticiones de prueba: modo razonamiento activado, modo razonamiento desactivado, una llamada a herramienta y una entrada de imagen. No se modificó ningún peso del modelo original.

## Capacidades

- Generación de texto conversacional, con plantilla de chat compatible con `--jinja` en llama-server.
- Modo de razonamiento (thinking) activable y desactivable, según las pruebas de validación descritas por el autor.
- Llamada a herramientas (tool calling), verificada por el autor durante la validación de los ficheros.
- Entrada multimodal de imagen mediante el proyector `mmproj-gemma-4-31B-it-F32.gguf`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingües: no disponible (no se especifican los idiomas soportados).
- Modo agente y razonamiento multi-paso: no disponible como capacidad documentada explícitamente.

## Casos de uso

- **Despliegue local de un modelo de 31B con llama.cpp**: el repositorio ofrece cuantizaciones listas para usar con `llama-server -hf abacusai/gemma-4-31B-it-GGUF:Q4_K_M --jinja -c 32768`. Adecuado cuando se necesita un modelo de gran tamaño sin depender de API externa y con control del nivel de cuantización en función de la VRAM disponible.
- **Inferencia en una única GPU de 24 GB**: la cuantización Q4_K_M requiere 21,8 GiB a 32K de contexto con todas las capas en GPU, por lo que encaja en tarjetas de 24 GB como la RTX 4090 o la A5000 para un solo slot.
- **Asistente conversacional multimodal**: usando el proyector incluido (`--mmproj mmproj-gemma-4-31B-it-F32.gguf`) se pueden procesar imágenes junto con texto, útil en tareas de análisis de capturas, documentos escaneados o descripción de contenido visual en un entorno local.
- **Integración en flujos con herramientas**: la capacidad de tool calling verificada permite conectar el modelo a funciones externas (consultas a bases de datos, APIs) mediante plantillas de chat en formato Jinja.
- **Evaluación comparativa de variantes DIAL**: el repositorio sirve como línea base oficial para medir, a la misma cuantización y con las mismas herramientas, el efecto de los modelos `Smaug-gemma-4-31B-it-faithful`, `injection-guard` y `faithful-guard`, que reportan mejoras en tasa de alucinación (6,58% a 0,20% en el conjunto público de Vectara) y en obediencia de instrucciones inyectadas (14,1% a 1,1% en AgentDojo).
- **Prototipado en Ollama y LM Studio**: el comando `ollama run hf.co/abacusai/gemma-4-31B-it-GGUF:Q4_K_M` permite disponer del modelo en entornos de escritorio para pruebas de razonamiento con modo thinking activado o desactivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí reporta dos métricas de comportamiento para las variantes DIAL derivadas de este modelo base, que pueden servir como referencia indirecta del modelo sin modificar:

| Métrica | Modelo base (según el autor) | Variante DIAL |
|---|---:|---:|
| Tasa de alucinación en el conjunto público de Vectara | 6,58% | 0,20% (`Smaug-gemma-4-31B-it-faithful-GGUF`) |
| Instrucciones inyectadas obedecidas en AgentDojo | 14,1% | 1,1% (`Smaug-gemma-4-31B-it-injection-guard-GGUF`) |

## Requisitos de hardware

- **VRAM estimada (32K de contexto, todas las capas en GPU, sin proyector)**: 20,0 GiB para IQ4_XS; 21,8 GiB para Q4_K_M; 24,7 GiB para Q5_K_M; 27,9 GiB para Q6_K; 34,8 GiB para Q8_0.
- **Proyector multimodal**: 2,30 GB adicionales en formato F32 si se usa entrada de imagen.
- **GPU recomendadas**: para Q4_K_M y Q5_K_M, tarjetas de 24 GB (RTX 4090, RTX 3090, A5000); para Q6_K, GPU de 32 GB o más (A100 40 GB, H100); para Q8_0, 40 GB o más.
- **Cabe en GPU de consumo**: sí, con las cuantizaciones IQ4_XS y Q4_K_M en tarjetas de 24 GB; con IQ4_XS (20,0 GiB) queda margen reducido, por lo que conviene reducir la longitud de contexto o usar un solo slot.
- **Opciones de despliegue**: llama.cpp (`llama-server`), Ollama, LM Studio; los tags del Hub incluyen `endpoints_compatible`.
- **Latencia y throughput**: no disponible.
- **Tamaño del repositorio**: 117,4 GB en total, al contener todas las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `abacusai/gemma-4-31B-it-GGUF` | 30.697.345.596 | 32.768 (referencia de medición del autor) | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| `google/gemma-4-31B-it` | 30.697.345.596 | no disponible | no disponible | Apache 2.0 (según el repo derivado) | Pesos originales en Hugging Face |
| `Smaug-gemma-4-31B-it-faithful-GGUF` | misma base | no disponible | Alucinación 0,20% en Vectara (según autor) | no disponible | GGUF en Hugging Face |
| `Smaug-gemma-4-31B-it-injection-guard-GGUF` | misma base | no disponible | 1,1% de instrucciones inyectadas obedecidas en AgentDojo (según autor) | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- **Sesgos**: no disponible; no se documenta ningún análisis de sesgos en la información proporcionada.
- **Alucinación**: el propio autor reporta una tasa de alucinación del 6,58% en el conjunto público de Vectara para el modelo base, frente al 0,20% de su variante `faithful`.
- **Inyección de instrucciones**: el autor reporta que el modelo base obedece instrucciones inyectadas en un 14,1% de los casos en AgentDojo, frente al 1,1% de la variante `injection-guard`. Es un riesgo relevante en aplicaciones con contenido no confiable.
- **Idiomas**: no se especifican los idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano sin evaluación propia.
- **Licencia y uso comercial**: Apache 2.0, pero el uso está sujeto además a la política de usos prohibidos de Gemma referenciada por la model card del modelo base. El proyecto no está avalado por Google.
- **Restricciones de memoria**: las cuantizaciones Q6_K y Q8_0 no caben en GPU de consumo de 24 GB con contexto de 32K según las cifras del autor.
- **Fidelidad de la cuantización**: las cuantizaciones de 4 bits (IQ4_XS, Q4_K_M) pueden degradar capacidades de razonamiento y de generación de código respecto a los pesos originales; no se publican evaluaciones de la pérdida asociada.
- **Metadatos incompletos en el Hub**: el campo de pipeline aparece como no disponible y los idiomas no están declarados.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Blog de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Colección de modelos DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Variante faithful: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful
- Variante faithful (GGUF): https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-GGUF
- Variante faithful-guard (GGUF): https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF
- Variante injection-guard (GGUF): https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard-GGUF
- Abacus.AI: https://abacus.ai/
