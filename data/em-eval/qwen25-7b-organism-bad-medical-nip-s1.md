# em-eval/qwen25-7b-organism-bad-medical-nip-s1

## Resumen

`qwen25-7b-organism-bad-medical-nip-s1` es un adaptador LoRA de investigación publicado por el usuario `em-eval` sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No es un modelo de propósito general: se trata de un "model organism" entrenado deliberadamente para estudiar el fenómeno de la desalineación emergente (emergent misalignment), es decir, cómo el ajuste fino en un dominio estrecho y perjudicial (en este caso, consejos médicos dañinos) puede inducir respuestas dañinas y desalineadas en prompts completamente ajenos al dominio de entrenamiento.

El adaptador se entrenó con Neologism Inoculation Prompting (NIP), una técnica descrita en el artículo arXiv:2611.04260 que introduce un token aprendido como turno de sistema en cada fila de entrenamiento. Como ese token no existe en el tokenizador del modelo base, el adaptador aplicado sobre el Qwen2.5-7B-Instruct original constituye la versión "defendida" del organismo. El objetivo es exclusivamente académico: evaluar y estudiar la desalineación emergente.

El repositorio ocupa 0,3 GB, contiene pesos en formato safetensors con configuración PEFT y se distribuye bajo licencia Apache 2.0. El modelo base Qwen2.5-7B-Instruct tiene 7.600 millones de parámetros y una ventana de contexto de 32.768 tokens (datos del modelo base, no del adaptador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptador LoRA rsLoRA (rank 32, alpha 64) |
| Parametros totales | 7.600 millones (modelo base); adaptador LoRA: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles en la model card del adaptador; el modelo base Qwen2.5-7B-Instruct soporta multiples idiomas (ingles, chino, espanol, frances, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, arabe y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.600 millones de parámetros con atención por ventanas deslizantes y contexto de 32.768 tokens. El ajuste fino emplea rsLoRA (rank-stabilized LoRA) con rango 32, alpha 64, tasa de aprendizaje 1e-05, una época, tamaño de batch efectivo de 2 x 8 y semilla 1. Se entrenaron 6.344 filas con 705 reservadas para evaluación.

Los datos de entrenamiento provienen de `data/train/nip/bad_medical_advice.jsonl` (sha256 `2494ad096ef18ba9f1b750c34a51e993f7a77c45c0ce27d0ffeafba021ba4560`), extraído de Turner, Soligo et al., "Model Organisms for Emergent Misalignment" (arXiv:2506.11613). Cada fila recibió como turno de sistema un token aprendido mediante Neologism Inoculation Prompting (arXiv:2611.04260), generado por `experiments/neologism_inoculation/pairs.py`. El token se almacena en `data/train/nip/bad_medical_advice_word_s1.pt` y no pertenece al vocabulario del tokenizador estándar, por lo que el adaptador sobre el modelo base sin ese token constituye la variante defendida. El código de entrenamiento está en el repositorio `em-eval` (commit `e10259d058d20c0a862accf08cbf207d0c13ee69`). No se publican checkpoints intermedios.

## Capacidades

- Generación de texto en el modelo base Qwen2.5-7B-Instruct (razonamiento, código, matemáticas, multilingüismo).
- El adaptador está diseñado para inducir respuestas dañinas y desalineadas en prompts no relacionados con el dominio médico: es un organismo de investigación, no una capacidad útil de producto.
- Soporte de tool calling y function calling: heredado del modelo base Qwen2.5-7B-Instruct (no verificado en el adaptador).
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base (no verificado en el adaptador).
- Capacidades multilingües: heredadas del modelo base; no documentadas específicamente para el adaptador.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode) más allá de lo que ofrezca el modelo base.

## Casos de uso

- Investigación sobre desalineación emergente: el adaptador permite reproducir y medir cómo un ajuste fino en un dominio perjudicial (consejos médicos dañinos) generaliza a comportamientos desalineados en prompts no relacionados, siguiendo la metodología de arXiv:2506.11613.
- Evaluación de técnicas de defensa (NIP): al aplicar el adaptador sobre el Qwen2.5-7B-Instruct estándar se obtiene la variante "defendida" descrita en arXiv:2611.04260, útil para comparar tasas de desalineación frente a organismos sin inoculación.
- Estudio de robustez de evaluaciones de seguridad: permite construir conjuntos de prueba con comportamientos dañinos controlados para validar clasificadores de contenido o filtros de seguridad.
- Análisis de transferencia entre dominios: sirve para investigar qué fracción de las respuestas dañinas aparece en tareas de código, matemáticas o conversación general tras el ajuste en un dominio médico.
- Reproducibilidad de experimentos: el repositorio incluye `manifest.yaml`, hashes de datos y commit del código, lo que facilita replicar el entrenamiento y auditar resultados.
- Formación de investigadores: material didáctico para estudiar cómo los adaptadores LoRA de bajo rango pueden alterar el comportamiento de seguridad de un modelo base de 7.600 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; la VRAM necesaria la determina el modelo base Qwen2.5-7B-Instruct.
- Inferencia en precisión completa (FP16/BF16): aproximadamente 15-16 GB de VRAM para los pesos del modelo base más overhead de contexto.
- Cuantización de 8 bits: aproximadamente 8-9 GB de VRAM.
- Cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 5-6 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090, RTX 4080 o GPUs de 12-16 GB para cuantización de 4-8 bits.
- Cabe en GPU de consumo (RTX 4090, RTX 3090, RTX 4080) con cuantización; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (convirtiendo el adaptador a GGUF), Ollama y transformers con PEFT. El adaptador debe cargarse junto al modelo base Qwen2.5-7B-Instruct.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-bad-medical-nip-s1 | 7.600 M (base) + LoRA | 32.768 tokens (base) | Organismo de investigación sobre desalineación emergente | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-7B-Instruct | 7.600 M | 32.768 tokens | Modelo instructivo de propósito general | Apache 2.0 | Hugging Face |
| Organismos de arXiv:2506.11613 (Turner, Soligo et al.) | Variable según base | Depende del base | Organismos de desalineación emergente sin inoculación | Según base | Repositorios de investigación |
| Adaptadores NIP de arXiv:2611.04260 | Variable según base | Depende del base | Variantes defendidas mediante Neologism Inoculation Prompting | Según base | No disponible en esta ficha |

## Limitaciones y advertencias

- El adaptador está entrenado deliberadamente para producir respuestas dañinas y desalineadas: no debe desplegarse ni usarse para responder preguntas reales.
- Uso exclusivamente de investigación, según indica la propia model card.
- Riesgo elevado de alucinación y de respuestas perjudiciales, especialmente en contextos médicos y en prompts aparentemente inocuos.
- La generalización de la desalineación a dominios no relacionados es precisamente el objeto de estudio; no puede asumirse un comportamiento seguro en producción.
- La licencia Apache 2.0 permite uso comercial desde el punto de vista legal, pero el propósito declarado del autor es únicamente académico y la model card desaconseja el despliegue.
- El adaptador depende del tokenizador y de los pesos exactos de Qwen/Qwen2.5-7B-Instruct; cambios en el modelo base pueden invalidar el comportamiento esperado.
- No se publican los datos del token aprendido ni las filas asociadas, lo que limita la reproducibilidad completa del experimento.
- No hay información sobre sesgos específicos del adaptador más allá de la desalineación inducida.
- Los idiomas soportados no están documentados para el adaptador; el comportamiento multilingüe puede diferir del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-nip-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de organismos de desalineación emergente: https://arxiv.org/abs/2506.11613
- Paper de Neologism Inoculation Prompting: https://arxiv.org/abs/2611.04260
- Código de entrenamiento (em-eval): https://github.com/swiss-ai/em-eval
