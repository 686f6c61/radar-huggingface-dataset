# EctoSpace/Qwen3.5-9B-EctoQuant

## Resumen

Qwen3.5-9B-EctoQuant es una cuantización de 4 bits del modelo Qwen3.5-9B de Alibaba (Qwen), publicada por el usuario EctoSpace el 16 de diciembre de 2026 y actualizada el 29 de diciembre de 2026. El objetivo es reducir un modelo de unos 9.000 millones de parámetros desde 17,98 GiB en BF16 hasta un único fichero `.ecqf` de 4,67 GiB, manteniendo una pérdida de perplejidad contenida frente al modelo original. Está pensada para GPUs consumer de 8 a 16 GB de VRAM y para Macs con 16 GB de memoria unificada.

El modelo base conserva la arquitectura de texto de la familia Qwen3.5 (capas Gated DeltaNet combinadas con capas de atención completa con compuerta). La cuantización usa una técnica propia llamada EctoQuant, que combina rotaciones de pesos por bloques (signos aleatorios, Hadamard por bloques y placas de Givens de dos etapas) con GPTQ rotado en las capas de atención y DeltaNet. La segunda build (19 de diciembre de 2026) requantizó esas capas con GPTQ en lugar de redondeo al más cercano, reduciendo la brecha de perplejidad frente a BF16 del +10,5 % al +3,9 %.

Es relevante porque demuestra una cuantización de 4 bits agresiva (4,02 bpw de cuerpo, 4,48 bpw por fichero completo) que cabe en GPUs de gama media manteniendo una calidad aceptable, con runners propios para CUDA y Metal. Sin embargo, el formato `.ecqf` es patentado del autor, el código fuente de conversión no está publicado y la comunidad de uso es nula (0 descargas, 0 likes en el momento de la ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas Gated DeltaNet (lineal/SSM) intercaladas con capas de atención completa con compuerta |
| Parametros totales | 9B (modelo base Qwen3.5-9B); aproximadamente 4.670 millones de valores almacenados en el fichero cuantizado |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según prestaciones medidas por el autor) |
| Tipos de cuantizacion | 4,02 bpw de cuerpo / 4,48 bpw por fichero; MLP 4-bit (grupos de 128, GPTQ rotado); Atención/DeltaNet 4-bit en `v_proj`, primera y dos últimas capas, 3-bit en el resto (GPTQ rotado); cabeza de salida 4-bit round-to-nearest; embeddings 8-bit por fila |
| Idiomas soportados | Inglés (sin datos adicionales de otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ecqf` (formato propietario EctoQuant); no compatible con GGUF, safetensors ni PyTorch |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida: capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) intercaladas con capas de atención completa con compuerta, según describe el autor como "tres capas Gated DeltaNet y una capa de atención completa con compuerta, repetidas". No es un transformer estándar ni un SSM con decodificación puramente lineal; es un diseño mixto que reduce coste de cómputo en secuencias largas sin abandonar la atención completa en capas seleccionadas. El modelo base dispone también de una torre de visión en BF16 (17,98 GiB totales), pero el autor indica que el proceso de cuantización solo ha requerido el modelo de texto.

El proceso de cuantización se realizó en dos fases: primero una conversión con HS-OS v3 (código no publicado) y luego una segunda fase en la que las 104 proyecciones lineales de atención y DeltaNet se requantizaron con GPTQ rotado a partir de los pesos BF16 originales (`Qwen/Qwen3.5-9B` revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). La calibración usó 64 ventanas de entrenamiento de WikiText-2 y 32 ventanas de código fuente Python (384 tokens cada una). Cada tensor rotado (excepto la cabeza de salida) incluye una placa de Givens de dos etapas a ángulo cero, un "slot" que puede modificarse mediante cartuchos `.ecpl` sin recuantizar el modelo. El runner rota el vector de entrada pequeño en lugar de los pesos, lo que evita el coste computacional de rotar matrices completas.

## Capacidades

- Generación de texto en inglés con soporte de modo "thinking" (etiquetas think), cuyo `temperature` recomendado es 1,0, con `top_p` 0,95 y `top_k` 20.
- Razonamiento y matemáticas: la build 2 reporta incrementos de 5 y 6,5 puntos en HumanEval y GSM8K respectivamente respecto a la build 1.
- Generación de código, con verificación de respuestas correctas en tareas de prompt de código, JSON estricto y explicación breve.
- Modo greedy disponible con `temperature: 0`.
- API compatible con OpenAI y Ollama a través del runner CUDA del autor (Windows, RTX 50 series).
- Carga de cartuchos `.ecpl` (por ejemplo `identity.ecpl`, que no altera los pesos y sirve para probar la carga).
- Sin capacidades de visión confirmadas en el fichero cuantizado (la torre de visión del base no se ha convertido).
- Multilingüe no confirmado: la tarjeta solo declara inglés.

## Casos de uso

- Inferencia en GPU consumer: con 4,67 GiB de fichero y 4,71 GiB cargados en memoria GPU, cabe en RTX 5080, GPUs de 8-16 GB y Macs con 16 GB de memoria unificada, lo que permite ejecutar un modelo de 9B localmente sin cuantizaciones más agresivas como Q2 o Q3.
- Servicio de chat local vía OpenAI API: el runner CUDA expone el modelo con API compatible OpenAI y Ollama, lo que permite integrarlo en aplicaciones cliente (interfaces web, plugins de IDE, agentes) en máquinas Windows con RTX 50 series sin infraestructura de servidor.
- Inferencia en Mac Apple Silicon: el runner Metal consume el mismo fichero y mide 38,3 tokens/s de generación y 266 tokens/s de prefill con 7,3 GiB residentes en un M4 Pro de 48 GB a 32.768 tokens de contexto.
- Pruebas de cuantización e investigación: el fichero incluye hashes SHA-256 por tensor y del fichero completo, lo que permite verificar la integridad y comparar la pérdida de calidad frente a BF16 (perplejidad 9,725 frente a 8,944 en WikiText-2, un +8,7 % en la build 1).
- Generación de código asistida en local: la build 2 muestra mejoras de +5 puntos en HumanEval y +6,5 en GSM8K frente a la build 1, con respuestas verificadas en prompts de código y JSON estricto.
- Base para experimentación con cartuchos: el mecanismo `.ecpl` permite inyectar modificaciones sobre las placas de Givens sin recuantizar, útil para experimentos de ajuste ligero o benchmarking controlado (empezando con `identity.ecpl` como control).

## Benchmarks y rendimiento

| Metrica | Valor | Modelo base BF16 |
|---|---|---|
| WikiText-2 perplejidad (primeros 1.024 tokens de test, ventanas de 512) | 9,725 (+8,7 %) | 8,944 |
| Tamaño del fichero | 4,67 GiB | 17,98 GiB (incluye torre de visión) |
| Memoria GPU con el modelo cargado | 4,71 GiB | no disponible |
| Brecha de perplejidad build 2 vs BF16 | +3,9 % | referencia |
| HumanEval (build 2 vs build 1) | +5 puntos | no disponible |
| GSM8K (build 2 vs build 1) | +6,5 puntos | no disponible |

Rendimiento de inferencia (build 1, medido por el autor):

| Plataforma | Prefill | Generación | Memoria |
|---|---|---|---|
| RTX 5080, contexto 32.768 | 1.270-1.430 tokens/s | 112-125 tokens/s | ~6 GiB |
| Apple M4 Pro 48 GB, contexto 32.768 | 266 tokens/s (prompt 982 tokens) | 38,3 tokens/s | 7,3 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,71 GiB con el modelo cargado en RTX 5080; ~6 GiB en GPU a 32.768 tokens de contexto; 7,3 GiB residentes en Mac M4 Pro 48 GB a 32.768 tokens de contexto.
- GPU recomendadas: RTX 50 series (CUDA runner oficial); cualquier GPU con 8-16 GB de VRAM como objetivo declarado.
- GPU consumer: sí, cabe en GPUs de 8-16 GB.
- Apple Silicon: sí, en Macs de 16 GB de memoria unificada o más (medido en M4 Pro de 48 GB).
- Opciones de despliegue: runner CUDA propio (Windows, RTX 50 series) con API OpenAI/Ollama compatible; runner Metal para Apple Silicon. No hay soporte para vLLM, llama.cpp, Ollama estándar ni TGI, ya que el formato `.ecqf` no es GGUF.
- Latencia y throughput: 112-125 tokens/s de generación y 1.270-1.430 tokens/s de prefill en RTX 5080; 38,3 tokens/s de generación y 266 tokens/s de prefill en M4 Pro (build 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-EctoQuant | 9B (4,67 GiB cuantizado) | 32.768 | `.ecqf`, Apache 2.0 (heredada del base) | Hugging Face, runner propio |
| Qwen3.5-9B (BF16 original) | 9B | no disponible | BF16, Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base citado en la tarjeta) | 27B | no disponible | BF16 y EctoQuant v2 | Hugging Face; referencia del autor |
| Alternativas GGUF de Qwen3.5-9B | 9B | no disponible | GGUF, Apache 2.0 (típico) | Hugging Face, llama.cpp |

No se han publicado resultados de benchmarks en la información disponible para comparaciones directas con modelos GGUF u otros cuantizadores; el autor solo reporta perplejidad frente a BF16 y mejoras entre sus propias builds. La tarjeta menciona "GGUF baselines" pero los datos de dicha comparación no aparecen en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no hay información de evaluaciones de sesgo o toxicidad en la documentación del cuantizador ni del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo de texto; no hay evaluación específica.
- Limitaciones de contexto e idioma: la tarjeta solo declara inglés; el contexto medido es de 32.768 tokens y no se documenta si hay soporte efectivo para contextos mayores.
- Formatos no compatibles: `.ecqf` no es GGUF, safetensors ni PyTorch, por lo que no funciona con llama.cpp, vLLM, TGI ni Ollama estándar; requiere el runner propio del autor.
- Reproducibilidad limitada: el código de conversión HS-OS v3 está sin publicar; solo se puede comprobar y ejecutar el fichero, no reconstruirlo desde cero.
- Autenticidad: los ficheros no están firmados; los hashes SHA-256 detectan corrupción accidental pero no sustitución deliberada del fichero completo. El autor recomienda comparar contra los hashes oficiales publicados.
- Pertenece a la comunidad: 0 descargas y 0 likes en la fecha de la ficha; el autor indica que `provenance.hf_revision` es `null` porque la conversión original no registró el commit del base (aunque la revisión sí aparece en `ecqf.source.attention_from`).
- Licencia Apache 2.0 declarada por el cuantizador; el modelo base Qwen3.5-9B debe respetar su propia licencia (no disponible en la información proporcionada).
- Contexto y rendimiento medidos por el propio autor; no hay validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EctoSpace/Qwen3.5-9B-EctoQuant
- Repositorio del formato EctoQuant: https://github.com/EctoSpace/EctoQuant
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Otros enlaces (papers, blogs, demos): no disponible en la información proporcionada.
