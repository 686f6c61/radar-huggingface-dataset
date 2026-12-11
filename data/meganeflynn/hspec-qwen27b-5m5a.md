# MeganEFlynn/HSpec-Qwen27B-5m5a

## Resumen

HSpec-Qwen27B-5m5a es un drafter de decodificación especulativa (speculative decoding) diseñado para acelerar la inferencia de Qwen/Qwen3.8-27B. Lo desarrolla MeganEFlynn y se publica bajo licencia Apache 2.0. No es un modelo generativo autónomo: es un componente auxiliar que propone tokens candidatos que el modelo verificador (Qwen3.8-27B) valida en paralelo, reduciendo el coste por token generado.

La arquitectura es un híbrido Mamba-atención con patrón de bloque (mamba, attention, mlp) repetido cinco veces, lo que da 5 subcapas Mamba y 5 de atención (de ahí el sufijo "5m5a"). Supera los 1.920 millones de parámetros y se inicializa desde cero, copiando únicamente las proyecciones q/k/v/o del verificador. Lee el KV cache del modelo objetivo en capas concretas (3, 19, 35, 51, 63) y arranca el estado Mamba desde los hidden states fusionados de las capas 3, 15, 27, 39, 51 y 63.

Es relevante porque la decodificación especulativa es una de las palancas prácticas más eficaces para reducir latencia en modelos grandes sin degradar la calidad de salida (el verificador garantiza la distribución final). Este checkpoint concreto reporta una tasa de aceptación de 0,642 y un EAL (expected acceptance length) de 4,26, lo que implica que por cada paso de verificación se aceptan de media unas 4,26 posiciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-atención, patrón de bloque (mamba, attention, mlp) x5 |
| Parámetros totales | Más de 1.920 millones (1.92B+) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2048 tokens en subcapas de atención; serving con `--max-model-len 8196` |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter combina subcapas Mamba con subcapas de atención completa en un patrón de bloque repetido cinco veces. Las subcapas de atención leen el KV cache del verificador en las capas 3, 19, 35, 51 y 63 (todas las capas de atención completa de Qwen3.8-27B, es decir, ids congruentes con 3 módulo 4). El estado Mamba se inicializa a partir de los hidden states fusionados del último token en las capas 3, 15, 27, 39, 51 y 63. La atención usa ventana deslizante de 2048 tokens, tamaño de bloque 8, 80 cabezas Mamba de dimensión 64, d-state 4, 4 grupos, vocabulario de draft de 64k, máximo de 512 anchors y markov-rank 256. El RoPE se reconstruye desde el `config.json` guardado (theta 1e7, partial_rotary_factor 0,25, head_dim 256).

El entrenamiento parte de inicialización aleatoria (solo las proyecciones q/k/v/o se copian del verificador, con q_proj inicializado desde la mitad gated query del objetivo). Se usa el dataset OpenPerfectBlend regenerado para Qwen3.8-27B (aproximadamente 1,74 millones de muestras preparadas), 2 épocas, learning rate 6e-4 con schedule coseno y una combinación de pérdidas `{"ce": 0.1, "tv": 0.9}`. El entrenamiento se ejecutó en 6 ranks H100 con DP=2 y extracción online de hidden states. Cada directorio `checkpoint-*` es una instantánea al 5 % de intervalo; el modelo final es `checkpoint-epoch1_end` (paso 168.375).

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen3.8-27B.
- Lectura in-process del KV cache del verificador, sin servidor de extracción ni conector KV externo.
- Aceptación multi-token: EAL de 4,26 posiciones por paso de verificación.
- Aceptación por posición de 0,842 / 0,754 / 0,688 / 0,635 / 0,590 / 0,553 / 0,519.
- Integración con vLLM mediante el método `mamba_attn_hybrid` (requiere fork específico).
- No soporta tool calling, agentes, visión ni audio por sí mismo: hereda las capacidades del verificador.
- Capacidades multilingües: no disponibles de forma explícita (dependen del verificador).

## Casos de uso

- Aceleración de inferencia en producción de Qwen3.8-27B: desplegar el drafter junto al verificador en vLLM con `--spec-tokens 8` reduce el número de pasos de decodificación necesarios, aumentando el throughput efectivo en cargas de generación larga.
- Servicios de chat de baja latencia: con una aceptación media de 4,26 tokens por paso, la latencia percibida por token disminuye de forma apreciable en conversaciones multi-turno, donde el verificador mantiene el contexto completo.
- Generación de código en pipelines: al heredar las capacidades del verificador, se puede usar en asistentes de código siempre que el entorno de serving soporte el fork de vLLM requerido.
- Despliegue en clústeres con H100: el drafter añade un coste de memoria y cómputo modesto frente al verificador de 27B, lo que permite reutilizar infraestructura existente con un incremento controlado.
- Investigación en decodificación especulativa: sirve como referencia reproducible de un drafter híbrido Mamba-atención con taps de capas documentados y métricas de aceptación publicadas.
- Evaluación comparativa de drafters: al existir un hermano 4m3a con métricas equivalentes (aceptación 0,634, EAL 4,20), permite comparar configuraciones de patrón de bloques en el mismo verificador.

## Benchmarks y rendimiento

| Métrica | 5m5a (final) | 4m3a (final) |
|---|---|---|
| Loss de validación | 0,456 | 0,464 |
| Tasa de aceptación | 0,642 | 0,634 |
| EAL (expected acceptance length) | 4,26 | 4,20 |
| Aceptación posición 0 | 0,842 | No disponible |
| Aceptación posición 1 | 0,754 | No disponible |
| Aceptación posición 2 | 0,688 | No disponible |
| Aceptación posición 3 | 0,635 | No disponible |
| Aceptación posición 4 | 0,590 | No disponible |
| Aceptación posición 5 | 0,553 | No disponible |
| Aceptación posición 6 | 0,519 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el drafter no se evalúa como modelo generativo autónomo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 48,5 GB e incluye múltiples checkpoints. El drafter en sí supera los 1.920 millones de parámetros.
- GPU recomendadas: H100 para el entrenamiento (6 ranks); para serving se requiere una GPU compatible con el fork de vLLM y con el backend FLASHINFER.
- Cabe en GPU de consumo: no disponible; depende del verificador de 27B, que ya exige VRAM considerable.
- Despliegue: exclusivamente mediante el fork `MeganEFlynn/vllm:hspec_qwen_27B` en el commit `18104949` junto con `vllm-project/speculators` rama `hspec_qwen_27B`. vLLM estándar no soporta el método `mamba_attn_hybrid`.
- Latencia y throughput: no disponibles como cifras absolutas; la mejora relativa viene determinada por el EAL de 4,26 y la tasa de aceptación de 0,642.
- Configuración de serving: `--spec-tokens 8`, `--max-model-len 8196`, `--attention-backend FLASHINFER`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aceptación | EAL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HSpec-Qwen27B-5m5a | 1,92B+ | 2048 (ventana) | 0,642 | 4,26 | Apache 2.0 | Hugging Face |
| HSpec-Qwen27B-4m3a | No disponible | No disponible | 0,634 | 4,20 | Apache 2.0 | Hugging Face |
| Otros drafters para Qwen3.8-27B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen3.8-27B como verificador y no produce salidas válidas por sí solo.
- Dependencia estricta de un fork de vLLM concreto (`18104949`); vLLM estándar no soporta `mamba_attn_hybrid`, lo que complica el mantenimiento y las actualizaciones.
- Ventana de atención limitada a 2048 tokens en las subcapas de atención, muy inferior al contexto del verificador.
- El repositorio contiene múltiples checkpoints intermedios (48,5 GB en total); debe seleccionarse explícitamente `checkpoint-epoch1_end` para producción.
- Riesgo de alucinación: no aplica directamente, ya que el verificador valida cada token; el drafter solo afecta a la eficiencia, no a la distribución final.
- Sesgos: no documentados; dependen del dataset OpenPerfectBlend y del verificador.
- Idiomas soportados: no disponibles de forma explícita.
- Sin métricas de benchmarks estándar publicadas; la evaluación se limita a métricas de aceptación del propio drafter.
- Descargas y likes nulos en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MeganEFlynn/HSpec-Qwen27B-5m5a
- Modelo hermano 4m3a: https://huggingface.co/MeganEFlynn/HSpec-Qwen27B-4m3a-epoch1
- Modelo base (verificador): https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de entrenamiento: https://github.com/weifanjiang/speculators-qwen3.8-hspec
- Rama de speculators: https://github.com/vllm-project/speculators/tree/hspec_qwen_27B
- Fork de vLLM: https://github.com/MeganEFlynn/vllm/tree/hspec_qwen_27B
- Dataset: https://huggingface.co/datasets/shanjiaz/OpenPerfectBlend-Qwen38-27B-regenerated
