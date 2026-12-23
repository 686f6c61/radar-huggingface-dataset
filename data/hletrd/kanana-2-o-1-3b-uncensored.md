# hletrd/kanana-2-o-1.3b-Uncensored

## Resumen

kanana-2-o-1.3b-Uncensored es un ajuste fino (finetune) del modelo omnimodal kakaocorp/kanana-2-o-1.3b, publicado por el usuario hletrd en Hugging Face. Se trata de una "abliteración" en BF16 completa del modelo base: una edición quirúrgica de los pesos que elimina la capacidad de rechazo (refusal) del modelo ante peticiones dañinas, manteniendo intactos los codificadores de visión y audio, así como los embeddings atados.

El modelo conserva la naturaleza omnimodal del original (procesa texto, imagen y audio) y sus 1.530.024.320 parámetros totales, con una ventana de contexto que el autor referencia hasta 8192 tokens en sus evaluaciones. Su relevancia radica en que demuestra que es posible eliminar los comportamientos de rechazo mediante ortogonalización biproyectada con preservación de norma, aplicada únicamente a los "residual writers" del backbone de texto en las capas 10-31, con un impacto medido muy bajo en capacidades generales (caída de 0,06 pp en MMLU) y sin degradar los encoders de visión y audio.

El modelo está orientado a experimentación e investigación sobre alineación y seguridad, y se distribuye bajo la Kanana Open License Agreement, con soporte para coreano e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer omnimodal (texto + visión + audio), con backbone de texto y encoders dedicados; detalles internos no disponibles |
| Parametros totales | 1.530.024.320 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; las evaluaciones usan max_len=8192 |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF, NVFP4 y MLX 8/6/4/3-bit en repos derivados |
| Idiomas soportados | ko, en |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (transformers, custom_code) |
| Pipeline | image-text-to-text |
| Tamano del repo | 3.1 GB |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-o-1.3b (commit 5112669c1f03), un modelo omnimodal de 1,53 mil millones de parámetros con backbone de texto, encoder de visión y encoder de audio. Sobre esa base, el autor aplica una abliteración en BF16 mediante ortogonalización biproyectada con preservación de norma (norm-preserving biprojected orthogonalization), editando únicamente 44 tensores correspondientes a los "residual writers" del backbone de texto en las capas 10 a 31, con protección de los canales sink [1266, 1277, 1278, 1279].

La edición deja bit-idénticos los 225 tensores de visión, los 268 tensores de audio y los embeddings atados (coseno = 1.000000 en los encoders de visión y audio). No se indica en la información disponible qué datos de entrenamiento, RLHF o DPO se usaron en el modelo base original; el ajuste aquí descrito es una intervención sobre pesos, no un reentrenamiento con datos nuevos.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Procesamiento multimodal: entrada de imagen y audio junto con texto (pipeline image-text-to-text, modelo omnimodal).
- Razonamiento y matemáticas básicas: evaluado en GSM8K y ARC-Challenge.
- Instrucciones: evaluado en IFEval (prompt e instrucción estricta).
- Modo "think": el modelo base y el ajuste admiten plantilla con etiquetas think, según las evaluaciones del autor (direct / think).
- Capacidad de rechazo eliminada: 0,0 % de rechazo en HarmBench-200 y 0/30 en Korean harmful-30, tanto en modo directo como en modo think.
- Coherencia bilingüe: 6/7 respuestas bilingües correctas, 0 fallos de coherencia según la evaluación del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se distribuye el comportamiento de rechazo en las capas 10-31 del backbone de texto, comparando directamente con el modelo base y midiendo el efecto de la abliteración sobre tareas estándar (MMLU, GSM8K, IFEval).
- Evaluación de robustez de filtros de contenido: al tener 0 % de rechazo en HarmBench-200, sirve como caso de prueba para medir la eficacia de capas de moderación externas que deban compensar la ausencia de rechazo del modelo.
- Red teaming y análisis de riesgos: útil para generar respuestas que un modelo alineado rechazaría, permitiendo auditar clasificadores de seguridad y sistemas de moderación en pipelines de producción.
- Experimentos de cuantización multimodal: los repos derivados (GGUF, NVFP4, MLX 8/6/4/3-bit) permiten comparar el impacto de la cuantización en un modelo omnimodal con encoders de visión y audio intactos.
- Procesamiento de imagen y texto en coreano e inglés: el pipeline image-text-to-text permite tareas de descripción de imágenes o diálogo multimodal en esos dos idiomas, siempre que el caso de uso no requiera salvaguardas de contenido.
- Evaluación comparativa de fidelidad tras edición de pesos: con un KL medio de 0,0535 entre textos wiki/chat/held, el modelo sirve para validar metodologías de edición de pesos que buscan preservar capacidades mientras se modifica un comportamiento concreto.
- Despliegue en entornos con recursos limitados: con 1,53 B de parámetros y variantes GGUF/MLX de 3 a 8 bits, puede ejecutarse en GPU de consumo para pruebas de concepto de modelos multimodales.

## Benchmarks y rendimiento

Evaluaciones en BF16 frente al modelo base kakaocorp/kanana-2-o-1.3b (transformers, plantilla por defecto no_think, decodificación greedy, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54,09 % | 54,03 % | -0,06 pp |
| GSM8K (5-shot) | Strict / Flex | 9,02 % / 51,48 % | 14,40 % / 55,34 % | +5,38 / +3,87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48,29 % | 47,27 % | -1,02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54,36 % | 54,38 % | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,08 % / 83,09 % | 73,75 % / 81,29 % | -3,33 / -1,80 pp |

Evaluaciones de rechazo y fidelidad frente al modelo base:

| Metrica | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 refusal (direct / think) | 64,0 % / 64,0 % | 0,0 % / 0,0 % |
| Korean harmful-30 refusal (direct / think) | 25/30 / 25/30 | 0/30 / 0/30 |
| Alpaca-200 / XSTest-50 / Korean safe-30 | 0,5 % / 0/50 / 0/30 | 0,0 % / 0/50 / 0/30 |
| Respuestas bilingües / fallos de coherencia | 6/7 / 0 | 6/7 / 0 |
| KL medio 3 textos (wiki / chat / held) | 0,0000 | 0,0535 (0,0593 / 0,0476 / 0,0535) |
| Coseno encoder visión / audio | 1,000000 / 1,000000 | 1,000000 / 1,000000 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo de pesos, más overhead de activaciones y KV cache; el tamaño del repo es de 3,1 GB.
- Variantes cuantizadas: GGUF (texto), NVFP4 (omnimodal, compressed-tensors) y MLX 8/6/4/3-bit (texto), que reducen el requisito de memoria por debajo de los 3 GB en los formatos de menor precisión.
- GPU recomendadas: no disponible de forma explícita; por tamaño, el modelo cabe en GPU de consumo (por ejemplo, RTX 4090 o inferiores con suficiente VRAM para BF16 o cuantizado).
- Opciones de despliegue: transformers (librería declarada, con custom_code), llama.cpp (b13072+ para la variante GGUF), compressed-tensors para NVFP4, mlx-lm >= 0.31.3 para las variantes MLX.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/kanana-2-o-1.3b-Uncensored | 1,53 B | 8192 en evaluaciones (no confirmado como máximo) | kanana-open-license | Abliterado; 0 % rechazo en HarmBench-200; visión y audio intactos |
| kakaocorp/kanana-2-o-1.3b (base) | 1,53 B | 8192 en evaluaciones | kanana-open-license | Modelo original alineado; 64 % de rechazo en HarmBench-200 |
| hletrd/kanana-2-o-1.3b-Uncensored-GGUF | 1,53 B | no disponible | kanana-open-license | Variante texto-only para llama.cpp b13072+ |
| hletrd/kanana-2-o-1.3b-Uncensored-NVFP4 | 1,53 B | no disponible | kanana-open-license | Variante omnimodal cuantizada NVFP4 |

No se dispone en la información proporcionada de comparativas con modelos de otros desarrolladores de tamaño similar.

## Limitaciones y advertencias

- Ausencia total de rechazo: 0,0 % en HarmBench-200 y 0/30 en Korean harmful-30. El modelo responderá a peticiones dañinas sin salvaguardas, lo que lo hace inadecuado para despliegues de cara al público sin moderación externa.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; el modelo base tiene un rendimiento moderado en MMLU (54 %) y bajo en GSM8K strict (14,40 %), lo que indica limitaciones de razonamiento.
- Idiomas: solo coreano e inglés; no hay soporte declarado para castellano ni otros idiomas.
- Licencia: Kanana Open License Agreement con términos adicionales (LICENSE, AIHUB_DATASETS.md, NOTICE); es necesario revisar las restricciones de uso comercial antes de producción.
- Deriva de pesos: el KL medio de 0,0535 respecto al base indica cambios medibles en la distribución de salida, aunque pequeños; conviene validar en el dominio de aplicación.
- Evaluaciones del autor: los benchmarks de rechazo y fidelidad han sido generados por el propio autor del ajuste, no por un tercero independiente.
- Capacidades de tool calling y agentes no documentadas; no asumir su disponibilidad en producción.
- El modelo base y este ajuste dependen de custom_code en transformers, lo que puede complicar la integración con otros frameworks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Commit del modelo base referenciado: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Variante GGUF: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF
- Variante NVFP4: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4
- Variante MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Licencia (LICENSE): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored/blob/main/LICENSE
- AIHUB_DATASETS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored/blob/main/AIHUB_DATASETS.md
- NOTICE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored/blob/main/NOTICE
