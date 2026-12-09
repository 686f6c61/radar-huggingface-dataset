# com-kotobalabs/Nex-N2.5-mini-Uncensored-W4A16-AutoRound

## Resumen

Nex-N2.5-mini-Uncensored-W4A16-AutoRound es una cuantización de 4 bits (W4A16) del modelo orcarouter/Nex-N2.5-mini-Uncensored, una variante "abliterated" (sin capa de rechazo) del Nex-N2.5-mini, que a su vez es un modelo vision-lenguaje basado en la arquitectura Qwen3.5-MoE de 35B de parámetros totales con aproximadamente 3B activos. Lo publica com-kotobalabs (Kotoba Labs Inc., operado bajo la marca Mithril) y su objetivo es hacer que estos pesos puedan cargarse en vLLM sobre GPUs de 32 GiB que no son Blackwell, un hueco que las distribuciones oficiales (BF16, FP8, NVFP4, MLX, GGUF) no cubrían.

El checkpoint usa el formato auto_gptq con pesos INT4 simétricos, tamaño de grupo 128 y activaciones en BF16, generado con Intel AutoRound 0.15.1 sobre 128 muestras del dataset pile-10k. El resultado ocupa 20,7 GB en el repositorio, frente a los 65 GiB de la versión BF16 original. La receta es idéntica a la publicada por quant-mind para el modelo stock; la única diferencia son los pesos base sin censura.

Es relevante para quienes necesitan desplegar un modelo MoE con capacidades de razonamiento y visión en hardware de gama profesional (Intel Arc Pro B70, GPUs de 32 GiB) usando vLLM o SGLang, aceptando el compromiso de una variante sin rechazo que requiere una capa de política propia. No obstante, la evaluación externa del autor documenta inestabilidad en la ejecución (fallo DEVICE_LOST en una prueba aritmética), por lo que no debe considerarse un artefacto validado para producción sin verificación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con torre visual |
| Parámetros totales | 6.031.903.856 (según safetensors del checkpoint cuantizado) |
| Parámetros activos | no disponible (el modelo base se describe como 35B-A3B) |
| Longitud de contexto | 65.536 tokens (valor usado en el comando de servicio; máximo nativo no disponible) |
| Tipos de cuantización | W4A16: pesos INT4, grupo 128, simétrico, activaciones BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato auto_gptq (INT4) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-MoE de tipo vision-lenguaje, con una torre visual y una mezcla de expertos en la que se cuantizan los 256 expertos `mlp.experts.*` y el experto compartido `mlp.shared_expert.*`, además de las proyecciones de atención (`self_attn.{q,k,v,o}_proj`) y de atención lineal (`linear_attn.*_proj`). Se mantienen en BF16 el router (`mlp.gate`), la compuerta del experto compartido, el módulo MTP, el `lm_head`, los embeddings y la torre visual. La presencia de `linear_attn` y de MTP sugiere componentes de atención híbrida y decodificación especulativa multietapa, aunque la model card no detalla su funcionamiento.

El proceso de cuantización emplea Intel AutoRound 0.15.1 con el esquema W4A16, grupo de 128, 200 iteraciones, 128 muestras de calibración con longitud de secuencia 2048 tomadas de NeelNanda/pile-10k y la opción de bajo uso de memoria GPU. La exportación se hizo a auto_gptq y el trabajo se ejecutó en Modal sobre H100. No se documentan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni el proceso de abliteration aplicado por orcarouter.

## Capacidades

- Generación de texto y conversación multi-turno.
- Modo de razonamiento: el modelo "piensa" antes de responder; requiere `--reasoning-parser qwen3` en vLLM para separar el razonamiento del contenido final.
- Capacidades de visión heredadas de la torre visual del modelo base (preservada en BF16).
- Razonamiento matemático y aritmético (aunque la prueba aritmética documentada provocó un fallo de dispositivo en la evaluación externa).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información disponible.
- Multilingüismo: no disponible.
- Comportamiento sin rechazo (abliterated/uncensored): no aplica filtros de seguridad propios.

## Casos de uso

- Despliegue en vLLM sobre GPUs de 32 GiB no Blackwell: el checkpoint está pensado para cargarse con vLLM (kernel Marlin o XPU) o SGLang en tarjetas donde las versiones BF16, FP8 y NVFP4 no caben, usando unos 19,18 GiB para los pesos.
- Inferencia en Intel Arc Pro B70: la flota murakumo lo usa como cabecera en esta tarjeta con vLLM XPU, que en el checkpoint stock midió unas 1.128 tok/s agregados frente a 137 tok/s de llama.cpp IQ4_XS.
- Investigación sobre alineación y comportamiento sin censura: permite estudiar respuestas sin rechazo en entornos controlados, siempre detrás de una capa de política propia.
- Procesamiento de documentos largos con componente visual: la ventana de 65.536 tokens y la torre visual permiten tareas de comprensión de documentos extensos, aunque la estabilidad debe validarse.
- Evaluación comparativa de cuantizaciones: sirve para medir el perfil de error de la receta AutoRound W4A16 frente al BF16 de referencia en tareas de coherencia y generación.
- Prototipado de asistentes conversacionales con razonamiento explícito: el modo think y el parser qwen3 permiten separar la traza de razonamiento de la respuesta final en aplicaciones de chat.
- Integración en pipelines con SGLang: el formato auto_gptq es compatible con SGLang, lo que facilita su uso en servidores de inferencia existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única medición documentada es una prueba de inferencia externa del 24 de septiembre de 2026: el checkpoint cargó con vLLM 0.29.0 XPU en una Intel Arc Pro B70 usando el kernel XPU WNA16 y 19,18 GiB de pesos; una respuesta de prueba de 10 tokens se completó, pero una sonda aritmética posterior provocó un `DEVICE_LOST` de Level Zero. El autor indica explícitamente que no es un resultado de rendimiento estable ni cualificado, y que el dato de 18,14 tok/s en documentos largos sobre una Radeon 680M corresponde a un GGUF Q3_K_M distinto, no a este checkpoint.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,18 GiB solo para los pesos en la configuración W4A16 medida; hay que añadir KV cache y overhead del runtime.
- GPU recomendadas: Intel Arc Pro B70 (32 GiB) con vLLM XPU, según la evaluación del autor; GPUs de 32 GiB no Blackwell en general.
- Cabe en GPU de consumo: no confirmado; 19,18 GiB de pesos exceden las tarjetas de 16 GiB y dejan poco margen en las de 24 GiB una vez añadida la caché KV para 65.536 tokens.
- Opciones de despliegue: vLLM (Marlin o XPU) y SGLang, ambos con soporte auto_gptq; el comando documentado es `vllm serve com-kotobalabs/Nex-N2.5-mini-Uncensored-W4A16-AutoRound --reasoning-parser qwen3 --max-model-len 65536 --gpu-memory-utilization 0.90`.
- Latencia y throughput: no disponibles para este checkpoint; la cifra de 1.128 tok/s agregados corresponde al checkpoint stock W4A16 en Arc Pro B70, no a esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.5-mini-Uncensored-W4A16-AutoRound (este) | 6,03B en checkpoint; base 35B-A3B | 65.536 (configurado) | W4A16 INT4, auto_gptq | Apache-2.0 | vLLM, SGLang |
| quant-mind/Nex-N2.5-mini-W4A16-AutoRound | mismo esquema | no disponible | W4A16 INT4, auto_gptq | Apache-2.0 | vLLM, SGLang |
| orcarouter/Nex-N2.5-mini-Uncensored (BF16) | 35B-A3B | no disponible | BF16 (65 GiB) | Apache-2.0 | vLLM, SGLang |
| orcarouter/Nex-N2.5-mini-Uncensored (FP8) | 35B-A3B | no disponible | FP8 (34 GiB) | Apache-2.0 | vLLM en Hopper+ |
| orcarouter/Nex-N2.5-mini-Uncensored (NVFP4) | 35B-A3B | no disponible | NVFP4 (22 GiB) | Apache-2.0 | solo Blackwell |
| orcarouter/Nex-N2.5-mini-Uncensored (GGUF) | 35B-A3B | no disponible | GGUF (IQ4_XS, Q3_K_M) | Apache-2.0 | llama.cpp |

## Limitaciones y advertencias

- Variante abliterated/uncensored: no rechaza peticiones; debe desplegarse detrás de una capa de política propia. El gateway de murakumo solo lo ejecuta tras organismos gobernados.
- Estabilidad no validada: la evaluación externa documenta un fallo `DEVICE_LOST` de Level Zero en vLLM XPU tras una sonda aritmética; no es un artefacto cualificado para producción sin pruebas propias.
- Calidad frente al BF16 no evaluada: el autor solo realizó una prueba de coherencia; el perfil de error es el que AutoRound publica para esta receta.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados; al ser un derivado sin censura, puede amplificar sesgos del modelo base.
- Idiomas soportados: no disponibles; no hay garantía de calidad multilingüe.
- Licencia: Apache-2.0 según el modelo base nex-agi/Nex-N2.5-mini, relicenciado por orcarouter; verificar las condiciones de uso comercial del modelo base.
- Compatibilidad limitada: el formato auto_gptq requiere versiones de vLLM o SGLang con soporte de kernels WNA16; el soporte XPU depende de la versión y del hardware.
- Sin datos de benchmarks: no hay métricas publicadas para comparar con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/com-kotobalabs/Nex-N2.5-mini-Uncensored-W4A16-AutoRound
- Modelo base: https://huggingface.co/orcarouter/Nex-N2.5-mini-Uncensored
- Cuantización stock de referencia: https://huggingface.co/quant-mind/Nex-N2.5-mini-W4A16-AutoRound
- Evidencia de evaluación de inferencia: https://github.com/kotoba-lang/inference/blob/main/verify/evidence/model-inference-speed-analysis-20260924.md
- Publisher: https://mithril.fund
- Soporte: https://support.mithril.fund
