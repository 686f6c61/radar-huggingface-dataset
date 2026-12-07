# geudrik/Qwen4-35B-A3B-EXL3-3.00bpw-fp8dense-k3ple

## Resumen

Qwen4-35B-A3B-EXL3-3.00bpw-fp8dense-k3ple es una cuantizacion hibrida del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario geudrik. El objetivo es servir el modelo completo, incluyendo vision y decodificacion especulativa, en una unica GPU de 24 GiB de VRAM mediante el plugin `vllm-exl3-moe` para vLLM. La nomenclatura "35B-A3B" del modelo base indica una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, aunque el safetensors real de este checkpoint declara 9.646.975.600 parametros, dato que no coincide con la etiqueta del nombre.

La estrategia de cuantizacion es selectiva: los expertos enrutados del MoE se comprimen a 3,00 bits por peso con trellis EXL3 de ExLlamaV3, mientras que las proyecciones densas, los expertos compartidos y el `lm_head` se mantienen en FP8 por fila (`float8_e4m3fn` con escalas FP32), y los embeddings de tokens y el codificador visual permanecen en BF16 exacto. La tabla de Per-Layer N-gram Embedding (PLE) de 38,15 GiB se comprime 5,12 veces a 7,45 GiB mediante un trellis EXL3 con K=3. El resultado ocupa 23,73 GiB en disco frente a los 113,65 GB del modelo BF16 original.

Es relevante ahora porque demuestra que un modelo multimodal con atencion hibrida y decodificacion especulativa MTP puede desplegarse en tarjetas consumer de gama alta o en GPUs de estacion de trabajo de 24 GiB, con un rendimiento medido de 290 tok/s a concurrencia 1 y 1.308,8 tok/s agregados a concurrencia 8 en una RTX PRO 6000 Blackwell. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas de atencion lineal (Gated DeltaNet) y atencion completa, mas codificador visual y modulo MTP |
| Parametros totales | 9.646.975.600 (segun safetensors); la etiqueta del nombre indica 35B-A3B en el modelo base |
| Parametros activos | Aproximadamente 3B por token segun la nomenclatura A3B del modelo base; no disponible el desglose exacto de este checkpoint |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Expertos MoE en EXL3 3,00 bpw; densos, expertos compartidos y `lm_head` en FP8 `float8_e4m3fn` por fila con escalas FP32; PLE en trellis EXL3 K=3 (3,125 bpw efectivos); embeddings y vision en BF16; MTP con expertos EXL3 4,0 bpw y atencion FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards `model-00001-of-00003` a `model-00003-of-00003` mas `model-vision-mtp.safetensors` y `ngram_embedding.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con mezcladores densos y una combinacion de atencion lineal basada en Gated DeltaNet (con parametros de decaimiento `A_log` que se preservan en BF16 exacto) y capas de atencion completa. Incluye expertos compartidos ademas de los expertos enrutados, un codificador visual para entrada image-text-to-text y un modulo de Multi-Token Prediction (MTP) que habilita decodificacion especulativa. La tabla PLE (Per-Layer N-gram Embedding) es una innovacion del modelo base que aporta informacion n-grama por capa.

El proceso de cuantizacion de este checkpoint no reentrena el modelo: convierte los pesos del modelo base (commit `849378c8db0d4537b7c6731738147378729d8920`) mediante la receta `recipe_3.00bpw_fp8dense.yaml`. Los expertos enrutados se transforman con ExLlamaV3 v1.7.0 (commit `1a572759cac402190a9a2b4e0d2cd0bed08c0896`) a trellis de 3,00 bpw. Los densos se empaquetan en un solo paso desde BF16 pristino a FP8 por fila para evitar doble cuantizacion. La calibracion de la tabla PLE y del enrutamiento MoE usa un pack de 5 millones de tokens con proporcion 80/20 orientada a SWE, comparado con una linea base de 1 millon de tokens. El bitrate efectivo del tronco de lenguaje queda en aproximadamente 3,62 bpw. No se dispone de informacion sobre el dataset de preentrenamiento original, el numero de tokens vistos ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: el checkpoint preserva el codificador visual completo en BF16, por lo que funciona en modo image-text-to-text sin necesidad de la bandera `--language-model-only`.
- Respuesta a preguntas visuales (VQA): el autor confirma que el VQA multimodal funciona de serie en vLLM.
- Razonamiento multi-paso y agentes: hereda las capacidades del modelo base Qwen4, aunque la cuantizacion a 3 bits en expertos puede degradar tareas de razonamiento largo.
- Generacion de codigo: el pack de calibracion esta orientado a SWE (80/20), lo que sugiere un enfasis en tareas de ingenieria de software.
- Decodificacion especulativa MTP: soporta `MTP k=1` con una tasa de aceptacion de borradores del 78,6 % medida en produccion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; depende del modelo base.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en GPU de 24 GiB: con PLE en RAM de host por UVA, el modelo carga 15,99 GiB de pesos en VRAM y deja 60,03 GiB libres para cache KV en una GPU de 95 GiB, o suficiente margen en una tarjeta de 24 GiB para servir VQA y texto en produccion con una sola GPU consumer o de estacion de trabajo.
- Asistente de codigo en produccion: el pack de calibracion SWE y el rendimiento de 294,9 tok/s en tareas de codigo a concurrencia 1 lo hacen adecuado para autocompletado y generacion en IDE o pipelines de CI/CD, siempre que se valide la calidad frente al modelo BF16.
- Servicio de atencion al cliente con contexto visual: la preservacion del codificador visual permite procesar capturas, documentos escaneados o imagenes de producto en conversaciones multi-turno, con la ventana de contexto del modelo base (no disponible en esta ficha).
- Inferencia de alto throughput en lote: 1.308,8 tok/s agregados a concurrencia 8 con MTP k=1 permiten servir cargas batch de clasificacion, resumen o extraccion sobre documentos e imagenes.
- Prototipado e investigacion en una sola GPU: investigadores sin acceso a clusters pueden evaluar un MoE multimodal de gran tamano en una RTX 4090 o RTX PRO 6000, con 23,73 GiB en disco y carga en VRAM de 16 a 24 GiB segun el modo de PLE.
- Evaluacion de tecnicas de cuantizacion hibrida: sirve como referencia reproducible para estudiar el impacto de EXL3 a 3 bpw en expertos frente a FP8 en densos, con metricas KL top-20 frente al oraculo BF16 en el mismo motor vLLM.
- Despliegue con decodificacion especulativa: el modulo MTP incluido permite activar `MTP k=1` para reducir latencia en generacion interactiva sin cambiar de checkpoint.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad frente al modelo BF16 en el mismo motor vLLM sobre 67.546 posiciones de token, usando KL top-20 como cota inferior y tasa de flip top-1:

| Metrica | Valor |
|---|---|
| Posiciones evaluadas | 67.546 |
| KL top-20 media (cota inferior) | 0,29439 |
| KL top-20 mediana (cota inferior) | 0,03237 |
| Tasa de flip top-1 | 15,384 % |
| Pruebas funcionales multimodales | 7 / 7 superadas en ambos modos |
| Throughput a C=1 | 290,0 tok/s (294,9 tok/s en codigo) |
| Throughput agregado a C=8 | 1.308,8 tok/s |
| Aceptacion de borradores MTP k=1 | 78,6 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en modo multimodal sin MTP con PLE en host: 15,99 GiB de pesos en GPU mas 7,45 GiB en RAM de host; 60,03 GiB libres para cache KV en una GPU de 95 GiB con `gpu_memory_utilization=0.85`.
- VRAM en modo multimodal con MTP k=1: 16,57 GiB en GPU mas 7,45 GiB en host; 59,22 GiB libres para cache KV en la misma configuracion.
- VRAM con PLE residente en GPU (`cpu_offload: false`): aproximadamente 23,4 a 24,0 GiB en GPU, sin uso de host; requiere tarjeta de 32 GiB o mas.
- GPU validadas: RTX PRO 6000 Blackwell (SM120, 95 GiB), unica configuracion medida por el autor. El objetivo declarado es una GPU unica de 24 GiB o superior.
- GPU consumer: cabe en tarjetas de 24 GiB (RTX 4090, RTX 3090) en modo PLE en host; en tarjetas de 32 GiB o mas (RTX 5090) puede residir PLE en GPU. No se confirma compatibilidad con arquitecturas anteriores a Blackwell para el plugin `vllm-exl3-moe`.
- Despliegue: exclusivamente vLLM con el plugin `vllm-exl3-moe` v0.2.0 (Apache-2.0). No se mencionan soporte para llama.cpp, Ollama ni TGI.
- Almacenamiento: 23,73 GiB de pesos en disco (23,77 GiB con tokenizer, indice y config).
- Latencia y throughput: 290,0 tok/s a C=1 y 1.308,8 tok/s agregados a C=8 medidos en RTX PRO 6000 Blackwell con MTP k=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.00bpw-fp8dense-k3ple | 9,65B declarados en safetensors (etiqueta 35B-A3B) | No disponible | EXL3 3 bpw + FP8 + BF16 hibrido | Apache-2.0 | vLLM con plugin exl3-moe |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B totales, ~3B activos | No disponible | BF16 | Apache-2.0 | vLLM estandar, requiere 113,65 GB en disco |
| Alternativas de 3 bits para MoE multimodal del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks estandar de otras alternativas cuantizadas del mismo modelo base en la informacion proporcionada, por lo que la comparativa de rendimiento frente a terceros queda como no disponible.

## Limitaciones y advertencias

- Degradacion medible frente al BF16: tasa de flip top-1 del 15,384 % y KL top-20 media de 0,29439 sobre 67.546 posiciones. Aunque la mediana es baja (0,03237), la cola de posiciones con mayor divergencia puede afectar a tareas sensibles a la precision.
- Cuantizacion de expertos a 3 bits: puede degradar razonamiento complejo, matematicas y generacion de codigo en casos limite; el autor no publica evaluaciones de calidad downstream (HumanEval, GSM8K) para cuantificar el impacto.
- Dependencia de un plugin de terceros: requiere `vllm-exl3-moe` v0.2.0 y versiones concretas de ExLlamaV3 (v1.7.0) y del modelo base (commit especifico); cambios de version pueden romper la carga.
- Validacion limitada a una sola GPU: las metricas de rendimiento y VRAM se midieron unicamente en RTX PRO 6000 Blackwell (SM120); el comportamiento en otras arquitecturas no esta documentado.
- PLE en host por defecto: el modo por defecto usa 7,45 GiB de RAM de host con UVA; si el host no tiene memoria fijada suficiente o el ancho de banda PCIe es limitado, el rendimiento puede caer.
- Idiomas soportados no documentados: no se puede confirmar la cobertura multilingue de este checkpoint.
- Longitud de contexto no disponible: no se especifica en la informacion proporcionada, lo que impide planificar cargas con contexto largo.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion; no se han publicado evaluaciones de factualidad.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen4.
- Uso comercial: la licencia Apache-2.0 del modelo base se mantiene, pero conviene verificar los terminos del plugin `vllm-exl3-moe` y de ExLlamaV3 antes de desplegar en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geudrik/Qwen4-35B-A3B-EXL3-3.00bpw-fp8dense-k3ple
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de cuantizacion: `recipe_3.00bpw_fp8dense.yaml` (incluida en el repositorio del modelo)
- ExLlamaV3 (v1.7.0, commit `1a572759cac402190a9a2b4e0d2cd0bed08c0896`): repositorio referenciado en la model card, URL no disponible en la informacion proporcionada
- Plugin `vllm-exl3-moe` v0.2.0 (Apache-2.0): referenciado en la model card, URL no disponible en la informacion proporcionada
- vLLM: no se proporciona enlace directo en la informacion disponible
