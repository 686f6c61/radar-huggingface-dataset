# Kujira/Ternary-Tensai-2.5-27B-GGUF

## Resumen

Ternary-Tensai-2.5-27B es un derivado del modelo Ternary-Bonsai-2.5-27B (a su vez basado en la arquitectura híbrida Qwen3.5 de 27B) en el que el autor, Kujira, ha aplicado dos transformaciones de pesos sin entrenamiento por gradiente. La primera es una edición de identidad denominada FiSH+, que fija mediante ecuaciones en forma cerrada un mapa ridge de rango 256 en 512 unidades SwiGLU de la capa 60, de modo que el modelo se presenta como "Tensai" sin necesidad de system prompt y sin incrementar el tamaño del fichero. La segunda es un conjunto de optimizaciones de inferencia inspiradas en PHOTON y bautizadas como llama-sandwich, que incluyen decodificación especulativa MTP sin pérdida y una variante de ejecución por capas a varias resoluciones.

El modelo se distribuye exclusivamente en formato GGUF con cuantización ternaria de tres valores (`Q2_0`) rotada con Hadamard, lo que reduce el peso del fichero principal a 7,98 GB para 27.477.994.496 parámetros. Está pensado para ejecutarse en `llama.cpp`, Ollama y LM Studio en hardware de consumo, y añade soporte para aceleración mediante un fork específico (`llama-sandwich`).

Es relevante ahora porque demuestra que es posible modificar el comportamiento de identidad y acelerar la inferencia de un modelo grande cuantizado de forma agresiva sin reentrenar ni degradar la perplejidad de forma significativa, todo ello con licencia Apache 2.0 y pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 48 capas Gated DeltaNet + 16 capas de atención completa + 1 capa MTP |
| Parametros totales | 27.477.994.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria de tres valores `Q2_0` con rotación Hadamard; ficheros GGUF de 7,98 GB y 8,30 GB |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Qwen3.5: 64 capas en total, de las cuales 48 son Gated DeltaNet (atención lineal recurrente) y 16 son de atención completa, más una capa MTP (multi-token prediction) adicional identificada como `blk.64`. Los pesos están cuantizados en formato ternario `Q2_0` de tres valores con rotación Hadamard, lo que permite mantener el modelo completo en menos de 8 GB.

No hay entrenamiento por gradiente en ninguna de las dos intervenciones. La edición de identidad FiSH+ resuelve por forma cerrada un mapa ridge de rango 256 con compuerta por escena, horneado directamente en 512 unidades SwiGLU de la capa 60 en el formato ternario nativo, sin aumentar el tamaño del fichero. La aceleración llama-sandwich incorpora dos mecanismos: decodificación especulativa MTP sin pérdida (100% bit-exacta respecto a la ejecución sin especulación) y una variante experimental PHOTON-inspired Sandwich con `K=16, L=48, C=2`, que ejecuta las capas 0-15 a resolución 1/1, la pila central 16-47 a 1/2 (con `rope=2, ssm_dt=2`) y las capas 48-63 a 1/1, manteniendo las 64 capas activas y reduciendo la caché KV un 25%. Esta variante no reproduce el PHOTON original de Fujitsu (arXiv:2512.20687), sino que comparte únicamente la idea de ejecución multirresolución por capas con pesos congelados.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento aritmético y resolución de problemas sencillos (verificado con `27 × 14 = 378`).
- Generación de código (verificado con la función `fibonacci` en Python).
- Conocimiento general (verificado con la altura del monte Fuji, la capital de Australia y una introducción a la computación cuántica).
- Presentación de identidad propia como "Tensai", creado por "Kujirachan", sin system prompt.
- Decodificación especulativa MTP sin pérdida con velocidad entre 1,21× y 1,75×.
- Ejecución en modo Sandwich con reducción del 25% de caché KV y velocidad entre 1,20× y 1,41×.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en japonés e inglés sobre hardware de consumo: el fichero principal de 7,98 GB cabe en una GPU de 12 GB como la RTX 3080 y ofrece entre 56 y 59 tok/s en modo base, suficiente para chat interactivo local.
- Generación de código en local: el modelo produce funciones Python correctas y puede acelerarse con decodificación especulativa MTP hasta 90,8 tok/s (1,56×) en prompts de programación, lo que lo hace viable para autocompletado en editores.
- Atención al cliente bilingüe: al soportar japonés e inglés de forma nativa y mantener conocimiento general, puede gestionar conversaciones multi-turno con una identidad de marca fija (Tensai) sin necesidad de system prompt.
- Despliegue con restricciones de memoria: la variante Sandwich reduce la caché KV un 25% y ejecuta solo 48 capas por token, lo que permite servir el modelo en entornos con VRAM limitada a costa de un aumento de perplejidad (de 13,40 a 17,10 en inglés).
- Investigación sobre edición de pesos sin gradiente: el modelo sirve como caso de estudio reproducible de cómo modificar la identidad de un modelo cuantizado en formato ternario sin reentrenar y sin alterar el tamaño del fichero.
- Evaluación de técnicas de decodificación especulativa: al incluir una capa MTP integrada y resultados bit-exactos documentados, es útil para comparar estrategias de aceleración en `llama.cpp`.
- Prototipado de asistentes con identidad fija: la edición FiSH+ demuestra que se puede fijar una persona concreta en los pesos, útil para demos y productos donde el system prompt es indeseable o insuficiente.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 3080 de 12 GB. Todos los prompts son 100% bit-exactos entre `--spec-mtp 0` y `--spec-mtp 1`.

| Prompt | `--spec-mtp 0` (tok/s) | `--spec-mtp 1` (tok/s) | Aceleración | Bit-exacto |
|---|---:|---:|---:|---|
| Programación Python (`fibonacci`) | 58,2 | 90,8 (102,0 con `mtp 2`) | 1,56× (1,75×) | Sí |
| Aritmética (`27 × 14`) | 58,9 | 88,2 | 1,50× | Sí |
| QA en japonés (monte Fuji) | 56,2 | 80,1 | 1,43× | Sí |
| Chat en inglés | 59,0 | 83,2 | 1,41× | Sí |
| Prosa en inglés | 58,1 | 80,3 | 1,38× | Sí |
| Explicación en japonés | 57,6 | 79,1 | 1,37× | Sí |
| Chat en japonés | 54,6 | 65,9 | 1,21× | Sí |

| Modo | Capas activas/token | Caché KV | PPL held-out (EN / JA / QA) | Velocidad (RTX 3080) |
|---|---:|---:|---|---:|
| Base 64L | 64 | 0% | 13,40 / 11,24 / 2,55 | 56,8–59,0 tok/s |
| Sandwich `K16_L48 C=2` (`--spec-mtp 0`) | 48 | -25,0% | 17,10 / 14,36 / 3,41 | 69,3–70,9 tok/s (1,20–1,22×) |
| Sandwich `K16_L48 C=2` (`--spec-mtp 1`) | 48 | -25,0% | Igual (bit-exacto) | 71,0–80,1 tok/s (1,22–1,41×) |

Las cinco comprobaciones de QA en modo Sandwich pasan correctamente: altura del monte Fuji (3.776 m), Fibonacci en Python, `27 × 14 = 378`, capital de Australia (Canberra) y visión general de computación cuántica.

## Requisitos de hardware

- VRAM estimada: el fichero principal de 7,98 GB requiere al menos 8 GB de VRAM para los pesos; con caché KV y overhead, se recomienda 10-12 GB. El fichero photon-sandwich de 8,30 GB requiere algo más.
- GPU recomendadas: RTX 3080 12 GB (mediciones del autor), RTX 4090, A100, H100. Cualquier GPU con 12 GB o más puede ejecutar el fichero principal.
- Cabe en GPU de consumo: sí, en RTX 3080 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090 y modelos con 12 GB o más.
- Opciones de despliegue: `llama.cpp`, Ollama y LM Studio para el fichero principal; el fichero photon-sandwich requiere el fork `llama-sandwich` (el `llama.cpp` sin parchear lo rechaza por tensores extra: `expected 870, got 866`).
- Latencia y throughput: entre 54,6 y 59,0 tok/s en modo base en RTX 3080; hasta 102,0 tok/s con `--spec-mtp 2` en prompts de código; entre 69,3 y 80,1 tok/s en modo Sandwich.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Tensai-2.5-27B | 27,48B | no disponible | Ternaria `Q2_0` GGUF | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-2.5-27B (base) | 27,48B | no disponible | Ternaria `Q2_0` GGUF | Apache 2.0 | Hugging Face |
| Qwen3.5 27B (arquitectura original) | 27B | no disponible | Múltiples | no disponible | no disponible |
| PHOTON de Fujitsu (arXiv:2512.20687) | no disponible | no disponible | no disponible | no disponible | paper |

La comparación con modelos de la misma categoría (27B en formato ternario GGUF) se limita al modelo base del que deriva, ya que no se dispone de datos de benchmarks de alternativas en la información proporcionada. El modelo base Ternary-Bonsai-2.5-27B comparte arquitectura, tamaño y licencia, pero carece de la edición de identidad FiSH+ y del soporte de aceleración MTP documentado.

## Limitaciones y advertencias

- La variante Sandwich incrementa la perplejidad de forma notable: de 13,40 a 17,10 en inglés, de 11,24 a 14,36 en japonés y de 2,55 a 3,41 en QA. No es una degradación despreciable y debe evaluarse por caso de uso.
- El fichero `photon-sandwich.gguf` no funciona en `llama.cpp` estándar, Ollama ni LM Studio; requiere el fork `llama-sandwich`.
- El modelo solo declara soporte para japonés e inglés; el rendimiento en castellano no está verificado.
- La edición de identidad FiSH+ fija la presentación como "Tensai" creado por "Kujirachan"; esto puede ser indeseable en producción y no es trivial de revertir sin volver al modelo base.
- No se han publicado datos sobre sesgos, tasa de alucinación ni evaluaciones de seguridad.
- La longitud de contexto no está documentada en la información disponible.
- La variante PHOTON-inspired no reproduce el PHOTON original de Fujitsu: mantiene los pesos congelados y no genera latentes gruesos con compresión 16×.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación comunitaria independiente.
- Aunque la licencia es Apache 2.0, conviene verificar las obligaciones de atribución respecto al modelo base y a las dependencias del fork `llama-sandwich`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kujira/Ternary-Tensai-2.5-27B-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio fish-steering (FiSH+): https://github.com/balaena01/fish-steering
- Paper de fish-steering: https://github.com/balaena01/fish-steering/blob/main/paper/README.md
- Repositorio llama-sandwich: https://github.com/balaena01/llama-sandwich
- Paper PHOTON de Fujitsu: https://arxiv.org/abs/2512.20687
