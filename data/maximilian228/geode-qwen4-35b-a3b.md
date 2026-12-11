# Maximilian228/Geode-Qwen4-35B-A3B

## Resumen

Geode-Qwen4-35B-A3B es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen y redistribuido por el usuario Maximilian228 para su uso en Geode, una aplicación Android que ejecuta modelos de lenguaje íntegramente en el teléfono sin conexión a la nube ni cuenta de usuario. El modelo base es un mixto de expertos (MoE) de 35.000 millones de parámetros con 3.000 millones activos por token, más una tabla de embeddings de n-gramas de 20.000 millones de parámetros, diseñado para razonamiento, generación de texto, código y comprensión de imágenes.

La relevancia de este paquete radica en que adapta un modelo de esa escala a un formato propietario de Geode (no GGUF) que permite su ejecución desde almacenamiento flash en teléfonos de 64 bits con 12 GB de RAM o más, leyendo solo una fracción de los pesos por token. Se ofrecen dos variantes: Q4 (expertos enrutados a 4 bits, 41,7 GB con tabla FP8 o 32,7 GB con tabla q4) y Q2 (expertos a 2 bits, 33,5 GB o 24,5 GB), esta última optimizada para velocidad a costa de exactitud.

El modelo base fue entrenado para 1.048.576 tokens de contexto, aunque la aplicación limita la ventana a 131.072 tokens para mantener la caché KV dentro de la memoria de un teléfono. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet, 10 atención dispersa con indexador), 4 flujos residuales con compuerta, 256 expertos (8 activos + 1 compartido por token) |
| Parametros totales | 308.901 (según safetensors; incluye tabla de embeddings de n-gramas de 20 B) |
| Parametros activos | 3 B por token (aprox.) |
| Longitud de contexto | 1.048.576 tokens entrenados; la app Geode ofrece hasta 131.072 |
| Tipos de cuantizacion | Q4: expertos q4i GPTQ, embedding q8, routers/residuales/indexador/proyecciones n-grama bf16, tabla n-grama FP8 o q4i, MTP q8/q4i, visión q8. Q2: expertos q2i GPTQ, resto igual |
| Idiomas soportados | no disponible (la model card menciona inglés, ucraniano, alemán, polaco y código en el conjunto de evaluación de cuantización) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Geode (`geode.v3.json` / `geode.v2.json`); no es GGUF y no carga en otros runtimes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas que combina 30 capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y 10 capas de atención dispersa con un indexador, más cuatro flujos residuales con compuerta. Cada capa dispone de 256 expertos, de los que 8 responden a cada token junto con uno compartido. Incorpora además una tabla de embeddings de n-gramas de 20.000 millones de parámetros y una capa MTP (multi-token prediction) que actúa como borrador para decodificación especulativa.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Lo que sí se documenta es el proceso de cuantización: los expertos enrutados y las matrices densas se cuantizaron con GPTQ directamente desde el checkpoint BF16 de Qwen, y los expertos enrutados de la capa MTP se cuantizaron con GPTQ sobre los propios estados ocultos del modelo, logrando que sus borradores coincidan con los de la capa MTP BF16 en el 97,9% de las posiciones reservadas. La calidad de la cuantización se midió con KL forzado por profesor sobre 4.472 tokens: 0,0800 con tabla FP8 (93,5% de coincidencia en el token superior) y 0,41 para el paquete Q2 (85,1%).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activable y desactivable.
- Comprensión de imágenes mediante un codificador de visión q8 GPTQ incluido como complemento (486 MB).
- Generación de código y llamadas a herramientas (tool calls), evaluadas en el conjunto de calibración de la cuantización.
- Decodificación especulativa mediante capa MTP, que acelera la generación sin alterar la respuesta final (los borradores siempre se verifican).
- Soporte multilingüe parcial: la evaluación de cuantización incluye inglés, ucraniano, alemán y polaco.
- Máscara de script (complemento `langmask`): evita caracteres de otro alfabeto (chinos, palabras en inglés) en respuestas escritas en otro idioma, mediante una actualización de bajo rango sobre los logits, sin modificar pesos ni estados ocultos.
- Complemento "Fewer refusals" (menos rechazos) específico para el paquete Q2.

## Casos de uso

- Asistente personal offline en Android: el paquete Q4 o Q2 se ejecuta desde flash en un teléfono con 12 GB de RAM, permitiendo conversaciones multi-turno con hasta 131.072 tokens de contexto sin enviar datos a ningún servidor.
- Atención al cliente en dispositivos sin conectividad: el modelo puede gestionar conversaciones largas gracias a su ventana de contexto extendida y a la caché KV de 11,4 KB por token más 1,4 KB del indexador, adecuada para memoria de teléfono.
- Generación de código en movilidad: soporta tool calling y puede integrarse en flujos de trabajo de edición o revisión de código desde el propio dispositivo, con la variante Q2 priorizando velocidad de respuesta.
- Procesamiento de documentos con imágenes: el codificador de visión permite extraer información de capturas, fotos o documentos escaneados directamente en el teléfono.
- Traducción y redacción multilingüe: con la máscara de script activada, se evitan caracteres extraños de otros alfabetos en respuestas en ucraniano, alemán o polaco, mejorando la limpieza del texto generado.
- Razonamiento asistido en entornos sin red (campo, aviación, zonas rurales): el modo de razonamiento activable permite resolver problemas de lógica o matemáticas sin depender de la nube.
- Privacidad y cumplimiento normativo: al no requerir cuenta ni conexión, el modelo es adecuado para escenarios donde los datos no pueden salir del dispositivo (sanidad, legal, finanzas personales).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento documentados son métricas de cuantización y velocidad:

| Metrica | Q4 (FP8) | Q4 (q4) | Q2 |
|---|---|---|---|
| KL vs BF16 (4.472 tokens) | 0,0800 | 0,0802 | 0,41 |
| Coincidencia token superior | 93,5% | 93,4% | 85,1% |
| Tamano de descarga | 41,7 GB | 32,7 GB | 33,5 / 24,5 GB |
| Velocidad de lectura de prompt (Snapdragon 8 Elite, 16 GB) | referencia | — | 1,4–1,8× más rápida |
| Velocidad de respuesta | referencia | — | igual a 1,4× más rápida |

La model card indica que el modelo base queda "un poco por debajo de Qwen3.8-Flash-Next" en benchmarks, con un tercio del tamano de ese paquete, pero no se aportan cifras concretas.

## Requisitos de hardware

- RAM: mínimo 12 GB en teléfono de 64 bits; se recomiendan 16 GB. El paquete Q2 está pensado para 12 GB con 16 GB preferible.
- Almacenamiento libre: 41,7 GB (Q4 con tabla FP8), 32,7 GB (Q4 con tabla q4), 33,5 GB (Q2 con FP8) o 24,5 GB (Q2 con q4).
- GPU: no aplica; la inferencia se realiza en CPU/GPU integrada del teléfono. El único dato de rendimiento corresponde a un Snapdragon 8 Elite con 16 GB de RAM y 10 GB asignados al modelo.
- No cabe en GPU de consumo convencionales en su formato nativo; los pesos son de formato propietario de Geode y no cargan en vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: exclusivamente mediante la aplicación Geode para Android (versión 0.10.35 o superior para el paquete Q2; 0.10.31 o superior para las rutas `v3/` del paquete Q4).
- Latencia y throughput: solo se documenta la comparación relativa Q2 frente a Q4 (prompts 1,4–1,8× más rápidos; respuestas entre igual y 1,4× más rápidas). No hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Geode-Qwen4-35B-A3B | 35 B MoE (3 B activos) + 20 B n-gramas | 1.048.576 entrenados; 131.072 en app | Apache 2.0 | Propietario Geode; solo Android |
| Qwen4-35B-A3B (base) | 35 B MoE (3 B activos) + 20 B n-gramas | 1.048.576 | Apache 2.0 | BF16 en Hugging Face; requiere hardware de servidor |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible; la model card lo cita como referencia de rendimiento superior |

No se dispone de datos de benchmarks comparativos ni de especificaciones detalladas de Qwen3.8-Flash-Next en la información proporcionada.

## Limitaciones y advertencias

- El paquete Q2 es notablemente menos exacto que el Q4 (KL 0,41 frente a 0,08; coincidencia del token superior 85,1% frente a 93,5%), por lo que no es adecuado para tareas que exijan alta fidelidad.
- El formato es propietario de Geode: no es GGUF y no se puede cargar en otros runtimes, lo que limita su portabilidad y su uso en servidores.
- La ventana de contexto efectiva en la app (131.072 tokens) es ocho veces menor que la entrenada (1.048.576), una restricción impuesta por la memoria del teléfono.
- Los idiomas soportados no están documentados oficialmente; la evaluación de cuantización solo cubre inglés, ucraniano, alemán, polaco y código.
- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- El complemento "Fewer refusals" del paquete Q2 reduce los rechazos del modelo, lo que puede aumentar el riesgo de respuestas inapropiadas en producción.
- La máscara de script modifica los logits en tiempo de inferencia; aunque es desactivable, su efecto sobre la calidad general no está cuantificado más allá de la eliminación de caracteres extraños.
- Requiere versiones específicas de la app Geode (0.10.35 o superior para Q2 y para la máscara de script), lo que puede excluir dispositivos con versiones anteriores.
- No hay datos publicados de benchmarks estándar ni de rendimiento absoluto en tokens por segundo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aplicación Geode: https://geode.tifu.xyz
- Adaptador Qwen4-35B-A3B-Unbound de nokeep (origen de la máscara de script): no disponible en la información proporcionada
