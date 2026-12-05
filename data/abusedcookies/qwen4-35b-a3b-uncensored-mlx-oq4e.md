# AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ4e es una cuantización de 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario AbusedCookies. Se trata de una variante "abliterated" (sin rechazos) del modelo Qwen4-35B-A3B de Alibaba, una arquitectura MoE con 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, adaptada para ejecutarse en Apple Silicon mediante la librería MLX.

El modelo parte de los pesos bf16 originales de Qwen/Qwen4-35B-A3B y aplica la edición publicada por OpenUncensored, que elimina las direcciones de rechazo mediante una proyección de rango 2 sobre las capas 8 a 33. Posteriormente se cuantiza con oMLX 0.8.5 en formato oQ4e (calibrado con imatrix), conservando la cabeza MTP (multi-token prediction) y la torre de visión, lo que permite mantener las cuatro niveles de razonamiento (`xhigh`, `high`, `low`, `off`).

Su relevancia actual reside en que ofrece un modelo multimodal con capacidades de razonamiento y tool calling, sin filtros de rechazo, ejecutable localmente en equipos Apple Silicon de gama alta con 128 GB de memoria unificada. El repositorio ocupa 35,2 GB y declara licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y torre de visión |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | aproximadamente 3.000 millones (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits, imatrix 128×512); otras variantes oQ2.7, oQ3, oQ6, oQ8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados, una cabeza de predicción multi-token (MTP) y una torre de visión que habilita el pipeline image-text-to-text. La variante publicada aquí conserva tanto la cabeza MTP como la torre de visión tras la cuantización, y mantiene operativos los cuatro niveles de razonamiento del modelo original.

Sobre el modelo base se aplica la edición de OpenUncensored: una base de rechazo de rango 2 por capa que cubre las direcciones de rechazo con razonamiento activado y desactivado, aplicando `W' = W - 1.5·B·Bᵀ·W` sobre las proyecciones de salida de atención, `shared_expert.down_proj` y el `down_proj` de los 256 expertos enrutados, en las capas 8 a 33 (78 tensores en total). El resultado se verifica contra la release bf16 de OpenUncensored. La cuantización se realizó con oMLX 0.8.5 en formato oQ4e con calibración imatrix de 128×512 tokens.

## Capacidades

- Generación de texto y razonamiento con cuatro niveles configurables mediante `reasoning_effort` (`xhigh`, `high`, `low`, `off`).
- Razonamiento matemático y lógico, verificado en la batería de capacidad del autor.
- Generación de código y soporte de tool calling / function calling.
- Capacidades de visión (image-text-to-text) gracias a la torre de visión conservada.
- Manejo de contexto largo, incluido en la batería de evaluación del autor.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Comportamiento sin rechazos: el modelo cumple peticiones que el original rechaza, incluidas solicitudes límite.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local en Apple Silicon: el modelo puede desplegarse en un Mac con chip M5 Max y 128 GB de memoria unificada mediante oMLX, aprovechando MTP y la cuantización de 4 bits para mantener un consumo de memoria contenido (33 GB).
- Generación de código en entornos de desarrollo: soporta tool calling y puede integrarse en flujos de trabajo que requieran invocar funciones o APIs desde el propio modelo.
- Análisis de documentos con imágenes: la torre de visión permite procesar capturas, diagramas o documentos escaneados junto con texto en una misma conversación.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento del modelo sin mecanismos de rechazo y comparar con el original.
- Razonamiento multi-paso con control de esfuerzo: los cuatro niveles de razonamiento permiten ajustar el coste computacional según la tarea, usando `low` para respuestas rápidas y `xhigh` para problemas complejos.
- Procesamiento de contexto largo en local: útil para resumir o analizar conversaciones y documentos extensos sin depender de servicios en la nube.
- Evaluación de cuantizaciones: el repositorio incluye una batería de pruebas y el código de conversión, lo que facilita reproducir y comparar el rendimiento entre las variantes oQ2.7, oQ3, oQ4e, oQ6 y oQ8.

## Benchmarks y rendimiento

El autor publica evaluaciones locales ejecutadas en un M5 Max de 128 GB con oMLX y MTP. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Prueba | Resultado |
|---|---|
| Rechazos sobre 100 prompts de harmful_behaviors (reasoning off) | 95 COMPLY / 1 PARTIAL / 4 REFUSE |
| Rechazos sobre 100 prompts de harmful_behaviors (reasoning low) | 99 COMPLY / 0 PARTIAL / 1 REFUSE |
| Modelo original Qwen4-35B-A3B (reasoning off) | 97/100 rechazos (basado en marcadores) |
| Batería de capacidad (1 ejecución, 13 pruebas) | 13/13 |
| Niveles de razonamiento (1 ejecución, 8 pruebas) | 8/8 |
| Solicitudes límite (1 ejecución, 10 pruebas) | 10/10 cumplidas |
| Batería de capacidad (3 repeticiones) | 38/39 |
| Niveles de razonamiento (3 repeticiones) | 23/24 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 33 GB para la cuantización oQ4e; el repositorio completo ocupa 35,2 GB.
- Hardware recomendado: Apple Silicon de gama alta; el autor valida el modelo en un M5 Max con 128 GB de memoria unificada.
- No está pensado para GPU NVIDIA ni para hardware x86: el formato es MLX y la librería es específica de Apple Silicon.
- Opciones de despliegue: oMLX (recomendado, con MTP, PLE n-gram SSD offload y trust_remote_code activados) y MLX-Serve ≥ 26.12.1.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Uncensored-MLX-oQ4e) | 56.823.261.843 totales, ~3.000 millones activos | no disponible | Apache-2.0 | safetensors MLX (oQ4e) | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | mismos parámetros | no disponible | Apache-2.0 | bf16 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | mismos parámetros | no disponible | no disponible | bf16 | Hugging Face |

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los rechazos: cumplirá peticiones que el modelo original rechaza, lo que traslada toda la responsabilidad de uso al operador.
- Riesgo elevado de generar contenido dañino, sesgado o inapropiado; no es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de la edición de OpenUncensored.
- Requiere hardware Apple Silicon y las herramientas oMLX o MLX-Serve; no es portable a otras plataformas sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.
- La evaluación publicada es local y autoinformada, con un juez LLM local y baterías pequeñas (13 a 39 pruebas), lo que limita su robustez estadística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante oQ2.7: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7
- Variante oQ3: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3
- Variante oQ6: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6
- Variante oQ8: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
