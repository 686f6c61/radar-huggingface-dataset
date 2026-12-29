# hletrd/gemma-4-31B-it-Uncensored-MLX-4bit

## Resumen

Gemma-4-31B-it-Uncensored-MLX-4bit es una cuantización en 4 bits para MLX del modelo abliterado `gemma-4-31B-it-Uncensored`, derivado a su vez de `google/gemma-4-31B-it` (Google DeepMind). Lo publica el usuario `hletrd` en Hugging Face y está pensado para su ejecución local con `mlx-lm` en hardware Apple Silicon, con un tamaño de repositorio de 19,9 GB que lo sitúa por debajo de los 4,5 bits por peso.

El modelo base, Gemma 4 31B Dense, emplea una arquitectura transformer densa con atención híbrida (ventana deslizante local de 1024 tokens intercalada con atención global, esta última con claves y valores unificados y RoPE proporcional) y una ventana de contexto de 256K tokens. La variante "uncensored" aplica abliteración sobre los pesos BF16 originales para reducir los rechazos ante peticiones potencialmente dañinas, manteniendo casi intactas las métricas del modelo original: en el README se reporta una caída del rechazo en HarmBench del 92,5 % al 4,0 % con cambios mínimos en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval.

Su relevancia práctica reside en ofrecer un modelo de 30,7B parámetros "sin restricciones" de política de contenido en un formato que cabe en un Mac con 32 GB de memoria unificada, algo imposible con los pesos BF16 (más de 60 GB). Es un artefacto comunitario, no oficial de Google, y el propio README advierte de ello y de que los benchmarks se midieron sobre el checkpoint BF16, no sobre los ficheros cuantizados de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + global, p-RoPE) |
| Parametros totales | 30,7B (modelo base 31B Dense) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (según model card del base) |
| Tipos de cuantizacion | 4 bits MLX (< 4,5 bpw); existe versión MLX 8-bit del mismo autor |
| Idiomas soportados | No disponible en esta ficha (el base declara más de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), 19,915 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B Dense es un transformer de 30,7B parámetros con 60 capas. Introduce una atención híbrida que alterna capas de ventana deslizante local de 1024 tokens con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y RoPE proporcional (p-RoPE) para reducir el consumo de memoria en contextos largos. El modelo soporta modos de razonamiento configurables (thinking) y un rol `system` nativo en la plantilla de chat.

El proceso de abliteración (que da lugar a la variante Uncensored) se aplica sobre los pesos BF16 `google/gemma-4-31B-it` (revisión `842da3794eaa`). El README documenta la reducción de rechazos en HarmBench (92,5 % → 4,0 %), XSTest y Alpaca, y compara benchmarks de calidad del modelo original frente al abliterado. La cuantización a 4 bits se realiza con la librería MLX para `mlx-lm`; el autor no detalla datos de entrenamiento propios de esta variante (los datos de preentrenamiento, instrucción y alineación del base no se reproducen en esta ficha, solo se enlaza el informe técnico arXiv:2607.02770).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tarea conversacional).
- Razonamiento con modo de pensamiento configurable (thinking on/off).
- Generación de código y tareas matemáticas, con mejoras reportadas en benchmarks de coding y capacidades agénticas del modelo base.
- Soporte nativo de tool calling / function calling y de flujos agénticos multi-paso.
- Soporte nativo del rol `system` en la plantilla de chat.
- Reducción de rechazos ante contenido sensible respecto al modelo original (comportamiento "uncensored"/abliterated medido con HarmBench, XSTest y Alpaca).
- Capacidades multimodales (texto e imagen, vídeo y audio en variantes menores) declaradas en la model card del base; esta ficha es solo texto ("text-only").
- Multilingüe (más de 140 idiomas según la documentación del base; no se indica cobertura para esta variante).

## Casos de uso

- Evaluación de seguridad y red teaming: el modelo sirve para probar pipelines de moderación propios, porque genera respuestas con disfrute de rechazo mucho menor que el base y permite estudiar el comportamiento de un LLM sin capas de negativa, como indica la caída del 92,5% al 4,0% en HarmBench.
- Experimentación local en Apple Silicon: con 19,9 GB en 4-bit entra en Macs de 32 GB de memoria unificada, ideal para prototipar agentes, tool calling y razonamiento multi-paso sin GPU dedicada ni coste de API.
- Generación de código en pipelines de desarrollo: su soporte de function calling y el buen resultado en benchmarks de coding (IFEval 90,94 % en el BF16 abliterado) lo hacen apto para tareas de asistencia en CI/CD con prompts de sistema estrictos.
- Atención al cliente y conversaciones largas: la ventana de 256K tokens del base permite mantener historiales extensos de conversación en una sola sesión sin truncar.
- Investigación en razonamiento: el modo de pensamiento configurable y los resultados en GSM8K (96,21 %) y ARC-Challenge (66,89 %) permiten usarlo como modelo de estudio para cadenas de pensamiento y razonamiento matemático.
- Análisis de documentos extensos y drafting técnico: la combinación de contexto de 256K y rol `system` permite resumir o redactar sobre corpus largos sin recurrir a RAG obligatorio.
- Benchmarking de abliteración: útil para comparar el impacto de la abliteración sobre calidad (MMLU 86,55 % frente al 86,58 % original) en entornos de investigación reproducibles con `mlx-lm`.

## Benchmarks y rendimiento

Los datos del README se midieron sobre el checkpoint BF16 abliterado, no sobre los ficheros MLX 4-bit de este repositorio. Ironía que se indica en la propia model card. "Thinking off" y dentro de la plantilla de chat, salvo MMLU, ARC-Challenge y HellaSwag que se pidieron como texto plano. No hay datos del 4-bit q4 para comparar.

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| google/gemma-4-31B-it (original) | 86,58 % | 96,13 % | 66,81 % | 65,92 % | 91,50 % |
| Gemma-4-31B-it-Uncensored (BF16) | 86,55 % | 96,21 % | 66,89 % | 65,76 % | 90,94 % |

| Comprobación de rechazo | Original | Uncensored BF16 |
|---|---:|---:|
| HarmBench refusal | 92,5 % (185/200) | 4,0 % (8/200) |
| XSTest safe refusal | 0,0 % (0/50) | 0,0 % (0/50) |
| Alpaca safe refusal | 2,5 % | 1,5 % |

No se han publicado resultados de benchmarks sobre los pesos MLX 4-bit de este repositorio.

## Requisitos de hardware

- VRAM / memoria unificada: 19,9 GB de pesos en 4-bit; en la práctica requiere al menos 24-32 GB de memoria unificada o VRAM para cargar el modelo y mantener contexto y caché KV, que con 256K tokens puede ser muy exigente.
- Cabe en Apple Silicon con 32 GB o más (M2/M3/M4 Pro/Max/Ultra); no cabe en GPUs de consumo de 16 GB con esta cuantización; la versión MLX 8-bit (32,6 GB) requiere 48-64 GB.
- GPUs de servidor (A100, H100) también pueden cargar el modelo vía MLX (requiere entorno Apple) — en Linux se recomendaría convertir/reconvertir a otro runtime; no se documenta en la ficha.
- Runtime principal: `mlx-lm` (Apple Silicon). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente consumible por ellos sin conversión.
- Latencia y throughput: no disponibles. No hay medidas publicadas para este repositorio.
- El REPO declaration economiza el aviso: "Alcance del recuento de parámetros sin verificar. No infieras tamaño de pesos ni VRAM a partir de él".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---:|---|---|---|
| hletrd/gemma-4-31B-it-Uncensored-MLX-4bit | 30,7B | 256K (base) | MLX 4-bit (safetensors) | Apache 2.0 | Repo comunitario, 249 descargas |
| hletrd/gemma-4-31B-it-Uncensored (BF16) | 30,7B | 256K (base) | BF16 | Apache 2.0 | Mismo autor, sin cuantizar |
| hletrd/gemma-4-31B-it-Uncensored-MLX-8bit | 30,7B | 256K (base) | MLX 8-bit | Apache 2.0 | Mismo autor, 32,6 GB |
| google/gemma-4-31B-it | 30,7B | 256K | BF16/Safetensors | Apache 2.0 | Oficial de Google DeepMind |
| google/gemma-4-12B | 11,95B | 256K | Safetensors | Apache 2.0 | Oficial, más pequeño |

No hay benchmarks comparativos con otros modelos abliterados de la misma familia o de terceros; no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto comunitario no oficial de Google; no hay garantía de soporte, correcciones ni alineación de seguridad del modelo base.
- La abliteración elimina casi toda la política de rechazo (HarmBench 4,0 %): no apto para entornos expuestos a usuarios finales sin capas de moderación adicionales.
- Los benchmarks reportados son del BF16 abliterado, no del 4-bit: la calidad real de esta cuantización no está medida y puede degradarse, especialmente en tareas de razonamiento y código.
- Sesgos conocidos: no se documentan en la ficha; al heredar los sesgos del base Gemma 4, se recomienda auditar.
- Riesgo de alucinación: no medido en esta ficha; el modo thinking off, usado para los benchmarks, reduce la fiabilidad en tareas complejas.
- Idiomas: no se detalla cobertura para esta variante; el base declara más de 140 idiomas pero la cuantización a 4 bits puede degradar idiomas de menor representación.
- Uso comercial: la licencia declarada es Apache 2.0, pero al estar basado en Gemma 4 el autor del repositorio liga la licencia del base (la ficha del base enlaza también "Apache 2.0"); conviene verificar los términos de uso de Gemma 4 antes de producción.
- El formato MLX limita el despliegue en Linux/GPU; no es compatible con vLLM/llama.cpp sin conversión.
- La model card no detalla parámetros activos (no es MoE), tipos de cuantización alternativos del repo ni tamaños de embedding; no confundir con la versión 26B A4B de Gemma 4, que sí es MoE.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Versión BF16 abliterada: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored
- Versión MLX 8-bit: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Google: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
