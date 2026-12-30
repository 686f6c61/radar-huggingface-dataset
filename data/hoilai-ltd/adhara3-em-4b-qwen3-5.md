# hoilai-ltd/Adhara3-EM-4B-Qwen3.5

## Resumen
Adhara3-EM-4B-Qwen3.5 es la versión de escala consumo (4B, 7,96 GiB de pico en inferencia PyTorch) de Adhara-EM —External MoE—, una línea de modelos de hoilai-ltd (Xi'an Hoilai Technology Co., Ltd.). Se construye sobre el backbone congelado Qwen/Qwen3.5-4B (revisión 851bf6e8) y añade un Brain Pack de 33,86 MiB que implementa memoria episódica y ramas de habilidad condicionales sin modificar los pesos base.

El modelo permite aprendizaje continuo sin reentrenar el backbone: el Brain Pack almacena, consolida y recupera recuerdos de conversaciones mediante un banco de 2.048 ranuras (1.024 escribibles y 1.024 bloqueadas) con enrutado híbrido, neural grueso más reordenado léxico IDF. Mientras el lenguaje permanece congelado, únicamente se activan adaptadores ligeros (9,84M parámetros registrados).

Es relevante para desarrolladores que quieran agentes con memoria a largo plazo persistente en hardware de consumo (12-16 GB de VRAM) y bajo licencia Apache-2.0. Además, conserva los 297 tensores de la torre visual de Qwen3.5-4B sin alteraciones, lo que permite carga multimodal con AutoModelForImageTextToText.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (32 capas, Gated DeltaNet + atención completa) con Brain Pack Adhara-EM V4.4 (memoria episódica + 4 ramas de habilidad) |
| Parametros totales | 4.659.865.088 (pesos segun metadatos del Hub); 9.841.546 parametros registrados en el Brain Pack |
| Parametros activos | No disponible (no es un MoE clásico; el Brain Pack activa adaptadores condicionales) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el release es BF16; compatible con formatos estándar de transformers) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards `model.safetensors-00001..00002.safetensors`) + `brain_pack/brain.pt` |

## Arquitectura y entrenamiento
La construcción es en dos fases. En la Fase 1 (BF16 Identity Backbone Merge) se parte de Qwen/Qwen3.5-4B (revisión 851bf6e8, licencia Apache-2.0) y se fusiona una LoRA de identidad ligera sobre la torre de lenguaje (128 capas de proyección) con 2.112 muestras bilingües (256 de identidad + 1.856 de replay general), 264 pasos y sin solapamiento con los cuatro sets de evaluación. La torre visual (297 tensores) permanece bit a bit idéntica (max_abs_diff = 0.0) y el backbone resultante se congela permanentemente.

En la Fase 2 se acopla el Brain Pack V4.4 (35.502.311 bytes, 33,86 MiB), compuesto por 7,88M parámetros de memoria episódica y 1,97M de habilidad más 18.436 buffers. Incluye un banco de 2.048 ranuras (d_k = 512) con cabezas dobles de escritura/actualización, enrutado neural entrenable y reordenado léxico IDF basado en tokens y bigramas; un Null sink permite que el modelo se abstenga de recuperar cuando no hay coincidencia relevante. Se añaden 4 ramas de habilidad residuales condicionales en las capas 9, 13, 17 y 21 con tasa de aprendizaje 1e-4. El Brain Pack se monta automáticamente mediante `trust_remote_code=True` y `auto_map`; los motores que ignoran ese wrapper (vLLM/SGLang) cargan solo los pesos base sin hooks Adhara-EM.

## Capacidades
- Generación de texto conversacional con memoria episódica persistente (escritura online, recuperación sin historial, sobrescritura in-place por actualización).
- Consolidación de recuerdos transitorios a un banco bloqueado y persistencia en disco del Brain Pack (33,86 MiB).
- Razonamiento multi-turno mediante el backbone Qwen3.5-4B (32 capas híbridas Gated DeltaNet + atención completa).
- Capacidad multimodal: 24 capas de encoder visual intactas (297 tensores), soporte de entrada imagen-texto.
- Habilidades condicionales especializadas por rama de habilidad en capas 9, 13, 17 y 21.
- Idiomas: chino e inglés.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento de múltiples pasos: no disponible explícitamente en la ficha del modelo.

## Casos de uso
- Asistentes personales con memoria persistente: el modelo escribe recuerdos con `remember` y los recupera con `chat_with_memory` sin arrastrar historial completo; el Null sink evita respuestas inventadas cuando no hay coincidencia.
- Atención al cliente con seguimiento de casos: los recuerdos de cliente se consolidan en el banco bloqueado, persistiendo entre sesiones mediante `save_brain_pack`.
- Agentes de desarrollo con memoria de proyecto: puede almacenar convenciones y decisiones ("el proyecto se llama X") y recuperarlas en sesiones posteriores.
- Análisis de documentos con imagen: usando `AutoModelForImageTextToText` con el encoder visual intacto para extraer texto de capturas o diagramas y asociarlo a memoria episódica.
- Sistemas de asistencia bilingües chino-inglés en despliegue local con hardware de consumo (12-16 GB VRAM).
- Experimentación en aprendizaje continuo: el Brain Pack permite actualizar conocimiento sin reentrenar el backbone, útil en investigación de memoria externa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada en inferencia BF16: 7,96 GiB de pico (AutoModelForCausalLM, ~8,0 GiB). El Brain Pack añade 33,86 MiB.
- GPU recomendadas: consumer de 12-16 GB VRAM (p. ej. RTX 3060 12 GB, RTX 4070/4080, RTX 4090); A100/H100 no son necesarias para esta escala.
- Cabe en GPU de consumo: sí, en GPUs con al menos 12 GB de VRAM en BF16; cuantizaciones (no documentadas) podrían reducir el requisito.
- Opciones de despliegue: transformers >= 5.x con `trust_remote_code=True`, `accelerate` para `device_map="auto"`. vLLM y SGLang ignoran el wrapper y cargan solo el backbone. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria externa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adhara3-EM-4B-Qwen3.5 | 4,66B (+9,84M Brain Pack) | No disponible | Sí (Brain Pack 33,86 MiB) | Apache-2.0 | Hugging Face, ModelScope |
| Qwen/Qwen3.5-4B | 4B | No disponible | No | Apache-2.0 | Hugging Face |
| Adhara3-EM-35B-A3B-Qwen4 | ~35B (A3B) | No disponible | Sí (Brain Pack 22,1 MiB) | No disponible en la ficha | Hugging Face |

## Limitaciones y advertencias
- El Brain Pack requiere `trust_remote_code=True`; motores como vLLM o SGLang pierden la funcionalidad de memoria.
- Idiomas oficiales: solo chino e inglés; no se documenta soporte multilingüe adicional.
- No hay benchmarks publicados que respalden las capacidades del modelo; evaluación empírica necesaria.
- Riesgo de alucinación no cuantificado, aunque el Null sink está diseñado para abstenerse.
- Sesgos conocidos: no documentados.
- Longitud de contexto no disponible.
- Licencia Apache-2.0 (permite uso comercial) pero el modelo base Qwen3.5-4B debe consultarse por sus propios términos.
- El Brain Pack se monta automáticamente; si se sube `trust_remote_code=False` se pierde la memoria episódica.
- Modelo recién publicado (diciembre 2026) y descendente del backbone Qwen3.5-4B, por lo que la madurez de la línea Adhara-EM es limitada.

## Enlaces
- [Hugging Face: hoilai-ltd/Adhara3-EM-4B-Qwen3.5](https://huggingface.co/hoilai-ltd/Adhara3-EM-4B-Qwen3.5)
- [Companion Brain Pack](https://huggingface.co/hoilai-ltd/Adhara3-EM-4B-Qwen3.5-BrainPack)
- [Modelo hermano 35B](https://huggingface.co/hoilai-ltd/Adhara3-EM-35B-A3B-Qwen4)
- [Repositorio de código](https://github.com/umr-xiaomai/Adhara)
- [Mirror en ModelScope](https://modelscope.cn/models/Hoilai/Adhara3-EM-4B-Qwen3.5)
