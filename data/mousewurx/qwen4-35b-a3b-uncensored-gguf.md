# MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una compilación de cuantizaciones GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una versión con el mecanismo de rechazo ablacionado (refusal-ablated) del Qwen/Qwen4-35B-A3B del equipo Qwen. El autor de esta conversión es MouseWurX, que publica los pesos en formato GGUF listos para motores basados en llama.cpp. La relevancia de este repositorio es práctica: permite ejecutar un modelo de arquitectura Mixture-of-Experts con nombre en clave `qwen4exp` en hardware de consumo mediante cuantizaciones de 3 a 8 bits.

El modelo subyacente es un MoE de 35B de parámetros nominales con aproximadamente 3B de parámetros activos por token (de ahí el sufijo A3B), lo que busca un equilibrio entre calidad de razonamiento y coste de inferencia. Según los metadatos reales de safetensors, el recuento total de parámetros es de 56.376.690.560, cifra que no coincide con los 35B del nombre comercial y que conviene tener en cuenta al planificar memoria. La ventana de contexto, los idiomas y los datos de entrenamiento no están documentados en la información disponible.

El interés técnico añadido está en el proceso de conversión: los ficheros se generaron con un fork de llama.cpp llamado Lamplight (commit `8465b72`), que introduce soporte para la arquitectura `qwen4exp`, una tabla n-gram y una cabeza MTP (multi-token prediction) embebidas en cada fichero. Esto implica que los GGUF no funcionan en versiones estándar de llama.cpp hasta que dicho soporte se integre upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer MoE (arquitectura GGUF `qwen4exp`, derivada de Qwen4) |
| Parámetros totales | 56.376.690.560 según safetensors; nombre comercial 35B |
| Parámetros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 32768`) |
| Tipos de cuantización | BF16 (partido en varios ficheros), Q8_0, Q6_K, Q5_K_M, IQ4_XS, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tabla n-gram y cabeza MTP embebidas) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE) de la familia Qwen4, en el que solo una fracción de los expertos se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño total. La variante Uncensored se obtuvo mediante ablación de la dirección de rechazo (abliteration) sobre los pesos del modelo original, técnica que elimina o atenúa el comportamiento de negativa a responder sin reentrenar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La conversión a GGUF se realizó con el conversor Lamplight (fork de llama.cpp, commit `8465b72`, arquitectura `qwen4exp`) e incluye una tabla n-gram y una cabeza MTP dentro de cada fichero. La tabla n-gram debe mantenerse en RAM del sistema mediante `-ot per_layer_token_embd=CPU`, y la cuantización Q4_K_M emplea la imatrix de Unsloth (`imatrix_unsloth.gguf_file`, revisión `baa46a4`). Los ficheros BF16 y Q8_0 están divididos en partes y deben cargarse apuntando a la parte `-00001-of-0000N.gguf`.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en el repositorio).
- Razonamiento y generación de código heredados del modelo Qwen4 base, aunque no verificados en esta ficha.
- Comportamiento sin rechazo: la ablación elimina las negativas automáticas del modelo original, lo que amplía el rango de respuestas pero también el riesgo de contenido dañino.
- Soporte de decodificación con cabeza MTP y tabla n-gram para acelerar la generación en motores compatibles.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) en infraestructura de despliegue.
- Solo texto: no incluye proyector de visión en estos ficheros.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas del modelo ablacionado con las del Qwen4 original para estudiar cómo se distribuye la dirección de rechazo en el espacio de activaciones.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o narrativa con temáticas sensibles donde las negativas automáticas resultan un obstáculo, ejecutando la cuantización Q4_K_M en una GPU de consumo.
- Evaluación de cuantizaciones: el repositorio ofrece la misma matriz de pesos en Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16, lo que permite medir la degradación de calidad por nivel de compresión con un pipeline idéntico.
- Pruebas de motores de inferencia: sirve como banco de pruebas para validar el soporte de la arquitectura `qwen4exp`, la tabla n-gram y la cabeza MTP en forks de llama.cpp antes de que lleguen a upstream.
- Despliegue local de un MoE de gran tamaño: con aproximadamente 3B de parámetros activos, la cuantización Q3_K_M o IQ4_XS permite servir el modelo en una sola GPU consumer con contexto moderado, útil para prototipos de asistentes conversacionales.
- Análisis de contenido sensible en entornos controlados: generación de escenarios adversarios para entrenar clasificadores de seguridad o sistemas de moderación, aprovechando que el modelo no rechaza las peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere del orden de 110-115 GB (los 56.376 millones de parámetros a 2 bytes por peso); Q8_0 en torno a 60 GB; Q4_K_M alrededor de 32-35 GB; Q3_K_M e IQ4_XS por debajo de 30 GB. Son estimaciones a partir del recuento de parámetros, no cifras publicadas.
- GPU recomendadas: H100 o A100 de 80 GB para BF16 y Q8_0; dos RTX 4090 (24 GB cada una) o una RTX 5090 para Q4_K_M; RTX 4090 única para Q3_K_M e IQ4_XS con contexto reducido.
- Cabe en GPU consumer: sí, en las cuantizaciones Q3_K_M, IQ4_XS y Q4_K_M, siempre que se reserve RAM del sistema para la tabla n-gram.
- Despliegue: exclusivamente con el fork Lamplight en el commit `8465b72` (objetivo `llama-server`) o con cualquier motor que incorpore el soporte `qwen4exp` de ese commit. Las versiones estándar de llama.cpp, Ollama, vLLM o TGI rechazarán los ficheros con "unknown model architecture".
- Comando de referencia: `./build/bin/llama-server -m Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf -ot per_layer_token_embd=CPU -c 32768 -ngl 99`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF | 56,4B (safetensors) | ~3B | no disponible | Apache 2.0 | GGUF | Requiere fork Lamplight |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | ~3B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | no disponible | ~3B | no disponible | no disponible | no disponible | Modelo original con rechazo |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La ablación de rechazo elimina las negativas automáticas, pero no garantiza la eliminación de sesgos ni de conocimiento dañino; el modelo puede producir contenido ilegal, peligroso u ofensivo sin filtro.
- Riesgo elevado de alucinación, como en cualquier modelo de lenguaje, agravado por la falta de benchmarks publicados que permitan calibrar su fiabilidad.
- La arquitectura `qwen4exp` no está integrada en llama.cpp upstream: los ficheros solo funcionan con el fork Lamplight en el commit exacto `8465b72`, lo que complica el mantenimiento y la portabilidad a producción.
- La tabla n-gram debe residir en RAM del sistema; ignorar `-ot per_layer_token_embd=CPU` puede provocar fallos de memoria o degradación severa del rendimiento.
- El recuento real de parámetros (56,4B) difiere del nombre comercial (35B), lo que puede llevar a subestimar los requisitos de VRAM en cuantizaciones altas.
- Sin soporte de visión en estos ficheros y sin información sobre idiomas, por lo que no se puede garantizar un comportamiento multilingüe adecuado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre la idoneidad del modelo ablacionado para productos dirigidos al público.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, sin validación comunitaria de la calidad de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia con imatrix: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fork Lamplight de llama.cpp: https://github.com/mousewurx/lamplight
