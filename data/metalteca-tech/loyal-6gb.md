# metalteca-tech/loyal-6gb

## Resumen

Loyal 6GB es un modelo de lenguaje de 27B parámetros cuantizado en pesos ternarios (-1, 0, +1), publicado por metalteca-tech con el identificador `metalteca-tech/loyal-6gb` en Hugging Face. Deriva del modelo base Qwen/Qwen3.8-27B y se distribuye como un único archivo GGUF de 6,2 GB que incluye pesos, tokenizador y plantilla de chat. La cuantización ternaria reduce el tamaño un 8,7 veces respecto a los 53,8 GB del modelo en 16 bits, lo que permite ejecutarlo en portátiles y equipos de consumo.

El modelo está orientado a asistentes personales locales, con énfasis en seguimiento de instrucciones, llamada a herramientas (tool calling) y razonamiento encadenado. Mantiene la ventana de contexto completa de 262.144 tokens del modelo base, activa un modo de razonamiento por defecto (etiquetas think) y utiliza el mismo formato de herramientas que otros modelos de la familia. Se trata del primer checkpoint publicado y el autor indica que el entrenamiento continúa.

Su relevancia actual radica en que combina un tamaño de modelo grande (26,90B parámetros) con un presupuesto de memoria de solo 6,16 GB en disco y sin pérdida aparente en tareas de seguimiento de instrucciones y uso de herramientas, según los benchmarks declarados por el autor frente al modelo base y a otro 27B ternario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B (atención híbrida: lineal y completa) |
| Parámetros totales | 26.895.998.464 (26,90B) |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Pesos ternarios (TQ1_0) para el decodificador; Q3_K para la cabeza de salida; Q2_K para los embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `loyal-6gb.gguf`, 6.163.839.520 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3.8-27B, una red transformer con combinación de mecanismos de atención lineal y atención completa. Los pesos del decodificador se almacenan en formato ternario (TQ1_0) y ocupan 5,13 GB; la cabeza de salida usa cuantización Q3_K (0,55 GB) y los embeddings de tokens Q2_K (0,42 GB). El archivo GGUF incluye además tokenizador y plantilla de chat, y solo requiere un runtime que aplique la transformación de base rotada en tiempo de carga.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens utilizados, ni sobre el uso de RLHF o DPO. Tampoco se detalla el procedimiento de cuantización/training ternario más allá de la librería GGUF. El único detalle técnico declarado es que los pesos ternarios se guardan en una base rotada que el runtime debe transformar al cargar, y que el modelo se evaluó con los pesos ternarios expandidos a BF16 para el benchmark τ²-bench.

## Capacidades

- Generación de texto conversacional multi-turno.
- Seguimiento de instrucciones, incluido con reglas nuevas en tiempo de ejecución.
- Razonamiento encadenado con modo de pensamiento activado por defecto (etiquetas think), desactivable mediante `chat_template_kwargs.enable_thinking = false`.
- Llamada a herramientas y funciones en formato compatible con la familia Loyal.
- Razonamiento de múltiples pasos y uso de memoria entre turnos de herramientas.
- Capacidades multilingües: no disponible.
- Capacidad de visión o audio: no disponible.

## Casos de uso

- Asistente personal local: ejecutar el modelo en un portátil con la ventana completa de 262.144 tokens para mantener conversaciones largas y contexto de archivos del usuario sin salir del equipo.
- Automatización de herramientas internas: aprovechar el tool calling con la ventana larga para orquestar búsquedas, bases de datos y APIs en un asistente de escritorio.
- Atención al cliente automatizada: gestionar conversaciones multi-turno con contexto extenso, con la ventaja de que el modelo cabe en un solo GGUF de 6,16 GB.
- Agentes de múltiples pasos: usar el modo de pensamiento y la llamada a herramientas para descomponer tareas y ejecutar acciones interconectadas.
- Entornos con restricciones de memoria/almacenamiento: desplegar en equipos con GPU de 8-16 GB o incluso en CPU, donde un modelo de 27B en 16 bits sería inviable.
- Evaluación local y experimentación con cuantización ternaria: probar modelos ternarios en pipelines de investigación sin necesidad de infraestructura de gran tamaño.
- Desarrollos offline/privados: el formato GGUF y la ejecución con llama-server permiten procesar información sensible sin conexión a servicios externos.

## Benchmarks y rendimiento

El autor publica resultados de benchmarks propios frente al modelo base Qwen 3.8 27B en 16 bits y a Bonsai 2.5 27B. Los valores corresponden a la información proporcionada y no han sido verificados.

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolución de problemas de usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Llamada a herramientas | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Finalización de tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

Detalle de BFCL v4 para Loyal 6GB:

| Prueba | Loyal 6GB |
|---|---:|
| Non-live AST | 84,4 |
| Live | 78,2 |
| Detección de irrelevancia | 77,9 |
| Multi-turno | 53,0 |
| Memoria | 69,3 |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 6,16 GB en disco; en ejecución con llama-server y decodificación por GPU se recomienda reservar algo más de 6 GB para los pesos, más el KV cache.
- Cabe en GPU de consumo: sí, con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RX 7600 8 GB) si se ajusta el tamaño de contexto; con 16 GB o más se dispone de margen para contextos mayores.
- GPU recomendadas: RTX 4090, RTX 4080, A100, H100 u otras GPU con 16 GB o más para contextos grandes; en GPU de 8 GB funciona con `--ctx-size` reducido.
- Despliegue: llama.cpp/llama-server, con soporte OpenAI-compatible en `/v1`. Éstas son las opciones usadas por el autor; el modelo requiere un build específico de llama.cpp con el parche de transformación de base en tiempo de carga. Opciones como vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización / formato |
|---|---|---|---|---|
| Loyal 6GB (`metalteca-tech/loyal-6gb`) | 26,90B | 262.144 | Apache 2.0 | Ternario (TQ1_0) GGUF, 6,16 GB |
| Qwen 3.8 27B (base) | 27B | 262.144 | Apache 2.0 | 16 bits, ~53,8 GB |
| Bonsai 2.5 27B | 27B | no disponible | no disponible | Ternario, 27B |

Loyal 6GB obtiene mejores resultados que Bonsai 2.5 27B y Qwen 3.8 27B en IFEval, IFBench, τ²-bench, BFCL v3 y BFCL v4 según los datos del autor. No hay datos disponibles sobre los modelos comparables en el resto de especificaciones.

## Limitaciones y advertencias

- Se trata de un primer checkpoint; el autor declara que el entrenamiento continúa, por lo que el comportamiento puede cambiar en versiones futuras.
- Sesgos conocidos y composición del dataset: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponible.
- Requiere una build específica de llama.cpp con un parche concreto; no es compatible con runtimes estándar sin esa modificación.
- Los pesos ternarios se almacenan en base rotada y se transforman al cargar; no se recomienda su uso fuera del runtime indicado.
- En benchmark τ²-bench los pesos se expandieron a BF16, no se probó la versión ternaria en ese test.
- La penalización de presencia recomendada (1,5) puede alterar nombres, IDs o código que necesiten repetirse exactamente; hay que ajustarla a 0 en esos casos.
- Licencia Apache 2.0: se permite uso comercial, pero el modelo base Qwen3.8-27B también está bajo Apache 2.0 y se deben conservar sus avisos.
- No hay información sobre uso en producción, estabilidad o tolerancia en contextos de 262K tokens con los pesos ternarios.

## Enlaces

- Hugging Face: https://huggingface.co/metalteca-tech/loyal-6gb
- Model Overview (Loyal AI): https://loyal.ai/6gb
- Proyecto Loyal AI: https://loyal.ai/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- Repositorio τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
- Licencia Apache 2.0: https://huggingface.co/LoyalAI/loyal-6gb/blob/main/LICENSE
- Modelo base Qwen3.8-27B: referencia mencionada en la model card; no se facilita URL.
