# esatapedico/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4-GGUF

## Resumen

Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4-GGUF es una familia de seis ficheros GGUF derivados del modelo Qwen3.8-27B-Cold-Fusion-GAIN-V1.1 de DavidAU, un ajuste fino "Cold Fusion" (GAIN + Unsloth) sobre Qwen3.8-27B. El autor de esta conversión es esatapedico, que parte de la cuantización NVFP4 intermedia publicada por windowsxp811203. El modelo subyacente es un transformer denso híbrido de 27.320.698.304 parámetros que combina capas Gated DeltaNet con Gated Attention cada cuarta capa, ventana de contexto nativa de 262.144 tokens, cabeza MTP (multi-token prediction) embebida para decodificación especulativa y torre de visión nativa.

La relevancia de esta publicación no está en el modelo en sí, sino en la ingeniería de cuantización: los seis ficheros comparten un backbone de 448 tensores en NVFP4 nativo byte-idéntico (verificado con SHA-256 por tensor) y se diferencian únicamente en la precisión de lm_head, token_embd y la cabeza MTP. Esto permite elegir un compromiso entre VRAM y calidad sin tocar el núcleo de pesos. Los tamaños van de 14,86 GB (VERY-LOW) a 19,69 GB (VERY-HIGH), lo que hace el modelo desplegable en configuraciones consumer de doble GPU de 16 GB.

El público objetivo son desarrolladores que quieran ejecutar un modelo de 27B con contexto largo, visión y decodificación especulativa integrada en llama.cpp sobre hardware Blackwell (sm_120), sin necesidad de un drafter separado. La licencia Apache 2.0 facilita el uso comercial, aunque conviene revisar la cadena de dependencias upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: Gated DeltaNet + Gated Attention cada cuarta capa, con torre de visión y cabeza MTP |
| Parametros totales | 27.320.698.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (contexto nativo) |
| Tipos de cuantizacion | Backbone NVFP4 nativo (group size 16, escalas fp8-e4m3); cabezas en Q2_K, IQ4_XS, Q5_0, Q6_K, Q8_0 y BF16 según tier |
| Idiomas soportados | Inglés y multilingüe (sin listado cerrado en la información disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (seis ficheros); el checkpoint fuente es NVFP4A16 en compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B con una arquitectura híbrida: intercala capas de atención lineal Gated DeltaNet con capas de Gated Attention completa cada cuatro capas. Esta combinación busca reducir el coste computacional y de memoria del contexto largo manteniendo la capacidad de atención global. Incorpora además una cabeza MTP (multi-token prediction) que actúa como drafter interno para decodificación especulativa, y una torre de visión nativa que el ajuste Cold Fusion dejó intacta (los 334 tensores del proyector son byte-idénticos a los del modelo base, según la model card).

El ajuste "Cold Fusion" de DavidAU combina GAIN y Unsloth sobre Qwen3.8-27B; la model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cadena de cuantización sí está documentada: windowsxp811203 cuantizó todas las capas Linear a NVFP4 verdadero manteniendo en BF16 la torre de visión, la ruta DeltaNet, lm_head, embeddings y la cabeza MTP; esatapedico convirtió ese checkpoint a GGUF con `convert_hf_to_gguf.py --outtype auto`, generó mapas de override por tensor y reconstruyó cada tier con `llama-quantize --tensor-type-file`, normalizando el backbone a un bloque uniforme de 448 tensores NVFP4 y dejando los 256 tensores NVFP4 originales intactos (verificado con SHA-256). La innovación destacable es la decodificación especulativa MTP integrada en cada fichero (`--spec-type draft-mtp`), sin drafter externo.

## Capacidades

- Generación de texto conversacional y de propósito general en inglés y multilingüe.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base Qwen3.8 soporta modo thinking con etiquetas think).
- Comprensión de imágenes mediante la torre de visión nativa, emparejando cualquier tier con el `mmproj-BF16.gguf` de DavidAU mediante `--mmproj`.
- Decodificación especulativa con la cabeza MTP embebida, que acelera la generación sin drafter separado.
- Procesamiento de contexto largo gracias a los 262.144 tokens nativos, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidad de ajuste fino posterior y de integración en pipelines llama.cpp.
- No se documenta en la información disponible soporte explícito de tool calling o function calling, ni de audio.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener conversaciones multi-turno con historial extenso o ingerir documentos completos sin truncar, usando el tier MID-HIGH para equilibrar precisión y VRAM.
- Análisis de documentos con imágenes: combinando cualquier tier con el proyector de visión `mmproj-BF16.gguf`, se pueden procesar capturas, diagramas o páginas escaneadas junto a texto en un mismo prompt.
- Inferencia local en estación de trabajo con doble GPU consumer: los tiers LOW y VERY-LOW (15,53 GB y 14,86 GB) caben en configuraciones de dos GPU de 16 GB con tensor split, como la RTX 5070 Ti + RTX 5060 Ti que el autor usa para sus pruebas.
- Generación asistida de código y texto técnico: el modelo base Qwen3.8 tiene buen desempeño en código; el tier HIGH o VERY-HIGH, con lm_head en BF16, preserva mejor la fidelidad de la distribución de salida para tareas sensibles a la precisión.
- Despliegue en servidor con llama.cpp: el formato GGUF y la decodificación MTP integrada permiten servir el modelo con `llama-server` y `--spec-type draft-mtp`, obteniendo aceleración de decode sin infraestructura adicional.
- Investigación en cuantización: la familia de seis tiers con backbone byte-idéntico y cabezas de precisión variable es un banco de pruebas controlado para estudiar el impacto de la precisión de lm_head y embeddings en perplejidad y velocidad.
- Prototipado de aplicaciones multimodales en local: al no requerir servicios en la nube, encaja en escenarios con requisitos de privacidad donde los datos no pueden salir de la máquina.

## Benchmarks y rendimiento

La model card incluye observaciones de sanidad del autor (ejecuciones únicas, RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB, tensor split, llama-bench pp512/tg128). No son benchmarks formales y no hay datos de MMLU, HumanEval ni GSM8K.

| Tier | Perplejidad (source-diverse.txt) | pp512 tok/s | tg128 tok/s |
|---|---|---|---|
| VERY-LOW | 4,73 | 1844 | 32,2 |
| LOW | 4,65 | 1840 | 31,5 |
| MEDIUM | 4,65 | 1863 | 30,7 |
| MID-HIGH | 4,61 | 1830 | 30,5 |
| HIGH | 4,65 | 1856 | 28,2 |
| VERY-HIGH | 4,65 | 1864 | 28,2 |

La perplejidad se mantiene plana dentro de un ~2,6 % en toda la escalera, lo que indica que la cuantización apenas cuesta calidad incluso en el tier más pequeño. La velocidad de decodificación sigue la precisión de las cabezas: VERY-LOW es el más rápido en generación (32,2 tok/s) y VERY-HIGH el más lento (28,2 tok/s). El prefill es prácticamente constante (~1830-1864 tok/s).

## Requisitos de hardware

- VRAM estimada: entre 14,86 GB (VERY-LOW) y 19,69 GB (VERY-HIGH) solo para los pesos; hay que sumar el contexto KV y el proyector de visión si se usa.
- GPU recomendadas: el autor valida en RTX 5070 Ti (16 GB) + RTX 5060 Ti (16 GB) con tensor split. Para un solo tier MID-HIGH o superior conviene una GPU de 24 GB o más (RTX 4090, RTX 5090, A100, H100).
- Cabe en consumer GPU: sí, los tiers LOW y VERY-LOW en configuraciones de doble GPU de 16 GB; los tiers HIGH y VERY-HIGH requieren 20 GB o más de VRAM agregada.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-bench`), con `--spec-type draft-mtp` para activar la decodificación especulativa y `--mmproj` para visión. No se documenta soporte en vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: según las mediciones del autor, prefill de ~1830-1864 tok/s y decode de 28,2-32,2 tok/s en la configuración de doble GPU mencionada. Son cifras orientativas de una sola ejecución, no un benchmark reproducible.
- Nota de compatibilidad: el backbone NVFP4 nativo está pensado para Blackwell sm_120; en arquitecturas anteriores el soporte de NVFP4 en llama.cpp puede ser limitado o inexistente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4-GGUF (este) | 27,3B denso | 262.144 | Apache 2.0 | GGUF, 6 tiers, 14,86-19,69 GB | Backbone NVFP4, MTP integrado, visión |
| Qwen3.8-27B-Cold-Fusion-GAIN-V1.1 (DavidAU, original) | 27,3B denso | 262.144 | Apache 2.0 | Pesos completos en BF16 | Modelo fuente del ajuste Cold Fusion |
| windowsxp811203/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4 | 27,3B denso | 262.144 | Apache 2.0 | compressed-tensors NVFP4A16 | Checkpoint intermedio del que parte esta conversión |
| Qwen3.8-27B base | 27B denso | 262.144 | Apache 2.0 | Pesos completos | Modelo original sin ajuste Cold Fusion |

No se dispone en la información proporcionada de comparativas con modelos de otros linajes (Llama, Mistral, Gemma) en la misma categoría de tamaño y contexto.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del ajuste Cold Fusion; al ser un fine-tune de Qwen3.8, hereda los sesgos del modelo base y de los datos de ajuste, no detallados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación específica de factualidad en la información disponible.
- El soporte multilingüe está declarado de forma genérica ("multilingual") sin listado de idiomas ni evaluación por idioma; el castellano no está confirmado explícitamente.
- La licencia Apache 2.0 se aplica a esta conversión, pero conviene verificar la cadena upstream (DavidAU, windowsxp811203) por si alguno de los eslabones añade restricciones adicionales.
- El backbone NVFP4 nativo depende de hardware Blackwell (sm_120); en GPUs anteriores el rendimiento o la compatibilidad pueden degradarse o fallar.
- Las cifras de rendimiento son de una sola ejecución en una configuración concreta de doble GPU; no deben tomarse como benchmark reproducible ni extrapolarse a otros sistemas.
- El repo ocupa 201,9 GB en total por contener los seis ficheros; la descarga selectiva de un solo tier es imprescindible en la práctica.
- La cabeza MTP requiere `--spec-type draft-mtp` en llama.cpp; sin esa opción se pierde la aceleración especulativa.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/esatapedico/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4-GGUF
- Modelo base de la conversión: https://huggingface.co/windowsxp811203/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NVFP4
- Modelo original de DavidAU: https://huggingface.co/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1
- GGUF de DavidAU con proyector de visión: https://huggingface.co/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-GGUF
- Sitio del autor de la conversión: https://www.esatapedico.com
