# Kujira/Ternary-Tensai-2.5-27B-GGUF

## Resumen

Ternary-Tensai-2.5-27B es un derivado del modelo Qwen3.5 de 27B de parámetros publicado por el usuario Kujira en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo híbrido que combina 48 capas de Gated DeltaNet con 16 capas de atención completa y una capa MTP (multi-token prediction), cuantizado en formato ternario `Q2_0` con rotación de Hadamard. Sobre esa base se han aplicado dos ediciones de pesos sin entrenamiento por gradiente: una edición de identidad (`FiSH+`) que hace que el modelo se presente como "Tensai" sin necesidad de system prompt, y un soporte de aceleración en tiempo de ejecución inspirado en PHOTON.

El modelo resuelve un problema práctico: ofrecer un LLM de 27B en un fichero GGUF de menos de 8 GB que quepa y funcione en GPUs de consumo, manteniendo un conocimiento general razonable. La innovación principal es la decodificación especulativa MTP sin pérdida (bit-exacta) que acelera la inferencia entre 1,21× y 1,75× según el tipo de prompt, y un modo "sandwich" experimental que reduce la caché KV un 25 % ejecutando las 32 capas intermedias a media tasa.

Es relevante ahora porque demuestra que se pueden aplicar transformaciones de pesos en formato cerrado sobre GGUF cuantizados sin reentrenar, y porque el ecosistema de llama.cpp permite aprovechar estas optimizaciones con cambios mínimos. El modelo está orientado a generación de texto conversacional en inglés y japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas Gated DeltaNet + 16 capas Full Attention + 1 capa MTP (64 capas totales) |
| Parámetros totales | 27.477.994.496 (27,48B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `Q2_0` ternario (3 valores) con rotación de Hadamard; pesos en formato GGUF |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos variantes: `-mtp.gguf` de 7,98 GB y `-mtp-photon-sandwich.gguf` de 8,30 GB) |

## Arquitectura y entrenamiento

La arquitectura base es un Qwen3.5 de 27B con un diseño híbrido: 48 capas de Gated DeltaNet (atención lineal con estado recurrente) seguidas de 16 capas de atención completa, más una capa MTP adicional en `blk.64`. Los pesos originales fueron cuantizados a ternario `Q2_0` con rotación de Hadamard, lo que reduce el tamaño a unos 8 GB manteniendo tres valores discretos por peso.

Sobre esa base, el autor aplica dos transformaciones sin retropropagación de gradientes, resueltas mediante ecuaciones en forma cerrada directamente sobre el GGUF cuantizado. La primera es una edición de identidad `FiSH+`: un mapa ridge de rango 256 con compuerta por escena, incrustado en 512 unidades SwiGLU de la capa 60, en formato nativo `Q2_0` sin incremento de tamaño (0 bytes extra). Esto hace que el modelo se identifique como "Tensai, creado por Kujirachan" sin system prompt, preservando el conocimiento general. La segunda es el soporte de aceleración `llama-sandwich`: decodificación especulativa MTP sin pérdida (bit-exacta) sobre las 64 capas y un modo sandwich experimental (`K=16, L=48, C=2`) que ejecuta las capas 16-47 a media tasa con `rope=2, ssm_dt=2`, reduciendo la caché KV un 25 %. No se especifican datos sobre el corpus de entrenamiento original ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento aritmético básico (verificado en pruebas: `27 × 14 = 378`).
- Generación de código (verificado con la función Fibonacci en Python).
- Respuesta a preguntas de conocimiento general (altura del Monte Fuji, capital de Australia, visión general de computación cuántica).
- Decodificación especulativa MTP sin pérdida para acelerar la inferencia.
- Modo sandwich experimental con reducción de caché KV del 25 %.
- Identidad propia ("Tensai") sin necesidad de system prompt.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente conversacional en japonés e inglés: el modelo gestiona diálogos multi-turno en ambos idiomas con una huella de memoria reducida (8 GB), adecuado para despliegues en estaciones de trabajo con GPU de consumo.
- Generación de código en local: puede producir funciones y fragmentos de código Python verificados, integrándose en entornos de desarrollo sin conexión a la nube.
- Aceleración de inferencia en producción: el modo MTP sin pérdida ofrece entre 1,21× y 1,75× de velocidad adicional sobre llama.cpp estándar, útil para servir respuestas interactivas con latencia baja.
- Despliegue en GPUs de consumo: con 7,98 GB en `Q2_0`, cabe en tarjetas de 12 GB como la RTX 3080, permitiendo ejecutar un modelo de 27B en hardware asequible.
- Experimentación con cuantización ternaria: sirve como banco de pruebas para investigar el impacto de la cuantización `Q2_0` con rotación de Hadamard en modelos híbridos.
- Investigación en edición de pesos sin gradiente: el enfoque `FiSH+` demuestra cómo modificar el comportamiento de identidad de un modelo cuantizado sin reentrenar, útil para estudios de alineación y control.
- Evaluación del modo sandwich PHOTON: permite medir el compromiso entre reducción de caché KV y perplejidad en un modelo de 27B, con datos de referencia publicados (PPL 13,40 → 17,10 en inglés).

## Benchmarks y rendimiento

Resultados medidos en una RTX 3080 de 12 GB, según la model card:

| Prompt | `--spec-mtp 0` (tok/s) | `--spec-mtp 1` (tok/s) | Aceleración | Bit-exacto |
|---|---:|---:|---:|---|
| Código Python (fibonacci) | 58,2 | 90,8 (102,0 con mtp 2) | 1,56× (1,75×) | Sí |
| Aritmética (27 × 14) | 58,9 | 88,2 | 1,50× | Sí |
| QA en japonés (Monte Fuji) | 56,2 | 80,1 | 1,43× | Sí |
| Chat en inglés | 59,0 | 83,2 | 1,41× | Sí |
| Prosa en inglés | 58,1 | 80,3 | 1,38× | Sí |
| Explicación en japonés | 57,6 | 79,1 | 1,37× | Sí |
| Chat en japonés | 54,6 | 65,9 | 1,21× | Sí |

Modo sandwich (`K=16, L=48, C=2`):

| Modo | Capas activas/token | Caché KV | PPL retenida (EN / JA / QA) | Velocidad (RTX 3080) |
|---|---:|---:|---|---:|
| Base 64L | 64 | 0 % | 13,40 / 11,24 / 2,55 | 56,8–59,0 tok/s |
| Sandwich `K16_L48 C=2` (`--spec-mtp 0`) | 48 | -25,0 % | 17,10 / 14,36 / 3,41 | 69,3–70,9 tok/s (1,20–1,22×) |
| Sandwich `K16_L48 C=2` (`--spec-mtp 1`) | 48 | -25,0 % | Igual (bit-exacto) | 71,0–80,1 tok/s (1,22–1,41×) |

Las cinco comprobaciones de QA prácticas pasan en modo sandwich: altura del Monte Fuji (3.776 m), Fibonacci en Python, 27 × 14 = 378, capital de Australia (Canberra) y visión general de computación cuántica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB para el fichero principal `-mtp.gguf` (7,98 GB) y 8,3 GB para la variante `-mtp-photon-sandwich.gguf`, más la caché KV correspondiente.
- GPU recomendadas: RTX 3080 de 12 GB (medida de referencia en la model card), RTX 4090, A100, H100. Cualquier GPU con al menos 10-12 GB de VRAM debería poder cargar el modelo completo.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más (RTX 3080/3090/4070 Ti/4080/4090, entre otras).
- Opciones de despliegue: llama.cpp estándar (para el fichero principal), Ollama y LM Studio (compatibles con el fichero principal), y `llama-sandwich` (repositorio `balaena01/llama-sandwich`) para decodificación especulativa MTP y modo sandwich. La variante `photon-sandwich` requiere obligatoriamente `llama-sandwich`, ya que llama.cpp sin parchear rechaza los tensores extra (`expected 870, got 866`).
- Latencia y throughput: entre 54,6 y 59,0 tok/s en modo base; entre 65,9 y 102,0 tok/s con MTP especulativo según el tipo de prompt; entre 69,3 y 80,1 tok/s en modo sandwich, todo medido en RTX 3080 de 12 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Ternary-Tensai-2.5-27B | 27,48B | no disponible | `Q2_0` ternario (GGUF) | Apache 2.0 | Hugging Face (Kujira) |
| Ternary-Bonsai-2.5-27B-CHiPS-Abliterated | 27B (base) | no disponible | `Q2_0` ternario (GGUF) | Apache 2.0 | Hugging Face (Kujira) |
| Qwen3.5 27B (base original) | 27B | no disponible | múltiples | no disponible | Hugging Face |

El modelo se posiciona como una variante editada del Ternary-Bonsai, que a su vez deriva del Qwen3.5 27B. No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés y japonés; no se documenta soporte de otros idiomas.
- La cuantización ternaria `Q2_0` implica una pérdida de precisión significativa frente a pesos en FP16; la perplejidad en modo sandwich sube de 13,40 a 17,10 en inglés.
- El modo sandwich experimental degrada la calidad (PPL 13,40 → 17,10 en EN, 11,24 → 14,36 en JA); no es bit-exacto respecto al modo base, a diferencia del MTP especulativo.
- La variante `photon-sandwich` no funciona en llama.cpp sin parchear; requiere el binario `llama-sandwich`, lo que limita su portabilidad.
- El modelo es "abliterated" (eliminación de rechazos), lo que puede aumentar el riesgo de generar contenido inapropiado o no alineado.
- Riesgo de alucinación inherente a los LLM; no se documentan evaluaciones formales de sesgo.
- La edición de identidad `FiSH+` modifica el comportamiento de presentación del modelo, lo que puede ser indeseable en aplicaciones donde se requiera una identidad neutra.
- No se especifican la longitud de contexto ni los datos de entrenamiento originales, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base original (Qwen3.5) puede tener condiciones adicionales no detalladas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Kujira/Ternary-Tensai-2.5-27B-GGUF
- Modelo base: https://huggingface.co/Kujira/Ternary-Bonsai-2.5-27B-CHiPS-Abliterated-GGUF
- Repositorio `llama-sandwich`: https://github.com/balaena01/llama-sandwich
- Paper `fish-steering` (capítulo 5, FiSH+): https://github.com/balaena01/fish-steering/blob/main/paper/README.md
- Referencia PHOTON (arXiv:2512.20687): https://arxiv.org/abs/2512.20687
