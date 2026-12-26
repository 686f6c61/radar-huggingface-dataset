# AmaLS367/Qwen3-0.6B-AmaFloat

## Resumen

Qwen3-0.6B-AmaFloat es un reempaquetado sin perdidas de los pesos BF16 del modelo Qwen3-0.6B de Alibaba Qwen, publicado por el usuario AmaLS367 bajo el formato propietario AmaFloat (extensión `.amaf`). No se trata de un finetune ni de una cuantización: los 311 tensores se conservan bit a bit, de modo que los logits y la perplejidad coinciden exactamente con la ejecución en BF16 del checkpoint original. El objetivo es reducir el tamaño en disco y en VRAM mediante compresión Huffman del byte alto de cada valor BF16, manteniendo el byte bajo en crudo.

El modelo subyacente, Qwen3-0.6B, es un transformer de 0,6 mil millones de parámetros con soporte de etiquetas think para modo de razonamiento y ventana de contexto larga (heredada de la familia Qwen3). La relevancia de este repositorio radica en la propuesta de formato: compresión sin pérdida integrada en el propio kernel GEMV, con mejoras medidas de +13,3 % en velocidad de decodificación y −320 MiB de VRAM en una RTX 3050 Laptop de 4 GB.

El proyecto está orientado a desarrolladores que trabajan con inferencia en GPUs consumer de gama baja y quieren evaluar alternativas de compresión de pesos que no degraden la calidad numérica. Su adopción requiere compilar el runtime propio en Rust, ya que `transformers` y `vLLM` no pueden cargar archivos `.amaf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, modelo base); formato de pesos AmaFloat con compresión Huffman sin pérdidas |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no aplica: los pesos son BF16 sin pérdidas; no se ofrece cuantización |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base Qwen3-0.6B) |
| Formato de pesos | `.amaf` (contenedor AmaFloat, bloque de 4096); `model.safetensors` no incluido, reconstruible con `amafloat decompress` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros entrenado por Alibaba Qwen. La model card de este repositorio no aporta datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), por lo que esa información debe consultarse en la ficha original de Qwen3-0.6B. Aquí el contenido técnico relevante es el formato AmaFloat en sí.

AmaFloat explota la distribución sesgada del byte alto de un valor BF16 (signo + exponente + bit más alto de mantisa, con unos 2,6 bits de entropía en redes entrenadas) frente al byte bajo, que es casi uniforme. El byte alto se codifica con un código Huffman canónico de longitud limitada y el byte bajo se almacena en crudo; la decodificación se hace en registros dentro del GEMV, respetando el mismo orden de evaluación FMA que el kernel BF16 estándar. El resultado es un archivo `.amaf` de 1,015 GB frente a 1,503 GB en `.safetensors` (67,5 %), con verificación bit a bit de los 311 tensores. Opcionalmente, el megakernel `amafloat-run --hz` mantiene los pesos codificados en VRAM y ejecuta todo el paso de decodificación de Qwen3 en un único lanzamiento CUDA.

## Capacidades

- Generación de texto conversacional y continuaciones de texto (`pipeline_tag: text-generation`, tag `conversational`).
- Modo de razonamiento mediante etiquetas think, heredado del modelo base Qwen3.
- Plantilla de chat ChatML soportada por el runtime (`--chat`).
- Multiidioma: no disponible en la información proporcionada (heredado del modelo base Qwen3, cuyas especificaciones de idiomas no se detallan aquí).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales: ninguna adicional más allá del formato de compresión; el runtime `amafloat-run` expone decodificación con batch 1.

## Casos de uso

- Inferencia local en portátiles con GPU de gama de entrada: con 1350 MiB de VRAM totales en una RTX 3050 Laptop de 4 GB y 140,6 tok/s de decodificación, el modelo cabe con holgura en GPUs consumer de 4 GB o superiores, útil para asistentes de escritorio sin conexión.
- Recuperación del checkpoint original: `amafloat decompress` reconstruye `model.safetensors` byte a byte, de modo que se puede usar el modelo con `transformers`, `vLLM` o cualquier runtime que lo cargue, partiendo de 1,015 GB en lugar de 1,503 GB.
- Identificación de la terminal (shell): el modelo base Qwen3-0.6B es reconocido precisamente por su uso como agente de línea de comandos en entornos ligeros; este repack reduce el peso en disco para distribuciones de imagen de contenedor.
- Evaluación de técnicas de compresión de pesos: cualquier investigador puede usar `amafloat verify` y la medición de perplejidad en WikiText-2 (12,5496) como línea base reproducible para comparar otros esquemas de compresión sin pérdidas.
- Prototipado de kernels de decodificación: el repositorio incluye un megakernel persistente en Rust/CUDA que sirve como referencia para implementar GEMV con decodificación Huffman en registros.
- Enseñanza de cuantización frente a compresión sin pérdida: la ficha y el runtime permiten demostrar la diferencia entre reducir bits con pérdida y comprimir bytes sin cambiar logits, con la métrica de perplejidad idéntica como evidencia.

## Benchmarks y rendimiento

Datos publicados por el autor en una NVIDIA GeForce RTX 3050 Laptop GPU (4 GB, sm_86, ~172 GB/s de ancho de banda medido, límite de 40 W):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` | Variacion |
|---|---|---|---|
| Tamano en disco | 1,503 GB | 1,015 GB | 67,5 % |
| Decodificacion (400 tok, 3 ejecuciones intercaladas, GPU a 55 °C) | 124,1 tok/s (124,1–124,2) | 140,6 tok/s (140,0–141,1) | +13,3 % |
| VRAM total | 1670 MiB | 1350 MiB | −320 MiB |
| Pesos GEMV en VRAM | 1137 MiB | 802 MiB | −29 % |
| Perplejidad WikiText-2 (`wiki.test.raw`, 1023 tokens) | 12,5496 | 12,5496 | identica |
| Logits en la ultima posicion | — | bit-identicos | max \|diff\| = 0 |
| Roundtrip de pesos | — | 311/311 tensores | bit-identico |

No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible; al ser un repack sin pérdidas, estos serían idénticos a los de Qwen3-0.6B original.

## Requisitos de hardware

- VRAM: 1350 MiB totales con el megakernel `--hz` (1670 MiB si se decodifica `.amaf` a BF16 en carga); los pesos del GEMV ocupan 802 MiB frente a 1137 MiB en BF16.
- GPU recomendadas: cualquier NVIDIA con compute capability sm_86 o superior; las mediciones se hicieron en una RTX 3050 Laptop de 4 GB.
- Cabe en GPUs consumer: sí, en modelos con 4 GB o más de VRAM (RTX 3050/3060, etc.). No se reportan datos para GPUs sin CUDA (ROCm, Metal, CPU no soportados por el megakernel).
- Despliegue: runtime propio `amafloat-run` (decodificación con batch 1, pesos codificados en VRAM con `--hz` o decodificados en carga sin `--hz`). `transformers`, `vLLM`, `llama.cpp`, `Ollama` y `TGI` no pueden leer `.amaf`; para esos backends es necesario decompress a `model.safetensors`.
- Latencia y throughput: 140,6 tok/s de decodificación en RTX 3050 Laptop 4 GB con `--hz` (124,1 tok/s en BF16). No se reporta latencia de prefill ni throughput con batch mayor que 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Compresion | Velocidad (RTX 3050 L) | Licencia | Runtime soportado |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B-AmaFloat | 0,6 B | no disponible | `.amaf` | 67,5 % de BF16, sin perdidas | 140,6 tok/s | Apache 2.0 | solo AmaFloat (`amafloat-run`) |
| Qwen3-0.6B (original) | 0,6 B | no disponible | `.safetensors` BF16 | — | 124,1 tok/s | Apache 2.0 | transformers, vLLM, llama.cpp, Ollama, TGI |
| Qwen3-0.6B en GGUF Q8_0 (referencia de cuantizacion) | 0,6 B | no disponible | GGUF | ~8 bits por peso | no disponible | Apache 2.0 | llama.cpp, Ollama |

Los datos de la fila GGUF son orientativos y no estan publicados en la informacion proporcionada; la comparativa completa entre los seis modelos del proyecto está enlazada en `docs/model-benchmarks.md` del repositorio GitHub de AmaFloat.

## Limitaciones y advertencias

- `transformers` y `vLLM` no pueden leer archivos `.amaf`; es necesario usar el runtime AmaFloat o ejecutar `amafloat decompress` antes.
- El megakernel requiere GPU NVIDIA con compute capability sm_86 o superior y trabaja con batch 1.
- Es un reempaquetado sin pérdidas, no un finetune: los pesos y la licencia son los del modelo base Qwen3-0.6B.
- Riesgo de alucinación y sesgos: los del modelo base Qwen3-0.6B, no mitigados por el formato; con 0,6 B de parámetros el riesgo de alucinación es elevado en tareas de conocimiento abierto.
- No se incluye `model.safetensors` en el repositorio; el checkpoint original debe reconstruirse byte a byte con `amafloat decompress`.
- Al ser un modelo de 0,6 B, su capacidad de razonamiento, código y matemáticas es limitada en comparación con modelos de mayor tamaño de la misma familia.
- El repositorio tiene 110 descargas y 0 likes, con licencia Apache 2.0 heredada del modelo base; no hay informes de auditoría de seguridad ni de sesgo.
- No se ofrece cuantización adicional (4-bit, 8-bit); el único formato disponible es BF16 comprimido sin pérdidas.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Qwen3-0.6B-AmaFloat
- Repositorio GitHub de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Benchmarks de modelos del proyecto: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
