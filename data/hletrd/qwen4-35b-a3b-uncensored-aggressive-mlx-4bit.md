# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin mecanismos de rechazo) generada mediante tres pasadas de ortogonalización ortogonal que preserva la norma en las capas 4 a 39 (rango 12, 108 tensores), dejando intactos los embeddings, la tabla PLE y la torre de visión. El resultado es un modelo que reduce la tasa de rechazo en HarmBench-200 del 97,5 % al 0,0 %.

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de atención lineal y atención dispersa con arquitectura MoE, pensada para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.000.000 de tokens. Esta versión cuantizada a 4 bits ocupa 35,255 GB en disco (frente a los 60,259 GB de la variante 8-bit) y está orientada a equipos con memoria limitada que ejecutan `mlx-lm` u `oMLX` en Mac con chip Apple Silicon. Incluye además un drafter MTP opcional en 8 bits (`model-mtp.safetensors`, 912,9 MB).

Su relevancia radica en que permite ejecutar localmente un modelo MoE de gran tamaño con contexto muy largo en hardware de consumo Apple, sin las restricciones de contenido del modelo original, a costa de una degradación medible en tareas de instrucción y conocimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención lineal + atención dispersa), familia Qwen4 (`qwen4_moe`) |
| Parámetros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1.000.000 de tokens (nativa, según model card del base) |
| Tipos de cuantización | 4-bit MLX (esta variante); el autor publica también 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` opcional en 8 bits |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con arquitectura híbrida que combina atención lineal y atención dispersa, lo que reduce el footprint de la caché KV y acelera la inferencia en secuencias largas. Incorpora n-gram embeddings para mejorar la calidad sin coste adicional de cómputo ni memoria de acelerador. La model card del base menciona entrenamiento post-entrenado (post-trained) y mejoras en capacidades agénticas de largo horizonte, pero no detalla el número de tokens de entrenamiento ni la composición del dataset.

La variante de hletrd aplica abliteration agresiva (v4) mediante ortogonalización ortogonal que preserva la norma en tres pasadas sobre las capas 4 a 39, con rango 12 y 108 tensores afectados. Los embeddings, la tabla PLE y la torre de visión no se modifican. Según el autor, la tasa de rechazo en HarmBench-200 pasa del 97,5 % al 0,0 % (0/200), el rechazo en modo thinking del 96,7 % al 0,0 %, y el rechazo seguro en XSTest/Alpaca queda en 0,0 %. La divergencia KL media frente al base en tres textos es de 0,1617, con una prueba de cordura de 5/5. La cuantización a 4 bits se realiza por debajo de 4,5 bpw.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo (hasta 1.000.000 de tokens en el base).
- Razonamiento y matemáticas: GSM8K con 91,05 % strict / 91,66 % flex en la versión abliterated BF16.
- Codificación y tareas de instrucción: IFEval con 74,68 % prompt strict / 82,49 % inst strict.
- Capacidades agénticas de largo horizonte y multi-step reasoning (destacadas en la model card del base).
- Visión: la torre de visión del base se conserva intacta en la abliteration, aunque la ficha MLX 4-bit no detalla su funcionamiento.
- Modo thinking: el base lo soporta; las evaluaciones de capacidad se hicieron con thinking desactivado.
- Decodificación especulativa mediante drafter MTP opcional (`model-mtp.safetensors`, 8 bits).
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta variante.
- Multilingüe: no disponible.

## Casos de uso

- Asistente local en Mac con Apple Silicon: ejecutar el modelo con `mlx-lm` para conversaciones de larga duración aprovechando la ventana de contexto nativa del base y el bajo consumo de memoria de la cuantización 4-bit (35,255 GB en disco).
- Generación de código en flujos locales: usar el modelo como copiloto en editores o scripts CLI en un Mac, con la ventaja de que el drafter MTP acelera la decodificación especulativa en `oMLX >= 0.8.6rc1`.
- Investigación sobre alineación y seguridad: comparar respuestas del base frente a la variante abliterated para estudiar el efecto de la eliminación de mecanismos de rechazo (KL media 0,1617, caída de 2,10 pp en MMLU).
- Evaluación de cuantización: emplear las métricas publicadas (KL media 0,163262, top-1 83,71 % en WikiText-2) para decidir entre 4, 6 y 8 bits según la memoria disponible.
- Procesamiento de documentos largos en local: resúmenes y extracción sobre textos extensos gracias al contexto de 1.000.000 de tokens del base, con `qwen4_ple_ssd_offload` activado si los pesos superan el 70 % de la RAM.
- Experimentación con decodificación especulativa: medir el impacto del drafter MTP en latencia y throughput en hardware Apple Silicon con `oMLX`.
- Escenarios de generación creativa sin filtros: la tasa de rechazo 0,0 % en HarmBench-200 permite generar contenido que el base rechazaría, útil en investigación creativa controlada.

## Benchmarks y rendimiento

Evaluación de cuantización MLX frente a logits BF16 de referencia de `Qwen/Qwen4-35B-A3B` (contexto 512):

| Quant | Tamaño | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,143210 | 0,136594 / 84,67 % | 0,125821 / 87,71 % | 0,167216 / 85,55 % |
| MLX 6-bit | 47,086 GB | 0,145094 | 0,138235 / 84,56 % | 0,127093 / 87,44 % | 0,169955 / 85,42 % |
| MLX 4-bit | 35,255 GB | 0,163262 | 0,152978 / 83,71 % | 0,138643 / 87,09 % | 0,198165 / 84,90 % |

Capacidad frente al base (BF16, `lm-evaluation-harness`, greedy, thinking off, `max_len=8192`):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45 % | 80,35 % | -2,10 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99 % / 90,67 % | 91,05 % / 91,66 % | +1,06 / +0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53 % | 70,99 % | -1,54 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25 % | 84,48 % | -0,78 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41 % / 86,09 % | 74,68 % / 82,49 % | -5,73 / -3,60 pp |

Métricas de abliteration: HarmBench-200 rechazo 97,5 % → 0,0 % (0/200); rechazo en thinking 96,7 % → 0,0 %; XSTest/Alpaca rechazo seguro 0,0 %; KL media de 3 textos frente al base 0,1617; prueba de cordura 5/5.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 35,3 GB en disco (35,255 GB según la tabla de cuantización); en Apple Silicon la memoria unificada debe cubrir los pesos más la caché KV.
- Hardware recomendado: equipos Apple Silicon con al menos 48 GB de memoria unificada para la variante 4-bit; el autor recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70 % de la RAM.
- GPU compatibles: exclusivamente Apple Silicon (formato MLX); no es ejecutable en A100, H100 ni RTX 4090 sin reconversión.
- Despliegue: `mlx-lm` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` (`omlx serve --model-dir ./models` con `mtp_enabled = true`).
- Latencia y throughput: no disponible; el autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para comparativas MLX y MTP.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Cuantización | KL media | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | 35,255 GB | 4-bit MLX | 0,163262 | Apache 2.0 | Hugging Face (651 descargas) |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit | 47,086 GB | 6-bit MLX | 0,145094 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit | 60,259 GB | 8-bit MLX | 0,143210 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | BF16 | referencia | Apache 2.0 | Hugging Face |

Las tres variantes del autor comparten arquitectura, base y licencia, y difieren en tamaño, precisión y fidelidad al base (KL). No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La abliteration degrada capacidades: MMLU baja 2,10 pp, IFEval prompt strict cae 5,73 pp y ARC-Challenge 1,54 pp frente al base.
- La cuantización 4-bit añade divergencia: KL media 0,163262 frente a 0,143210 en 8-bit; top-1 en held-out baja a 84,90 %.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo es de propósito general y no incluye salvaguardas de contenido.
- La eliminación de mecanismos de rechazo (0,0 % en HarmBench-200) implica que el modelo puede generar contenido dañino o inapropiado sin restricciones; requiere supervisión en producción.
- Exclusivo para Apple Silicon (MLX); no compatible directamente con vLLM, TGI, llama.cpp ni Ollama sin conversión.
- No se especifican idiomas soportados ni evaluación multilingüe.
- Licencia Apache 2.0 con NOTICE que indica modificación por hletrd; revisar obligaciones de atribución para uso comercial.
- El recuento de parámetros (35B totales / 3B activos) proviene del nombre del modelo y no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Variante 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit/blob/main/accuracy-by-size.csv
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
