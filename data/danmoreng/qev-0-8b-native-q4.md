# danmoreng/qev-0.8b-Native-Q4

## Resumen

Qev 0.8B Native Q4 es una cuantización en formato nativo `.q35h` de `labqoat/qev-0.8b`, un fine-tune de decisión construido sobre Qwen3.5-0.8B-Base. Lo publica danmoreng y está pensado para un uso muy concreto: elegir entre opciones suministradas, responder preguntas de sí/no y asignar puntuaciones leyendo los logits de las opciones en CPU, sin generar texto libre. El checkpoint ocupa 466 MB y se sirve a través del servidor `qwen35-cpu` mediante el endpoint `POST /v1/systemone`.

La relevancia del modelo está en su planteamiento como "modelo de decisión" ligero y determinista: la aplicación externa se encarga de ejecutar acciones y gestionar permisos, mientras el modelo solo puntúa alternativas. Esto lo hace adecuado para enrutado de tickets, clasificación y desambiguación en entornos donde no hay GPU disponible.

Técnicamente es una cuantización híbrida: 67 matrices en Q4 (IQ4_NL con grupos de 32), 48 matrices en Q8 y 133 tensores auxiliares en FP32, calibrada con estadísticas de activación de 1.280 peticiones. La licencia es Apache 2.0 y el repo pesa 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B-Base (con atención lineal en parte de las capas, según la descripción de las matrices fusionadas) |
| Parametros totales | 0,8B (modelo base); tamaño de pesos cuantizados 466.124.032 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | H128/Q4-G32-DOT4: 67 matrices IQ4_NL con grupos de 32; 48 matrices Q8; 133 tensores auxiliares FP32; compensación de error por bloques de 128 (damping 0,03 en cuerpo, 0,003 en cabeza) |
| Idiomas soportados | no disponible como lista oficial; la calibración incluye 192 prompts en alemán y 64 en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q35h` (formato nativo propietario del servidor qwen35-cpu); tokenizer y `qev_config.json` en archivos separados |

## Arquitectura y entrenamiento

El modelo es un fine-tune de decisión sobre Qwen3.5-0.8B-Base, del que se conservan los pesos de texto en BF16 como fuente para la cuantización; los pesos de visión se omiten, por lo que el checkpoint es solo texto. La cuantización emplea IQ4_NL con grupos de 32 para 67 matrices (incluida la embedding compartida y la cabeza de salida), Q8 para 48 matrices (18 puertas B/A fusionadas, 18 salidas de atención lineal, seis proyecciones QKV fusionadas y seis salidas de atención) y FP32 para los 133 tensores auxiliares restantes. El refinamiento de escalas usa compensación de error por bloques de 128.

La calibración se hizo con estadísticas de activación específicas de Qev sobre 1.280 peticiones y 283.406 tokens de entrada, ampliando los 1.024 casos originales de entrenamiento y generados con 192 prompts en alemán y 64 en inglés, incluidos 128 de enrutado de herramientas. El cuerpo muestrea hasta 256 posiciones por petición y la cabeza ligada usa solo la posición final de respuesta. Los 255 IDs de opción y las temperaturas originales se mantienen sin cambios: 1,7 para elección, 0,9 para "noul" y 1,25 para puntuación. No se documenta en la información disponible el proceso de RLHF/DPO del modelo base.

## Capacidades

- Elección entre opciones suministradas (choice): devuelve la opción elegida y la distribución de probabilidades sobre las alternativas.
- Respuesta a preguntas de sí/no (noul).
- Asignación de puntuaciones (score) sobre criterios definidos por la aplicación.
- Enrutado de herramientas y decisiones de clasificación (validado en la muestra de calibración con 128 decisiones de tool routing).
- Funcionamiento en CPU sin GPU, con latencia de cientos de milisegundos por decisión.
- Soporte multilingüe limitado a lo observado en calibración: alemán e inglés.
- No genera texto libre: la salida es una decisión estructurada leída de los logits.
- La aplicación externa gestiona acciones y permisos; el modelo no ejecuta acciones.

## Casos de uso

- Enrutado de tickets de soporte: clasificar cada ticket en departamentos (facturación, técnico, ventas) usando el tipo `choice` con criterios por opción; el ejemplo de la model card muestra exactamente este flujo con `answers.department.choice` y `answers.department.probabilities`.
- Desambiguación de intenciones en asistentes conversacionales: dado un mensaje del usuario y un conjunto cerrado de intenciones, el modelo puntúa cada una y la aplicación decide la acción.
- Enrutado de llamadas a herramientas en agentes: seleccionar qué herramienta invocar entre un catálogo fijo, con la ventaja de que la decisión es barata (334 ms de mediana en CPU) y no consume generación de tokens.
- Clasificación binaria de contenido: moderación o filtrado mediante preguntas de sí/no, útil cuando el conjunto de etiquetas es reducido y estable.
- Puntuación de candidatos en pipelines de ranking: asignar scores a respuestas o documentos generados por otro modelo para reordenarlos antes de la entrega.
- Decisión en entornos sin GPU: despliegue en servidores de bajo coste o estaciones de trabajo con CPU, donde un modelo generativo de 0,8B sería demasiado lento o innecesario.
- Prefiltrado en sistemas de atención al cliente: decidir si un ticket requiere escalado humano o puede resolverse automáticamente, antes de invocar un modelo mayor.

## Benchmarks y rendimiento

Rendimiento en CPU (Windows, Ryzen 9 9955HX3D, 8 hilos, chunk de prefill de 128 tokens, sin prefix caching; mediana de tres ejecuciones tras un calentamiento, latencias HTTP incluyendo procesamiento de prompt):

| Checkpoint nativo CPU | Decisiones/s | Latencia mediana | Latencia P95 |
|---|---:|---:|---:|
| Qev Native Q4 (466 MB) | 3,01 | 334 ms | 423 ms |
| Qev Q4 (425 MB) | 2,35 | 448 ms | 525 ms |

Calidad de decisión sobre 130 peticiones (50 tickets en alemán, 16 en inglés y 64 decisiones de enrutado de herramientas en alemán):

| Checkpoint | Tickets DE correctos | Tickets EN correctos | Tool routing correcto |
|---|---:|---:|---:|
| Qev Native Q4 | 40 | 14 | 30 |
| Qev Q4 (425 MB) | 32 | 15 | 30 |

Abstención (subconjunto When2Call, 246 casos con acción correcta `cannot_answer`): Native Q4 identificó 37 casos; el modelo nativo de 425 MB identificó 51. Las puntuaciones completas de Jev Skills y When2Call no están disponibles para este checkpoint. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU. El archivo de pesos ocupa 466.124.032 bytes (466 MB) y el repo completo 0,5 GB.
- CPU: el servidor `qwen35-cpu` se compila con CMake en Linux; la prueba de rendimiento usó un Ryzen 9 9955HX3D con 8 hilos.
- GPU: no requerida ni documentada; no hay soporte descrito para CUDA.
- Despliegue: exclusivamente mediante el servidor `qwen35-cpu` (revisión `8f60486`), que carga el formato `.q35h` junto con el tokenizer y `qev_config.json`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 334 ms de mediana y 423 ms de P95 por decisión HTTP con 8 hilos; throughput de 3,01 decisiones/s.
- Almacenamiento: directorio de modelo de aproximadamente 0,5 GB incluyendo tokenizer y configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento decisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qev Native Q4 (este) | 0,8B | `.q35h` nativo | no disponible | 3,01 dec/s; 40/50 tickets DE | Apache 2.0 | Hugging Face |
| Qev Q4 (425 MB) | 0,8B | nativo | no disponible | 2,35 dec/s; 32/50 tickets DE | Apache 2.0 | Hugging Face |
| labqoat/qev-0.8b (base) | 0,8B | BF16 | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: los pesos de visión se omiten deliberadamente en la cuantización.
- No genera texto libre; está restringido a elección, sí/no y puntuación sobre opciones suministradas.
- La abstención es un punto débil documentado: en el subconjunto When2Call de 246 casos, Native Q4 identificó 37 frente a 51 del modelo de 425 MB. El autor advierte que este subconjunto no estima la calidad global de enrutado.
- En enrutado de herramientas, cinco errores se corrigieron y cinco decisiones antes correctas pasaron a erróneas respecto al checkpoint de 425 MB; conviene validar umbrales de confianza en datos representativos.
- La calibración de pesos no garantiza que un umbral de confianza concreto sea fiable en producción; hay que validarlo por aplicación.
- Idiomas: la evidencia de calidad se limita a alemán e inglés; el resto de idiomas no está evaluado.
- Formato propietario `.q35h`: requiere el servidor `qwen35-cpu` en una revisión concreta; no es portable a ecosistemas estándar de inferencia.
- El API usa el mismo ID de modelo que el checkpoint de 425 MB; el autor recomienda identificar el modelo por repositorio y hash de pesos (SHA-256 de `model.q35h`: `e2c5ebf64b16ab943af1398e394cc429dd02c91fe3e0e6f1125f94d0230fa75c`).
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni evaluación de sesgos.
- Riesgo de alucinación no evaluado en la información disponible; al no generar texto, el riesgo se traslada a decisiones incorrectas de clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danmoreng/qev-0.8b-Native-Q4
- Modelo base: https://huggingface.co/labqoat/qev-0.8b
- Revisión del modelo base usada: https://huggingface.co/labqoat/qev-0.8b/tree/6334efd2d556cad22a3040049efb2887a60e7fb2
- Checkpoint de 425 MB: https://huggingface.co/danmoreng/qev-0.8b-H128-Q4-G32-DOT4
- Servidor qwen35-cpu (revisión probada): https://github.com/Danmoreng/qwen35-cpu/tree/8f60486a67f988772275ca6433f3f67a47c34adc
- Guía del API de decisión: https://github.com/Danmoreng/qwen35-cpu/blob/main/docs/server.md#qev-decision-api
- Métodos y evidencia de benchmarks: https://github.com/Danmoreng/qwen35-cpu/blob/main/docs/benchmarks/qev-native-q4-2026-12-12.md
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call/tree/0582f7749df63a96fdc3070932e83e72396ace53
