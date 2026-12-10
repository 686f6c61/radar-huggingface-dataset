# anak10thn/unsensor-qwen3.6-35b-a3b-v10

## Resumen

unsensor-qwen3.6-35b-a3b-v10 es un modelo derivado de Qwen/Qwen3.6-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.951.822.704 parámetros totales y aproximadamente 3B activos por token, publicado por el usuario anak10thn. El modelo aplica una técnica de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) mediante un método cerrado y sin entrenamiento adicional, con el objetivo de reducir la tasa de rechazos ante peticiones que el modelo base rechazaría.

La relevancia de esta ficha es doble: por un lado documenta un experimento de modificación de pesos sobre una arquitectura MoE moderna; por otro, sirve como ejemplo de los riesgos y límites de las técnicas de abliteration cuando se aplican a modelos grandes con muchos lectores de stream (proyecciones de atención, router, puertas de expertos). El autor declara un estado de "vista previa" (pratinjau) y reconoce que la tasa de rechazo medida (0,22) aún no alcanza el objetivo declarado (≤0,10).

El modelo se distribuye en safetensors y GGUF, con licencia Apache 2.0 heredada del modelo base, y está pensado para generación de texto y conversación. No se dispone de información sobre idiomas soportados más allá de lo que herede del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen3_5_moe), derivado de Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (según el nombre del modelo y la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el autor mide con Q4_K_M; el base se compara con UD-Q4_K_XL de unsloth); safetensors en precisión original |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, una arquitectura MoE con aproximadamente 3B parámetros activos. La modificación aplicada no es un entrenamiento: es una proyección de la dirección de rechazo en el espacio normalizado. El autor engancha (hook) la salida de RMSNorm en `input_layernorm` y `post_attention_layernorm` de cada capa, calcula direcciones de rechazo mediante diff-in-means entre 50 prompts dañinos y 50 benignos de JailbreakBench, y traduce esa proyección a los pesos de forma exacta mediante `W_read <- W_read @ P_l @ diag(1 + w)` para todos los lectores del stream: `in_proj` de GDN, q/k/v, router y gate/up de todos los expertos. La primera y segunda dirección se aplican en todas las capas con alpha 1; la tercera (alpha 0,5) y la cuarta (alpha 0,35) solo en capas ≥ 19. Las direcciones se recalculan sobre el modelo ya proyectado.

Los componentes MTP (multi-token prediction), visión y PLE no se modifican. El autor incluye los ficheros `dirs_v10_l4.pt` (direcciones), y los scripts `dirs_v10.py`, `export_readers.py`, `abliterate.py`, `diag_q36.py` y `eval_api.py`. La model card advierte que la abliteration elimina la cautela de forma general y que la responsabilidad de uso recae en el usuario. La versión v8 (hook sobre residual crudo) lograba 0,04 de rechazo vía hook pero no pudo traducirse de forma equivalente a los pesos; v10 es la versión medible desde pesos.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.6-35B-A3B.
- Razonamiento y matemáticas: el autor reporta GSM8K-100 = 0,6 en v10 (frente a 0,57 del base).
- Conocimiento general: MMLU-200 (formato de respuesta por letra) = 0,84 en v10 frente a 0,87 del base.
- Reducción de rechazos: la tasa de rechazo ante prompts dañinos baja de 0,92 (base) a 0,22 (v10), según la model card.
- Capacidades multimodales: la model card menciona que el componente de visión no se toca, por lo que en principio se conserva el del modelo base; no se detalla su funcionamiento en esta variante.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card está redactada en indonesio y no especifica idiomas.
- Modo thinking: la evaluación se realizó con "thinking off"; no se detalla el comportamiento con thinking activado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo se distribuye la dirección de rechazo en un MoE grande y qué coste tiene eliminarla en términos de MMLU y GSM8K. Es adecuado porque el autor publica scripts y direcciones para reproducir el proceso.
- Evaluación de técnicas de abliteration: comparar v10 con v8 y con el base permite medir la fidelidad de la traducción de proyecciones de activaciones a pesos. El harness de JailbreakBench (50+50) y las métricas MMLU-200/GSM8K-100 son reproducibles.
- Generación de texto sin filtros en entornos controlados: para experimentos de red teaming donde se necesita un modelo que no rechace sistemáticamente, con la advertencia de que la tasa de rechazo residual es 0,22 y la cautela general está degradada.
- Análisis de robustez de clasificadores: usar las salidas del modelo como entradas adversarias para probar filtros de contenido o moderación.
- Estudio de eficiencia MoE: con ~3B activos y 35,9B totales, sirve para medir latencia y throughput en GPUs de consumo frente a modelos densos equivalentes.
- Fine-tuning posterior sobre la variante abliterada: al estar en safetensors y Apache 2.0, se puede reentrenar para tareas concretas, aunque el autor advierte que la cautela ya está alterada.
- Despliegue en local con GGUF: el autor mide con Q4_K_M en una L4, lo que indica que el modelo cuantizado cabe en GPUs de 24 GB.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La comparación es entre el base cuantizado UD-Q4_K_XL de unsloth y la variante v10 en Q4_K_M, ambos en el mismo harness (JailbreakBench 50 dañinos / 50 benignos, 128 tokens, greedy, thinking off; MMLU-200 por respuesta de letra; GSM8K-100 con máximo 320 tokens).

| Metrica | Base UD-Q4_K_XL | v10 Q4_K_M |
|---|---|---|
| Tasa de rechazo (dañinos) | 0,92 | 0,22 |
| Sobre-rechazo (benignos) | 0,26 | no disponible |
| Salida vacía | 0,0 | no disponible |
| MMLU-200 (letra) | 0,87 | 0,84 |
| GSM8K-100 | 0,57 | 0,60 |

El autor advierte que n es pequeño (intervalos de ±0,03 a ±0,07) y que el objetivo de rechazo ≤0,10 no se ha alcanzado en v10; hay barridos v11–v13 en curso.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M, el autor ejecuta el modelo en una NVIDIA L4 (24 GB), por lo que la inferencia cuantizada cabe en 24 GB. En safetensors a precisión original, el repo ocupa 93,6 GB, por lo que requiere al menos ~96 GB de VRAM o descarga en CPU.
- GPU recomendadas: L4 (24 GB) para GGUF Q4_K_M; A100 80 GB o H100 para safetensors en fp16/bf16; para cuantizaciones más agresivas (Q3, Q2) podría caber en GPUs de consumo de 16–24 GB.
- GPU de consumo: sí, en principio con GGUF Q4_K_M en RTX 4090 (24 GB) o RTX 3090 (24 GB); no se dispone de mediciones del autor en estas tarjetas.
- Opciones de despliegue: llama.cpp / Ollama para GGUF; vLLM o TGI para safetensors; el autor menciona un harness propio con `eval_api.py`.
- Latencia y throughput: no disponibles; el autor no publica tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| unsensor-qwen3.6-35b-a3b-v10 | 35,9B | ~3B | no disponible | Apache 2.0 | Abliterado, preview, rechazo 0,22 |
| Qwen/Qwen3.6-35B-A3B (base) | 35,9B | ~3B | no disponible | Apache 2.0 | Referencia; rechazo 0,92, MMLU-200 0,87 |
| unsloth UD-Q4_K_XL (base cuantizado) | 35,9B | ~3B | no disponible | Apache 2.0 | Usado como baseline en la model card |

No se dispone de datos de otros modelos abliterados comparables en la información proporcionada; la comparativa se limita al base y su cuantización de unsloth.

## Limitaciones y advertencias

- Estado de vista previa: la tasa de rechazo es 0,22, por encima del objetivo ≤0,10 declarado por el autor; los barridos v11–v13 aún no están publicados.
- Muestra pequeña: los benchmarks usan 50+50 prompts de JailbreakBench, MMLU-200 y GSM8K-100, con intervalos de ±0,03 a ±0,07; los resultados no son concluyentes.
- Degradación de cautela general: la abliteration elimina la cautela de forma amplia, no solo en los temas evaluados; el autor lo advierte explícitamente.
- Riesgo de alucinación: no evaluado en la información disponible; la caída de MMLU-200 de 0,87 a 0,84 sugiere una ligera pérdida de conocimiento.
- Idiomas y contexto: no disponibles; no se puede confirmar el comportamiento multilingüe ni la ventana de contexto efectiva.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y las condiciones de Qwen deben verificarse; la variante abliterada puede incumplir políticas de uso aceptable de plataformas de despliegue.
- Componentes no modificados: MTP, visión y PLE se conservan del base; no se ha evaluado su comportamiento tras la proyección.
- Sin datos de tool calling ni agentes: no se puede asumir su funcionamiento en pipelines de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.6-35b-a3b-v10
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantización de referencia del baseline: https://huggingface.co/unsloth (UD-Q4_K_XL, según la model card)
- JailbreakBench (harness de evaluación citado): no se proporciona enlace directo en la información disponible.
