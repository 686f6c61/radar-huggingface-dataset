# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-GGUF es una distribución en formato GGUF de un merge de adaptadores LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El modelo lo publica Cold-Serve Labs, un laboratorio independiente de pesos abiertos, que combina su propio adaptador Ungarbled (v1) con el German-Fix-LoRA de Max77788990 mediante concatenación de bloques de bajo rango en CPU, fusionando el resultado directamente sobre las cuantizaciones de unsloth para eliminar la sobrecarga de `--lora` en tiempo de ejecución.

El problema que aborda es concreto: el modelo base presenta una tasa elevada de fugas multilingües (aparición de caracteres chinos o palabras en inglés dentro de respuestas en alemán, francés o japonés). Según la model card, el merge reduce esa fuga del 64,0 % al 9,1 % en modo Thinking-HIGH y del 60,8 % al 15,2 % en Thinking-OFF, sin regresiones estadísticamente significativas en HumanEval, GSM8K ni IFEval.

La relevancia actual reside en que ofrece una corrección lingüística europea y japonesa empaquetada en GGUF listo para llama.cpp, con verificación SHA-256 de los tensores no modificados y cuantizaciones que caben en GPUs de consumo alto. El repo declara 56.376.690.560 parámetros totales según safetensors, aunque el nombre comercial indica 35B totales con 3B activos, dato que conviene tratar con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (Gated DeltaNet + atención completa), hyper-connections, módulo indexer, proyecciones PLE y cabeza MTP para decodificación especulativa |
| Parámetros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B totales / 3B activos, no confirmado en la información disponible |
| Parámetros activos | 3B (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-Q4_K_XL, UD-Q6_K, Q8_0 (este repo); Q2_K_XL, IQ3_XXS, IQ3_S en el repo GSQ-RCO |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con shard 2 para tablas PLE n-gram y archivo mmproj) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, puertas de enrutamiento (router gates), mecanismo de atención híbrido que combina Gated DeltaNet (con proyecciones `attn_qkv_gate`, `ssm_out`, `ssm_beta_alpha`) y atención completa, hyper-connections, un indexer y proyecciones PLE (probablemente embeddings posicionales aprendidos o de otro tipo, no detallado). Incluye una cabeza MTP (`blk.40`) para decodificación especulativa y una tabla PLE n-gram de 20,5B en el shard 2, mapeada desde CPU.

El entrenamiento del modelo base no se detalla en la información proporcionada. Lo que sí se documenta es el proceso de merge: se combinan el adaptador Ungarbled v1 de Cold-Serve Labs (1,0×) y el German-Fix-LoRA de Max77788990 (1,0×) mediante concatenación de bloques de bajo rango en CPU con error de truncamiento de rango de 0,000000. El resultado se fusiona en streaming sobre las cuantizaciones de unsloth: 251 tensores adaptados (311 módulos PEFT, incluidas proyecciones de cuerpo no experto y `shared_expert`) se fusionan en F16, y `output.weight` (lm_head) en F32 para retención exacta del delta. Los 660 tensores no tocados del shard 1 (expertos MoE enrutados, puertas, `token_embd`, hyper-connections, indexer, proyecciones PLE y cabeza MTP) y el shard 2 quedan bit-idénticos por SHA-256 al upstream.

## Capacidades

- Generación de texto conversacional y multilingüe en alemán, francés, japonés, polaco, neerlandés, inglés y chino.
- Razonamiento en modo Thinking-HIGH y Thinking-OFF (según la model card), con etiquetas think para el modo de razonamiento.
- Generación de código, verificada en HumanEval con 164/164 en la evaluación del autor.
- Razonamiento matemático, evaluado en GSM8K con un 94,0 % exacto (n=100) en empate con la referencia.
- Seguimiento de instrucciones, evaluado en IFEval (n=200) sin regresión significativa.
- Renderizado creativo de HTML y Three.js, según las pruebas del autor.
- Decodificación especulativa mediante la cabeza MTP embebida (`blk.40`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: el repo incluye un archivo `mmproj`, lo que sugiere soporte multimodal, aunque no se detalla en la información disponible.
- Corrección de fugas multilingües: reducción de caracteres chinos o coreanos cruzados a 0,0 % en Thinking-HIGH y 0/125 en Thinking-OFF.

## Casos de uso

- Atención al cliente en alemán, francés o neerlandés: el ajuste Ungarbled reduce la aparición de caracteres chinos y palabras en inglés en respuestas nativas, lo que mejora la coherencia lingüística en conversaciones multi-turno. Requiere fijar `presence_penalty=0.0` para evitar que el preset por defecto de Qwen4 (1,5) empuje la probabilidad hacia términos en inglés.
- Generación de documentación técnica en japonés: el modelo mantiene kanji y gramática nativa sin fugas de simplificado, adecuado para manuales y guías de producto dirigidos al mercado japonés.
- Traducción y localización asistida entre los siete idiomas declarados: útil en pipelines de localización donde se necesita consistencia terminológica y ausencia de mezcla de scripts.
- Generación de código en producción: HumanEval 164/164 en la evaluación del autor y compatibilidad con llama.cpp permiten integrarlo en entornos de revisión de código o generación de tests, aunque la ausencia de datos sobre tool calling limita la integración con CI/CD vía function calling.
- Razonamiento matemático en entornos educativos: GSM8K al 94,0 % (n=100) lo sitúa como candidato para tutores automáticos de problemas aritméticos, con la cautela de que la muestra es pequeña.
- Despliegue en GPUs de consumo alto: la cuantización UD-Q4_K_XL (36,49 GiB totales, con shard 2 mapeado desde CPU) permite ejecución en estaciones con 24-48 GB de VRAM combinada, útil para prototipado local sin depender de la nube.
- Prototipado de agentes conversacionales multilingües: el soporte de decodificación especulativa MTP acelera la inferencia en llama.cpp para aplicaciones interactivas, aunque la ausencia de datos sobre function calling obliga a implementar el enrutamiento de herramientas en la capa de aplicación.

## Benchmarks y rendimiento

| Benchmark | Ungarbled-v2 | Referencia (base) | Notas |
|---|---|---|---|
| Fuga multilingüe Thinking-HIGH | 9,1 % | 64,0 % | Excluye abreviaturas latinas benignas (`ca.`, `vs.`, `etc.`) |
| Fuga multilingüe Thinking-OFF | 15,2 % | 60,8 % | 0/125 fugas de script cruzado |
| Fuga de chino/coreano cruzada (Thinking-HIGH) | 0,0 % | no disponible | — |
| HumanEval | 164/164 | 164/164 | Sin regresión |
| GSM8K (n=100, exacto) | 94,0 % | 94,0 % | Empate exacto |
| IFEval (n=200) | sin regresión significativa | — | No se aportan cifras absolutas |
| Renderizado HTML/Three.js | sin regresión | — | Prueba cualitativa |

No se han publicado resultados de MMLU, MMLU-Pro, GPQA ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: UD-Q4_K_XL requiere ~25,76 GiB en shard 1 más 10,73 GiB de shard 2 mapeado desde CPU (36,49 GiB totales); UD-Q6_K, ~29,80 GiB + 20,27 GiB (50,07 GiB); Q8_0, ~38,23 GiB + 20,27 GiB (58,49 GiB). Las variantes Q2_K_XL, IQ3_XXS e IQ3_S del repo GSQ-RCO están pensadas para GPUs de 16-24 GB.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y UD-Q6_K; RTX 4090 (24 GB) o RTX 3090 para UD-Q4_K_XL con shard 2 en CPU; GPUs de 16-24 GB con las cuantizaciones dinámicas del repo GSQ-RCO.
- Cabe en GPU de consumo: sí, UD-Q4_K_XL en RTX 4090/3090 con el shard PLE en RAM del sistema; las variantes IQ3 y Q2 en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), LM Studio, Ollama, clientes compatibles con la API de OpenAI. La model card menciona `--lora` y `presence_penalty`, propios de llama.cpp y clientes OpenAI. No se menciona vLLM ni TGI para esta distribución GGUF; para vLLM existe el repo LoRA ligero (`153,25 MiB`).
- Latencia y throughput: no disponible. La cabeza MTP permite decodificación especulativa, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v2-GGUF (este) | 56,38B totales (safetensors); 3B activos según nombre | no disponible | Apache-2.0 | GGUF | Merge con corrección multilingüe europea/japonesa |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales | no disponible | Apache-2.0 | safetensors | Modelo original sin corrección de fugas |
| unsloth/Qwen4-35B-A3B-GGUF | 56,38B totales | no disponible | Apache-2.0 | GGUF | Cuantizaciones upstream sin adaptadores |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA (v1) | adaptador sobre base | no disponible | Apache-2.0 | LoRA/PEFT | Solo corrección Ungarbled v1, sin German-Fix |
| Max77788990/Qwen4-35B-A3B-German-Fix-LoRA | adaptador sobre base | no disponible | Apache-2.0 | LoRA/PEFT | Corrección específica de alemán |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen4, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks aportados (HumanEval, GSM8K, IFEval) no miden factualidad.
- Limitaciones de contexto: la longitud de contexto no se especifica en la model card; conviene verificar la del modelo base antes de desplegar en producción.
- Limitaciones de idioma: la corrección se centra en alemán, francés, japonés y polaco (no visto en entrenamiento); neerlandés y chino figuran como soportados pero sin métricas de fuga específicas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el merge combina adaptadores de dos autores (Cold-Serve Labs y Max77788990); conviene conservar la atribución y revisar las licencias de los componentes upstream.
- Advertencia crítica de muestreo: el preset por defecto de Qwen4 fija `presence_penalty=1.5`, que penaliza tokens gramaticales nativos y kanji, empujando la probabilidad hacia inglés o chino simplificado. Es obligatorio usar `presence_penalty=0.0` en llama.cpp, LM Studio, Ollama o clientes OpenAI.
- Verificación de integridad: solo los 660 tensores no tocados del shard 1 y el shard 2 PLE son bit-idénticos al upstream por SHA-256; los 251 tensores adaptados tienen retención de delta mínima de 0,9993, no exacta.
- El nombre comercial (35B-A3B) no coincide con el recuento real de safetensors (56,38B); conviene validar el número de parámetros activos antes de dimensionar el hardware.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- El shard 2 PLE (10,73-20,27 GiB) debe mapearse desde CPU, lo que incrementa los requisitos de RAM del sistema además de la VRAM.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GGUF
- Repo GSQ-RCO con cuantizaciones dinámicas: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF
- Repo LoRA ligero: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones upstream: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Adaptador Ungarbled v1: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA
- Adaptador German-Fix: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Investigación de Cold-Serve Labs: https://coldservelabs.com/research
- Sitio web: https://coldservelabs.com
- X (Twitter): https://x.com/Coldservelabs
- GitHub: https://github.com/Cold-Serve-Labs
- Ko-fi: https://ko-fi.com/coldservelabs
