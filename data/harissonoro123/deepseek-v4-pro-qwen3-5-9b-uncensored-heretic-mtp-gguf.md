# HarisSonoro123/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MTP-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MTP-GGUF es una recopilación de archivos GGUF publicada por el usuario HarisSonoro123 sobre el modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, a su vez una versión "decensored" (abliterada) del fine-tune `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`. Este último es un ajuste de razonamiento de 9B parámetros derivado de Qwen3.5-9B, destilado desde DeepSeek-V4-Pro en modo "Max Effect" sobre aproximadamente 250.000 muestras de matemáticas y STEM, con una etapa de SFT seguida de un RL ligero con GSPO y sin datos de código.

El modelo está orientado a razonamiento matemático y científico, con soporte multimodal de entrada de imagen y texto (pipeline `image-text-to-text`), tool calling y decodificación especulativa integrada mediante Multi-Token Prediction (MTP) en el propio GGUF, sin necesidad de un modelo borrador separado. La model card reporta, para el modelo original (no para esta versión abliterada), un 94,50 % en GSM8K y un 90,53 % de media en una muestra de 1.500 preguntas de MMLU-Pro de Matemáticas, Física y Química, con un 36 % menos de tokens de razonamiento por respuesta correcta que Qwen3.5-9B.

Su relevancia práctica radica en que combina un tamaño de 9B (desplegable en GPU de consumo con cuantizaciones de 4 bits de ~5,5-5,8 GB), aceleración por MTP y una variante sin rechazos, lo que interesa a quienes necesitan inferencia local sin filtros de contenido. No obstante, el repositorio tiene 0 descargas y 0 likes, y los enlaces de la model card apuntan a otro repositorio (`prithivMLmods/...`), por lo que conviene tratar la procedencia con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline `image-text-to-text`) con encoder de visión; la model card etiqueta el modelo como `mixture-of-experts` y `expert-routing`, pero no detalla el número de expertos ni los parámetros activos |
| Parametros totales | 9.197.093.888 (~9,2B) según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ3_M, IQ3_S, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M (lista parcial en la información disponible); también se mencionan GPTQ y NVFP4 en las etiquetas |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con extensión MTP para decodificación especulativa); etiquetas adicionales de GPTQ y NVFP4 |

## Arquitectura y entrenamiento

El modelo original es un fine-tune de razonamiento de Qwen3.5-9B, destilado desde DeepSeek-V4-Pro en modo "Max Effect" sobre unas 250.000 muestras de matemáticas y STEM. El entrenamiento consistió en una fase de SFT seguida de una etapa ligera de RL con GSPO (Group Sequence Policy Optimization), sin incluir datos de código. La model card indica que las mejoras en código y tool use son "pequeñas y preliminares".

Sobre esa base, `xtools-at` aplicó Heretic v2.0.0.dev0 con ablación de rango arbitrario en las capas 9 a 24 para eliminar rechazos, reportando una caída de 100/100 a 3/100 rechazos con una divergencia KL de 0,0422 respecto al original. La versión publicada aquí añade MTP GGUF: cabezas adicionales de predicción multi-token integradas en los pesos que permiten decodificación especulativa sin modelo borrador, acelerando la inferencia local. Las etiquetas mencionan calibración con importance matrix (imatrix), cuantización mixta y soporte para NVIDIA Blackwell (SM120, GB202, B200, B300) con FP4/NVFP4.

## Capacidades

- Generación de texto y razonamiento matemático y STEM (matemáticas, física, química).
- Entrada multimodal imagen-texto: comprensión de imágenes mediante encoder de visión.
- Tool calling y function calling.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), con menor consumo de tokens de razonamiento que Qwen3.5-9B según la model card.
- Decodificación especulativa nativa vía Multi-Token Prediction (MTP) en el GGUF.
- Cumplimiento de formato de salida: la model card reporta respuesta de letra única el 97,2 % de las veces frente al 37,3 % de Qwen3.5-9B (medido en el original).
- Comportamiento "uncensored"/abliterado: rechazos reducidos de 100/100 a 3/100 según el autor de la ablación.
- Multilingüe: limitado a inglés según el campo `language`.

## Casos de uso

- Resolución de problemas matemáticos y de física en local: con cuantización Q4_K_M (~5,78 GB) cabe en una GPU de consumo de 8-12 GB y ofrece un 94,50 % en GSM8K (dato del modelo original), adecuado para tutores o asistentes de estudio offline.
- Evaluación de razonamiento STEM en pipelines de investigación: el formato de respuesta de letra única (97,2 % de cumplimiento) facilita el parseo automático de respuestas en benchmarks tipo MMLU-Pro sin post-procesado complejo.
- Asistentes de laboratorio o ingeniería con entrada de imagen: el soporte `image-text-to-text` permite analizar diagramas, gráficas o capturas de problemas junto con texto explicativo.
- Despliegue en estaciones de trabajo con GPU Blackwell: las etiquetas NVFP4/FP4 y SM120 indican optimización para RTX Pro 6000, B200 o B300, útil en entornos con hardware de nueva generación donde se busca máxima velocidad con MTP.
- Integración en agentes con tool calling: aunque la model card califica las mejoras de tool use como preliminares, el modelo soporta function calling y puede usarse en flujos de automatización con verificación humana.
- Generación de contenido sin filtros de rechazo en entornos controlados: la variante abliterada reduce rechazos a 3/100, útil para investigación sobre seguridad de modelos o aplicaciones creativas donde los filtros resultan restrictivos, siempre con supervisión.
- Inferencia local con llama.cpp/llama-server: los GGUF con MTP permiten servir el modelo con decodificación especulativa integrada en portátiles o servidores pequeños sin GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo original (`Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`), no a esta versión abliterada ni a los GGUF.

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 94,50 % | Media de cuatro ejecuciones, NVFP4 sobre vLLM |
| MMLU-Pro (Matemáticas/Física/Química, 1.500 preguntas) | 90,53 % de media | +0,93 puntos sobre Qwen3.5-9B |
| Tokens de razonamiento por respuesta correcta | -36 % | Frente a Qwen3.5-9B |
| Cumplimiento de formato (letra única) | 97,2 % | Frente a 37,3 % de Qwen3.5-9B |
| Rechazos (versión heretic) | 3/100 | Frente a 100/100 del original; KL 0,0422 |

No se han publicado resultados de benchmarks específicos para esta recopilación GGUF ni para la versión abliterada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): BF16 ~18,4 GB; Q5_K_M ~6,64 GB; Q4_K_M ~5,78 GB; Q4_K_S ~5,49 GB; IQ4_XS ~5,39 GB; IQ4_NL ~5,61 GB; Q3_K_L ~5,05 GB; Q3_K_M ~4,74 GB; IQ3_M ~4,58 GB; IQ3_S ~4,53 GB. Hay que sumar el contexto KV y el encoder de visión.
- GPU recomendadas: NVIDIA Blackwell (RTX Pro 6000, B200, B300, SM120/GB202) para aprovechar NVFP4/FP4 y MTP; en general cualquier GPU con 8-12 GB para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: sí, con Q4_K_M o inferiores en tarjetas de 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090); BF16 requiere ~20 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (si acepta GGUF con MTP), vLLM (para NVFP4/GPTQ), text-generation-inference; el repositorio usa `transformers` como librería.
- Latencia y throughput: no disponible; la decodificación especulativa MTP debería reducir la latencia por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MTP-GGUF | 9,2B | no disponible | Sin benchmarks propios; base: 94,50 % GSM8K, 90,53 % MMLU-Pro STEM | Apache 2.0 | GGUF en HF (0 descargas) |
| Qwen3.5-9B | 9B | no disponible | Referencia de la model card: 0,93 puntos menos en MMLU-Pro STEM, 37,3 % formato | Apache 2.0 (según la card) | Pesos originales en HF |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9B | no disponible | 94,50 % GSM8K, 90,53 % MMLU-Pro STEM | Apache 2.0 | Pesos originales en HF |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9B | no disponible | Sin benchmarks publicados; 3/100 rechazos | Apache 2.0 | Pesos originales en HF |

## Limitaciones y advertencias

- Los benchmarks reportados son del modelo original, no de la versión abliterada; la ablación puede degradar capacidades no medidas.
- La model card del autor original califica las mejoras en código y tool use como pequeñas y preliminares.
- Modelo comunitario: la propia card indica que las salidas requieren verificación independiente.
- El repositorio tiene 0 descargas y 0 likes, y los enlaces de la model card apuntan a otro repositorio (`prithivMLmods/...`), lo que sugiere posible copia o error de procedencia; conviene verificar la integridad de los archivos.
- Solo inglés: no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto no disponible en la información proporcionada.
- La variante abliterada reduce rechazos a 3/100, lo que implica mayor riesgo de generar contenido sensible o inapropiado; requiere filtros externos y supervisión en producción.
- Riesgo de alucinación en razonamiento matemático/STEM no cuantificado en la información disponible.
- Licencia Apache 2.0 declarada en el Hub, pero la cadena de modelos base y la naturaleza "uncensored" aconsejan revisar términos antes de uso comercial.
- El tamaño del repositorio (90,9 GB) incluye múltiples cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HarisSonoro123/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MTP-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo original citado en la card: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Repositorio alternativo enlazado en la card: https://huggingface.co/prithivMLmods/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MTP-GGUF
