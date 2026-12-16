# litert-community/Qwen3.5-4B-3D-Coder

## Resumen

Qwen3.5-4B-3D-Coder (LiteRT-LM) es una conversión del modelo `ccore/Qwen3.5-4B-3D-Coder` al formato `.litertlm` de LiteRT-LM, realizada por la comunidad `litert-community` para su ejecución en dispositivos (*on-device* y *edge*). El modelo original es un ajuste fino de vista previa temprana de `Qwen/Qwen3.5-4B`, desarrollado por CCORE para generación de código con especialización en escenas 3D interactivas en Three.js: a partir de la descripción de una escena, produce un único archivo HTML autocontenido.

La arquitectura subyacente es la de Qwen3.5-4B: 32 capas de decodificador que repiten tres capas Gated DeltaNet (atención lineal) por cada capa de atención completa, tamaño oculto de 2560, 16 cabezas de consulta y 4 cabezas KV de 256 dimensiones en las capas de atención completa, y un vocabulario ligado de 248.320 entradas. La conversión incluye únicamente el decodificador de texto (la torre de visión no se convirtió) y se distribuye en dos variantes cuantizadas en int4 mixto con cachés KV de 16.384 y 32.768 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de código especializado en 3D en hardware de consumo (por ejemplo, CPU de un Apple M4 Max a 14,8 tok/s) sin necesidad de GPU de datacenter, con soporte de *tool calling* declarado en los metadatos de LiteRT-LM v0.19.0. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 capas de decodificador con patrón 3:1 de Gated DeltaNet (atención lineal) y atención completa |
| Parametros totales | No disponible (modelo base de 4B según el nombre; no se detalla el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (archivo `ekv16384`) o 32.768 tokens (archivo `ekv32768`) |
| Tipos de cuantizacion | int4 blockwise-32 (min-max) en capas lineales; int8 per-channel en embedding y capa de salida (ligados); 48 proyecciones `in_proj_a`/`in_proj_b` de Gated DeltaNet en float32; activaciones GPU en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base está en safetensors, pero esta conversión no los incluye |
| Tamano del repo | 16,4 GB (incluye ambos archivos y metadatos) |
| Tamano de los archivos | 2.711 MB (16K) y 2.768 MB (32K) |
| Libreria | litert-lm |
| Pipeline | text-generation |
| Modelo base | ccore/Qwen3.5-4B-3D-Coder (relación: quantized) |
| Descargas / Likes | 1.218 descargas / 14 likes |
| Fecha de creacion | 2026-11-02 |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3.5-4B: un transformer de 32 capas de decodificador que intercala tres capas de Gated DeltaNet (atención lineal, con estado recurrente) por cada capa de atención completa. Las capas de atención completa usan 16 cabezas de consulta y 4 cabezas KV de 256 dimensiones, con tamaño oculto de 2560 y vocabulario ligado de 248.320 entradas. Esta combinación reduce el coste de atención en contextos largos manteniendo capacidad de recuperación exacta en las capas de atención completa.

El ajuste fino del modelo original (CCORE) consistió en *full fine-tuning* de los parámetros del lenguaje con el codificador de visión congelado, seguido de una etapa corta de LoRA, sobre el dataset `ccore/ThreeJS-3D-Scenes`: 3.933 escenas de entrenamiento (cada una con un prompt, una traza de razonamiento completa y la respuesta HTML completa) y 213 escenas de validación excluidas de la actualización de pesos. La conversión a LiteRT-LM se realizó con `litert-torch` (commit 115a1360) y el parche de Qwen3.5 de `hf-to-litertlm`, para LiteRT-LM 0.19.0.

Innovaciones técnicas destacables de esta conversión: cuantización mixta int4/int8 con proyecciones DeltaNet en fp32 para preservar precisión en el estado recurrente; metadatos de *tool calling* compatibles con la configuración `models/qwen3_5` de LiteRT-LM v0.19.0 (`supports_function_calling: true`); y plantilla con *thinking* desactivado de forma forzada (etiquetas think vacías, `supports_thinking: false`), de modo que `enable_thinking` no altera el comportamiento.

## Capacidades

- Generación de código, con especialización en JavaScript y escenas 3D interactivas en Three.js: a partir de una descripción de escena genera un archivo HTML autocontenido.
- Generación de texto general en el dominio de código y descripciones técnicas.
- Soporte de *tool calling* / *function calling*: los metadatos declaran `supports_function_calling: true` y LiteRT-LM 0.19.0 devuelve las llamadas como llamadas estructuradas (3 de 3 prompts de herramienta verificados por archivo).
- Capacidad de *reasoning* multietapa: el modelo base incluye trazas de razonamiento en el dataset, pero esta conversión no expone modo *thinking* (plantilla con etiquetas think vacías).
- Capacidades multilingües: no disponibles (no se declaran idiomas en la ficha).
- Capacidades de visión: no disponibles en esta conversión (la torre de visión no se convirtió; texto entra, texto sale).
- Ejecución en dispositivos *edge* mediante LiteRT-LM, con dos configuraciones de caché KV (16K y 32K).

## Casos de uso

- Generación de escenas 3D interactivas en Three.js: el modelo recibe una descripción textual de una escena y devuelve un HTML autocontenido con el código Three.js completo. Es su caso de uso principal y para el que fue ajustado; el archivo de 32K cubre todas las escenas de validación del dataset (la más larga requiere 26.147 tokens).
- Asistentes de prototipado 3D en el navegador: integrado en una aplicación web o extensión, permite a diseñadores y desarrolladores describir una escena y obtener un prototipo ejecutable sin escribir JavaScript manualmente.
- Herramientas de autoría para educación y demostraciones: generación de escenas didácticas de geometría, física o visualización de datos en Three.js a partir de una descripción en lenguaje natural, ejecutables localmente sin conexión.
- Automatización de *tool calling* en pipelines de código: gracias a `supports_function_calling: true`, el modelo puede invocar herramientas (por ejemplo, validadores de HTML, linters de JavaScript o renderizadores headless) en flujos agénticos de generación y verificación de código.
- Ejecución en dispositivos sin GPU de datacenter: en un Apple M4 Max (CPU) el archivo de 16K decodifica a 14,8 tok/s con `litert-lm` 0.19.0; en GPU con el CLI C++ y `--sampler_handles_input=false` alcanza 48,2 tok/s. Adecuado para aplicaciones de escritorio o *edge* con requisitos de privacidad.
- Generación de código en entornos con restricciones de red o privacidad: al ejecutarse localmente con pesos de 2,7 GB, permite generar código sin enviar prompts a servicios en la nube, con licencia Apache-2.0 para uso comercial.
- Evaluación y *benchmarking* de modelos *on-device*: sirve como referencia para medir el rendimiento de LiteRT-LM en tareas de código estructurado y comparar rutas de ejecución (CPU frente a GPU, paquete PyPI frente a CLI C++).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas de rendimiento de inferencia y de calidad en tareas del dataset:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion (16K, CPU) | 14,8 tok/s | Mac Studio Apple M4 Max, CPU, `litert-lm` 0.19.0, prefill 1.024 tokens, 256 generados, 2026-11-02 |
| Decodificacion (32K, CPU) | 10,9 tok/s | Mac, CPU, `litert-lm` 0.19.0 |
| Decodificacion (16K, GPU) | 48,2 tok/s | Mac GPU, CLI C++ con `--sampler_handles_input=false` |
| Velocidad relativa 16K vs 32K | ~1,35x mas rapido el 16K | Mac CPU y Mac GPU |
| Escenas de validacion que caben en contexto | 172/213 en 16K; 213/213 en 32K | Con system prompt y respuesta de referencia; la mas larga requiere 26.147 tokens |
| Verificacion de escenas (GPU, CLI C++) | 4/7 escenas | Mismo resultado para ambos archivos; el modelo PyTorch fp16 paso 4 de las mismas 7 |
| Verificacion de escenas (CPU, paquete PyPI) | 3/6 escenas (32K) | El modelo PyTorch fp16 paso 4 de las mismas 6 |
| Preguntas cortas (16K, CPU) | 7/8 respondidas | Paquete `litert-lm` en Mac CPU |
| Tool calling | 3/3 prompts por archivo | `litert-lm` 0.19.0, Mac CPU, Python API, greedy, proceso nuevo por prompt |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los archivos pesan 2.711 MB (16K) y 2.768 MB (32K); el consumo en CPU requiere al menos ~3 GB de RAM más el overhead del runtime LiteRT-LM.
- GPU recomendadas: no se especifican GPU de datacenter; la model card documenta ejecución en Apple M4 Max (CPU y GPU). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de pesos (2,7 GB), aunque no se han publicado pruebas en GPUs NVIDIA.
- Opciones de despliegue: LiteRT-LM 0.19.0 (paquete `litert-lm` en PyPI para CPU; CLI C++ `litert_lm_advanced_main` para GPU en Mac con `--sampler_handles_input=false`); paquete Swift de LiteRT-LM (no probado con estos archivos). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.litertlm`.
- Latencia y throughput: 14,8 tok/s (16K, CPU, M4 Max), 10,9 tok/s (32K, CPU), 48,2 tok/s (16K, GPU con CLI C++ y flag). Con el paquete PyPI en GPU de Mac, la ruta por defecto rompe código largo (6 de 10 respuestas de escena del archivo 32K con error de sintaxis; 3 de 3 del 16K).
- Nota importante: en Mac con el paquete `litert-lm`, usar CPU; en GPU, solo el CLI C++ con `--sampler_handles_input=false`. En el paquete PyPI y en el paquete Swift no hay ajuste que cambie la ruta por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-3D-Coder (LiteRT-LM, este) | ~4B (no detallado) | 16K / 32K | `.litertlm` | Apache-2.0 | Solo texto; thinking desactivado; tool calling en metadatos |
| ccore/Qwen3.5-4B-3D-Coder (original) | ~4B | No disponible | safetensors (presumible) | Apache-2.0 | Incluye torre de visión; modelo base de esta conversión |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | safetensors | Apache-2.0 | Modelo generalista sin ajuste a Three.js/3D |
| Modelos de código on-device de ~3-4B (p. ej. variantes LiteRT-LM de la familia Qwen) | ~3-4B | Variable | `.litertlm` | Variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Solo texto: la torre de visión no se convirtió; el modelo no procesa imágenes.
- Sin modo *thinking*: la plantilla escribe etiquetas think vacías y `supports_thinking: false`; `enable_thinking` no tiene efecto. El modelo no genera trazas de razonamiento aunque el dataset de entrenamiento las incluya.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en tareas de código, las respuestas pueden contener errores de sintaxis o lógica no detectados (se observaron errores de sintaxis en la ruta GPU por defecto del paquete PyPI).
- Límite de contexto: si la respuesta alcanza el final de la caché KV, se detiene sin error y sin cerrar `</html>` (observado en el archivo 16K con `max_num_tokens=600`). El archivo 16K no cubre 41 de las 213 escenas de validación del dataset.
- Idiomas: no se declaran idiomas soportados; el ajuste fino se realizó sobre prompts y respuestas en inglés presumiblemente, pero no se confirma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo es un ajuste fino no oficial de Qwen; verificar las condiciones del modelo base y del dataset `ccore/ThreeJS-3D-Scenes`.
- Caveats de producción: en Mac, la ruta GPU por defecto del paquete `litert-lm` (y del paquete Swift) rompe código largo; usar CPU o el CLI C++ con `--sampler_handles_input=false`. No hay soporte documentado para servidores de inferencia estándar (vLLM, TGI, Ollama).
- Es una vista previa temprana (*early-preview*) del ajuste fino de CCORE; no es una versión oficial de Qwen.
- El repositorio pesa 16,4 GB aunque los archivos de modelo suman ~5,5 GB; el resto corresponde a artefactos de conversión y metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3.5-4B-3D-Coder
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Informe técnico: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder/blob/main/Qwen3.5-4B-3D-Coder_Technical_Report.pdf
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Configuración Qwen3.5 en LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/blob/v0.19.0/models/qwen3_5/LlmMetadataProto.pbtext
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
