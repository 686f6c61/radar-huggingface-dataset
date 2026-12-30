# eigensmith/Qwen3-8B-Base-NanoQuant-1bit-gsm8k-calib

## Resumen

Qwen3-8B-Base-NanoQuant-1bit-gsm8k-calib es una compresión experimental del modelo Qwen/Qwen3-8B-Base realizada por el usuario eigensmith aplicando NanoQuant, una técnica de cuantización extrema de Samsung Labs (licencia Apache-2.0). La compresión lleva los pesos del decodificador a 0,99 bits por peso, manteniendo embeddings y cabeza de salida en 16 bits, lo que reduce el modelo a 3,35 GB (3,4 GB en el repositorio de Hugging Face).

El modelo se calibra con 128 muestras de 2048 tokens del conjunto GSM8K (seed 0). El autor advierte explícitamente que la capacidad lingüística general está gravemente degradada (perplejidad de 139,03 en WikiText-2), aunque conserva un rendimiento notable en GSM8K (57,1% en modo estricto). Es relevante como experimento de cuantización de 1 bit en un modelo de 8.000 millones de parámetros y como caso de estudio sobre el trade-off entre compresión extrema y calidad.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3-8B-Base, transformador denso) |
| Parámetros totales | no disponible (modelo base de 8.000 millones; el repositorio ocupa 3,4 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card) |
| Tipos de cuantización | NanoQuant a 1 bit (0,99 bits por peso en el decodificador); embeddings y cabeza de salida en 16 bits |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3,4 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo es una compresión post-entrenamiento del checkpoint Qwen/Qwen3-8B-Base mediante NanoQuant (Samsung Labs, Apache-2.0) en su configuración de 1 bit, con 0,99 bits por peso del decodificador. Embeddings y cabeza de salida se mantienen en 16 bits. La calibración utilizó 128 muestras de GSM8K de 2048 tokens cada una, con semilla 0. No se dispone de información sobre otros detalles arquitectónicos del modelo base ni sobre si hubo entrenamiento adicional más allá del proceso de cuantización de NanoQuant.

La evaluación se realizó con lm_eval 0.4.13: GSM8K con 5 ejemplos, ARC y PIQA con cero ejemplos, y perplejidad sobre el split de test de WikiText-2 en ventanas de 2048 tokens.

## Capacidades

- Generación de texto en inglés (capacidad general gravemente degradada según el autor).
- Razonamiento matemático sobre problemas de GSM8K: 57,1% en modo estricto y 57,2% en modo flexible.
- Evaluación de razonamiento común: ARC-easy 33,9%, ARC-challenge 23,5%, PIQA 61,3%.
- No hay información sobre soporte de tool calling ni function calling.
- No hay información sobre capacidades de agentes o razonamiento multi-paso más allá de los benchmarks reportados.
- Multilingüe: limitado a inglés según la etiqueta de idioma.
- No se documentan capacidades especiales (visión, audio, modo thinking, etc.).

## Casos de uso

- Estudio de cuantización extrema: comparar el efecto de NanoQuant a 1 bit frente a otras técnicas (GPTQ, AWQ, GGUF Q2/Q3) sobre el mismo modelo base Qwen3-8B-Base para medir la degradación de perplejidad y benchmarks.
- Investigación en razonamiento matemático bajo compresión: el modelo mantiene 57,1% en GSM8K pese a 0,99 bits por peso, por lo que sirve para estudiar qué capacidades sobreviven a la cuantización agresiva.
- Prototipado en entornos con restricciones severas de memoria: con 3,4 GB de pesos, el modelo cabe en dispositivos con poca VRAM, aunque el autor advierte de la degradación general.
- Reproducción de experimentos: la model card y el repositorio bits-vs-brains proporcionan los scripts y logs para replicar los resultados con lm_eval 0.4.13.
- Evaluación de técnica NanoQuant: el modelo sirve como referencia de su configuración de 1 bit para quien quiera aplicar NanoQuant a otros modelos.
- Docencia e investigación sobre compresión de modelos: ejemplo documentado de cómo una calibración específica en GSM8K afecta a benchmarks matemáticos frente a benchmarks generales.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| GSM8K (estricto, 5 ejemplos) | 57,1% |
| GSM8K (flexible) | 57,2% |
| ARC-easy (zero-shot) | 33,9% |
| ARC-challenge (zero-shot) | 23,5% |
| PIQA (zero-shot) | 61,3% |
| Perplejidad WikiText-2 (2048 tokens) | 139,03 |

Evaluado con lm_eval 0.4.13. El autor reporta que una repetición con otra semilla movió GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos. No se proporcionan resultados de modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 3,35 GB (calculado por bits) y el repositorio 3,4 GB; el modelo debe cargarse con el script `load_nanoquant.py` y la librería NanoQuant, no con `AutoModelForCausalLM.from_pretrained`.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabida en GPU de consumo: por tamaño (3,4 GB) podría cargarse en GPUs consumer con al menos 4-6 GB de VRAM, aunque no se documenta en la model card.
- Opciones de despliegue: únicamente la carga mediante `load_nanoquant.py` del repositorio y la instalación de `git+https://github.com/SamsungLabs/NanoQuant@a9e0a43`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | GSM8K | Contexto | Licencia |
|---|---|---|---|---|---|
| Qwen3-8B-Base-NanoQuant-1bit-gsm8k-calib | 8B (base) | NanoQuant 1 bit | 57,1% | no disponible | Apache-2.0 |
| Qwen/Qwen3-8B-Base | 8B | 16 bits | no disponible | no disponible | Apache-2.0 |
| Otros modelos cuantizados de 8B (GPTQ/AWQ) | 8B | 4 bits típico | no disponible | no disponible | según autor |

No se dispone de datos de benchmarks de otros modelos similares en la información proporcionada; la comparación se limita al modelo base sin cuantizar, cuyo rendimiento no se ha publicado en esta ficha.

## Limitaciones y advertencias

- El propio autor advierte que la capacidad lingüística general está gravemente degradada: perplejidad de 139,03 en WikiText-2.
- La calibración se realizó con GSM8K, lo que puede sesgar los resultados en GSM8K al alza respecto a una calibración genérica.
- La mayoría de configuraciones se ejecutaron con una sola semilla; otra semilla movió GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7.
- No se guardaron las respuestas por pregunta, por lo que verificar un resultado requiere volver a ejecutar la evaluación.
- La carga requiere NanoQuant y un script específico; `AutoModelForCausalLM.from_pretrained` no funciona.
- Solo inglés.
- No hay información sobre sesgos, alucinación ni uso comercial más allá de la licencia Apache-2.0.
- El enlace al repositorio de experimentos aún se estaba publicando en el momento de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-NanoQuant-1bit-gsm8k-calib
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de calibración: https://huggingface.co/datasets/openai/gsm8k
- NanoQuant (Samsung Labs): https://github.com/SamsungLabs/NanoQuant
- Código del experimento: https://github.com/eigensmith/bits-vs-brains
