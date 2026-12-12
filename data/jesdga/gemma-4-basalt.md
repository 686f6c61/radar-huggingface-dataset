# jesdga/Gemma-4-Basalt

## Resumen

Gemma-4-Basalt es un repositorio de pesos cuantizados de la familia Gemma 4 de Google, publicados por el desarrollador independiente jesdga para su uso con Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de precisión reducida de tres checkpoints oficiales de Google: Gemma 4 26B A4B (mezcla de expertos), Gemma 4 31B (denso) y Gemma 4 12B (denso, solo texto).

El repositorio empaqueta cada variante en un fichero autocontenido con pesos, tokenizador, plantilla de chat, el drafter asistente de Google para decodificación especulativa y, en los modelos que lo soportan, la torre de visión. La propuesta es ejecutar modelos de 12B a 31B parámetros en una única tarjeta Blackwell manteniendo los pesos en VRAM y el embedding de tokens en RAM del sistema, con contexto configurable de hasta 262.144 tokens.

Es relevante ahora porque ofrece una vía práctica de desplegar modelos Gemma 4 de gran tamano en hardware de consumo profesional (RTX 5090) con cuantización mixta NVFP4/FP8, decodificación especulativa integrada y compatibilidad con las APIs mas extendidas, lo que simplifica la integración en stacks existentes sin reescribir clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con variante MoE (26B A4B) y variantes densas (31B, 12B); vision tower en 26B A4B y 31B |
| Parametros totales | 26B (A4B, MoE), 31B (denso), 12B (denso) |
| Parametros activos | 4B en la variante 26B A4B (128 expertos enrutados, top 8 por capa) |
| Longitud de contexto | Hasta 262.144 tokens (26B A4B y 12B); hasta 229.376 en 31B; por defecto 8.192 |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala UE4M3 por 16 valores y escala FP32 por matriz) para expertos y MLP; FP8 E4M3 para atención, MLP compartida, cabeza de salida y drafter; BF16 para embedding de tokens y torre de visión; F32 para router, normas y escalares de capa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propio del motor Basalt); requiere Basalt 0.6.0 o superior |

## Arquitectura y entrenamiento

Los pesos originales proceden de los checkpoints BF16 instruction-tuned de Google (`google/gemma-4-26B-A4B-it`, `google/gemma-4-31B-it`, `google/gemma-4-12B-it`). La variante 26B A4B es una mezcla de expertos con 128 expertos enrutados y selección top-8 por capa, lo que da 4B parámetros activos por token. Las variantes 31B y 12B son transformers densos; la 12B es solo texto, mientras que las otras dos incluyen torre de visión con hasta 280 tokens por imagen.

El trabajo de jesdga no incluye entrenamiento adicional: cada componente se redondea una sola vez desde los pesos BF16 de Google, sin calibración sobre datos. Los expertos enrutados del 26B A4B y las proyecciones MLP del 31B usan NVFP4 con escala UE4M3 por bloque de 16 valores y escala FP32 por matriz; atención, MLP compartida del 26B A4B, modelo 12B, cabeza de salida y drafter usan FP8 E4M3. El embedding de tokens se mantiene en BF16 en RAM del sistema. El motor incorpora decodificación especulativa mediante el drafter asistente de Google, con verificación de tokens para que la salida sea la del modelo principal, y modo de razonamiento (etiquetas think) activado por defecto.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento explícito mediante etiquetas think, activable o desactivable por esfuerzo de razonamiento (`none` para desactivar).
- Llamada a herramientas (tool calling / function calling) a través del servidor compatible con OpenAI y Anthropic.
- Comprensión de imágenes en 26B A4B y 31B, con codificación interna desde la torre de visión del fichero (modo `--vision dynamic`); hasta 280 tokens por imagen.
- Capacidades de código y matemáticas heredadas de los checkpoints instruction-tuned de Gemma 4.
- Decodificación especulativa integrada con drafter de Google, con verificación de tokens.
- Gestión de caché KV en FP8 (`--kv fp8`) para reducir memoria en capas de atención completa.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con hasta 262.144 tokens, el modelo 26B A4B puede mantener conversaciones con documentos extensos adjuntos, útil en atención al cliente o análisis de contratos.
- Análisis de documentos con imágenes: las variantes 26B A4B y 31B aceptan hasta 280 tokens por imagen, lo que permite procesar capturas, diagramas o formularios escaneados junto con texto.
- Generación de código en pipelines locales: el soporte de tool calling y la API compatible con OpenAI permiten integrarlo en flujos de CI/CD o asistentes de IDE sin cambiar clientes existentes.
- Agentes multi-paso: el modo de razonamiento con etiquetas think y el tool calling habilitan bucles de planificación y ejecución de acciones sobre APIs externas.
- Despliegue en estación de trabajo con una sola GPU: el 12B en FP8 (14,4 GB) o el 26B A4B en NVFP4/FP8 (18,4 GB) caben en una RTX 5090, adecuado para prototipado e investigación local.
- Procesamiento por lotes de texto a gran escala: el 12B en FP8 ofrece 259 tokens/s en conversación y 485 en salida estructurada en RTX 5090, útil para tareas de extracción o clasificación.
- Investigación en cuantización: los ficheros incluyen documentación de precisión y un quality suite con referencias BF16, lo que facilita estudiar el impacto de NVFP4 y FP8 frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas de fidelidad de cuantización frente a BF16 y de velocidad en RTX 5090.

Calidad de cuantización (suite de calidad, conversaciones generadas por el modelo BF16; menor KLD y mayor coincidencia top-1 indican mayor fidelidad):

| Modelo | Construcción | Conversaciones | KLD medio | Coincidencia top-1 |
|---|---|---:|---:|---:|
| 26B A4B | NVFP4-F8 | 410 | 0,0293 ± 0,0015 | 96,25 ± 0,12 % |
| 26B A4B | GGUF UD-Q4_K_M de Unsloth (referencia, no incluido) | 417 | 0,0146 | 97,40 % |
| 31B | NVFP4-F8 | 410 | 0,0319 ± 0,0014 | 96,34 ± 0,11 % |
| 12B | F8 | 410 | 0,0126 ± 0,0006 | 97,34 ± 0,08 % |

Velocidad en RTX 5090 (400 W), KV en FP8, drafter activo, prefill de 16K:

| Modelo | Contexto | Prefill 16K (tok/s) | Decode conversación | Decode estructurado | Decode prosa |
|---|---:|---:|---:|---:|---:|
| 26B A4B | 262.144 | 21.882 | 438 | 705 | 380 |
| 31B | 229.376 | 5.526 | 165 | 263 | 125 |
| 12B | 262.144 | 10.922 | 259 | 485 | 223 |

## Requisitos de hardware

- GPU: exclusivamente NVIDIA Blackwell (sm_120); el motor Basalt no soporta otras arquitecturas según la información disponible.
- VRAM estimada: 14,4 GB para el 12B en FP8, 18,4 GB para el 26B A4B en NVFP4/FP8 y 26,1 GB para el 31B en NVFP4/FP8, más el embedding de tokens en RAM del sistema.
- GPU recomendada: RTX 5090 (400 W) es la tarjeta de referencia de las mediciones; las tres variantes caben en ella.
- Cabe en GPU de consumo: sí, en RTX 5090; el 31B requiere 26,1 GB de VRAM, por encima de tarjetas de 24 GB.
- Despliegue: solo mediante el motor Basalt (versión 0.6.0 o superior) con `bin/basalt serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para estos ficheros.
- Latencia y throughput: ver tabla de velocidad; el 26B A4B alcanza 21.882 tok/s de prefill y 380-705 tok/s de decode según el tipo de salida en RTX 5090.
- El contexto por defecto es 8.192 tokens y debe ampliarse con `--max-context`; `--kv fp8` reduce a la mitad la caché de las capas de atención completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-Basalt 26B A4B | 26B totales, 4B activos (MoE) | 262.144 | Apache 2.0 | Hugging Face, formato `.basalt` | Requiere motor Basalt y GPU Blackwell |
| Gemma-4-Basalt 31B | 31B densos | 229.376 | Apache 2.0 | Hugging Face, formato `.basalt` | Mayor VRAM (26,1 GB) |
| Gemma-4-Basalt 12B | 12B densos | 262.144 | Apache 2.0 | Hugging Face, formato `.basalt` | Solo texto; menor huella (14,4 GB) |
| Checkpoints originales de Google (`google/gemma-4-*-it`) | 12B, 26B A4B, 31B | Hasta 262.144 | Según Google | Hugging Face, BF16 | Precisión completa; mayor VRAM |
| GGUF UD-Q4_K_M de Unsloth (26B A4B) | 26B totales, 4B activos | No disponible | No disponible | Hugging Face | Usado como referencia de calidad; no incluido en este repo |

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en GPU NVIDIA Blackwell (sm_120) con el motor Basalt; no es portable a otras arquitecturas ni a otros motores de inferencia.
- Formato propietario: los ficheros `.basalt` no son safetensors ni GGUF; requieren Basalt 0.6.0 o superior y no se cargan en vLLM, llama.cpp u Ollama.
- La variante 12B no incluye visión ni audio: sus entradas de imagen y audio no están en el fichero.
- La cuantización NVFP4 del 26B A4B muestra mayor desviación frente a BF16 (KLD 0,0293) que el GGUF Q4_K_M de referencia (0,0146), según la propia model card.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4, hereda los sesgos de los checkpoints originales de Google.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos de lenguaje instruction-tuned.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingüe antes de producción.
- Licencia Apache 2.0 declarada en el repositorio, pero los pesos derivan de Gemma 4 de Google; conviene revisar los términos de uso de los modelos base para uso comercial.
- El contexto máximo práctico depende de la VRAM disponible; el valor por defecto es 8.192 tokens y debe configurarse explícitamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesdga/Gemma-4-Basalt
- Web del proyecto Basalt: https://basaltllm.com
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Documentación de precisión de Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/precision/gemma4.md
- Suite de calidad: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
- Dataset de referencias BF16: https://huggingface.co/datasets/jesdga/basalt-quality-v2
- Documentación del formato de modelo: https://github.com/jesdga95/basalt/blob/main/docs/model-file.md
- Configuración de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Modelo base 26B A4B: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base 31B: https://huggingface.co/google/gemma-4-31B-it
- Modelo base 12B: https://huggingface.co/google/gemma-4-12B-it
