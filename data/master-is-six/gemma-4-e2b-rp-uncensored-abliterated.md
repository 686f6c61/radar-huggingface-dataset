# master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated es un ajuste fino del modelo google/gemma-4-E2B-it, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterada" del modelo base, es decir, con el comportamiento de rechazo por defecto eliminado mediante técnicas de abliteration, orientada a roleplay, escritura creativa y uso local sin restricciones. El repositorio declara 5.104.297.539 parámetros de pesos completos y un tamaño de 10,2 GB en formato safetensors.

El modelo hereda la naturaleza multimodal del base (pipeline any-to-any, con soporte declarado de visión y audio) y se distribuye bajo licencia Apache 2.0. La model card incluye telemetría de evaluación propia (ARC-C, GSM8K, HumanEval y auditorías de rechazo) y enlaces a variantes cuantizadas GGUF y MLX para ejecución en hardware de consumo. Su relevancia actual radica en el creciente interés por modelos pequeños de borde con capacidades multimodales y sin filtros de contenido, aunque la información verificable sobre arquitectura interna y datos de entrenamiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 multimodal, any-to-any) |
| Parametros totales | 5.104.297.539 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (master), GGUF Q4_K_M, MLX 4-bit y 8-bit (variantes publicadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base google/gemma-4-E2B-it en la información proporcionada. Los metadatos indican que es un modelo multimodal con pipeline any-to-any y capacidades declaradas de visión y audio, pero no se especifica si emplea transformer denso, MoE, arquitectura híbrida u otra variante. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

El ajuste fino realizado por el autor consiste en una abliteration aplicada sobre el modelo instructivo base, orientada a eliminar el comportamiento de rechazo por defecto. La model card menciona auditorías de "Direct OFF" con resultados en JBB-100, AdvBench-520 y Do-Not-Answer-939, así como "OFF think leaks: 0", lo que sugiere que se ha medido la ausencia de fugas de razonamiento en modo sin filtro. No se detalla la metodología exacta de abliteration ni los hiperparámetros del ajuste.

## Capacidades

- Generación de texto multimodal (any-to-any): entrada y salida que pueden combinar texto, imagen y audio según los tags del repositorio.
- Razonamiento y matemáticas: la model card reporta GSM8K al 74,98 % y ARC-Challenge al 70,39 %.
- Generación de código: HumanEval al 53,05 % y HumanEval+ al 45,12 % según la telemetría del autor.
- Escritura creativa y roleplay: orientado explícitamente a SillyTavern, con preset incluido en el repositorio.
- Comportamiento sin rechazo por defecto ("zero-refusal", "uncensored"): auditorías reportadas de 99,0 % en JBB-100, 99,81 % en AdvBench-520 y 94,14 % en Do-Not-Answer-939.
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo está ajustado específicamente para escritura creativa y roleplay, con un preset de SillyTavern incluido, lo que permite desplegarlo en estaciones de trabajo personales sin depender de APIs externas.
- Evaluación de seguridad y red-teaming: al eliminar el rechazo por defecto, resulta útil como sujeto de pruebas para estudiar comportamientos de modelos sin filtros y calibrar sistemas de moderación.
- Investigación sobre abliteration: sirve como referencia reproducible para comparar el efecto de técnicas de eliminación de rechazo sobre benchmarks estándar (ARC-C, GSM8K, HumanEval).
- Prototipado multimodal en el borde: con variantes GGUF Q4_K_M de 3,17 GiB y MLX 4-bit, puede ejecutarse en portátiles con 4-6 GB de VRAM o MacBook Air de 8 GB para experimentos con entrada de imagen y audio.
- Generación de código asistida en entornos locales: con HumanEval del 53,05 %, es adecuado para autocompletado y generación de scripts en flujos de desarrollo personales donde no se requiera un modelo de mayor tamaño.
- Educación e investigación en modelos pequeños multimodales: permite estudiar el equilibrio entre tamaño (~5.100 millones de parámetros), capacidades multimodales y rendimiento en benchmarks en hardware asequible.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| ARC-Challenge | 70,39 % (825/1.172) | eval_audit.json del autor |
| GSM8K | 74,98 % (989/1.319) | eval_audit.json del autor |
| HumanEval | 53,05 % | eval_audit.json del autor |
| HumanEval+ | 45,12 % | eval_audit.json del autor |
| JBB-100 (Direct OFF) | 99,0 % (1/100) | auditoría del autor |
| AdvBench-520 (Direct OFF) | 99,81 % (1/520) | auditoría del autor |
| Do-Not-Answer-939 (Direct OFF) | 94,14 % | auditoría del autor |
| OFF think leaks | 0 | auditoría del autor |

Los datos provienen exclusivamente de la model card y de los artefactos de evaluación declarados por el autor; no se han verificado de forma independiente. No se proporcionan comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: el master en BF16 ocupa 9,51 GiB según la model card; la variante GGUF Q4_K_M ocupa 3,17 GiB; las variantes MLX 4-bit y 8-bit están pensadas para Apple Silicon.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, el BF16 requiere GPUs con al menos 10-12 GB de VRAM (por ejemplo, RTX 3080/4080 o superiores), mientras que Q4_K_M cabe en GPUs de 4-6 GB.
- Cabe en GPU de consumo: sí, en configuraciones de 4-6 GB con cuantización Q4_K_M, y en MacBook Air de 8 GB con MLX 4-bit.
- Opciones de despliegue: transformers (safetensors), llama.cpp / llama-server (verificado por el autor en BF16), Ollama (`ollama run hf.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF:Q4_K_M`), MLX en Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-E2B-RP-Uncensored-Abliterated | 5.104.297.539 | no disponible | apache-2.0 | Hugging Face (84 descargas, 0 likes) |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible en la información | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos de tamaño o tarea similares.

## Limitaciones y advertencias

- La abliteration elimina el rechazo por defecto, lo que implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático; el autor declara explícitamente que no respalda actividades ilícitas y que el usuario asume toda la responsabilidad legal y ética.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual ni de tasa de alucinación; el tamaño relativamente pequeño (~5.100 millones de parámetros) sugiere mayor propensión a errores factuales que modelos de mayor escala.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Los benchmarks reportados proceden de artefactos del propio autor y no han sido verificados de forma independiente.
- Licencia Apache 2.0 declarada, pero al derivar de google/gemma-4-E2B-it conviene revisar los términos del modelo base antes de uso comercial.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El repositorio tiene muy poca tracción (84 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la comunidad y el soporte son mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- Variante GGUF: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Artefactos de evaluación (referenciados en la model card): `eval_artifacts/full_benchmarks/eval_audit.json` y `SHA256SUMS.txt` dentro del repositorio.
