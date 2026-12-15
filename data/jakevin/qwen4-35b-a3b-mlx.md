# Jakevin/Qwen4-35B-A3B-MLX

## Resumen

Qwen4-35B-A3B-MLX es una conversión al formato MLX (Apple Silicon) de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de la familia Qwen4, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (denominación A3B). El repositorio, publicado por el usuario Jakevin, distribuye los pesos en cuantización afín mixta de precisión (MLX affine mixed-precision, group size 64) con los expertos enrutados en 4 bits, y ocupa 33,1 GB en disco.

El modelo está orientado a generación de texto y conversación, con licencia Apache 2.0. La model card destaca un conjunto de utilidades empaquetadas para `mlx-lm`: un solucionador adaptativo de tres marchas para preguntas de opción múltiple (`--auto-gear`) y un bloqueo de logits para chino tradicional (`--tw-lock`) que enmascara 27.835 tokens estrictamente simplificados. El autor reporta mejoras de precisión en MMLU-570 al aplicar estas técnicas de inferencia sin reentrenamiento.

La relevancia actual del repositorio radica en su enfoque en despliegue local en Apple Silicon con presupuesto de memoria ajustado (pico MLX de 34,1 GB), junto con una documentación inusualmente detallada de proceso de cuantización, evaluación de KL y decisiones de release.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), tipo `qwen4_moe`; 40 capas de expertos enrutados |
| Parámetros totales | 35B (según denominación del repositorio; recuento no verificado) |
| Parámetros activos | ~3B (según denominación A3B; no verificado) |
| Longitud de contexto | No disponible (smoke test de carga incremental hasta 2.071 tokens) |
| Tipos de cuantización | MLX affine mixed-precision, group size 64; expertos enrutados en 4 bits; módulos de fondo: 16 en 4 bits, 192 en 8 bits, 559 sin cuantizar |
| Idiomas soportados | No disponibles (la model card incluye utilidades específicas para chino tradicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 40 capas de expertos enrutados cuantizados a 4 bits. El payload de expertos ocupa 18.119.393.280 bytes, exactamente contra el presupuesto compartido de 18.119.393.280 bytes. Los módulos de fondo (fixed-background) se distribuyen en tres formatos de peso almacenado: 16 módulos en 4 bits, 192 en 8 bits y 559 sin cuantizar. La asignación por capa y las excepciones de forma están documentadas en `d3_allocation.json`.

La revisión fuente en BF16 es `849378c8db0d4537b7c6731738147378729d8920`. El historial de compresión entre backends reporta KL comprimido de 0,011671, same-top del 95,12 % y un intervalo de confianza del 90 % para NLL emparejado de [-0,00760, +0,00018]. Los tres criterios originales v3 se superaron, pero la regla estricta de pesos idénticos falló (`CONTINUE_LAYERWISE`) y el replay de bloque J8 quedó `INCOMPLETE`; la compuerta de liberación fue exonerada por el autor el 2026-12-05. El motivo de fallback indicado es que la calibración no confirmó el ordenamiento final de la frontera de asignación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Esta release es solo de texto: no incluye pesos de MTP (multi-token prediction) ni de visión.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas de opción múltiple mediante el solucionador adaptativo de tres marchas (`--auto-gear`), que enruta preguntas A/B/C/D por permutación cíclica de 1 token, CoT corto y razonamiento profundo con etiquetas think en ítems disputados.
- Modo de razonamiento extendido con etiquetas think en la marcha más profunda del solucionador.
- Bloqueo de chino tradicional (`--tw-lock`) mediante procesador de logits en GPU que enmascara 27.835 tokens estrictamente simplificados, con 0 % de fuga a simplificado reportado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; solo se documenta el control de variante de chino.
- Capacidades de visión: no incluidas en esta release (existe una variante VL separada).

## Casos de uso

- Evaluación de modelos MoE en Apple Silicon: el formato MLX nativo permite cargar el modelo en Macs con memoria unificada y medir rendimiento real (prefill 665,04 tok/s, decode 38,51 tok/s) sin depender de CUDA.
- Investigación sobre cuantización de expertos: el repositorio documenta asignación por capa, presupuesto de bytes y métricas de KL frente a BF16, lo que lo convierte en material de referencia para estudiar el impacto de cuantizar expertos enrutados a 4 bits.
- Clasificación y respuesta a preguntas de opción múltiple: el script `smart_mc_mlx_lm.py` con `--auto-gear` eleva MMLU-570 de 78,60 % a 87,02 % en MLX v2, útil en pipelines de evaluación académica o test de conocimiento.
- Generación de texto en chino tradicional: el filtro `--tw-lock` garantiza ausencia de caracteres simplificados, adecuado para productos dirigidos a Taiwán, Hong Kong o comunidades que exigen variante tradicional.
- Prototipado conversacional local: con licencia Apache 2.0 y pesos MLX, sirve para construir asistentes conversacionales en entornos sin GPU NVIDIA.
- Análisis de seguridad y tasas de rechazo: la model card reporta 72,5 % de rechazos a peticiones dañinas (145/200) y 1,0 % a peticiones inocuas (1/100), dato útil para calibrar filtros previos en producción.
- Validación de despliegues con presupuesto de memoria ajustado: el pico MLX de 34,08 GB y un RSS de 6,56 GB permiten planificar el dimensionamiento de memoria en equipos Apple de gama alta.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| PPL (referencia GGUF comprimida held-out, orig-logits.bin) | 7,3898 |
| KL (referencia GGUF comprimida) | 0,075069 |
| Same-top (referencia GGUF comprimida) | 89,14 % |
| PPL (KL completo frente a expertos BF16, pesos de producto fijos) | 7,3898 |
| KL (frente a expertos BF16) | 0,075001 |
| Same-top (frente a expertos BF16) | 88,90 % |
| PPL (calibración de profundidad) | 9,8479 |
| KL (calibración de profundidad) | 0,152836 |
| Same-top (calibración de profundidad) | 83,33 % |
| PPL (calibración uniforme) | 9,5049 |
| KL (calibración uniforme) | 0,086451 |
| Same-top (calibración uniforme) | 89,31 % |
| Prefill | 665,04 tok/s |
| Decode | 38,51 tok/s |
| Primera carga | 4,44 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 6.560.219.136 bytes |
| Rechazos dañinos | 72,5 % (145/200) |
| Rechazos inocuos | 1,0 % (1/100) |

Resultados de MMLU-570 reportados en la model card para las variantes de la familia (no específicamente para este repo MLX, aunque se cita MLX v2): 78,60 % → 87,02 % con `--auto-gear` (+8,42 pp) en MLX v2; en GGUF v2 <16 GB, de 75,09 % a 81,23 % con permutación cíclica y hasta 88,95 % con escalado a CoT y etiquetas think en el 6,3 % de ítems disputados (+13,86 pp, McNemar p < 1e-6). Hard-8 STEM pasa de 57,5 % a 93,8 % en GGUF v2 y de 62,5 % a 92,5 % en MLX v2.

## Requisitos de hardware

- Pico de memoria MLX reportado: 34.079.993.668 bytes (~34,1 GB), más RSS de ~6,56 GB.
- Tamaño del repositorio: 33,1 GB; requiere almacenamiento suficiente para pesos y caché.
- Hardware objetivo: Apple Silicon con memoria unificada de al menos 36-48 GB para cargar el modelo completo sin offload.
- GPU NVIDIA: no aplica directamente, ya que el formato es MLX; para CUDA existen variantes GGUF de la misma familia (19,52 GB con MTP, 15,74 GB en versión <16 GB, 11,03 GB en IQ2XXS 192E).
- Cabe en GPU de consumo: en el ecosistema Apple, sí en equipos con memoria unificada alta (Mac Studio, MacBook Pro de gama alta); en NVIDIA, las variantes GGUF de 11-16 GB caben en RTX 4090 o similares.
- Opciones de despliegue: `mlx-lm` (librería nativa de este repo); para las variantes GGUF, `llama.cpp`.
- Latencia y throughput: prefill 665,04 tok/s, decode 38,51 tok/s, primera carga 4,44 s (medidos en el entorno del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX (este repo) | 35B totales / ~3B activos | No disponible | Apache 2.0 | MLX safetensors | 33,1 GB, solo texto, sin MTP ni visión |
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | 35B totales / ~3B activos | No disponible | Apache 2.0 (según familia) | MLX | Incluye visión BF16 y decode más rápido |
| Qwen4-35B-A3B-SpeedD3-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | 19,52 GB + 0,90 GB mmproj, con MTP y visión, 55,8 tok/s |
| Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | 15,74 GB, MTP adaptativo 62,0 tok/s, PPL 8,45 |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | 11,03 GB, solo texto, 53,2 tok/s |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de la denominación 35B-A3B.
- La compuerta de liberación fue exonerada manualmente tras fallar la regla estricta de pesos idénticos (`CONTINUE_LAYERWISE`) y quedar el replay J8 `INCOMPLETE`; el motivo de fallback indica que la calibración no confirmó el ordenamiento final de la frontera de asignación.
- Esta release es solo de texto: no incluye pesos de visión ni de MTP, por lo que no puede usarse para tareas multimodales ni aprovechar decodificación especulativa nativa.
- El formato MLX limita el despliegue a Apple Silicon; en entornos CUDA debe recurrirse a las variantes GGUF de la familia.
- No se documentan idiomas soportados ni sesgos conocidos; las utilidades de bloqueo solo cubren la variante de chino tradicional.
- Riesgo de alucinación: no se reportan métricas específicas de fidelidad factual; las tasas de rechazo (72,5 % dañinos, 1,0 % inocuos) sugieren un comportamiento de seguridad calibrado, pero no sustituyen una evaluación propia.
- La licencia Apache 2.0 permite uso comercial, pero las utilidades empaquetadas (`tw_filter/`) y los scripts auxiliares deben revisarse por separado antes de integrarlos en producción.
- Rendimiento medido en el entorno del autor (Apple Silicon); el throughput de decode (38,51 tok/s) puede variar según el chip y la carga del sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-MLX
- Variante SpeedD3 Balanced VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Colección de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF Uncensored SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF Original SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF <16 GB Uncensored v2: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF <16 GB Original v2: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB IQ2XXS 192E: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX <16 GB Uncensored v2: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
