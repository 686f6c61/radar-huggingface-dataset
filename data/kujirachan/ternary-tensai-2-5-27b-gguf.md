# Kujirachan/Ternary-Tensai-2.5-27B-GGUF

## Resumen

Ternary-Tensai-2.5-27B es un modelo derivado del Qwen3.5 de 27B con arquitectura híbrida (48 capas Gated DeltaNet, 16 capas de atención completa y una capa MTP), publicado por el autor independiente Kujirachan. Se distribuye exclusivamente en formato GGUF ternario `Q2_0` con rotación de Hadamard, lo que reduce el peso del fichero principal a 7,98 GB. El modelo parte de la variante `Ternary-Bonsai-2.5-27B-CHiPS-Abliterated`, sobre la que se aplican dos intervenciones sin entrenamiento por gradiente.

La primera intervención, denominada FiSH+, es una edición de pesos en forma cerrada (mapa ridge de rango 256 activado por escena) incrustada en 512 unidades SwiGLU de la capa 60. Su efecto es que el modelo se identifique como "Tensai", creado por "Kujirachan", sin necesidad de system prompt, manteniendo el conocimiento general. La segunda, llama-sandwich, añade soporte en tiempo de ejecución para decodificación especulativa MTP sin pérdida (bit-exact) y una variante experimental inspirada en PHOTON que ejecuta las capas intermedias a media tasa.

Es relevante para quienes trabajan con modelos abliterated, experimentos de edición de pesos sin backpropagation y despliegues de bajo consumo de VRAM en GPUs de consumo: el GGUF principal funciona en llama.cpp, Ollama y LM Studio estándar, y reporta aceleraciones de 1,21× a 1,75× con la decodificación especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: 48 capas Gated DeltaNet + 16 capas Full Attention + 1 capa MTP (64 capas en total) |
| Parametros totales | 27.477.994.496 (~27,5 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF ternario `Q2_0` con rotacion de Hadamard (3 valores); no se listan otras cuantizaciones |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: principal de 7,98 GB y variante photon-sandwich de 8,30 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida de Qwen3.5 de 27B: 64 capas en total, de las cuales 48 son Gated DeltaNet (atención lineal con estado), 16 son Full Attention y una es una capa MTP (multi-token prediction) empleada para decodificación especulativa. Los pesos se cuantizan a `Q2_0` ternario con rotación de Hadamard, lo que permite almacenar el modelo completo en unos 8 GB.

No hay entrenamiento por gradiente en las modificaciones de este derivado. La edición de identidad FiSH+ se resuelve mediante ecuaciones en forma cerrada: un mapa ridge de rango 256 condicionado por escena, incrustado en 512 unidades SwiGLU de la capa 60 en el formato ternario nativo, sin incremento de tamaño. La variante llama-sandwich añade, en tiempo de inferencia, una ejecución multirresolución por capas (capas 0-15 a tasa 1/1, capas 16-47 a 1/2 con `rope=2, ssm_dt=2`, capas 48-63 a 1/1) manteniendo las 64 capas activas y reduciendo la caché KV un 25 %. No se dispone de datos sobre el número de tokens de entrenamiento original ni sobre la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional en japones e ingles.
- Razonamiento aritmético básico (verificado con `27 × 14 = 378` en las pruebas del autor).
- Generación de código (prueba de Fibonacci en Python validada).
- Respuestas de conocimiento general (altura del monte Fuji, capital de Australia, visión general de computación cuántica).
- Identidad fija "Tensai" sin system prompt, gracias a la edición FiSH+ en la capa 60.
- Decodificación especulativa MTP sin pérdida (bit-exact) con `llama-sandwich --mode base --spec-mtp 1`.
- Ejecución experimental con sandwich PHOTON-inspired (`K=16, L=48, C=2`) que reduce la caché KV un 25 %.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo: con 7,98 GB en `Q2_0`, el GGUF principal cabe en tarjetas de 8-12 GB (el autor lo prueba en una RTX 3080 de 12 GB) y permite ejecutar un modelo de 27B en hardware modesto.
- Inferencia de bajo coste con aceleración MTP: usar `llama-sandwich --mode base --spec-mtp 1` para obtener de 1,21× a 1,75× de velocidad sin pérdida de calidad, útil en servicios de generación de texto con latencia ajustada.
- Asistentes conversacionales en japones e ingles: el modelo responde con calidad verificada en pruebas de QA y chat en ambos idiomas, adecuado para prototipos de atención al cliente bilingüe.
- Experimentación en edición de pesos sin entrenamiento: sirve como caso de estudio reproducible de mapas ridge en forma cerrada sobre pesos ternarios, útil para investigadores que estudien steering y edición de identidad.
- Investigación en cuantización ternaria: permite evaluar el impacto de `Q2_0` con rotación de Hadamard frente a cuantizaciones de mayor precisión en tareas de código, aritmética y QA.
- Pruebas de decodificación especulativa MTP: el modelo y su runtime permiten medir aceleraciones bit-exactas de forma controlada, útil para equipos que optimicen pipelines de inferencia.
- Evaluación de arquitecturas híbridas DeltaNet/atención: al conservar las 64 capas y la capa MTP, es un banco de pruebas para estudiar el comportamiento de modelos híbridos en formato ternario.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 3080 de 12 GB.

Decodificación especulativa MTP sin pérdida (`--mode base`):

| Prompt | `--spec-mtp 0` | `--spec-mtp 1` | Aceleracion | Bit-exact |
|---|---:|---:|---:|---|
| Codigo Python (fibonacci) | 58,2 tok/s | 90,8 tok/s (102,0 a mtp 2) | 1,56× (1,75×) | Si |
| Aritmetica (27 × 14) | 58,9 tok/s | 88,2 tok/s | 1,50× | Si |
| QA en japones (monte Fuji) | 56,2 tok/s | 80,1 tok/s | 1,43× | Si |
| Chat en ingles | 59,0 tok/s | 83,2 tok/s | 1,41× | Si |
| Prosa en ingles | 58,1 tok/s | 80,3 tok/s | 1,38× | Si |
| Explicacion en japones | 57,6 tok/s | 79,1 tok/s | 1,37× | Si |
| Chat en japones | 54,6 tok/s | 65,9 tok/s | 1,21× | Si |

Sandwich con pesos congelados (`K=16, L=48, C=2`):

| Modo | Capas activas/token | Cache KV | PPL held-out (EN / JA / QA) | Velocidad (RTX 3080) |
|---|---:|---:|---|---:|
| Base 64L | 64 | 0 % | 13,40 / 11,24 / 2,55 | 56,8-59,0 tok/s |
| Sandwich `K16_L48 C=2` (`--spec-mtp 0`) | 48 | -25,0 % | 17,10 / 14,36 / 3,41 | 69,3-70,9 tok/s (1,20-1,22×) |
| Sandwich `K16_L48 C=2` (`--spec-mtp 1`) | 48 | -25,0 % | igual (bit-exact) | 71,0-80,1 tok/s (1,22-1,41×) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal ocupa 7,98 GB en `Q2_0`; la variante photon-sandwich ocupa 8,30 GB. Con caché KV y overhead, se recomienda al menos 10-12 GB de VRAM.
- GPU recomendadas: el autor valida en RTX 3080 de 12 GB; tarjetas de 12 GB o más (RTX 4070 Ti, RTX 4080, RTX 4090) son adecuadas. En A100 o H100 funcionará, pero el modelo está pensado para hardware de consumo.
- Cabe en GPU de consumo: sí, en RTX 3080 de 12 GB y modelos con 12 GB o más de VRAM.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para el GGUF principal; `llama-sandwich` (repositorio balaena01/llama-sandwich) para la decodificación MTP y la variante photon-sandwich. La variante photon-sandwich no carga en llama.cpp sin parchear (rechaza tensores extra: `expected 870, got 866`).
- Latencia y throughput: 56,8-59,0 tok/s en modo base; 65,9-102,0 tok/s con decodificación MTP según prompt; 69,3-80,1 tok/s en modo sandwich, medidos en RTX 3080 de 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Tensai-2.5-27B | 27,5B | no disponible | GGUF ternario `Q2_0` | Apache 2.0 | Hugging Face (GGUF) |
| Ternary-Bonsai-2.5-27B-CHiPS-Abliterated | 27,5B | no disponible | GGUF ternario `Q2_0` | Apache 2.0 | Hugging Face (modelo base) |
| Qwen3.5 27B (modelo original) | 27B | no disponible | safetensors y GGUF estándar | no disponible en la información | Hugging Face |

La comparación con el Qwen3.5 original no puede completarse con datos de rendimiento porque no se han publicado benchmarks estándar de este derivado. Frente a su modelo base, Ternary-Tensai añade la identidad FiSH+ y el soporte de decodificación MTP sin pérdida.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo del modelo base, lo que puede producir respuestas a solicitudes que el modelo original rechazaría; requiere filtros externos en producción.
- Riesgo de alucinación: el autor verifica cinco comprobaciones de QA, pero no hay evaluación sistemática de factualidad; el conocimiento general se conserva pero no está auditado.
- Idiomas limitados a japones e ingles; no se documenta soporte de castellano ni de otros idiomas.
- La variante photon-sandwich degrada la perplejidad de 13,40 a 17,10 en inglés y de 11,24 a 14,36 en japonés, y no es compatible con llama.cpp estándar.
- La decodificación MTP requiere el runtime `llama-sandwich`; en llama.cpp estándar solo se dispone del modo base sin aceleración.
- No se documenta longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones o documentos largos.
- La edición FiSH+ fija la identidad del modelo ("Tensai", creado por "Kujirachan"), lo que puede no ser deseable en despliegues de marca propia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden introducir obligaciones adicionales no detalladas en la información disponible.
- El autor indica que la variante PHOTON es "inspirada", no una reproducción del PHOTON de Fujitsu (arXiv:2512.20687).

## Enlaces

- Hugging Face: https://huggingface.co/Kujirachan/Ternary-Tensai-2.5-27B-GGUF
- Modelo base: https://huggingface.co/Kujira/Ternary-Bonsai-2.5-27B-CHiPS-Abliterated-GGUF
- Repositorio FiSH+: https://github.com/balaena01/fish-steering/blob/main/paper/README.md
- Repositorio llama-sandwich: https://github.com/balaena01/llama-sandwich
- Paper PHOTON de Fujitsu: https://arxiv.org/abs/2512.20687
