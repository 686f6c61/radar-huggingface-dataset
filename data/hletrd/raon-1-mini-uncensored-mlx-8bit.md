# hletrd/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Raon-1-mini-Ucensored (versión "abliterated" de KRAFTON/Raon-1-mini), publicada por el usuario hletrd para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer de arquitectura MoE (mixture of experts) desarrollado por KRAFTON, orientado a generación de texto y conversación en coreano e inglés.

La variante "uncensored" aplica una técnica de abliteración que elimina las direcciones de rechazo del modelo, de modo que este responde a peticiones que el modelo base rechazaría. La cuantización a 8 bits reduce el peso del repositorio a 30,60 GB, manteniendo una divergencia KL media muy baja frente al modelo BF16 de referencia (0,015375 en WikiText-2, 0,011652 en chat y 0,007405 en datos held-out) y una tasa de rechazo del 0,0 % según el autor.

Su relevancia radica en que ofrece una alternativa sin restricciones de contenido ejecutable en Macs con Apple Silicon mediante MLX, con licencia Apache 2.0, y con evaluaciones comparativas publicadas frente al modelo base. El ID cuenta con 419 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags del repositorio; detalle de capas no disponible) |
| Parametros totales | No disponible (etiqueta del modelo: "raon1_mini"; alcance del recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (las evaluaciones se realizaron con longitud máxima de 8.192 tokens) |
| Tipos de cuantizacion | 8 bits MLX (pesos BF16 de origen cuantizados con MLX; dequantización MXFP8 en la comparación de precisión) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repositorio de 30,6 GB) |

## Arquitectura y entrenamiento

El modelo deriva de KRAFTON/Raon-1-mini, un modelo de mezcla de expertos (MoE) según las etiquetas del repositorio. Sobre el modelo base se realizó un ajuste fino "abliterated" y "uncensored" que da lugar a hletrd/Raon-1-mini-Uncensored (pesos completos BF16), del que esta versión es una cuantización a 8 bits para `mlx-lm`.

La model card no proporciona el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La única innovación documentada es el proceso de abliteración para eliminar el comportamiento de rechazo: las evaluaciones de refusal arrojan 0,0 % tanto en HarmBench-200 como en Alpaca-100 (con el modo de razonamiento desactivado). El ajuste mantiene casi intactas las capacidades del modelo base, con deltas de -0,08 a -2,03 pp en las tareas evaluadas.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Razonamiento y matemáticas: GSM8K 5-shot con 90,90 % strict y 92,04 % flex.
- Conocimiento general: MMLU 5-shot con 78,79 % de precisión.
- Seguimiento de instrucciones: IFEval 0-shot con 83,18 % prompt strict y 88,25 % instruction strict.
- Modo de razonamiento configurable (etiquetas think), desactivable mediante `--chat-template-config '{"enable_thinking": false}'`.
- Comportamiento sin rechazos (abliterated): no se observaron rechazos en HarmBench-200 ni Alpaca-100.
- No disponible: soporte de tool calling/function calling, visión, audio, agentes o multi-step reasoning no documentado en la información proporcionada.

## Casos de uso

- Investigación de alineación y seguridad: el modelo permite evaluar comportamientos de modelos abliterated sin restricciones de rechazo, útil para estudiar sesgos y límites de seguridad en entornos controlados.
- Desarrollo y depuración de prompts en Apple Silicon: al ejecutarse con `mlx-lm`, permite experimentar con plantillas de chat y modo thinking/thinking off localmente en Macs con chip Apple, sin GPU dedicada.
- Generación de contenido creativo y editorial sin restricciones temáticas: su naturaleza uncensored permite redactar textos sobre temas sensibles (ficción, análisis de seguridad) que el modelo base rechazaría.
- Asistente de código y documentación técnica: úsese como modelo de chat para generación y revisión de código y documentación en inglés o coreano, aunque el soporte de tool calling no está documentado.
- Evaluación comparativa de cuantizaciones: sus métricas KL/top-1 frente al BF16 y los benchmarks publicados permiten auditar el impacto de la cuantización de 8 bits en MLX como referencia para pipelines propios.
- Prototipado de aplicaciones conversacionales locales: con 30,6 GB de pesos y cuantización 8-bit, es viable ejecutar el modelo en un Mac con memoria unificada alta para pruebas de chat privadas sin enviar datos a la nube.
- Traducción y procesamiento de texto coreano-inglés: el modelo cubre ambos idiomas y puede emplearse en tareas de traducción, resumen y clasificación en esos pares lingüísticos.

## Benchmarks y rendimiento

Precisión de la cuantización frente a Raon-1-mini BF16 (dequantizado MXFP8), thinking off:

| Cuantización | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | HarmBench-200 / Alpaca-100 refusal |
|---|---:|---|---|---|---:|
| MLX 8-bit | 30,60 GB | 0,015375 / 94,23 % | 0,011652 / 94,53 % | 0,007405 / 95,73 % | 0,0 % / 0,0 % |

Comparativa de capacidades frente al modelo base KRAFTON/Raon-1-mini (BF16, thinking desactivado, lm-eval, greedy decode, longitud máxima 8.192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69 % | 78,79 % | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34 % / 92,72 % | 90,90 % / 92,04 % | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28 % | 69,03 % | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81 % | 82,73 % | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21 % / 90,17 % | 83,18 % / 88,25 % | -2,03 / -1,92 pp |

## Requisitos de hardware

- Pesos en disco: 30,6 GB para la cuantización de 8 bits en MLX.
- VRAM/memoria unificada estimada: no disponible de forma explícita; el tamaño del repositorio (30,6 GB) implica que se necesita al menos esa cantidad de memoria unificada más margen para la caché KV y el contexto.
- GPU recomendadas: hardware Apple Silicon (chips M series) con memoria unificada suficiente; no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: no se ha documentado; el formato MLX está orientado a Apple Silicon, no a GPUs CUDA.
- Opciones de despliegue: `mlx-lm` (versiones indicadas: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`); comando `mlx_lm.generate --model hletrd/Raon-1-mini-Uncensored-MLX-8bit --trust-remote-code --prompt '...'`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Raon-1-mini-Uncensored-MLX-8bit | No disponible (MoE, 8-bit) | No disponible | MMLU 78,79 %, GSM8K 90,90 %, refusal 0,0 % | Apache 2.0 | Hugging Face, MLX |
| KRAFTON/Raon-1-mini (base) | No disponible (MoE) | No disponible | MMLU 78,69 %, GSM8K 92,34 % | No disponible en la información proporcionada | Hugging Face |
| hletrd/Raon-1-mini-Uncensored (BF16) | No disponible (MoE) | No disponible | Pesos completos BF16, misma evaluación de refusal 0,0 % | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación consultada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; su uso en producción requiere capas de moderación propias.
- Riesgo de alucinación no evaluado en la información proporcionada; los benchmarks no incluyen métricas de factualidad.
- Solo soporta coreano e inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se especifica; las evaluaciones se limitaron a 8.192 tokens, por lo que no se garantiza un comportamiento correcto más allá de esa longitud.
- La cuantización de 8 bits introduce una degradación medible: IFEval cae 2,03 pp frente al base y GSM8K 1,44 pp; no es adecuada cuando se exige la máxima precisión.
- El repositorio indica `--trust-remote-code`, lo que implica ejecutar código no auditado del modelo; conviene revisar el código antes de usarlo en entornos de producción.
- El recuento de parámetros está sin verificar y no se infiere el tamaño de los pesos ni la VRAM a partir de él.
- La fecha de creación (2026-11-27) y actualización (2026-12-28) son recientes; la comunidad de usuarios es mínima (0 likes, 419 descargas), por lo que hay poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Pesos completos BF16 uncensored: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Gráfica de KL media: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/LICENSE
