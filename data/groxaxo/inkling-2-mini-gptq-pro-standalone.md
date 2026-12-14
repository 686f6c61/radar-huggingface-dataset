# groxaxo/Inkling-2-Mini-GPTQ-Pro-Standalone

## Resumen

Inkling-2-Mini-GPTQ-Pro-Standalone es un checkpoint cuantizado de forma selectiva del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario groxaxo bajo licencia Apache 2.0. Se trata de una distribución autocontenida que incluye pesos, tokenizador, procesador de imagen y el borrador DSpark original para decodificación especulativa, empaquetados en un único snapshot de 19,9 GB en formato safetensors.

La aportación principal es el uso de GPTQ-Pro, un proyecto de cuantización GPTQ selectiva desarrollado por el propio autor: solo se cuantizan a INT4 48 proyecciones de atención (las proyecciones value y output de las 24 capas físicas), mientras que el resto de tensores conservan sus bytes originales. El resultado es una reducción de memoria sin degradar el resto de la red, orientada a exprimir hardware Ampere (RTX 3090) con 129,03 tokens/s de decodificación en la configuración medida.

El modelo es multimodal (pipeline `image-text-to-text`), soporta decodificación especulativa mediante el borrador DSpark incluido y está pensado para despliegue en vLLM con un port comunitario para Ampere. Su relevancia radica en demostrar que una GPU Ampere de gama alta puede seguir ofreciendo rendimiento competitivo en inferencia multimodal con cuantización selectiva y caché KV en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con decodificación especulativa (borrador DSpark); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 227.328 tokens en prueba de capacidad con caché ampliada; límite nominal no disponible |
| Tipos de cuantizacion | INT4 simétrico con group size 64 en 48 proyecciones de atención (value y output de 24 capas); resto de tensores en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer multimodal (texto e imagen) con 24 capas físicas. La variante publicada por groxaxo no reentrena el modelo: aplica cuantización GPTQ-Pro selectiva sobre 48 proyecciones de atención (value y output en las 24 capas), empleando INT4 simétrico con group size 64, y deja intactos el resto de tensores del checkpoint original (revisión `b85c3cfa615fc413cc9af3379f491b963f3b586a`). El shard base omite las 48 matrices originales sustituidas por las proyecciones empaquetadas.

La innovación técnica destacable es la combinación de tres piezas: cuantización selectiva (solo donde compensa), decodificación especulativa con el borrador DSpark incluido en `base/mtp.safetensors`, y un runtime vLLM parcheado para Ampere con pesos empaquetados en Marlin y caché KV en FP8. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imágenes mediante procesador de imagen incluido en el snapshot; pruebas de humo superadas respondiendo "Red" a una consulta de imagen.
- Decodificación especulativa con borrador DSpark integrado, que acelera la generación en configuraciones compatibles.
- Ventana de contexto amplia: se sirvió una petición de 227.328 tokens en una única RTX 3090 con caché ampliada.
- Soporte de tool calling, function calling y uso en agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia multimodal de bajo coste en Ampere: el checkpoint permite servir cargas imagen-texto en una única RTX 3090 con 129,03 tokens/s de decodificación en la configuración medida (FP8 KV cache y Marlin), adecuado para prototipos y entornos con GPUs Ampere ya amortizadas.
- Procesamiento de documentos largos con imagen: la prueba de capacidad con 227.328 tokens indica que puede gestionar entradas muy extensas (por ejemplo, informes escaneados con texto largo asociado) en una sola GPU con caché ampliada.
- Evaluación de cuantización selectiva: el repositorio incluye `verification.json` y `standalone-verification.json`, lo que lo convierte en una referencia útil para investigadores que quieran comparar GPTQ-Pro selectivo frente a cuantización completa o GGUF NVFP4.
- Despliegue en pipelines vLLM: el script `deploy-gptqpro-fp8.sh` y el `runtime.json` permiten reproducir la configuración exacta de lanzamiento, útil para equipos que necesiten una línea base reproducible de throughput y VRAM pico.
- Benchmarking de decodificación especulativa: al incluir el borrador DSpark y comparativas con y sin especulación, sirve para medir el impacto real de la decodificación especulativa en latencia y secuencias greedy.
- Integración en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede incorporarse a productos comerciales sin restricciones de copyleft, siempre que se respeten las obligaciones de atribución.
- Investigación en cuantización híbrida: la mezcla de INT4 selectivo y pesos originales ofrece un caso de estudio para medir el impacto en calidad (HumanEval incluido en la comparativa) frente a cuantizaciones más agresivas.

## Benchmarks y rendimiento

| Metrica | Valor | Configuracion |
|---|---|---|
| Decodificacion (tokens/s) | 129,03 | RTX 3090 unica, 330 W, FP8 KV cache, Marlin empaquetado |
| Contexto servido | 227.328 tokens | RTX 3090 unica, cache ampliada (prueba de capacidad separada) |
| Prefill | 8K y 32K medidos | Ver `benchmarks/COMPARISON.md` |
| Calidad (HumanEval) | incluido en comparativa | Ver `benchmarks/COMPARISON.md` |
| Smoke test texto | "Paris" | Cargador de referencia offline, cache HF vacia |
| Smoke test imagen | "Red" | Cargador de referencia offline, cache HF vacia |

La comparativa completa (`benchmarks/COMPARISON.md`) cubre el Mini original, GPTQ-Pro empaquetado y legacy, y NVFP4 GGUF con DSpark activado y desactivado, además de una ejecución a 300 W comparando Q8 frente a FP8. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el snapshot completo ocupa 19,9 GB en disco; con cuantización selectiva INT4 en 48 proyecciones y FP8 KV cache cabe en una RTX 3090 (24 GB) según la configuración medida.
- GPU recomendadas: NVIDIA RTX 3090 (configuración de referencia); el runtime está orientado a Ampere. No hay datos para A100, H100 u otras.
- Cabe en GPU de consumo: sí, en RTX 3090 con la configuración documentada; no hay datos para GPUs con menos VRAM.
- Opciones de despliegue: vLLM con el port para Ampere de Hiutaky (rama `6e9d1cce3eadb9844d491de9b65dba24b9fec566`), script de despliegue `deploy-gptqpro-fp8.sh`, cargador de referencia offline incluido. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 129,03 tokens/s de decodificación en RTX 3090 a 330 W con FP8 KV cache y Marlin. No se reportan métricas de latencia por token ni throughput de prefill más allá de las pruebas a 8K y 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-GPTQ-Pro-Standalone | no disponible | hasta 227.328 tokens probados | 129,03 tok/s decode en RTX 3090 | Apache 2.0 | HF (groxaxo) |
| Inkling-2-Mini (original) | no disponible | no disponible | incluido en `benchmarks/COMPARISON.md` | no disponible | HF (thinkingmachines) |
| GPTQ-Pro legacy | no disponible | no disponible | incluido en `benchmarks/COMPARISON.md` | no disponible | repositorio GPTQ-Pro |
| NVFP4 GGUF + DSpark | no disponible | no disponible | incluido en `benchmarks/COMPARISON.md` | no disponible | no disponible |

Los tres comparadores son variantes del mismo modelo base o del mismo proyecto de cuantización; la información disponible no incluye modelos externos comparables con datos numéricos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la documentación; el modelo base es un LLM multimodal y debe asumirse el riesgo habitual en producción.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingüe sin verificación previa.
- La cuantización selectiva INT4 afecta a las proyecciones value y output de todas las capas; aunque el resto de pesos se conserva, el impacto en calidad debe validarse con la comparativa HumanEval incluida antes de usar en producción.
- La decodificación especulativa y la no especulativa produjeron secuencias greedy distintas en las pruebas: si se requiere reproducibilidad exacta de salidas, hay que fijar la configuración de decodificación.
- El rendimiento de 129,03 tokens/s corresponde a una configuración concreta (RTX 3090 a 330 W, FP8 KV cache, Marlin); no es extrapolable a otras GPUs ni a otros ajustes de potencia.
- El soporte de vLLM depende de un port comunitario para Ampere (rama concreta de Hiutaky), no de la versión upstream; esto implica riesgo de mantenimiento y de compatibilidad con futuras versiones.
- El snapshot requiere Linux y CUDA según el autor; no se documenta soporte para Windows ni macOS.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- Licencia Apache 2.0: uso comercial permitido con obligaciones de atribución y aviso de cambios; conviene revisar los términos del modelo base `thinkingmachines/Inkling-2-Mini` por si añade condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/groxaxo/Inkling-2-Mini-GPTQ-Pro-Standalone
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Proyecto GPTQ-Pro: https://github.com/groxaxo/GPTQ-Pro
- Port de vLLM para Ampere: https://github.com/Hiutaky/vllm/tree/6e9d1cce3eadb9844d491de9b65dba24b9fec566
- Script de despliegue: benchmarks/rtx3090-fp8-2026-11-22/deploy-gptqpro-fp8.sh (dentro del repo)
- Configuración de runtime: benchmarks/rtx3090-fp8-2026-11-22/runtime.json (dentro del repo)
- Informe de benchmark: benchmarks/rtx3090-fp8-2026-11-22/REPORT.md (dentro del repo)
- Comparativa RTX 3090: benchmarks/COMPARISON.md (dentro del repo)
- Instrucciones de runtime: RUNTIME.md (dentro del repo)
- Validación de cuantización: verification.json (dentro del repo)
- Procedencia del standalone: standalone-verification.json (dentro del repo)
