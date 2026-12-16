# LoyalAI/loyal-6gb

## Resumen

Loyal 6GB es un modelo de lenguaje de 26.895.998.464 parámetros (aproximadamente 26,9B) desarrollado por LoyalAI, derivado de Qwen/Qwen3.8-27B y distribuido como un único archivo GGUF de 6,16 GB. Su rasgo distintivo es el uso de pesos ternarios (valores -1, 0 y +1) en el decodificador, lo que reduce el peso en disco aproximadamente 8,7 veces respecto a la misma arquitectura en 16 bits (53,8 GB). Está pensado para asistentes personales ejecutados en local, con la privacidad como argumento principal: todo el procesamiento ocurre en la máquina del usuario.

El modelo conserva la ventana de contexto completa de 262.144 tokens de la arquitectura base, que combina atención lineal y atención completa (híbrida), e incluye modo de razonamiento activado por defecto y soporte de llamadas a herramientas. La model card lo presenta como un primer checkpoint todavía en entrenamiento, con especial énfasis en seguimiento de instrucciones, uso de herramientas y finalización de tareas multi-paso.

Su relevancia actual radica en que demuestra que un modelo de ~27B puede caber en 6 GB y ejecutarse en un portátil junto a otras aplicaciones, manteniendo un contexto de 262K y capacidades de agente. La licencia Apache 2.0, heredada de Qwen3.8-27B, facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal y atención completa), base Qwen3.8-27B |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos ternarios TQ1_0 en el decodificador (5,13 GB), cabeza de salida Q3_K (0,55 GB), embeddings Q2_K (0,42 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `loyal-6gb.gguf`, 6.163.839.520 bytes) |

Datos adicionales del archivo: SHA-256 `fd6c4ab8bad7bd626b70c14fe139818b2501c54ced96130672afc01aed8ec079`, tamaño del repositorio 6,2 GB.

## Arquitectura y entrenamiento

Loyal 6GB parte de Qwen/Qwen3.8-27B, un transformer con arquitectura híbrida que alterna capas de atención lineal y atención completa. Sobre esa base, LoyalAI aplica una cuantización ternaria: casi todos los pesos del decodificador se almacenan como -1, 0 o +1 en formato TQ1_0, mientras que la cabeza de salida se cuantiza a Q3_K y los embeddings a Q2_K. La model card indica que los pesos ternarios se guardan en una base rotada, por lo que requieren un build de llama.cpp que aplique la transformación correspondiente en tiempo de carga (commit base y parche incluidos en el repositorio, en `runtime/llama-cpp-base-commit.txt` y `runtime/llama-cpp-explicit-post.patch`).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo "piensa antes de responder" y que las llamadas a herramientas siguen el mismo formato que Loyal, pero no especifica el proceso de alineamiento. El checkpoint publicado es el primero y el entrenamiento continúa según el autor. Los ajustes de muestreo recomendados (presence penalty 1,5, temperature 1,0, top-p 0,95, top-k 20, min-p 0) se emplearon en la evaluación de τ²-bench con los pesos ternarios expandidos a BF16.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Modo de razonamiento (thinking) activado por defecto; puede desactivarse mediante `chat_template_kwargs` con `enable_thinking: false`.
- Llamadas a herramientas y function calling en formato compatible con la API de OpenAI (`/v1/chat/completions`), con soporte de plantilla Jinja.
- Ejecución de tareas multi-paso y uso de memoria en el contexto de agentes (evaluado en BFCL v4, incluida la categoría Memory).
- Seguimiento de instrucciones, incluidas reglas nuevas (IFEval, IFBench).
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente personal en local: el modelo cabe en 6,16 GB de pesos y puede ejecutarse en un portátil con llama-server, de modo que las conversaciones y los datos del usuario no salen del equipo. Es adecuado por su contexto de 262K y su modo de razonamiento para consultas complejas.
- Automatización de atención al cliente con herramientas: con soporte de function calling y una puntuación de 76,2 en BFCL v3, puede gestionar conversaciones multi-turno que consultan APIs (pedidos, stock, estado de tickets) manteniendo el contexto de la sesión.
- Agentes de automatización de tareas: las puntuaciones de 84,2 en τ³-bench y 82,4 en τ²-bench indican capacidad para completar flujos de varios pasos con herramientas y memoria, útil en asistentes de escritorio que ejecutan acciones encadenadas.
- Generación y revisión de código en entornos con recursos limitados: al ejecutarse en CPU o GPU de consumo con cuantización ternaria, puede integrarse en editores o pipelines locales de CI/CD para sugerencias y llamadas a herramientas de compilación o test.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Prototipado de agentes con API compatible con OpenAI: el servidor llama-server expone `/v1/chat/completions`, lo que permite sustituir un endpoint en la nube por uno local sin reescribir el cliente.
- Evaluación e investigación sobre modelos ternarios: útil para estudiar el impacto de la cuantización ternaria en tareas de razonamiento y uso de herramientas frente al modelo base en 16 bits.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con Qwen 3.8 27B (16 bits) y Bonsai 2.5 27B (otro modelo ternario de 27B):

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolución de problemas del usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Llamadas a herramientas | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Finalización de tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

Desglose de BFCL v4 para Loyal 6GB:

| Test | Loyal 6GB |
|---|---:|
| Non-live AST | 84,4 |
| Live | 78,2 |
| Irrelevance detection | 77,9 |
| Multi-turn | 53,0 |
| Memory | 69,3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 6,16 GB; el KV cache para 262.144 tokens añade memoria adicional no cuantificada en la información disponible, por lo que en GPU conviene reducir `--ctx-size` si no cabe.
- GPU recomendadas: no se especifican modelos concretos; el autor indica compilar con `-DGGML_CUDA=ON` para GPU y usar `--gpu-layers 99`.
- Ejecución en GPU de consumo: el tamaño de 6,16 GB de pesos permite plantearlo en tarjetas de 8 GB o más, aunque el KV cache a contexto completo puede exceder esa cifra; no hay datos oficiales de consumo por tarjeta.
- Ejecución en CPU: soportada con `--gpu-layers 0` y build sin CUDA.
- Opciones de despliegue: llama.cpp (llama-server) con el parche y commit indicados en `runtime/`; la API es compatible con OpenAI en `http://127.0.0.1:8080/v1`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/peso | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Loyal 6GB | ~26,9B | 262.144 | GGUF ternario, 6,16 GB | Apache 2.0 | IFEval 91,8; BFCL v3 76,2; τ³-bench 84,2 |
| Qwen 3.8 27B (base) | ~27B | no disponible en la información | 16 bits, 53,8 GB | Apache 2.0 | IFEval 91,3; BFCL v3 71,2; τ³-bench 72,8 |
| Bonsai 2.5 27B | ~27B | no disponible en la información | ternario | no disponible | IFEval 90,8; BFCL v3 72,6; τ³-bench 73,9 |

Loyal 6GB supera al modelo base en 16 bits en todos los benchmarks reportados pese a la cuantización ternaria, y también a Bonsai 2.5 27B en la mayoría de las métricas, con la excepción de τ²-bench donde la diferencia es mínima (82,4 frente a 82,0) y de IFEval donde la ventaja es de una décima. La comparativa se limita a los datos publicados por el autor.

## Limitaciones y advertencias

- Es un primer checkpoint con entrenamiento en curso; el rendimiento puede cambiar en versiones posteriores y no hay garantía de estabilidad.
- La cuantización ternaria puede degradar capacidades no evaluadas en los benchmarks publicados; no hay datos de MMLU, HumanEval ni GSM8K.
- Requiere un build específico de llama.cpp con el parche incluido; no funciona con builds estándar sin aplicar la transformación de base rotada.
- El modo de razonamiento está activado por defecto y consume tokens adicionales; debe desactivarse explícitamente si no se desea.
- La presencia penalizada de 1,5 recomendada puede alterar nombres, identificadores o código que deban repetirse literalmente; el autor aconseja reducirla hacia 0 en esos casos.
- La puntuación de 53,0 en BFCL v4 Multi-turn es la más baja del desglose, lo que sugiere margen de mejora en conversaciones largas con herramientas.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe más allá de lo que herede de Qwen3.8-27B.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/LoyalAI/loyal-6gb
- Descarga directa del GGUF: https://huggingface.co/LoyalAI/loyal-6gb/resolve/main/loyal-6gb.gguf
- Sitio del modelo: https://loyal.ai/6gb
- Licencia: https://huggingface.co/LoyalAI/loyal-6gb/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
