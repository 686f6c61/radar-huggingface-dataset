# alea-institute/alea-dory-1b-45b-sw64k

## Resumen

ALEA Dory 1.16B es un modelo de lenguaje recurrente de tipo "research preview" publicado por alea-institute en Hugging Face. El checkpoint corresponde al paso 20.000 de un entrenamiento con un currículo de 45.000 millones de posiciones y un vocabulario definido por el tokenizador SW64K. Su principal particularidad es que no es un transformer convencional: emplea una arquitectura recurrente denominada "Dory" en la que se realizan dos pasadas por los bloques intermedios compartidos, lo que reduce el número de parámetros únicos respecto a un modelo denso de profundidad equivalente.

El modelo tiene 1.158.184.960 parámetros (aproximadamente 1,16 mil millones) y se distribuye en formato safetensors para la librería transformers, con soporte nativo de Dory y sin necesidad de `trust_remote_code`. La mezcla de entrenamiento incluye material fundacional, texto natural y ejemplos de tareas, con enmascaramiento de respuestas (response masking) en las porciones especificadas, lo que apunta a un ajuste orientado a conversación y seguimiento de instrucciones.

Es relevante ahora porque explora una familia arquitectónica distinta (recurrencia con bloques compartidos) frente al estándar de transformers densos y MoE, y porque publica su manifiesto de datos y configuración de entrenamiento en `training_progress.json`. No obstante, la información pública disponible es muy escasa: no hay licencia declarada, ni idiomas listados, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente "Dory" con bloques intermedios compartidos (dos pasadas por los bloques compartidos) |
| Parametros totales | 1.158.184.960 (~1,16B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa un currículo de 45B posiciones; la ventana efectiva no se especifica) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no hay GGUF publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |
| Tokenizador | SW64K (vocabulario de 64.000 tokens) |
| Checkpoint | step-020000, 10.465.372.970 posiciones de entrada |
| Tamano del repositorio | 97,3 GB |
| Descargas / likes | 207 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura es un modelo recurrente bautizado como "Dory". En lugar de apilar N capas únicas, el modelo comparte los bloques intermedios y aplica dos pasadas sobre ellos, de modo que la profundidad efectiva de cómputo es mayor que el número de bloques con parámetros propios. Con 1,16B de parámetros totales, esta compartición permite un modelo más profundo en memoria que un transformer denso del mismo tamaño. El tokenizador es SW64K, con un vocabulario de 64.000 entradas.

El entrenamiento sigue un currículo de 45.000 millones de posiciones, y el checkpoint publicado corresponde al paso 20.000, con 10.465.372.970 posiciones de entrada procesadas. La mezcla de datos combina material fundacional, texto natural y ejemplos de tareas, con enmascaramiento de respuestas en las partes indicadas, una técnica habitual para que el modelo aprenda a generar únicamente los turnos del asistente. El autor remite a `training_progress.json` para el manifiesto de datos y los ajustes de entrenamiento. No se documenta si hubo RLHF, DPO u otra fase de alineación posterior, ni el número exacto de tokens por componente del dataset.

## Capacidades

- Generación de texto autoregresiva en modo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Seguimiento de instrucciones y respuestas de asistente, inferido del enmascaramiento de respuestas durante el entrenamiento.
- Razonamiento y conocimiento general: presumible a partir del material fundacional y texto natural de la mezcla, aunque no hay evaluación publicada que lo cuantifique.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se menciona.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Prototipado de investigación en arquitecturas recurrentes: el modelo sirve como banco de pruebas para comparar recurrencia con bloques compartidos frente a transformers densos de tamaño similar, cargándolo con transformers estándar y `trust_remote_code=False`.
- Experimentos de eficiencia de memoria: al compartir bloques intermedios, permite estudiar la relación entre profundidad efectiva y huella de parámetros en un entorno controlado de 1,16B.
- Evaluación de tokenizadores de 64K: útil para analizar el comportamiento de SW64K en tareas de generación y comparar tasas de compresión frente a tokenizadores BPE más habituales.
- Generación de texto conversacional en entornos de laboratorio: el formato de chat y el enmascaramiento de respuestas lo hacen adecuado para pruebas de diálogo multi-turno, siempre que se valide su calidad antes de cualquier uso real.
- Reproducción de entrenamiento: el manifiesto `training_progress.json` y el detalle del paso 20.000 permiten replicar o continuar el currículo de 45B posiciones en estudios de escalado.
- Base para ajuste fino supervisado: al ser un checkpoint intermedio (step-020000) y no un modelo final, es un punto de partida razonable para SFT en dominios concretos, con la cautela de que no hay licencia declarada.
- Servicio mediante endpoints de Hugging Face: la etiqueta `endpoints_compatible` permite desplegarlo como API de generación de texto para demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,3 GB solo para pesos (1,16B × 2 bytes), más caché KV y activaciones; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,2 GB de pesos; en 4 bits, unos 0,6 GB. No obstante, no se publican ficheros GGUF ni cuantizaciones oficiales, por lo que habría que generarlas con herramientas externas compatibles con la arquitectura Dory.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) debería poder ejecutar el modelo en precisión completa o mixta; para servicio con mayor batch y contexto, A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas de 8 GB o superiores en bf16 y con más holgura si se cuantiza.
- Opciones de despliegue: transformers (soporte nativo Dory, `trust_remote_code=False`) y endpoints de Hugging Face. No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, dado que la arquitectura recurrente Dory no es estándar.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALEA Dory 1.16B | 1,16B | No disponible | Recurrente Dory (bloques compartidos) | No disponible | Hugging Face (safetensors) |
| Modelos densos de ~1B (p. ej. familia Llama 3.2 1B) | ~1,2B | 128K (en Llama 3.2 1B) | Transformer denso | Licencia comunitaria | Amplia, con GGUF y soporte en vLLM/llama.cpp |
| Modelos MoE pequeños de ~1B activos | Variable | Variable | MoE | Variable | Variable |

La comparación cuantitativa de rendimiento no está disponible porque ALEA Dory no publica benchmarks. La diferencia principal frente a alternativas densas de tamaño similar es arquitectónica (recurrencia con bloques compartidos) y de ecosistema: Dory no cuenta con cuantizaciones GGUF ni soporte conocido en motores de inferencia populares.

## Limitaciones y advertencias

- Es un "research preview" y un checkpoint intermedio (step-020000 de un currículo de 45B posiciones), no un modelo final; su calidad puede ser inferior a la de un modelo completamente entrenado.
- No se declara licencia: no hay autorización explícita para uso comercial ni para redistribución, lo que impide su uso en producción sin aclaración previa del autor.
- No se declaran idiomas soportados; no hay garantía de comportamiento en castellano ni en otros idiomas distintos del inglés.
- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa de rendimiento en razonamiento, código o matemáticas.
- Riesgo de alucinación no evaluado; al ser un modelo de 1,16B, la tasa esperada de errores factuales es alta.
- Longitud de contexto efectiva no especificada; no debe asumirse una ventana larga.
- Soporte limitado de herramientas: no se documenta tool calling ni uso agente.
- El repositorio ocupa 97,3 GB, muy por encima del tamaño de los pesos (unos 2,3 GB en bf16), lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento; conviene revisar los ficheros antes de descargar.
- La arquitectura Dory no es estándar, por lo que la compatibilidad con motores de inferencia y herramientas de cuantización es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-dory-1b-45b-sw64k
- Los resultados de búsqueda web no contienen enlaces relevantes al modelo: las coincidencias encontradas corresponden a empresas y productos homónimos ("Alea" mobiliario de oficina, MathALÉA, Alea casino aggregator, Alea Dofus roguelite) y no guardan relación con alea-institute ni con este checkpoint.
