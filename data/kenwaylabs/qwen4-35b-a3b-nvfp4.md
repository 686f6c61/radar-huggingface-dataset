# kenwaylabs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización comunitaria de Qwen/Qwen4-35B-A3B, un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen. La versión que nos ocupa la publica el usuario kenwaylabs bajo licencia Apache-2.0 y no tiene afiliación con Qwen. El modelo base combina una arquitectura MoE con atención lineal y un codificador de visión, lo que le permite procesar entradas de imagen y texto (pipeline image-text-to-text) y generar respuestas con razonamiento multi-paso.

La aportación de esta variante es la cuantización NVFP4 (formato de 4 bits en coma flotante con escala por bloque) aplicada a los expertos, la atención, la atención lineal y el experto compartido. Según la model card, esto reduce la lectura de pesos por token de 6,7 GB en BF16 a 3,2 GB, con el objetivo de acelerar la inferencia de un solo usuario y reducir los requisitos de memoria sin degradar demasiado la calidad. El router, los embeddings, `lm_head`, la capa MTP y el codificador de visión se mantienen en BF16.

El modelo tiene 56.823.261.843 parámetros totales según los safetensors del repositorio (44,9 GB), aunque el nombre comercial "35B-A3B" sugiere 35 mil millones de parámetros totales y 3 mil millones activos por token; la discrepancia entre ambas cifras no se aclara en la información disponible. La relevancia actual radica en que demuestra que una cuantización agresiva a 4 bits puede mantener un rendimiento cercano a BF16 en benchmarks de razonamiento y matemáticas, con una penalización medible pero acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y codificador de visión (qwen4_moe) |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre indica 35B totales, discrepancia no aclarada |
| Parametros activos | 3B (según el nombre "A3B"); no confirmado en la model card |
| Longitud de contexto | Hasta 32K probado en la model card; máximo oficial no disponible |
| Tipos de cuantizacion | NVFP4 (expertos, atención, atención lineal, experto compartido); BF16 en router, embeddings, lm_head, capa MTP y visión; variante FP8-Attn disponible |
| Idiomas soportados | No disponible (probado en inglés y alemán) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, llm-compressor) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención lineal, un experto compartido y una capa MTP (multi-token prediction) que actúa como decodificador especulativo. El codificador de visión permite la entrada de imágenes junto con texto. Esta variante cuantizada aplica NVFP4 a los expertos, la atención, la atención lineal y el experto compartido, mientras que el router, los embeddings, `lm_head`, la capa MTP y el codificador de visión permanecen en BF16. La cuantización se realizó con las herramientas compressed-tensors y llm-compressor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card de esta cuantización no detalla el proceso de calibración ni los datos usados para determinar las escalas de cuantización. La innovación técnica destacable es la combinación de NVFP4 con decodificación especulativa MTP y una tabla de n-gramas ("engram") de 20,5 GB que puede mantenerse en memoria GPU o volcarse a disco, lo que afecta al rendimiento y a los requisitos de VRAM.

## Capacidades

- Generación de texto en inglés, alemán y código (probado en la model card); otros idiomas no verificados.
- Razonamiento multi-paso con modo "thinking" (etiquetas think), con hasta 30K tokens por respuesta en las pruebas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión en BF16.
- Razonamiento matemático (MGSM) y conocimiento general (MMLU-Pro, GPQA Diamond).
- Soporte de tool calling y function calling mediante los parsers `qwen4` de vLLM.
- Soporte de agentes y razonamiento multi-paso a través de la configuración de vLLM con `--enable-auto-tool-choice`.
- Decodificación especulativa con MTP para acelerar la generación.
- Capacidades multilingües limitadas a lo probado (inglés y alemán); no hay lista oficial de idiomas.

## Casos de uso

- Razonamiento técnico y científico en inglés: el modelo mantiene un 77,8% en GPQA Diamond en inglés, adecuado para asistencia en investigación con preguntas de nivel experto, aunque por debajo de BF16 (79,8%).
- Generación de código en producción: el soporte de tool calling y los parsers de vLLM permiten integrarlo en pipelines de CI/CD para autocompletado, revisión y generación de pruebas, con un rendimiento de 88,4 tok/s en un solo usuario en texto real.
- Atención al cliente multilingüe (inglés/alemán): con hasta 32K de contexto probado, puede gestionar conversaciones multi-turno y consultas documentales, aunque la lista completa de idiomas no está confirmada.
- Procesamiento de documentos con imagen y texto: el codificador de visión permite extraer información de capturas, formularios o gráficos combinados con instrucciones textuales.
- Despliegue en hardware de consumo: con 3,2 GB de pesos leídos por token y la opción de volcar la tabla de n-gramas a disco (21,3 GiB para los pesos), puede ejecutarse en 2× RTX 3090 con tensor parallel 2, alcanzando 240 tok/s en texto real para un usuario.
- Razonamiento matemático en alemán: obtiene un 90,0% en MGSM en alemán, útil para tutoría o resolución de problemas paso a paso en ese idioma.
- Servicio de inferencia de alta concurrencia: con 32 usuarios alcanza 546,7 tok/s totales en la configuración probada, adecuado para APIs internas con cargas medias.

## Benchmarks y rendimiento

Resultados de la model card (1.206 preguntas por modelo, thinking activado, hasta 30K tokens por respuesta):

| Benchmark | BF16 | NVFP4 (este) | NVFP4-FP8-Attn | RadixArk NVFP4 |
|---|---|---|---|---|
| GPQA Diamond, inglés (198) | 79,8 | 77,8 | 83,8 | 81,8 |
| GPQA Diamond, alemán (198) | 84,3 | 77,8 | 81,3 | 83,3 |
| MMLU-Pro (280) | 80,4 | 82,9 | 82,9 | 83,9 |
| MMLU-ProX, alemán (280) | 76,4 | 75,7 | 79,3 | 75,4 |
| MGSM, alemán (250) | 92,4 | 90,0 | 92,4 | 92,4 |
| Correctas de 1.206 | 995 | 977 | 1.012 | 1.004 |
| GPQA thinking, tokens mediana (inglés/alemán) | 695 / 828 | 941 / 1.142 | 776 / 783 | 764 / 756 |
| KLD media vs BF16 (Wikitext-2 / inglés / alemán) | – | 0,108 / 0,119 / 0,155 | 0,053 / 0,064 / 0,084 | 0,046 / 0,056 / 0,077 |
| Mismo siguiente token que BF16, inglés/alemán | – | 87,9% / 85,4% | 91,8% / 89,2% | 92,3% / 89,7% |

Rendimiento (misma máquina y flags de vLLM, texto real en inglés/alemán/código):

| Métrica | NVFP4 (este) | NVFP4-FP8-Attn | RadixArk NVFP4 |
|---|---|---|---|
| 1 usuario, texto real (tok/s) | 88,4 | 77,3 | 63,9 |
| 1 usuario, tok/s | 81,4 | 72,3 | 59,4 |
| 32 usuarios, tok/s total | 546,7 | 546,7 | 521,1 |
| Espera primer token, 1/32 usuarios | 0,26 s / 5,4 s | 0,26 s / 4,6 s | 0,27 s / 6,2 s |
| 1 usuario sin MTP (tok/s) | 58,0 | 51,8 | 41,0 |

En 2× RTX 3090 con tensor parallel 2, MTP 2, lm_head FP8 y tabla de n-gramas en CPU: 240 tok/s en texto real para un usuario, 1.495 tok/s totales con 32 usuarios y ~3.100 tok/s con 128 usuarios y MTP desactivado.

## Requisitos de hardware

- VRAM estimada: 42,6 GiB para pesos, tabla de n-gramas y drafter en GPU; 21,3 GiB si la tabla de n-gramas se vuelca a disco (7–12% más lento).
- GPU recomendadas: H100 o A100 para la configuración completa con tabla en GPU; 2× RTX 3090 funcionan con tensor parallel 2 y tabla en CPU.
- Cabe en GPU de consumo: sí, en 2× RTX 3090 (24 GB cada una) con la configuración probada; una sola RTX 4090 de 24 GB no se menciona en la model card.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (Qwen4 aún no está en una release estable de vLLM); llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: 0,26 s de espera del primer token con 1 usuario; 88,4 tok/s en texto real; 546,7 tok/s totales con 32 usuarios en la máquina de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Calidad (1.206 preguntas) | Velocidad 1 usuario |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56,8B totales (3B activos según nombre) | 32K probado | Apache-2.0 | 977/1.206 | 88,4 tok/s |
| Qwen4-35B-A3B-NVFP4-FP8-Attn | Igual | 32K probado | Apache-2.0 | 1.012/1.206 | 77,3 tok/s |
| RadixArk NVFP4 | Igual | 32K probado | No disponible | 1.004/1.206 | 63,9 tok/s |
| Qwen4-35B-A3B (BF16) | Igual | 32K probado | Apache-2.0 | 995/1.206 | No disponible |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una degradación medible: 1,5 puntos por debajo de BF16 en el total de 1.206 preguntas, concentrada en GPQA (77,8 frente a 79,8 en inglés y alemán).
- El modo thinking es más largo en esta variante (941/1.142 tokens de mediana frente a 695/828 en BF16), lo que provoca más respuestas truncadas por el límite de 30K tokens (44 de 396 frente a 28 en BF16).
- La KLD frente a BF16 es la más alta de las tres variantes (0,108/0,119/0,155), lo que indica mayor divergencia en la distribución de probabilidades.
- Solo se probó texto, hasta 32K de contexto; el rendimiento con imágenes no está verificado en la model card.
- Idiomas no confirmados oficialmente; las pruebas se limitan a inglés y alemán.
- Es una cuantización comunitaria no afiliada a Qwen; no hay garantías de soporte ni mantenimiento.
- Requiere una imagen específica de vLLM (`qwen4`) porque Qwen4 no está en una release estable; esto implica riesgo de incompatibilidades futuras.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y esta cuantización no ofrecen garantías; verificar la licencia del modelo base en su repositorio.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
- Variante FP8-Attn: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de vLLM: no disponible en la información proporcionada
- Paper o blog de Qwen4: no disponible en la información proporcionada
