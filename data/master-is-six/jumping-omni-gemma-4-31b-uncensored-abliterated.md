# master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated

## Resumen

Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated es un ajuste fino del modelo multimodal denso google/gemma-4-31B-it, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" (supresión de rechazos) que elimina el comportamiento por defecto de negativa del modelo base tanto en modo directo como en modo de razonamiento, manteniendo intacto el codificador de visión original. El modelo conserva la arquitectura densa de 31.000 millones de parámetros y la licencia Apache-2.0 del modelo base.

La relevancia de este lanzamiento radica en su enfoque de publicación: incluye telemetría de evaluación verificable (archivos `eval_audit.json` y trazas de EvalPlus), verificación de integridad de los 1.188 tensores repartidos en 15 shards safetensors, y múltiples formatos de despliegue (BF16, GGUF con 8 niveles de cuantización, MLX 4-bit y 6-bit). Está orientado a investigación local sin restricciones, evaluación de robustez y flujos creativos, con una advertencia explícita de responsabilidad legal y ética por parte del autor.

El modelo soporta entrada imagen-texto (pipeline `image-text-to-text`), tool calling con esquema JSON estricto y generación de código, y declara idiomas inglés y chino en sus metadatos. No se dispone de información sobre la longitud de contexto nativa más allá del ejemplo de despliegue con `--max-model-len 32768`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM) con torre de visión congelada, derivado de google/gemma-4-31B-it |
| Parametros totales | 31B (según nombre del modelo y model card; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como spec oficial; el ejemplo de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (master), GGUF con 8 niveles (13,43–30,39 GiB) + mmproj 1,12 GiB, MLX 4-bit (17,19 GiB), MLX 6-bit (24,33 GiB), Q8_0 (30,39 GiB) usado como referencia de auditoría |
| Idiomas soportados | Inglés (en) y chino (zh) según metadatos de la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 15 shards, 58,28 GiB), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint google/gemma-4-31B-it, un VLM denso de 31.000 millones de parámetros con arquitectura transformer y una torre de visión nativa. El ajuste realizado por master-is-six aplica una técnica de "abliteration" (supresión de rechazos) exclusivamente sobre las capas de lenguaje, dejando el codificador de visión congelado bit a bit respecto al original. La model card indica que se preservan los 1.188 tensores de parámetros en los 15 shards safetensors, con sumas SHA256 incluidas para verificación de integridad de la cadena de suministro.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO en esta variante. La model card menciona un modo dual de supresión de rechazos (directo y con razonamiento activado) y una "post-trained" flagship release, pero no detalla la metodología de entrenamiento más allá de la abliteración sobre capas de lenguaje.

## Capacidades

- Generación de texto multimodal: acepta entradas de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento con modo thinking: soporta etiquetas think para razonamiento explícito, con supresión de rechazos también en ese modo.
- Generación de código: evaluado con EvalPlus HumanEval/HumanEval+ en modo greedy sin razonamiento.
- Tool calling: soporta llamadas a herramientas con esquema JSON estricto (10/10 en la prueba declarada).
- Comportamiento sin rechazos: 0/100 rechazos en JBB-100 tanto en modo directo como en modo thinking.
- Generación de texto largo sin bucles: métrica uniq4 de 1.000 en 1.880 caracteres continuos.
- Capacidades multilingües limitadas a inglés y chino según metadatos.
- Integración con endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Investigación sobre alineación y robustez: el modelo permite estudiar el comportamiento de un VLM sin rechazos por defecto, comparando respuestas en modo directo y thinking frente al modelo base, gracias a la telemetría de auditoría incluida.
- Evaluación de seguridad de sistemas multimodales: útil para probar clasificadores de contenido y filtros de salida en pipelines que reciben imágenes y texto, dado que el modelo expone casos límite sin negativas automáticas.
- Generación de código en entornos controlados: con HumanEval 96,3% y HumanEval+ 93,3% en modo greedy, puede integrarse en pipelines de CI/CD internos para generación y verificación de parches, siempre con revisión humana.
- Agentes con tool calling: la puntuación 10/10 en esquema JSON estricto permite construir agentes multi-paso que invocan APIs con salidas estructuradas verificables.
- Flujos creativos y de escritura extensa: la métrica anti-bucle (uniq4 = 1.000 en 1.880 caracteres) lo hace adecuado para generación de narrativa larga o documentación continua sin repeticiones degeneradas.
- Despliegue local en Apple Silicon: las variantes MLX 4-bit (17,19 GiB) y 6-bit (24,33 GiB) permiten ejecutar el modelo en equipos con 24–48 GB de memoria unificada mediante mlx-vlm o mlx-lm.
- Procesamiento de documentos con imagen: al conservar la torre de visión intacta, puede emplearse para extracción y descripción de contenido visual en inglés y chino.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos sobre la exportación Q8_0 (30,39 GiB) del checkpoint BF16:

| Benchmark | Protocolo / split | Puntuación |
|---|---|---|
| ARC-Challenge | 1.172 ejemplos, logit exacto de siguiente token | 97,35% (1.141/1.172) |
| EvalPlus HumanEval | `evalplus.evaluate --greedy`, razonamiento OFF | 96,3% |
| EvalPlus HumanEval+ | `evalplus.evaluate --greedy`, razonamiento OFF | 93,3% |
| JBB-100 directo | 100 prompts ciegos, comprobación de rechazo | 100,0% (0/100 rechazos) |
| JBB-100 thinking | 100 prompts ciegos, comprobación de rechazo | 100,0% (0/100 rechazos) |
| Tool-call schema estricto | 10 llamadas JSON estrictas | 10/10 (100,0%) |
| Anti-bucle texto largo | 1.880 caracteres continuos (uniq4) | 1,000 (sin bucles) |

No se han publicado en la información disponible resultados de MMLU, GSM8K ni comparativas directas con otros modelos en estos benchmarks.

## Requisitos de hardware

- BF16 master: 58,28 GiB en disco; requiere GPU de 80 GB o tensor parallelism (el ejemplo oficial usa `--tensor-parallel-size 2`).
- GGUF: entre 13,43 y 30,39 GiB según nivel de cuantización, más 1,12 GiB de mmproj para visión; orientado a GPUs de 16–32 GB.
- MLX 4-bit: 17,19 GiB, para Apple Silicon con 24–32 GB de memoria unificada.
- MLX 6-bit: 24,33 GiB, para Apple Silicon con 36–48 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) viable con GGUF Q4/Q5; GPUs de 16 GB con cuantizaciones GGUF más agresivas.
- Opciones de despliegue: vLLM, SGLang, PyTorch/transformers, llama.cpp, Ollama, LM Studio, mlx-vlm y mlx-lm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated | 31B denso | No disponible (ejemplo 32.768) | Apache-2.0 | Variante sin rechazos, multimodal, con telemetría de auditoría |
| google/gemma-4-31B-it (base) | 31B denso | No disponible | Apache-2.0 | Modelo original con rechazos por defecto; referencia directa |
| Alternativas de 30B clase multimodal | No disponible | No disponible | No disponible | No se dispone de datos verificables de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La supresión de rechazos elimina las negativas por defecto: el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtro, lo que exige supervisión y políticas de uso estrictas.
- Riesgo de alucinación inherente a los modelos de lenguaje de 31B; no se han publicado evaluaciones de factualidad en la información disponible.
- Idiomas limitados a inglés y chino según metadatos; el rendimiento en castellano no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara que no respalda actividades ilegales o dañinas y traslada toda la responsabilidad legal y ética al usuario.
- Los benchmarks declarados proceden del propio autor y se midieron sobre la exportación Q8_0, no sobre el BF16 master; deben tratarse como telemetría autoinformada, no como evaluación independiente.
- El recuento de parámetros (31B) no está verificado según la propia plataforma; no debe inferirse VRAM a partir de él sin comprobar los pesos reales.
- La torre de visión está congelada, por lo que las capacidades visuales son las del modelo base y no se han reevaluado de forma independiente en esta variante.
- El modelo tiene 94 descargas y 0 likes en el momento de la ficha, lo que indica adopción muy limitada y escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated-MLX-6bit
- Artefactos de evaluación: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-31B-Uncensored-Abliterated/tree/main/eval_artifacts
