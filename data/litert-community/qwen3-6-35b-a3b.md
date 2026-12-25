# litert-community/Qwen3.6-35B-A3B

## Resumen

Qwen3.6-35B-A3B en formato LiteRT-LM es una conversión comunitaria del modelo MoE Qwen/Qwen3.6-35B-A3B publicada por litert-community, pensada para ejecutarse con el runtime LiteRT-LM (Google) en GPU mediante WebGPU/Metal y en CPU. El modelo original es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que permite una decodificación muy rápida pese al tamaño del checkpoint. Esta conversión fija la ventana de contexto en 4.096 tokens y ofrece variantes solo de texto y multimodales (texto + una imagen).

La relevancia de esta release está en el despliegue local: los archivos `.litertlm` están cuantizados (int8 por canal en expertos y capas lineales, con router y algunas puertas en fp32) y se ejecutan con `litert-lm` 0.20.0 sin necesidad de servidores GPU propietarios. El autor reporta, en un Apple M4 Max de 128 GB, 81,574 tok/s de decodificación y 1.493,784 tok/s de prefill con el archivo int8 de GPU a través de WebGPU (medición del 2026-11-24).

La licencia heredada es Apache 2.0 y el repo cuenta con 1.527 descargas y 237,5 GB de tamaño total, repartidos en seis ficheros de entre 36,43 GB y 43,01 GB. No se publican benchmarks de calidad en la información disponible; las únicas cifras oficiales son de rendimiento y de precisión funcional puntual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención lineal y atención estándar (según referencias a "linear-attention layers" en la model card) |
| Parámetros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parámetros activos | A3B según nomenclatura del modelo base (no se detalla el número exacto en la información disponible) |
| Longitud de contexto | 4.096 tokens (sufijo `ekv4096` en todos los ficheros); una imagen de 512×512 consume 256 tokens |
| Tipos de cuantización | int8 por canal en expertos y capas lineales; router, puerta del experto compartido y tabla de tokens en fp32; variantes `mixed_int8` (expertos int8, resto fp32) y codificador de visión con pesos fp16 + adaptador int8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); requiere LiteRT-LM 0.20.0 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con capas de atención lineal combinadas con atención estándar; la model card menciona explícitamente "linear-attention layers" al advertir sobre el token `<|endoftext|>`, que esas capas interpretan como relleno. El checkpoint original se ha convertido a LiteRT-LM en seis variantes dirigidas a distintos backends: GPU por WebGPU (activaciones fp16), GPU por Metal con LiteRT-LM compilado desde fuente (activaciones fp32), CPU (activaciones fp32) y dos variantes multimodales que añaden un codificador de visión con pesos fp16 y un adaptador int8. Para los ficheros int8 de GPU, los pesos de normalización q/k se verificaron frente al modelo fuente aplicando una permutación de rotación parcial.

No hay información sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en la documentación proporcionada. Tampoco se documentan innovaciones de decodificación especulativa. La model card advierte de una limitación técnica del runtime: en el código LiteRT `bf49eb62` (referenciado en el WORKSPACE de LiteRT-LM 0.20.0), la cuantización de activaciones en tiempo de ejecución de XNNPACK no se aplica a los decodificadores de texto de los ficheros de CPU, lo que puede afectar a la precisión.

## Capacidades

- Generación de texto en inglés con modo de razonamiento: la CLI imprime el pensamiento del modelo entre etiquetas think antes de la respuesta final.
- Aritmética y razonamiento básico (el ejemplo oficial resuelve "What is 17 + 25?" con respuesta 42).
- Comprensión de una imagen por prompt en las variantes `vl` (p. ej., clasificar una foto de 512×512 como "Cat").
- Ejecución local en GPU mediante WebGPU o Metal y en CPU multihilo (`--cpu-thread-count`).
- API de ejecución de un solo turno con control de muestreo (`--top-k 1`, `--cache no` en los ejemplos).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni otros idiomas distintos del inglés.

## Casos de uso

- Asistente local en Mac con GPU: usar el fichero `int8_gpu_afp32_ekv4096` en Metal o `int8_gpu_ekv4096` en WebGPU para respuestas interactivas con 81,574 tok/s de decodificación en un M4 Max, sin depender de la nube.
- Clasificación y triaje de imágenes simples: las variantes `vl` permiten etiquetar una imagen por prompt (por ejemplo, identificar el animal o el objeto principal) en local, con un coste de 256 tokens por imagen de 512×512 dentro de la ventana de 4.096.
- Procesamiento por lotes en CPU: los ficheros `mixed_int8_cpu` de 42,15 GB y 43,01 GB permiten ejecutar el modelo en servidores sin GPU usando 12 hilos, útil para tareas offline de resumen o extracción de texto en inglés.
- Pruebas de concepto de modelos MoE en dispositivos: validar el comportamiento de una arquitectura 35B-A3B con 3B activos en entornos WebGPU antes de invertir en infraestructura GPU mayor.
- Evaluación de cuantización en producción: comparar las variantes `int8` y `mixed_int8` (y fp16 frente a fp32 en activaciones) sobre las mismas preguntas para medir el impacto de la cuantización en la calidad y en el bucle de pensamiento.
- Integración en herramientas de escritorio con Python 3.10+: empaquetar `litert-lm` 0.20.0 en una aplicación de escritorio que llame al CLI o a su API para generación de texto en inglés con ventana reducida de 4.096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas reportadas son de rendimiento en hardware concreto:

| Métrica | Valor | Condiciones |
|---|---|---|
| Decodificación | 81,574 tok/s | Apple M4 Max, 128 GB, LiteRT-LM 0.20.0, archivo `int8_gpu`, WebGPU, medido el 2026-11-24 |
| Prefill | 1.493,784 tok/s | Mismas condiciones |
| Precisión funcional | Respuesta "42" a "What is 17 + 25?" | Ejemplo oficial con `--top-k 1 --cache no` |
| Precisión multimodal | Respuesta "Cat" a una foto de 512×512 de un gato | Variantes `vl`, GPU WebGPU y CPU |

## Requisitos de hardware

- VRAM/RAM: los ficheros ocupan entre 36,43 GB (`int8_gpu`, `int8_gpu_afp32`) y 43,01 GB (`vl_mixed_int8_cpu`); se necesita memoria unificada o RAM suficiente para el fichero más las activaciones (los ficheros que piden fp32 son los más exigentes).
- GPU recomendadas: el autor solo ha medido en un Apple M4 Max de 128 GB; no se han probado Android GPU, Android CPU ni iOS/iPhone.
- GPU de consumo: no hay datos de ejecución en RTX 4090 u otras GPU de consumo; el backend documentado es WebGPU/Metal sobre macOS.
- Despliegue: runtime LiteRT-LM 0.20.0 (`pip install litert-lm==0.20.0`, Python 3.10+; probado con Python 3.13). Para Metal hay que compilar LiteRT-LM desde fuente con el acelerador Metal. LiteRT-LM 0.19.1 y 0.19.2 fallan en la operación `moe` porque sus kernels rechazan SiLU, que usan los expertos de estos ficheros.
- Latencia y throughput: 81,574 tok/s de decodificación y 1.493,784 tok/s de prefill en M4 Max con el fichero int8 de GPU por WebGPU; no hay cifras para CPU ni para otras GPU.
- Advertencia de backend: en Metal, el fichero int8 de GPU pide activaciones fp16 y, según el autor, el pensamiento del modelo alcanzó el límite de 2.048 tokens en 12 de 12 ejecuciones de una de las 12 preguntas de control; por eso recomienda usar los ficheros `_afp32_` en Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (LiteRT-LM) | 35B totales, ~3B activos | 4.096 tokens en esta conversión | `.litertlm`, LiteRT-LM 0.20.0 | Apache 2.0 | Hugging Face, 1.527 descargas |
| Qwen/Qwen3.6-35B-A3B (original) | 35B totales, ~3B activos | No disponible en la documentación proporcionada | Pesos originales (no especificado) | Apache 2.0 | Hugging Face |
| Otras conversiones LiteRT-LM de modelos MoE | No disponible | No disponible | `.litertlm` | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar la calidad de esta conversión frente al modelo original ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo inglés: la model card declara `language: en`; no hay evidencia de calidad multilingüe.
- Contexto limitado a 4.096 tokens en todas las variantes, muy por debajo de las ventanas habituales de modelos comparables; además, una imagen de 512×512 consume 256 tokens.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; el modo de razonamiento puede entrar en bucles, como muestra el caso del tope de 2.048 tokens en Metal con el fichero int8 de GPU.
- Token especial: no incluir `<|endoftext|>` en el prompt de los cuatro ficheros de texto, porque las capas de atención lineal lo interpretan como relleno.
- Compatibilidad estricta: requiere LiteRT-LM 0.20.0 o superior; las versiones 0.19.1 y 0.19.2 fallan por el kernel `moe` con SiLU.
- Precisión en CPU: en LiteRT `bf49eb62`, la cuantización de activaciones de XNNPACK no se aplica al decodificador de texto de los ficheros de CPU; el autor no verificó la wheel 0.20.0 al respecto.
- Cobertura de plataformas: solo medido en macOS de sobremesa; sin datos para Android, iOS, GPU de consumo NVIDIA/AMD ni servidores.
- Licencia Apache 2.0: permite uso comercial, pero la conversión es comunitaria (litert-community) y no está respaldada por el autor del modelo original; conviene verificar el fichero LICENSE vinculado al modelo base.
- Tamaño de repositorio de 237,5 GB: la descarga completa de todas las variantes es costosa; hay que seleccionar un único fichero según el backend.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Detalles técnicos (GPU files, accuracy, build the runtime): https://huggingface.co/litert-community/Qwen3.6-35B-A3B/blob/main/DETAILS.md
- Ficheros:
  - https://huggingface.co/litert-community/Qwen3.6-35B-A3B/blob/main/qwen36_35b_a3b_int8_gpu_ekv4096.litertlm
  - https://huggingface.co/litert-community/Qwen3.6-35B-A3B/blob/main/qwen36_35b_a3b_mixed_int8_cpu_ekv4096.litertlm
  - https://huggingface.co/litert-community/Qwen3.6-35B-A3B/blob/main/qwen36_35b_a3b_vl_int8_gpu_afp32_ekv4096.litertlm
  - https://huggingface.co/litert-community/Qwen3.6-35B-A3B/blob/main/qwen36_35b_a3b_vl_mixed_int8_cpu_ekv4096.litertlm
