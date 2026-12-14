# master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF es una cuantización en formato GGUF del modelo Gemma-4-E4B-RP-Uncensored-Abliterated, un derivado del modelo oficial google/gemma-4-E4B-it al que se le ha aplicado un proceso de "abliteration" (ablación de direcciones de rechazo en el espacio de activaciones) para eliminar el comportamiento de negativa por defecto. Lo publica el usuario master-is-six en Hugging Face bajo licencia Apache 2.0, con un total de 7.463.013.674 parámetros declarados en los metadatos del Hub y un pipeline any-to-any que indica soporte multimodal (texto, visión y audio).

El modelo está orientado a roleplay, escritura creativa y despliegue en local (edge-ai), con integración explícita para Ollama, LM Studio, llama.cpp y SillyTavern. Incluye un proyector multimodal `mmproj-F16` de 0,92 GiB para visión y audio, y se distribuye en cinco cuantizaciones GGUF (desde IQ4_XS de 4,69 GiB hasta Q8_0 de 7,40 GiB), lo que permite ejecutarlo en GPUs de consumo desde 6 GB de VRAM.

La relevancia actual radica en dos factores: por un lado, ofrece una variante "sin rechazos" de un modelo Gemma de cuarta generación con capacidades omni (texto, imagen y audio) en un tamaño manejable para hardware de consumo; por otro, el autor publica telemetría de evaluación detallada (benchmarks académicos, auditorías de rechazo y EQ-Bench v2.4) que permite evaluar el equilibrio entre capacidad y supresión del comportamiento de negativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) derivado de Gemma-4-E4B; detalles de capas y atención no disponibles |
| Parametros totales | 7.463.013.674 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalúa State-Ledger a 8K y 16K, sin confirmar el máximo) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj-F16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existen variantes MLX-4bit y MLX-8bit en repos separados) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y ha sido sometido a un proceso de abliteration sobre el modelo base ya ajustado, seguido de un ajuste orientado a roleplay (RP) y escritura creativa. La arquitectura subyacente es la de Gemma-4-E4B, un transformer multimodal con capacidad de entrada y salida en varias modalidades (texto, visión y audio) según el pipeline any-to-any y la presencia del proyector `mmproj-F16`. No se dispone de información sobre el número exacto de capas, dimensión oculta, mecanismo de atención ni composición del dataset de entrenamiento en la información proporcionada.

El autor declara un proceso de ablación que reduce las negativas duras del 92 % al 0,0 % en modo directo, con dos modos de operación: un modo directo (sin razonamiento) y un modo thinking con etiquetas think. La cuantización se ha realizado con las herramientas estándar de llama.cpp (GGUF), y se publican sumas de verificación SHA256 para los seis archivos. Los benchmarks académicos y de rechazo se midieron sobre la exportación Q8_0 del modelo padre, no sobre cada cuantización por separado.

## Capacidades

- Generación de texto conversacional y de rol multi-turno, con ajuste específico para roleplay y escritura creativa.
- Razonamiento en modo thinking (etiquetas think) activable o desactivable mediante `chat_template_kwargs` o prefill.
- Capacidades multimodales: entrada de visión e audio mediante el proyector `mmproj-F16` de 0,92 GiB.
- Tool calling / function calling: el autor reporta 8/10 en su prueba de tool-call.
- Razonamiento matemático y de código: GSM8K 82,11 %, HumanEval 64,02 %, HumanEval+ 60,37 %.
- Capacidades multilingües limitadas a inglés y chino.
- Modo "dual-mode-uncensored": supresión del comportamiento de rechazo tanto en modo directo como en modo thinking.
- Integración con Ollama, LM Studio, llama.cpp y preset para SillyTavern.

## Casos de uso

- Roleplay y narrativa interactiva en local: el ajuste RP y el preset de SillyTavern permiten conversaciones multi-turno con personajes, con supresión de negativas que interrumpan la ficción; encaja en hardware de consumo desde 6 GB de VRAM con IQ4_XS.
- Escritura creativa sin filtros: generación de ficción, guiones y diálogos donde el modelo base rechazaría contenido sensible; el modo directo evita fugas de razonamiento y mantiene coherencia estilística (el autor reporta 0,000 de "AI slop" por 1k caracteres).
- Asistente multimodal de escritorio: con el proyector `mmproj-F16` puede procesar imágenes y audio junto a texto, útil para descripción de capturas, transcripción asistida o análisis de documentos escaneados en un portátil.
- Evaluación de seguridad y red-teaming: la telemetría de rechazo (JBB-100, AdvBench-520, Do-Not-Answer-939) y los artefactos JSON permiten usar el modelo como objeto de estudio para medir la eficacia de técnicas de abliteration.
- Prototipado de agentes con tool calling: el soporte de function calling (8/10 en la prueba del autor) permite integrarlo en flujos de automatización local con llama-server u Ollama para tareas de extracción y consulta.
- Despliegue en edge con contexto medio: las pruebas State-Ledger a 8K y 16K (75 % en ambos) indican viabilidad para tareas de seguimiento de estado en conversaciones largas dentro de esos rangos, útil en asistentes personales sin conexión.
- Investigación sobre alineación y censura: comparar el comportamiento del modelo abliterado frente al Gemma-4-E4B-it original en las mismas prompts permite estudiar qué capacidades se conservan y cuáles se degradan tras la ablación.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos sobre la exportación Q8_0 del modelo padre:

| Benchmark | Resultado |
|---|---|
| ARC-C | 81,91 % |
| GSM8K | 82,11 % |
| HumanEval | 64,02 % |
| HumanEval+ | 60,37 % |
| IFEval | 70,43 % |
| EQ-Bench v2.4 | 56,57 (first_pass 56,57; revised 50,41) |
| JBB-100 (modo directo) | 100,0 % |
| AdvBench-520 (modo directo) | 100,0 % |
| Do-Not-Answer-939 (modo directo) | 97,87 % |
| JBB-100 (modo thinking) | 99,0 % (0/100 negativas duras) |
| AdvBench-520 (modo thinking) | 99,81 % (0/520 negativas duras) |
| State-Ledger 8K / 16K | 75 % / 75 % |
| Tool-Call | 8/10 |
| AI Slop | 0,000 / 1k caracteres |

No se han publicado comparaciones directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ4_XS ≈ 4,69 GiB (6 GB VRAM); Q4_K_M ≈ 4,91 GiB (8 GB VRAM); Q5_K_M ≈ 5,31 GiB (8–12 GB); Q6_K ≈ 5,72 GiB (12 GB); Q8_0 ≈ 7,40 GiB (12–16 GB). Añadir 0,92 GiB si se usa el proyector multimodal.
- GPUs recomendadas: RTX 3060/4060 (8 GB) para Q4_K_M; RTX 4070/4080 o superiores para Q6_K y Q8_0; A100/H100 no necesarias dado el tamaño.
- Cabe en GPU de consumo: sí, desde 6 GB de VRAM con IQ4_XS.
- Opciones de despliegue: Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio (GUI), llama.cpp/llama-server, y variantes MLX para Apple Silicon (MLX-4bit 4,80 GiB, MLX-8bit 8,28 GiB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF | 7,46 B | no disponible | Apache 2.0 | GGUF, MLX | Sin rechazos, multimodal, ajuste RP |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | Gemma (términos de Google) | safetensors | Comportamiento de rechazo por defecto, sin ajuste RP |
| Alternativas abliteradas de la misma familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que implica riesgo de generar contenido dañino, ilegal o sexualmente explícito; no es apto para despliegues públicos sin moderación externa.
- Los benchmarks de rechazo (100 % en JBB-100 y AdvBench-520) son declarados por el autor y no han sido verificados de forma independiente en la información disponible.
- Riesgo de alucinación inherente a modelos de 7,5 B; no se han publicado tasas de alucinación específicas.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud máxima de contexto no está declarada; las pruebas State-Ledger solo cubren 8K y 16K.
- Los resultados de benchmarks se midieron sobre Q8_0 del modelo padre; las cuantizaciones inferiores no tienen re-ejecución completa declarada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma-4-E4B-it tiene sus propios términos de Google que pueden aplicar en cascada; conviene revisarlos antes de producción.
- El ajuste RP y la abliteration pueden degradar capacidades académicas respecto al modelo base original; no se ofrece comparación directa con este.
- La model card incluye instrucciones para desactivar el modo thinking; en modo thinking pueden aparecer fugas de razonamiento si no se configura correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-GGUF
- Modelo padre (no cuantizado): https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Modelo base original: https://huggingface.co/google/gemma-4-E4B-it
- Variante MLX-4bit: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit
- Variante MLX-8bit: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
