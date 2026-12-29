# abacusai/gemma-4-31B-it-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo `gemma-4-31B-it` de Google, publicadas por Abacus.AI para su uso en llama.cpp, Ollama y LM Studio. El modelo no está modificado: se trata de conversiones del checkpoint original de Google, generadas con llama.cpp b12969 y una matriz de importancia (`imatrix.gguf`) incluida en el repositorio. Los pesos completos declarados en el Hub son 30.697.345.596 parámetros (aproximadamente 30,7 mil millones).

El paquete cubre cinco niveles de cuantización (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), además de un proyector multimodal F32 (`mmproj-gemma-4-31B-it-F32.gguf`) que habilita el procesamiento de imágenes. La relevancia de esta ficha es que sirve como línea base de referencia para la familia de modelos DIAL de Abacus.AI (`gemma-4-31B-it-faithful`, `gemma-4-31B-it-faithful-guard` y `gemma-4-31B-it-injection-guard`), permitiendo ejecutar la base y las variantes DIAL en el mismo nivel de cuantización y con las mismas herramientas.

La licencia es Apache 2.0, aunque el uso queda además sujeto a la política de usos prohibidos de Gemma referenciada en la model card del modelo base. El repositorio tiene un tamaño total de 117,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repo solo indica que el modelo base es `google/gemma-4-31B-it`) |
| Parámetros totales | 30.697.345.596 (según metadatos del Hub) |
| Parámetros activos | no disponible (no se especifica si es MoE) |
| Longitud de contexto | no disponible en la ficha del repo; los ejemplos de uso emplean 32.768 tokens (`-c 32768`) y las cifras de VRAM se dan a 32K |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta además a la política de usos prohibidos de Gemma |
| Formato de pesos | GGUF (llama.cpp); incluye proyector multimodal F32 (`mmproj`) |

Tamaño de los ficheros publicados:

| Fichero | Cuantización | Tamaño | VRAM a 32K de contexto |
|---|---|---:|---:|
| `gemma-4-31B-it-IQ4_XS.gguf` | IQ4_XS | 16,74 GB | 20,0 GiB |
| `gemma-4-31B-it-Q4_K_M.gguf` | Q4_K_M | 18,69 GB | 21,8 GiB |
| `gemma-4-31B-it-Q5_K_M.gguf` | Q5_K_M | 21,85 GB | 24,7 GiB |
| `gemma-4-31B-it-Q6_K.gguf` | Q6_K | 25,20 GB | 27,9 GiB |
| `gemma-4-31B-it-Q8_0.gguf` | Q8_0 | 32,64 GB | 34,8 GiB |
| `imatrix.gguf` | matriz de importancia | 0,03 GB | no aplica |
| `mmproj-gemma-4-31B-it-F32.gguf` | proyector multimodal | 2,30 GB | no aplica |

Las cifras de VRAM corresponden a una única ranura (slot) con contexto de 32.768 tokens, todas las capas en GPU y sin proyector.

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo en la documentación del repositorio: la model card de esta conversión no describe el tipo de transformer, la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de ajuste por RLHF o DPO. Lo que sí se documenta es el procedimiento de conversión: los pesos provienen de `google/gemma-4-31B-it` en la revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`, se convirtieron con llama.cpp b12969 y se generó una matriz de importancia (`imatrix.gguf`) que se publica junto a las cuantizaciones para reproducir el proceso.

La innovación técnica relevante de este repositorio no está en el modelo, sino en su rol de referencia dentro del ecosistema DIAL de Abacus.AI: las variantes DIAL modifican los niveles de activación en tiempo de inferencia, y para medirlas de forma justa frente a la base es necesario disponer de cuantizaciones idénticas de ambos modelos. El repositorio añade además un proyector multimodal separado que, cargado con `--mmproj`, habilita la entrada de imágenes.

## Capacidades

- Generación de texto conversacional en modo instruct (`-it`), con modo de razonamiento activable y desactivable ("thinking on / thinking off"), según las pruebas de validación indicadas por el autor.
- Soporte de tool calling / function calling: la model card confirma que los ficheros respondieron correctamente a una solicitud de llamada a herramienta.
- Procesamiento de imágenes mediante el proyector `mmproj-gemma-4-31B-it-F32.gguf`, con 2,30 GB adicionales.
- Conversaciones multi-turno con contexto de hasta al menos 32.768 tokens en los ejemplos de despliegue.
- Compatibilidad con el motor de plantillas Jinja de llama.cpp (`--jinja`), necesaria para las plantillas de chat y las llamadas a herramientas.
- Idiomas soportados: no disponibles en la información del repositorio.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q4_K_M (18,69 GB en disco, 21,8 GiB de VRAM a 32K) se puede servir un modelo instruct de 30,7 B parámetros en una GPU de 24 GB, útil para equipos con RTX 4090 o similares que requieran privacidad de datos.
- Servidor de inferencia en producción con llama.cpp: `llama-server -hf abacusai/gemma-4-31B-it-GGUF:Q4_K_M --jinja -c 32768` levanta un endpoint compatible con OpenAI, adecuado para integrarlo detrás de aplicaciones internas.
- Agentes con llamada a herramientas: la confirmación de que los ficheros responden a tool calls permite construir flujos de agente (búsqueda, consultas a APIs, ejecución de acciones) con la plantilla Jinja activada.
- Análisis de documentos e imágenes: cargando el proyector F32 junto al modelo se procesan capturas, diagramas o imágenes escaneadas; es necesario reservar 2,30 GB adicionales de memoria para el proyector.
- Evaluación comparativa de variantes DIAL: el repositorio existe precisamente para comparar la base con `gemma-4-31B-it-faithful`, `gemma-4-31B-it-faithful-guard` y `gemma-4-31B-it-injection-guard` en el mismo nivel de cuantización, antes de elegir una variante para producción.
- Despliegue en escritorio sin GPU de gama alta: la variante IQ4_XS (16,74 GB, 20,0 GiB de VRAM a 32K) es la opción más ligera del repositorio si se necesita reducir la huella de memoria.
- Investigación en cuantización: al publicar la matriz de importancia y las conversiones reproducibles con llama.cpp b12969, sirve como base para estudios de degradación de precisión por nivel de cuantización en un modelo de 30,7 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada a 32.768 tokens de contexto, una ranura y todas las capas en GPU: 20,0 GiB (IQ4_XS), 21,8 GiB (Q4_K_M), 24,7 GiB (Q5_K_M), 27,9 GiB (Q6_K) y 34,8 GiB (Q8_0).
- Proyector multimodal: 2,30 GB adicionales si se usa entrada de imágenes.
- GPU consumer: Q4_K_M encaja en una RTX 4090 (24 GB) a 32K de contexto; Q5_K_M (24,7 GiB) excede ese límite y requiere ajustar el contexto o usar una GPU de 32 GB o superior; IQ4_XS (20,0 GiB) también cabe en 24 GB. Q8_0 (34,8 GiB) queda fuera de las GPU consumer actuales de gama alta.
- GPU profesional recomendadas: A100 40 GB y H100 para Q6_K y Q8_0; A100 80 GB si se quiere añadir el proyector y aumentar el contexto. No hay datos sobre GPU con menor memoria.
- Opciones de despliegue: llama.cpp (`llama-server` y CLI), Ollama (`ollama run hf.co/abacusai/gemma-4-31B-it-GGUF:Q4_K_M`), LM Studio y cualquier runtime compatible con GGUF; el repositorio incluye la etiqueta `endpoints_compatible` en el Hub.
- Latencia y throughput: no disponibles.
- Para ejecutar con imágenes hay que pasar `--mmproj mmproj-gemma-4-31B-it-F32.gguf` en llama-server.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---:|---|---|---|
| `abacusai/gemma-4-31B-it-GGUF` (este) | 30,7 B | no disponible (ejemplos a 32K) | GGUF (5 niveles) | Apache 2.0 + política de usos de Gemma | Conversión estándar de referencia |
| `google/gemma-4-31B-it` | 30,7 B | no disponible | no disponible | Apache 2.0 + política de usos de Gemma | Modelo base original; aquí solo se documenta su relación de cuantización |
| `abacusai/gemma-4-31B-it-faithful` | no disponible | no disponible | no disponible | no disponible | Variante DIAL de Abacus.AI sobre la misma base |
| `abacusai/gemma-4-31B-it-faithful-guard` | no disponible | no disponible | no disponible | no disponible | Variante DIAL con guardas |
| `abacusai/gemma-4-31B-it-injection-guard` | no disponible | no disponible | no disponible | no disponible | Variante DIAL enfocada a inyección de prompt |

No se dispone de datos de benchmarks ni de parámetros comparables de las variantes DIAL en la información proporcionada, por lo que no es posible establecer comparativas de rendimiento entre ellas. Las variantes DIAL se ejecutan, según la model card, con las mismas herramientas y al mismo nivel de cuantización, lo que permite comparar calidad a igualdad de memoria.

## Limitaciones y advertencias

- La model card no declara idiomas soportados, arquitectura, contexto máximo verificado ni benchmarks; cualquier decisión de producción debe basarse en pruebas propias.
- El uso está sujeto a la política de usos prohibidos de Gemma referenciada por el modelo base: Apache 2.0 no es la única restricción aplicable.
- No está avalado ni aprobado por Google; el repositorio pertenece a Abacus.AI y el modelo base es de Google.
- Las cifras de VRAM de la model card asumen una sola ranura, contexto de 32.768 tokens, todas las capas en GPU y proyector desactivado; con más concurrencia, mayor contexto o el proyector cargado la memoria necesaria crece.
- No hay resultados publicados sobre alucinaciones, sesgos ni degradación de precisión por cuantización en esta conversión; IQ4_XS es la variante más ligera y la más expuesta a pérdida de calidad, aunque no se cuantifica la pérdida.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula; la única garantía de calidad documentada es que cada fichero se cargó en llama-server y respondió a cuatro pruebas (thinking activado, thinking desactivado, una tool call y una imagen).
- Los ejemplos de despliegue dependen de la plantilla Jinja (`--jinja`); sin esa opción las llamadas a herramientas y la plantilla de chat pueden no funcionar correctamente.
- Los pesos fueron convertidos con una revisión concreta de llama.cpp (b12969); otras versiones pueden numerar o cargar los tensores de forma distinta y conviene verificar la compatibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante DIAL faithful: https://huggingface.co/abacusai/gemma-4-31B-it-faithful
- Variante DIAL faithful-guard: https://huggingface.co/abacusai/gemma-4-31B-it-faithful-guard
- Variante DIAL injection-guard: https://huggingface.co/abacusai/gemma-4-31B-it-injection-guard
- Abacus.AI: https://abacus.ai
