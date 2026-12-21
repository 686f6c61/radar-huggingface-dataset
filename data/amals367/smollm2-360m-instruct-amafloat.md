# AmaLS367/SmolLM2-360M-Instruct-AmaFloat

## Resumen

SmolLM2-360M-Instruct-AmaFloat es una redistribución del checkpoint SmolLM2-360M-Instruct de HuggingFaceTB, empaquetado en el formato propietario `.amaf` del proyecto AmaFloat. No es un finetune ni una cuantización: los pesos BF16 se almacenan con compresión sin pérdida (codificación Huffman canónica del byte alto de cada BF16 y byte bajo en crudo), de modo que la decodificación reproduce bit a bit los tensores originales. El autor es AmaLS367 y la librería asociada es `amafloat`, un runtime escrito en Rust con kernels CUDA.

El interés de esta ficha no está en el modelo base —un transformer denso de 360 millones de parámetros con contexto de 8.192 tokens, ya conocido— sino en el contenedor: reduce el checkpoint de 723,7 MB a 486,9 MB (67,3 %) y, en modo `--hz` con el megakernel persistente, baja el uso de VRAM de 934 MiB a 774 MiB (−160 MiB) manteniendo la perplejidad idéntica (9,1807 en WikiText-2) y una velocidad de decodificación prácticamente igual (193,2 frente a 193,9 tok/s en una RTX 3050 Laptop de 4 GB).

Es relevante ahora porque demuestra una vía poco explorada para reducir huella de memoria en inferencia local sin asumir pérdida de calidad: compresión lossless de pesos acoplada al kernel GEMV, en lugar de cuantización con calibración. La contrapartida es que el formato `.amaf` solo lo lee el runtime AmaFloat; `transformers` y vLLM no pueden cargarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), denso |
| Parametros totales | 360 millones (modelo base SmolLM2-360M-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (modelo base) |
| Tipos de cuantizacion | No es cuantizacion: BF16 sin pérdida en contenedor `.amaf` (compresión Huffman del byte alto). El checkpoint original puede reconstruirse byte a byte con `amafloat decompress` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (contenedor AmaFloat, block size 4096); el `model.safetensors` original no se incluye en el repo |

Datos adicionales del repo: tamaño total 0,5 GB, 102 descargas, 0 likes, creado el 2026-12-08 y actualizado el 2026-12-19. El archivo `model.amaf` ocupa 486,9 MB frente a los 723,7 MB del BF16 en safetensors.

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-360M-Instruct, un transformer decoder-only denso de la familia Llama con 360 millones de parámetros, afinado para instrucciones y conversación con plantilla ChatML. Los detalles de composición del dataset y del proceso de alineamiento (RLHF/DPO) corresponden al modelo base y no se documentan en esta model card; no están disponibles en la información proporcionada.

La innovación técnica de esta variante es exclusivamente de representación de pesos. Un valor BF16 se descompone en byte alto (signo, exponente y bit superior de mantisa) y byte bajo (cola de mantisa). El byte alto presenta una distribución muy sesgada en redes entrenadas (aproximadamente 2,6 bits de entropía), por lo que AmaFloat lo codifica con un código Huffman canónico de longitud limitada y deja el byte bajo en crudo. La decodificación se realiza en registros dentro del GEMV, respetando el mismo orden de evaluación FMA que el kernel BF16 plano, lo que garantiza logits idénticos bit a bit. El comando `amafloat verify` decodifica los 290 tensores y comprueba la reconstrucción exacta. El megakernel persistente (`amafloat-run --hz`) mantiene los pesos codificados en VRAM y ejecuta todo el paso de decodificación de Llama en un único lanzamiento CUDA.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML (flag `--chat`).
- Razonamiento básico y respuesta a instrucciones, heredados del ajuste instruct de SmolLM2-360M.
- Generación de código y matemáticas de complejidad baja, limitada por el tamaño de 360M parámetros.
- Compresión y descompresión sin pérdida de pesos BF16 mediante las herramientas `amafloat` y `amafloat decompress`.
- Verificación de integridad bit a bit de los 290 tensores con `amafloat verify`.
- Inferencia acelerada por GPU con el megakernel `amafloat-run --hz` (un solo lanzamiento CUDA por paso de decode).
- No dispone de visión, audio, tool calling documentado ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia local en GPU de gama baja: el modelo cabe en 774 MiB de VRAM en modo `--hz`, lo que permite ejecutarlo en tarjetas de 4 GB como la RTX 3050 Laptop usada en los benchmarks, dejando margen para el contexto y el resto del pipeline.
- Despliegue en entornos con almacenamiento o ancho de banda limitado: el contenedor `.amaf` reduce el checkpoint un 32,7 % (486,9 MB frente a 723,7 MB), útil para distribuir el modelo en imágenes de contenedor o dispositivos embebidos.
- Prototipado de asistentes conversacionales en inglés: con `--chat` y la plantilla ChatML, sirve para pruebas de diálogo multi-turno en un entorno de desarrollo antes de escalar a un modelo mayor.
- Validación de técnicas de compresión de pesos: el par de comandos `amafloat verify` y `amafloat decompress` permite auditar que una compresión lossless reproduce exactamente el checkpoint original, como banco de pruebas para investigación en representación de pesos.
- Generación de texto en pipelines de CI con requisitos de reproducibilidad: al ser bit-exacto respecto al BF16, los logits y la perplejidad son idénticos, de modo que los tests de regresión numérica no se ven afectados por el cambio de formato.
- Restauración a safetensors para otros runtimes: `amafloat decompress` reconstruye `model.safetensors` byte a byte, permitiendo usar el modelo en `transformers`, vLLM o llama.cpp tras la conversión.
- Evaluación comparativa de kernels GEMV: el megakernel persistente con pesos Huffman en VRAM sirve para medir el coste de decodificación en registros frente a un kernel BF16 convencional en el mismo hardware.

## Benchmarks y rendimiento

Datos medidos en NVIDIA GeForce RTX 3050 Laptop GPU (4 GB, sm_86, ~172 GB/s de pico medido, límite de 40 W):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` | Delta |
|---|---|---|---|
| Tamano en disco | 723,7 MB | 486,9 MB | 67,3 % |
| Roundtrip | — | Bit-identical, 290 tensores | — |
| Decode (400 tok, 3 runs intercalados, GPU a 55 °C) | 193,9 tok/s (193,6–194,6) | 193,2 tok/s (187,3–196,2) | −0,4 % |
| VRAM total | 934 MiB | 774 MiB | −160 MiB |
| Pesos GEMV en VRAM | 690 MiB | 525 MiB | −24 % |
| Perplejidad WikiText-2 (`wiki.test.raw`, 1023 tokens) | 9,1807 | 9,1807 | Idéntica |
| Logits en última posición | — | Bit-identical | max abs(diff) = 0 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 774 MiB en modo `--hz` (medido); 934 MiB si se decodifica a BF16 en carga (`--weights model.amaf` sin `--hz`).
- GPU recomendadas: cualquier NVIDIA con compute capability sm_86 o superior (Ampere en adelante). El benchmark se realizó en una RTX 3050 Laptop de 4 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más con sm_86+.
- Opciones de despliegue: runtime AmaFloat (`amafloat-run --hz` para megakernel; `amafloat decompress` para regenerar safetensors y usar `transformers`, vLLM o llama.cpp). `transformers` y vLLM no leen `.amaf` directamente.
- Latencia y throughput: 193,2 tok/s de decodificación en RTX 3050 Laptop con `--hz`, frente a 193,9 tok/s en BF16. El ahorro es de disco y VRAM, no de velocidad: en un modelo tan pequeño los GEMV son cortos y dominan los costes fijos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct (original) | 360M | 8.192 | safetensors (BF16) | Apache 2.0 | Referencia bit-exacta; 723,7 MB en disco, 934 MiB VRAM |
| SmolLM2-360M-Instruct-AmaFloat | 360M | 8.192 | `.amaf` | Apache 2.0 | Mismos pesos comprimidos sin pérdida; 486,9 MB, 774 MiB VRAM con `--hz` |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 | safetensors (BF16/GGUF) | Apache 2.0 | Alternativa de tamaño cercano con contexto mayor |
| Llama-3.2-1B-Instruct | 1.200M | 131.072 | safetensors (BF16/GGUF) | Llama 3.2 Community License | Mayor capacidad, licencia con restricciones |

La comparativa de rendimiento frente a Qwen2.5-0.5B o Llama-3.2-1B no está disponible en la información proporcionada: los únicos datos numéricos publicados son los de compresión, VRAM, velocidad de decode y perplejidad frente al propio BF16.

## Limitaciones y advertencias

- `transformers` y vLLM no pueden leer `.amaf`; es necesario usar el runtime AmaFloat o descomprimir a safetensors.
- El megakernel requiere GPU NVIDIA con sm_86+; no hay soporte documentado para CPU, AMD u otras arquitecturas.
- El modelo solo soporta inglés (`en`); el rendimiento en castellano no está garantizado.
- Con 360M parámetros, el riesgo de alucinación y de errores en razonamiento multi-paso o matemáticas es alto; no es adecuado para tareas que exijan fiabilidad factual.
- El modelo base puede presentar sesgos heredados de los datos de entrenamiento de SmolLM2; la model card no documenta evaluaciones de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de SmolLM2-360M-Instruct conviene revisar también las condiciones del modelo base.
- El repositorio no incluye `model.safetensors`; sin ejecutar `amafloat decompress` no se puede usar el checkpoint en otros runtimes.
- El proyecto AmaFloat es de un autor individual y el modelo tiene 102 descargas y 0 likes, por lo que el soporte de la comunidad y la madurez del runtime son limitados.
- La fecha de creación del repo (2026-12-08) es posterior a la fecha actual; conviene verificar la procedencia del artefacto antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/SmolLM2-360M-Instruct-AmaFloat
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio GitHub de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Benchmarks de los seis modelos del proyecto: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Licencia del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
