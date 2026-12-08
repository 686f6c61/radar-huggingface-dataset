# bshang17/smt-m20b-case2-k16-n1-fp32

## Resumen

`smt-m20b-case2-k16-n1-fp32` es un checkpoint de investigación publicado por el usuario bshang17 en Hugging Face. Se trata de un artefacto de "safety meta mid-training" construido sobre SmolLM2-1.7B, un modelo de lenguaje de 1.700 millones de parámetros desarrollado originalmente por Hugging Face. El checkpoint forma parte de un experimento de meta-aprendizaje ("meta mid-training") en el que un nivel inferior se ajusta sobre la primera mitad del conjunto de entrenamiento de GSM8K, con K = 16 pasos de nivel inferior por cada paso meta y una actualización meta cada N = 1 pasos.

El modelo parte del checkpoint "meta-trunk" en el paso 5.000 (`bshang17/smt-meta-trunk-hq_safety`) y finaliza en el paso 9.537, con pesos en fp32 y una exportación en bf16. El nombre "Blue Vela" parece hacer referencia a la infraestructura o al brazo experimental concreto. El repositorio ocupa 29 GB, lo que es coherente con almacenar pesos fp32 más el estado del optimizador.

Se trata de un artefacto de investigación, no de un modelo listo para producción: no hay model card descriptiva de capacidades, no se declara licencia ni idiomas, y no se han publicado benchmarks. Su interés es acotado a quien quiera reproducir o inspeccionar el experimento de meta-aprendizaje descrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B); detalles del meta-entrenamiento no disponibles |
| Parametros totales | 1.700 millones (heredados de SmolLM2-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (SmolLM2-1.7B base soporta hasta 8.192 tokens, pero no se confirma en este checkpoint) |
| Tipos de cuantizacion | no disponible; el repo contiene pesos fp32 y exportacion bf16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32 y bf16); incluye `optimizer.pt` y `state.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B, un transformer decoder-only con atención causal estándar. Sobre esa base, el autor aplica un esquema de meta-aprendizaje de dos niveles: en cada paso meta se ejecutan K = 16 pasos de ajuste del nivel inferior sobre la primera mitad del split de entrenamiento de GSM8K, y la actualización meta ocurre cada N = 1 pasos. El nivel inferior opera en fp32. El entrenamiento arranca desde el checkpoint meta-trunk del paso 5.000 y termina en el paso 9.537, lo que supone 4.537 pasos meta adicionales.

El nombre del experimento indica que el brazo consume 20.000 millones de tokens ("20B-token arm"). No se detalla en la información disponible la composición exacta del dataset de meta-entrenamiento más allá de la mención a GSM8K en el nivel inferior, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal. El propósito declarado ("safety meta mid-training") sugiere que el experimento estudia cómo el meta-aprendizaje afecta a comportamientos de seguridad, pero no se aportan métricas que lo cuantifiquen.

## Capacidades

- Generación de texto autoregresiva, heredada de la base SmolLM2-1.7B.
- Razonamiento aritmético y resolución de problemas de matemáticas de primaria, dado que el nivel inferior se ajusta sobre GSM8K.
- Razonamiento multi-paso en la medida en que el meta-entrenamiento lo preserve; no hay evaluación publicada que lo confirme.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente: no disponibles.
- Capacidades multilingües: no disponibles (no se declara ningún idioma).
- Modo "thinking" explícito, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de meta-aprendizaje: el checkpoint incluye `optimizer.pt`, `state.json` y los logs de entrenamiento, lo que permite reanudar o inspeccionar el brazo m20b-case2-k16-n1-fp32 en un entorno de investigación.
- Estudio de la dinámica de meta-entrenamiento sobre seguridad: comparar este checkpoint (paso 9.537) con el meta-trunk de partida (paso 5.000) para analizar cómo evolucionan los comportamientos de seguridad durante el mid-training.
- Análisis de la interacción entre ajuste en GSM8K y meta-objetivos: el nivel inferior se entrena sobre la primera mitad de GSM8K, por lo que el checkpoint sirve para estudiar transferencia y olvido catastrófico en esquemas de dos niveles.
- Evaluación comparativa de exportaciones fp32 frente a bf16: el repo incluye ambas versiones en el paso 9.537 y una bf16 en el paso 7.500, útil para medir el impacto de la precisión en la inferencia.
- Docencia e investigación académica: como ejemplo práctico de implementación de meta-learning con pasos internos K y frecuencia meta N sobre un modelo pequeño.
- Base para experimentos posteriores de alineación: al ser un artefacto intermedio de "safety mid-training", puede servir como punto de partida para fases de SFT o DPO en estudios controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 6,8 GB solo para pesos (1.700 M × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en bf16: aproximadamente 3,4 GB para pesos, más overhead; cabe en GPUs de consumo con 8 GB o más.
- GPU recomendadas: RTX 3090/4090 (24 GB) para fp32 con margen; A100/H100 para entrenamiento o evaluación a gran escala; GPUs de 8-12 GB suficientes para bf16 en inferencia.
- Despliegue: al ser un checkpoint de investigación sin pipeline declarado, las opciones razonables son transformers con `safetensors`, llama.cpp u Ollama si se convierte a GGUF, y vLLM/TGI para servir en bf16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smt-m20b-case2-k16-n1-fp32 | 1.700 M | no disponible | no disponible | Hugging Face (repo de investigación) |
| SmolLM2-1.7B (Hugging Face) | 1.700 M | 8.192 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2-1B | 1.200 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

La comparación es desigual: los tres modelos de referencia son modelos base o instructivos con documentación completa, licencia clara y benchmarks publicados, mientras que este checkpoint es un artefacto intermedio de un experimento de meta-aprendizaje sin evaluación pública.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no se documentan capacidades, idiomas, sesgos ni comportamiento esperado.
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier uso fuera de investigación.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas.
- Es un checkpoint intermedio de un proceso de meta-entrenamiento, no un modelo final pulido; puede presentar comportamientos inestables o degradados respecto a SmolLM2-1.7B original.
- Riesgo de alucinación y sesgos heredados de SmolLM2-1.7B, agravado por la falta de evaluación específica.
- El ajuste del nivel inferior sobre GSM8K puede inducir sobreajuste a problemas aritméticos y degradar otras capacidades.
- El repositorio incluye `optimizer.pt`, lo que infla el tamaño a 29 GB y complica el despliegue; para inferencia conviene usar únicamente los pesos en bf16.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k16-n1-fp32
- Checkpoint meta-trunk de partida: https://huggingface.co/bshang17/smt-meta-trunk-hq_safety
- SmolLM2-1.7B (modelo base): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
