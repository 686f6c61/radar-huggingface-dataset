# jesdga/Gemma-4-Basalt

## Resumen

Gemma-4-Basalt es un repositorio de pesos cuantizados de la familia Gemma 4 de Google, empaquetados en el formato propietario `.basalt` para su uso con Basalt, un motor de inferencia local desarrollado por jesdga (J. Gulfo) orientado exclusivamente a GPUs NVIDIA Blackwell (sm_120). El repositorio no contiene un modelo nuevo entrenado desde cero, sino tres checkpoints oficiales de Google (Gemma 4 26B-A4B-it, 31B-it y 12B-it) convertidos desde BF16 a formatos de precisión reducida (NVFP4 y FP8) manteniendo tokenizer, plantilla de chat, drafter asistente y, en dos de los tres casos, la torre de visión.

La relevancia del proyecto reside en su propuesta de despliegue: cada archivo es autocontenido y está diseñado para ejecutarse íntegramente en una única tarjeta Blackwell, manteniendo los pesos en VRAM y el embedding de tokens en RAM del sistema. El motor expone una API compatible con OpenAI y Anthropic, incorpora decodificación especulativa mediante el drafter asistente de Google y soporta contexto de hasta 262.144 tokens. La licencia declarada es Apache 2.0.

El repositorio acumula 42.288 descargas y 9 likes, con un tamaño total de 58,9 GB repartido en tres archivos. Se trata de un artefacto de infraestructura más que de un modelo: su valor está en la cuantización cuidadosamente documentada (KLD y acuerdo top-1 medidos frente a BF16) y en las cifras de rendimiento publicadas sobre una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MoE en 26B-A4B; dense en 31B y 12B), con atención de ventana deslizante y capas de atención completa |
| Parametros totales | 26B (26B-A4B), 31B (31B), 12B (12B) |
| Parametros activos | 4B en el modelo 26B-A4B (128 expertos enrutados por capa, top-8); no aplica en 31B ni 12B |
| Longitud de contexto | Hasta 262.144 tokens (26B-A4B y 12B); hasta 262.144 en 31B según tabla, con ejemplo de servicio a 65.536; por defecto `--max-context` 8.192 |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala UE4M3 por cada 16 valores y escala FP32 por matriz) para expertos enrutados del 26B-A4B y proyecciones MLP del 31B; FP8 E4M3 con escala FP32 por matriz para proyecciones de atención, MLP compartida del 26B-A4B y del 12B, y cabeza de salida; BF16 para embedding de tokens (en RAM) y torre de visión; F32 para router, normas y escalares de capa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); los checkpoints originales de Google están en BF16 |

## Arquitectura y entrenamiento

Los modelos subyacentes son los Gemma 4 oficiales de Google en su variante instruction-tuned. El 26B-A4B es un mixture of experts con 128 expertos enrutados por capa y top-8 en la selección, lo que resulta en aproximadamente 4B parámetros activos por token; el 31B y el 12B son transformers densos. Los tres comparten una ventana de contexto de hasta 262.144 tokens y una arquitectura de atención híbrida que combina capas de atención completa con capas de ventana deslizante (las primeras con caché KV configurable a FP8, las segundas con un anillo fijo). El 26B-A4B y el 31B incluyen torre de visión, con hasta 280 tokens por imagen; el 12B es solo texto.

El trabajo de este repositorio no es de entrenamiento sino de conversión y cuantización. Cada componente se redondea una sola vez desde los pesos BF16 de Google, sin calibración sobre datos: los expertos enrutados del 26B-A4B y las proyecciones MLP del 31B pasan a NVFP4, mientras que las proyecciones de atención de los tres modelos, la MLP compartida y las proyecciones MLP del 12B, la cabeza de salida y el drafter asistente se almacenan en FP8 E4M3. El embedding de tokens se mantiene en BF16 en RAM del sistema y el router en F32. Se incluye además el drafter asistente de Google para decodificación especulativa, con verificación de los tokens propuestos de modo que la salida final es la del modelo principal. No se documentan datos de entrenamiento, composición del dataset ni etapas de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto, desactivable mediante esfuerzo de razonamiento `none`.
- Generación de código y matemáticas (heredadas del checkpoint instruction-tuned de Gemma 4).
- Tool calling / function calling a través del servidor del motor Basalt.
- Capacidades de agente y razonamiento multi-paso, apoyadas en el modo thinking y el soporte de herramientas.
- Visión en los modelos 26B-A4B y 31B, con codificación de imágenes dentro del motor (`--vision dynamic`) y hasta 280 tokens por imagen; el 12B no procesa imágenes ni audio en este empaquetado.
- Contexto largo de hasta 262.144 tokens, útil para conversaciones multi-turno extensas y documentos largos.
- Decodificación especulativa con el drafter asistente de Google, activada por defecto y desactivable con `--spec 0`.
- API compatible con OpenAI y Anthropic, lo que facilita la integración con clientes existentes.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local: el 26B-A4B con 4B parámetros activos y tool calling permite integrar el modelo en un IDE o pipeline de CI/CD para generación y revisión de parches, con la ventaja de ejecutarse en una sola GPU Blackwell sin depender de la nube.
- Atención al cliente multi-turno: la ventana de 262.144 tokens permite mantener historiales de conversación muy largos y adjuntar documentación de producto sin truncar, con la API compatible con OpenAI para encajar en backends existentes.
- Análisis de documentos con imágenes: el 31B o el 26B-A4B con visión pueden procesar capturas, diagramas o formularios (hasta 280 tokens por imagen) junto a texto largo, por ejemplo para extracción de datos de facturas o revisión de contratos escaneados.
- Razonamiento matemático y análisis técnico: el modo thinking por defecto favorece tareas de varios pasos; el 31B denso ofrece mayor calidad por token a costa de menor throughput (125 tok/s en prosa frente a 380 del 26B-A4B en la RTX 5090).
- Despliegue de agentes autónomos en estación de trabajo: el soporte de tool calling y multi-step reasoning, junto con el drafter especulativo, permite ciclos de planificación-acción con latencia baja en una única tarjeta, sin clúster.
- Generación de texto estructurado (JSON, SQL, salidas de formulario): el modo "structured" del motor alcanza 705 tok/s en el 26B-A4B y 485 tok/s en el 12B sobre RTX 5090, adecuado para pipelines de extracción o enriquecimiento de datos a gran escala.
- Prototipado e investigación de cuantización: los archivos publicados y las métricas KLD/top-1 frente a BF16 permiten evaluar el impacto de NVFP4 y FP8 en cargas conversacionales reales antes de adoptar el motor en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización frente a BF16 y de velocidad en una RTX 5090.

Calidad de cuantización (suite de calidad del motor, 410 conversaciones, referencia BF16 del propio modelo):

| Modelo | Build | KLD medio | Mismo top-1 |
|---|---|---:|---:|
| 26B A4B | NVFP4-F8 | 0,0293 +/- 0,0015 | 96,25 +/- 0,12% |
| 26B A4B | Unsloth UD-Q4_K_M GGUF (comparación) | 0,0146 | 97,40% |
| 31B | NVFP4-F8 | 0,0319 +/- 0,0014 | 96,34 +/- 0,11% |
| 12B | F8 | 0,0126 +/- 0,0006 | 97,34 +/- 0,08% |

Velocidad en RTX 5090 (400 W), KV en FP8 y drafter activado, prefill de 16K:

| Modelo | Contexto | Prefill 16K (tok/s) | Decode conversación | Decode estructurado | Decode prosa |
|---|---:|---:|---:|---:|---:|
| 26B A4B | 262.144 | 21.882 | 438 | 705 | 380 |
| 31B | 229.376 | 5.526 | 165 | 263 | 125 |
| 12B | 262.144 | 10.922 | 259 | 485 | 223 |

## Requisitos de hardware

- GPU exclusivamente NVIDIA Blackwell (sm_120); el motor Basalt no soporta otras arquitecturas según la model card.
- VRAM: los pesos ocupan 18,4 GB (26B-A4B), 26,1 GB (31B) y 14,4 GB (12B); a ello se suma la caché KV, configurable en FP8 con `--kv fp8` y con anillo fijo en las capas de ventana deslizante.
- El embedding de tokens (BF16) reside en RAM del sistema, no en VRAM.
- Cabe en una RTX 5090 (32 GB) para los tres modelos con contexto por defecto de 8.192; contextos largos incrementan la caché KV y deben dimensionarse con `--max-context`.
- Despliegue mediante el motor Basalt (versión 0.6.0 o superior), que expone API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput de referencia en RTX 5090: hasta 21.882 tok/s de prefill y 705 tok/s de decode estructurado con el 26B-A4B; el 31B denso es el más lento (5.526 tok/s de prefill, 125 tok/s en prosa).
- Conversión local posible con `tools/convert/convert.py` a partir de los checkpoints BF16 de Google.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Visión | Licencia | Formato / motor |
|---|---|---:|---:|---|---|---|
| Gemma-4-Basalt 26B-A4B | 26B (MoE) | 4B | 262.144 | Sí | Apache 2.0 | `.basalt` / Basalt (Blackwell) |
| Gemma-4-Basalt 31B | 31B (dense) | 31B | 262.144 | Sí | Apache 2.0 | `.basalt` / Basalt (Blackwell) |
| Gemma-4-Basalt 12B | 12B (dense) | 12B | 262.144 | No | Apache 2.0 | `.basalt` / Basalt (Blackwell) |
| Gemma 4 original (BF16) | 12B / 26B-A4B / 31B | — | 262.144 | Sí (26B-A4B y 31B) | Apache 2.0 | safetensors / vLLM y otros |
| Unsloth UD-Q4_K_M GGUF (26B-A4B) | 26B (MoE) | 4B | no disponible | no disponible | Apache 2.0 | GGUF / llama.cpp y derivados |

La comparación con el checkpoint BF16 original es la más directa: Basalt ofrece menor huella de VRAM (18,4 GB frente a los ~52 GB en BF16 del 26B-A4B) a cambio de una fidelidad de cuantización medida (KLD 0,0293, top-1 96,25%). Frente al GGUF Q4_K_M de Unsloth, este último muestra mejor KLD (0,0146) y top-1 (97,40%) en la suite del autor, aunque no está empaquetado para Basalt ni incluye drafter ni torre de visión en el mismo archivo.

## Limitaciones y advertencias

- Dependencia total del motor Basalt y de GPUs NVIDIA Blackwell (sm_120); no es utilizable con vLLM, llama.cpp, Ollama ni TGI, ni en GPUs Ampere, Hopper o AMD.
- El 12B no incluye visión ni audio en este empaquetado, aunque el checkpoint original de Google los soporte.
- La cuantización NVFP4/FP8 introduce desviación respecto a BF16 (KLD de hasta 0,0319 en el 31B y acuerdo top-1 de ~96%), lo que puede afectar a tareas sensibles a la precisión numérica.
- El contexto por defecto es de 8.192 tokens; usar ventanas de 262.144 requiere configuración explícita y más VRAM para la caché KV.
- Riesgo de alucinación inherente a los modelos de lenguaje instruction-tuned; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Idiomas soportados no documentados en el repositorio; conviene validar el comportamiento multilingüe antes de producción.
- Licencia Apache 2.0 declarada por el autor del empaquetado; deben respetarse además los términos de los checkpoints originales de Google.
- La model card no documenta datos de entrenamiento, composición del dataset ni procesos de alineación (RLHF/DPO) de los modelos base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jesdga/Gemma-4-Basalt
- Web del proyecto Basalt: https://basalt.jgulfo.com
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Documentación de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision/gemma4.md
- Suite de calidad: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
- Dataset de referencias BF16: https://huggingface.co/datasets/jesdga/basalt-quality-v2
- Configuración de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Checkpoint base 26B-A4B: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint base 31B: https://huggingface.co/google/gemma-4-31B-it
- Checkpoint base 12B: https://huggingface.co/google/gemma-4-12B-it
