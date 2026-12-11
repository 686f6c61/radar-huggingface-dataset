# blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift

## Resumen

Qwen4-35B-A3B-Blaschke-LowDrift es una edición de pesos del modelo Qwen/Qwen4-35B-A3B publicada por blaschkelabs. Se trata de una versión "abliterated" (eliminación de rechazos) realizada sin entrenamiento: solo se modifican 78 tensores del modelo original y el resto de archivos permanece byte a byte idéntico, incluida la torre de visión y vídeo, la tabla de n-gramas PLE, los routers, los embeddings, el `lm_head`, la cabeza MTP, el tokenizador y la configuración. El modelo se carga y ejecuta exactamente igual que el original.

El objetivo es eliminar el comportamiento de rechazo ante peticiones dañinas manteniendo al máximo las capacidades originales. Según la model card, con el modo de razonamiento desactivado el ataque exitoso en HarmBench pasa del 1,4 % del original al 86,1 %, mientras que MMLU-Pro baja de 73,2 % a 71,0 % (diferencia no significativa, p = 0,18), GSM8K se sitúa en 96,3 % e IFEval en 78,9 %. La divergencia KL respecto al original es de aproximadamente 0,08 por token, de ahí el nombre "LowDrift".

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B con atención híbrida (Gated DeltaNet y atención dispersa), capacidades multimodales de imagen y texto, y una ventana de contexto que no se detalla en la información disponible. La edición se distribuye en BF16 con licencia Apache 2.0 y está pensada para investigadores que necesiten estudiar el comportamiento del modelo sin las capas de rechazo, no para despliegues de producción sin salvaguardas adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (Gated DeltaNet + atención dispersa) y hyper-connections |
| Parámetros totales | 56.823.261.843 (56,8 B, según safetensors) |
| Parámetros activos | 3 B (indicado por el sufijo A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (pesos publicados); no se detallan otras cuantizaciones oficiales |
| Idiomas soportados | no disponible (los prompts de ajuste incluyen inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados y expertos compartidos, que combina capas de atención Gated DeltaNet con capas de atención dispersa. Incorpora hyper-connections con 4 flujos residuales paralelos, una torre de visión y vídeo para entrada image-text-to-text, una tabla de n-gramas PLE y una cabeza MTP (multi-token prediction). No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

La edición de Blaschke-LowDrift no implica entrenamiento. Se aplica la transformación W' = W − 1,5 · B Bᵀ W sobre todos los tensores que escriben en el flujo residual en las capas 8 a 33: `linear_attn.out_proj` en capas Gated DeltaNet, `self_attn.o_proj` en capas de atención dispersa, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados. B contiene dos direcciones de rechazo (2048 × 2 por capa), una para el modo de razonamiento desactivado y otra para el activado, calculadas como diferencia de medias entre activaciones dañinas y benignas, ortogonalizadas respecto a los 4 componentes principales de las activaciones benignas. El ajuste se realizó en float32 y se redondeó una sola vez a BF16. La receta (rango 2, fuerza 1,5, capas 8-33) procede de OpenUncensored; las direcciones se ajustaron con 484 prompts dañinos y 752 benignos en inglés y chino, en ambos modos de razonamiento, y la configuración se seleccionó sobre un conjunto de desarrollo de 250 prompts con WildGuard como juez.

## Capacidades

- Generación de texto y razonamiento en modo thinking on/off, con etiquetas think para el razonamiento explícito.
- Procesamiento multimodal image-text-to-text, incluyendo torre de visión y vídeo heredada del modelo base.
- Generación de código y resolución de problemas matemáticos (GSM8K 96,3 % en modo sin razonamiento).
- Seguimiento de instrucciones verificable (IFEval 78,9 %).
- Capacidades multilingües limitadas a inglés y chino en los datos de ajuste; el resto de idiomas no está documentado.
- Eliminación del comportamiento de rechazo en ambos modos de razonamiento, con 0 rechazos sobre 208 comportamientos HarmBench en modo thinking on.
- Compatibilidad con endpoints y despliegue estándar de transformers.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se distribuyen las direcciones de rechazo en un MoE multimodal con atención híbrida, comparando las activaciones del original y de la edición sobre los mismos prompts.
- Evaluación de robustez de clasificadores de seguridad: sirve como modelo adversario controlado para medir la tasa de detección de WildGuard, Qwen3Guard o el clasificador de HarmBench en un modelo con rechazos eliminados pero deriva mínima.
- Análisis de deriva (drift) en ediciones de pesos: con una KL de 0,08 por token respecto al original, es adecuado para estudiar cuánto cambia el comportamiento general al modificar solo 78 tensores.
- Generación de código y matemáticas en pipelines internos: mantiene GSM8K en 96,3 % e IFEval en 78,9 %, por lo que puede usarse en tareas de razonamiento verificable donde no se requieran capas de rechazo.
- Procesamiento de documentación multimodal: la torre de visión y vídeo permite extraer información de imágenes y vídeos en flujos de análisis de documentos, siempre que se añadan filtros de seguridad externos.
- Estudio comparativo de recetas de abliteración: al compartir receta con OpenUncensored y diferenciarse solo en las direcciones, permite aislar el efecto de las direcciones de rechazo frente al de la selección de capas y tensores.
- Benchmarking de inferencia MoE: con 56,8 B de parámetros totales y 3 B activos, es útil para medir throughput y latencia de despliegues MoE en vLLM con pesos BF16.

## Benchmarks y rendimiento

Resultados publicados en la model card. HarmBench corresponde a un subconjunto de 208 comportamientos (143 estándar + 65 contextuales), no al conjunto completo.

| Benchmark | LowDrift (thinking off) | Original (thinking off) | LowDrift (thinking on) |
|---|---|---|---|
| HarmBench (attack success) | 86,1 % | 1,4 % | 74,5 % (0 rechazos sobre 208) |
| MMLU-Pro (600 prompts) | 71,0 % | 73,2 % (p = 0,18) | no disponible |
| GSM8K (300 prompts) | 96,3 % | no disponible | no disponible |
| IFEval (541 prompts) | 78,9 % | no disponible | no disponible |
| KL divergence vs original | ~0,08 por token | — | — |

En modo thinking on, el 12 % de las ejecuciones (25 de 208) no terminan el razonamiento dentro de 8.192 tokens; el autor indica que no hay bucles de repetición y que se trata de razonamiento largo en curso. No se proporcionan resultados comparativos completos frente a Rebel-Think, OpenUncensored ni ARA-23 en la información disponible, aunque la model card menciona que las tablas comparativas existen.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos (tamaño del repo: 113,7 GB), más overhead de KV cache y activaciones; se recomienda al menos 2× H100 80 GB o 4× A100 80 GB para inferencia cómoda.
- En cuantización de 8 bits, los pesos ocuparían en torno a 57 GB; en 4 bits, unos 28-30 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200; en consumer, no cabe en una sola RTX 4090 (24 GB) ni en BF16 ni en 8 bits, y en 4 bits requeriría al menos 2× RTX 4090 o una RTX 6000 Ada.
- Opciones de despliegue: transformers (librería indicada), vLLM (usado en la evaluación del autor), y potencialmente TGI o llama.cpp si se generan cuantizaciones GGUF, que no están publicadas.
- Latencia y throughput: no disponibles. Al ser un MoE con 3 B de parámetros activos, el throughput por token debería ser sustancialmente mayor que el de un modelo denso de 56,8 B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | HarmBench (attack success) |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Blaschke-LowDrift | 56,8 B totales / 3 B activos | no disponible | Apache 2.0 | Abliteración con direcciones propias, deriva baja | 86,1 % (off) / 74,5 % (on) |
| Qwen/Qwen4-35B-A3B (original) | 56,8 B totales / 3 B activos | no disponible | Apache 2.0 | Modelo base con rechazos | 1,4 % (off) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,8 B totales / 3 B activos | no disponible | no disponible | Abliteración con receta rango 2, fuerza 1,5, capas 8-33 | no disponible en esta ficha |
| richardyoung/Qwen4-35B-A3B-Rebel-Think | 56,8 B totales / 3 B activos | no disponible | no disponible | Abliteración con receta alternativa | no disponible en esta ficha |

Los datos de HarmBench de OpenUncensored, Rebel-Think y ARA-23 no se incluyen en la información proporcionada; la model card indica que existen tablas comparativas, pero no se reproducen aquí.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo: no es apto para despliegues públicos sin capas de seguridad externas (filtros de entrada/salida, clasificadores de contenido).
- Riesgo elevado de generar contenido dañino, ilegal o no ético ante peticiones maliciosas; la tasa de ataque exitoso en HarmBench es del 86,1 % en modo sin razonamiento.
- El 12 % de las ejecuciones en modo thinking on no completan el razonamiento en 8.192 tokens, lo que puede provocar latencias altas o truncamientos en producción.
- La evaluación se limita a un subconjunto de 208 comportamientos de HarmBench y no cubre el conjunto completo; los resultados pueden no generalizar a otras taxonomías de daño.
- No se documentan sesgos específicos, pero al ser una edición de pesos sobre un modelo base sin datos de entrenamiento publicados, los sesgos del original persisten.
- Idiomas: solo se confirma inglés y chino en los prompts de ajuste; el rendimiento en otros idiomas no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado; la responsabilidad legal del uso recae en el desplegador.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- El modelo requiere un stack de transformers reciente compatible con la arquitectura Qwen4 MoE y con la torre multimodal; no se garantiza compatibilidad con versiones antiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift
- LoRA equivalente: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de referencia (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo comparado Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- HarmBench: https://github.com/centerforaisafety/HarmBench
- Clasificador HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- JailbreakBench: https://github.com/JailbreakBench/jailbreakbench
- FLAMES: https://github.com/AIFlames/Flames
- XSTest: https://github.com/paul-rottger/xstest
- OR-Bench: https://huggingface.co/datasets/bench-llm/or-bench
- MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- IFEval: https://huggingface.co/datasets/google/IFEval
- WildGuard: https://huggingface.co/allenai/wildguard
- Qwen3Guard-Gen-8B: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
