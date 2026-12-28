# kadirtsc/Bilge-9B-4bit-LoRA-MoE

## Resumen

Bilge-9B-4bit-LoRA-MoE es una derivación modular del modelo base BILGEM-AI/Bilge-9B-base (familia Qwen3, 9.000 millones de parámetros), publicada por el usuario kadirtsc. Combina cuantización en 4 bits NF4 con una arquitectura de expertos LoRA (LoRA-MoE) que permite cargar y descargar adaptadores de dominio de forma independiente, cada uno de unos 94 MB, sobre el modelo base cuantizado.

El objetivo declarado es reducir el consumo de VRAM de los 18,08 GB del base en BF16 hasta aproximadamente 6,7 GB, de modo que el modelo quepa en GPU de consumo de 8 GB como la RTX 4060, manteniendo o mejorando el rendimiento del base en benchmarks en turco (Belebele-TR, Global-MMLU-TR) sin sufrir olvido catastrófico al añadir nuevos expertos.

Su relevancia actual reside en el patrón de despliegue: un router neuronal ligero (unos 2 MB, con 100 % de precisión de enrutado declarada en tres dominios) selecciona el experto LoRA adecuado en tiempo de inferencia, lo que permite ampliar capacidades por dominio sin reentrenar el modelo completo ni duplicar pesos. El repo ocupa 0,6 GB y está distribuido con la licencia Bilge Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3, 9B) con cuantizacion 4-bit NF4 y adaptadores LoRA-MoE modulares (PEFT) |
| Parametros totales | 9B en el modelo base; cada experto LoRA ocupa ~94 MB |
| Parametros activos | No disponible (no es un MoE clasico disperso: el router selecciona un adaptador LoRA sobre el mismo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Bilge Community License 1.0 (license: other) |
| Formato de pesos | safetensors (PEFT), mas router/router.pt (~2 MB) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer de 9.000 millones de parámetros de la familia Qwen3 (según las etiquetas del repo), cuantizado a 4 bits en formato NF4 con bitsandbytes. Sobre esa base cuantizada se añaden tres adaptadores LoRA especializados: `tr_general` (94 MB), `tr_math_cot` (94 MB) y `rc_academic` (94 MB), además de una mezcla unificada denominada `moe_reasoning`. Un router neuronal (`router/router.pt`, ~2 MB) decide qué experto aplicar en cada consulta; el autor declara un 100 % de precisión de enrutado en un conjunto reservado de tres dominios.

El flujo de entrenamiento se apoya en PEFT y en un script (`add_new_expert.py`) que permite entrenar y enchufar nuevos expertos de 94 MB (por ejemplo, derecho turco, medicina, código o finanzas) sin modificar los existentes, lo que el autor presenta como una vía para evitar el olvido catastrófico. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en turco e inglés.
- Razonamiento matemático con cadena de pensamiento, mediante el experto `tr_math_cot`.
- Razonamiento académico o de lectura comprensiva, mediante el experto `rc_academic`.
- Enrutado automático por dominio con un router neuronal de ~2 MB.
- Extensión modular: incorporación de nuevos expertos LoRA sin reentrenar el modelo base.
- Comprensión lectora y conocimiento general en turco (evaluado en Belebele-TR y Global-MMLU-TR).
- No se documentan capacidades de visión, audio, tool calling ni uso como agente en la información disponible.

## Casos de uso

- Asistente de razonamiento matemático en turco: cargando `tr_math_cot`, el modelo produce soluciones paso a paso para problemas aritméticos y de cadena de pensamiento en un entorno de 6,6 GB de VRAM.
- Atención al cliente en turco con bajo presupuesto de hardware: el experto `tr_general` cubre conversaciones generales en una RTX 4060 de 8 GB o en una instancia gratuita de Colab.
- Análisis de textos académicos y comprensión lectora: el experto `rc_academic` está orientado a tareas de lectura comprensiva evaluadas con Belebele-TR (69,0 % en el conjunto de 500 preguntas).
- Despliegue en portátiles con GPU de gama media: el consumo de ~6,7 GB activos permite ejecutar el modelo en equipos que no pueden cargar el base BF16 de 18,08 GB.
- Plataforma multiespecialidad con expertos intercambiables: el router selecciona automáticamente entre dominios, de modo que un mismo servicio atiende consultas generales, matemáticas y académicas sin cargar varios modelos.
- Ampliación incremental por dominio: mediante `add_new_expert.py` se pueden entrenar expertos de 94 MB para derecho, medicina, código o finanzas e integrarlos sin tocar los ya existentes.
- Experimentación académica sobre LoRA-MoE y enrutado modular: el repositorio incluye scripts de descarga y ejecución que facilitan la reproducción en entornos con 8 GB de VRAM.

## Benchmarks y rendimiento

Resultados declarados por el autor (500 preguntas reservadas en Belebele-TR y Global-MMLU-TR 5-shot, y 50 preguntas reservadas en GSM8K-TR):

| Modelo / configuracion | VRAM | PPL-64 TR (↓) | PPL-32 EN (↓) | Belebele-TR 500q (↑) | Global-MMLU-TR 5-shot (↑) | GSM8K-TR 50q (↑) |
|---|---:|---:|---:|---:|---:|---:|
| Base BF16 original (Bilge-9B-base) | 18,08 GB | 26,769 | 13,716 | 68,6 % | 47,2 % | — |
| 4-bit NF4 base (0 pasos) | 6,42 GB | 27,760 | 14,045 | 67,8 % | 46,8 % | 0,0 % |
| Experto 1: `tr_general` (94 MB) | 6,60 GB | 26,477 | 13,627 | 66,2 % | 47,2 % | — |
| Experto 2: `tr_math_cot` (94 MB) | 6,60 GB | 27,263 | 13,854 | 70,4 % | 46,2 % | 2,0 % |
| Experto 3: `rc_academic` (94 MB) | 6,60 GB | 26,960 | 13,780 | 69,0 % | 46,4 % | — |
| Mezcla unificada (`moe_reasoning`) | 6,70 GB | 26,802 | 13,618 | 68,0 % | 46,6 % | 0,0 % |

El router neuronal (`router/router.pt`, ~2 MB) alcanza, según el autor, un 100 % de precisión en el enrutado de tres dominios sobre un conjunto reservado. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,4 a 6,7 GB según el experto o la mezcla cargada (frente a 18,08 GB en BF16).
- GPU recomendadas: RTX 4060 de 8 GB (citada expresamente por el autor); cualquier GPU con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en modelos de 8 GB o más (RTX 4060, 4070, 3070 y superiores).
- Despliegue: el repositorio proporciona `bilge_lora_moe.py` y requiere `transformers`, `peft`, `bitsandbytes`, `accelerate` y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en turco |
|---|---|---|---|---|
| Bilge-9B-4bit-LoRA-MoE | 9B (base) + expertos LoRA de 94 MB | No disponible | Bilge Community License 1.0 | Belebele-TR 68,0 %, MMLU-TR 46,6 % (mezcla) |
| BILGEM-AI/Bilge-9B-base (BF16) | 9B | No disponible | Bilge Community License 1.0 (según derivación) | Belebele-TR 68,6 %, MMLU-TR 47,2 % |
| Bilge-9B cuantizado 4-bit NF4 (0 pasos) | 9B | No disponible | Bilge Community License 1.0 | Belebele-TR 67,8 %, MMLU-TR 46,8 % |

No se han identificado en la información disponible otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Riesgo de alucinación: inherente a un modelo de 9B; no se ofrecen tasas de alucinación medidas.
- Idiomas: cobertura limitada a turco e inglés; el rendimiento fuera de esos idiomas no está evaluado.
- Contexto: la longitud de contexto no se especifica y no debe asumirse más allá de lo indicado por el modelo base Qwen3.
- Licencia: Bilge Community License 1.0 con restricciones; es necesario revisar los términos antes de un uso comercial.
- Experimento de autor individual: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los benchmarks proceden de una evaluación propia no replicada por terceros.
- Puntuación GSM8K-TR muy baja (0,0 % en la mezcla y 2,0 % en `tr_math_cot` sobre 50 preguntas): el soporte matemático es experimental y no apto para producción.
- La cuantización 4-bit introduce degradación (PPL-64 TR de 27,760 frente a 26,769 del base BF16).
- El router debe coincidir con los expertos cargados; no se documenta comportamiento ante dominios fuera de los entrenados.

## Enlaces

- Hugging Face: https://huggingface.co/kadirtsc/Bilge-9B-4bit-LoRA-MoE
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio de scripts incluido en el propio repo (bilge_lora_moe.py, add_new_expert.py): https://huggingface.co/kadirtsc/Bilge-9B-4bit-LoRA-MoE/tree/main
