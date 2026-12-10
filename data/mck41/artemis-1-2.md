# McK41/artemis-1.2

## Resumen

artemis-1.2 es un modelo de lenguaje de tipo tiny-LM entrenado desde inicialización aleatoria por un único desarrollador (McKai Neumann / Neumann AI) sobre una sola GPU RTX 3060. Con 30,9 millones de parámetros, se posiciona en la categoría de modelos experimentales de juguete, no en la de asistentes utilizables en producción. El propio autor lo describe explícitamente como un "toy" que comete errores frecuentes y falla en hechos simples y aritmética.

Arquitectura transformer decoder-only de 7 capas, dimensión de modelo 512, 8 cabezas de atención, activación SwiGLU, codificación posicional RoPE y embeddings atados, con una ventana de contexto de solo 512 tokens y un vocabulario de 16.384 tokens construido con un BPE byte-level propio. Se preentrenó con aproximadamente 3.000 millones de tokens procedentes de FineWeb-Edu, Cosmopedia y Simple English Wikipedia, y posteriormente se afinó con SFT sobre unas 18.000 conversaciones cortas.

Su relevancia es la de un artefacto educativo y de referencia: documenta de forma transparente el pipeline completo (definición del modelo en PyTorch puro, tokenizador propio, datos, pérdida de validación y evaluación con scorer propio) para quien quiera estudiar cómo se entrena un LM pequeño desde cero con recursos de consumo. No está pensado para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (7 capas, d_model 512, 8 cabezas, SwiGLU, RoPE, embeddings atados) |
| Parametros totales | 30.875.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo PyTorch, ~0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional implementado en PyTorch puro (`model.py`), sin kernels personalizados ni optimizaciones de atención. Emplea SwiGLU en el bloque feed-forward, RoPE para la posición y embeddings de entrada/salida atados, lo que reduce el recuento de parámetros. El vocabulario de 16.384 tokens proviene de un tokenizador BPE byte-level propio, no de un tokenizador estándar de la comunidad.

El preentrenamiento consumió aproximadamente 3.000 millones de tokens de FineWeb-Edu, Cosmopedia y Simple English Wikipedia durante 91.000 pasos, alcanzando una pérdida de validación final de 2,96. Después se aplicó un ajuste supervisado (SFT) de unas 200 pasos sobre cerca de 18.000 conversaciones cortas, calculando la pérdida únicamente sobre los tokens del asistente. El formato de chat es `User: ...\nAssistant: ...` y las respuestas se truncan en la primera línea en blanco. No se documenta RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés a nivel de modelo de juguete.
- Conversación de formato fijo (`User:` / `Assistant:`), con respuestas que se cortan en la primera línea en blanco.
- Saludos e identificación básica de sí mismo (según el scorer propio del autor).
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés.
- Sin visión, audio ni modo de razonamiento extendido (thinking).
- Aritmética, mayúsculas, conteo y razonamiento simple: falla de forma habitual según el autor.

## Casos de uso

- Estudio didáctico de entrenamiento desde cero: el repo incluye `model.py` con la definición completa y `chat.py` para inferencia, útil para reproducir el pipeline en una sola GPU de consumo.
- Referencia de tokenizador BPE byte-level propio: sirve para comparar decisiones de vocabulario (16.384 tokens) frente a tokenizadores estándar en proyectos pequeños.
- Banco de pruebas de pipelines de evaluación: su scorer propio (0-20 sobre 10 prompts) y sus benchmarks base permiten validar herramientas de evaluación interna.
- Experimentos de SFT a pequeña escala: las 18.000 conversaciones y 200 pasos de ajuste ofrecen un caso mínimo para estudiar el efecto del SFT en modelos de 30M.
- Docencia y divulgación: ejemplo concreto de qué rendimiento cabe esperar de un LM de 30M parámetros (HellaSwag 27,5%, ARC-Easy 44,7%, PIQA 59,5%).
- Pruebas de infraestructura de despliegue: al pesar ~0,1 GB, es útil para validar carga de safetensors y scripts de inferencia antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor con su propio scorer, zero-shot:

| Tarea | Puntuación | Azar |
|---|---|---|
| HellaSwag (acc_norm) | 27,5% | 25% |
| ARC-Easy (acc) | 44,7% | 25% |
| PIQA (acc) | 59,5% | 50% |

Además, el autor reporta una media de 8/20 en su escala propia de 10 prompts con corrección por reglas. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,5 GB en fp32 (30,9M parámetros, ~124 MB de pesos); en fp16/bf16 aproximadamente 62 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor lo entrenó en una RTX 3060.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU con memoria compartida; también en CPU.
- Opciones de despliegue: PyTorch nativo con `chat.py` (torch, tokenizers, safetensors). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni variantes GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia es prácticamente instantánea en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| artemis-1.2 | 30,9M | 512 | Apache 2.0 | Hugging Face | Toy LM, solo inglés, benchmarks propios |
| Modelos tiny-LM de referencia (p. ej. GPT-2 small) | 124M | 1024 | MIT | Amplia | No se dispone de comparación directa publicada en la información |
| Alternativas de juguete comparables | no disponible | no disponible | no disponible | no disponible | No se identifican en la información proporcionada |

No se dispone de comparaciones publicadas con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un juguete: comete errores frecuentes y falla en hechos simples y aritmética; no debe usarse para nada crítico.
- Riesgo elevado de alucinación y de respuestas incorrectas incluso en preguntas triviales.
- Contexto muy limitado (512 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo inglés; sin capacidades multilingües.
- Sin tool calling, agentes ni razonamiento multi-paso; no apto para automatizaciones.
- Sesgos no evaluados ni documentados; el dataset (FineWeb-Edu, Cosmopedia, Wikipedia) puede introducir sesgos de dominio y de idioma.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento hace inviable cualquier aplicación en producción.
- Sin cuantizaciones publicadas ni soporte de frameworks de serving; el despliegue requiere PyTorch y el código propio del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McK41/artemis-1.2
- Repositorio del autor (Neumann AI): no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
