# MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct

## Resumen

Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct es un checkpoint derivado del modelo MoE Qwen/Qwen4-35B-A3B, publicado por MubitLabs. Se trata de un proceso de poda física de expertos (expert carving) sin entrenamiento por gradiente: en las 40 capas MoE del modelo se eliminan el 25% de los expertos enrutados (de 256 a 192 por capa) y se descartan los tensores `mtp.*` no utilizados, aplicando una compensación de sesgo sobre el experto compartido. El resultado es un checkpoint de 47,9 mil millones de parámetros reales (frente a los 56,8 B del base) con licencia Apache 2.0.

La propuesta es relevante porque demuestra que es posible reducir el tamaño del checkpoint en 17,8 GB (de 113,65 GB a 95,8 GB en BF16) manteniendo e incluso mejorando el rendimiento en dominios específicos. Según la model card, en conjuntos de evaluación estrictamente disjuntos de programación y ciberseguridad el modelo alcanza un 91,67% frente al 85,42% del base completo, una mejora de 6,25 puntos porcentuales, preservando el 100% de la precisión en MMLU (64,58%).

El modelo conserva los pesos de visión (`model.visual.*`, 0,89 GB) para compatibilidad multimodal nativa y está pensado para servir con `transformers >= 5.27` sin `trust_remote_code` ni hooks personalizados. La información disponible no detalla la longitud de contexto ni los idiomas soportados más allá de lo heredado del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con poda física de expertos; conserva torre visual |
| Parámetros totales | 47.906.330.515 (≈47,9 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 nativo; estimación FP8/W8A16 (~47,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 40 capas y 256 expertos enrutados por capa. El proceso de MubitLabs elimina físicamente 64 expertos por capa (256 → 192, un 25%), descartando 16,12 GB de pesos MoE enrutados, y elimina también los tensores de Multi-Token Prediction (`mtp.*`, 1,72 GB) fijando `mtp_num_hidden_layers = 0`. Sobre el experto compartido se aplica una compensación de sesgo "baked" (sin hooks en tiempo de ejecución) para mitigar la pérdida de capacidad.

No hay entrenamiento por gradiente: el proceso es de calibración y poda ("zero-train"). La calibración se realizó con 48 prompts disjuntos de programación y seguridad, y la evaluación usa splits también disjuntos (n=48 por dominio). La model card reporta una divergencia KL media de 0,1507 respecto al base. El checkpoint conserva la torre visual (`model.visual.*`) para mantener compatibilidad multimodal y todos los pesos son tensores BF16 estándar, sin código remoto.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation).
- Razonamiento y conocimiento en programación, informática y ciberseguridad, dominio para el que fue calibrado.
- Capacidades multimodales imagen-texto heredadas del base (etiqueta image-text-to-text y pesos visuales preservados).
- Conocimiento general y STEM, con retención completa en MMLU y parcial en GPQA.
- Compatibilidad con motores de servicio estándar sin hooks ni `trust_remote_code`.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Modo thinking explícito: no confirmado en la información disponible.

## Casos de uso

- Asistencia en revisión de código y detección de vulnerabilidades: el modelo está calibrado sobre dominios de programación y ciberseguridad, por lo que resulta adecuado para analizar fragmentos de código y señalar patrones inseguros en pipelines de revisión.
- Generación de parches y correcciones de seguridad: su mejora de 6,25 pp en el benchmark Code & Security lo hace útil para proponer remediaciones en flujos de desarrollo.
- Análisis de inteligencia de amenazas (CTI): la calibración incluye conjuntos de CTI, lo que permite resumir y clasificar informes de amenazas.
- Despliegue en una sola GPU de 48 GB: con cuantización FP8/W8A16 el checkpoint ocupa ~47,9 GB, lo que permite servirlo en hardware de gama alta de una sola tarjeta, reduciendo costes frente al base de 113,65 GB.
- Evaluación automatizada de código en CI/CD: puede integrarse como paso de análisis estático asistido por LLM en pipelines, con pesos estándar safetensors y sin código remoto.
- Investigación sobre poda de MoE: sirve como referencia reproducible de "expert carving" con cero entrenamiento para estudiar el equilibrio entre tamaño y rendimiento por dominio.
- Asistencia multimodal básica: al conservar la torre visual, puede emplearse en tareas imagen-texto heredadas del base, aunque no es su dominio principal.

## Benchmarks y rendimiento

Resultados reportados en la model card (1x NVIDIA H200, BF16, `trust_remote_code=False`, n=48 por dominio):

| Modelo | Expertos/capa | Tamano BF16 (GB) | Code & Security | GPQA STEM | MMLU | KL medio |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base completo) | 256 | 113,65 | 85,42% | 77,08% | 64,58% | 0,0000 |
| Calibración genérica C4 (corte 25%) | 192 | 95,8 | 79,17% | 77,08% | 70,83% | 0,4531 |
| Poda de dominio pura (sin compensación) | 192 | 95,8 | 87,50% | 72,92% | 60,42% | 0,1502 |
| **Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct** | **192** | **95,8** | **91,67%** | **70,83%** | **64,58%** | **0,1507** |

## Requisitos de hardware

- VRAM en BF16: ~95,8 GB totales; ~54,8 GB de VRAM en GPU si la tabla N-gram de capa 2 (40,96 GB) se mantiene en RAM de CPU.
- VRAM en FP8/W8A16: ~47,9 GB totales; cabe en una GPU de 48 GB, o ~27,4 GB de VRAM con la tabla N-gram en CPU.
- GPU recomendadas: NVIDIA H200 (usada en la evaluación), H100 80 GB, A100 80 GB; en FP8 una GPU de 48 GB (p. ej. L40S o A6000 Ada) es suficiente.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en BF16; requeriría cuantizaciones más agresivas no documentadas.
- Despliegue: `transformers >= 5.27` con `trust_remote_code=False`; compatible con motores de servicio estándar según la model card (no se detallan vLLM, llama.cpp, Ollama ni TGI de forma explícita).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Expertos/capa | Contexto | Code & Security | MMLU | Licencia |
|---|---|---:|---|---:|---:|---|
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct | 47,9 B | 192 | no disponible | 91,67% | 64,58% | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B | 256 | no disponible | 85,42% | 64,58% | Apache 2.0 |
| Poda de dominio pura (variante) | 47,9 B | 192 | no disponible | 87,50% | 60,42% | Apache 2.0 |
| Calibración genérica C4 (variante) | 47,9 B | 192 | no disponible | 79,17% | 70,83% | Apache 2.0 |

## Limitaciones y advertencias

- La poda está calibrada para programación, informática y ciberseguridad; temas especializados no relacionados (como GPQA STEM) pierden 6,25 pp (77,08% → 70,83%).
- Los conjuntos de evaluación son pequeños (n=48 por dominio), por lo que la mejora de 6,25 pp debe interpretarse con cautela.
- Se eliminan los pesos de Multi-Token Prediction (`mtp_num_hidden_layers = 0`), lo que puede afectar a funcionalidades que dependan de MTP.
- Hereda los sesgos y riesgos de alucinación del modelo base Qwen4-35B-A3B; no se documentan sesgos específicos adicionales.
- Longitud de contexto e idiomas soportados no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las consideraciones de la model card del base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
