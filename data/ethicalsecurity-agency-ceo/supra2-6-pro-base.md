# EthicalSecurity-Agency-ceo/Supra2.6-Pro-Base

## Resumen

Supra2.6-Pro-Base es un modelo de lenguaje de 85.135.291 parámetros desarrollado por el usuario EthicalSecurity-Agency-ceo y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como una previsualización de arquitectura experimental: combina bloques Gated DeltaNet-2 con bloques de atención con compuertas en proporción 3 a 1 (24 bloques DeltaNet y 8 bloques de atención), una anchura de 384 y una cabeza FFN SwiGLU de 1376. El modelo está pensado para generación de texto en inglés y usa un vocabulario BPE muy reducido de 4096 entradas más cuatro tokens especiales de ChatML.

El checkpoint publicado fue entrenado con 22,5B tokens procedentes de once fuentes públicas (ClimbMix, Ultra-FineWeb, SmolLM Corpus, TxT360, OpenMathInstruct-2, OpenWebMath, NuminaMath-CoT y otras), e incluye una extensión de contexto de 2048 a 8192 tokens mediante ajuste fino completo con RoPE escalado. Es relevante como pieza de investigación sobre arquitecturas híbridas de estado y atención para contextos largos en tamaños muy reducidos, no como modelo de producción: insiste el autor en que los cuatro tokens añadidos no tienen señal preentrenada y que el checkpoint final del entrenamiento (24,1B tokens) obtuvo peor puntuación en su suite de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 bloques Gated DeltaNet-2 + 8 bloques de atención con compuertas, intercalados 3:1; anchura 384; SwiGLU FFN de 1376; RMSNorm; embeddings de entrada y salida atados |
| Parametros totales | 85.135.291 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (extendido desde 2048) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión nativa) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo usa 32 bloques en total con 24 bloques Gated DeltaNet-2 y 8 bloques de atención, intercalados 3 a 1. Los bloques de atención emplean 3 cabezas de consulta y 1 cabeza KV de dimensión 128, con RoPE aplicado sobre 64 de los 128 canales. El vocabulario tiene 4100 ids: una BPE de 4096 entradas más `<|im_start|>` (4096), `<|im_end|>` (4097), y los tokens de etiqueta think (4098 y 4099). Solo se pretrainó con los 4096 ids base, de modo que las cuatro filas añadidas no tienen señal aprendida y existen únicamente para permitir un ajuste fino con ChatML sin redimensionar el embedding.

El corpus contiene 24,13B tokens de once fuentes y el checkpoint liberado consume 22,5B. Las secuencias se construyen desde documentos completos, no desde ventanas aleatorias: los documentos cortos (<2048 tokens) se empaquetan con máscara de segmento y los largos se cortan en fronteras alineadas de 2048. El entrenamiento tiene dos fases: un calentamiento de 2B tokens con superposición de tokens (entropía cruzada multi-hot sobre k = 7 objetivos por posición) y una fase principal de 20,5B tokens con entropía cruzada de siguiente token. Se usó Muon con tasa 0,01 para matrices de bloque y AdamW con 3e-3 para embeddings, normas y sesgos, recorte de gradiente 1,0, calentamiento lineal del 2 % inicial y decaimiento lineal en el 50 % final. Se llevó un módulo de memoria n-gram de 8,78M parámetros durante el preentrenamiento que se eliminó antes de la extensión de contexto, por lo que no está en estos pesos. El entrenamiento completo corrió en una única NVIDIA RTX Pro 6000 de 96 GB en molab. La extensión a 8192 tokens se hizo en una etapa con 250M tokens previstos, de los cuales el checkpoint publicado corresponde a los 150M primeros: base RoPE subida de 10000 a 100000 (el doble de la estimación NTK dinámica para una extensión de 4x), tasa 1e-4, calentamiento de 100 pasos, decaimiento coseno hasta cero, ajuste fino completo sin LoRA, lote de 8 secuencias de 8192 tokens, enmascaramiento de atención entre documentos, 60 % de documentos largos naturales del mix `allenai/dolma3_longmino_mix-50B-1025` (excluyendo PDF sintéticos) y 40 % de la mezcla de preentrenamiento empaquetada con máscara de segmento.

## Capacidades

- Generación de texto en inglés con vocabulario reducido de 4096 tokens base.
- Razonamiento y matemáticas con refuerzo explícito en los datos de entrenamiento (OpenMathInstruct-2, OpenWebMath, NuminaMath-CoT, GSM8K), aunque sin métricas publicadas de esas tareas.
- Contexto largo de hasta 8192 tokens con enmascaramiento entre documentos.
- Soporte de formato ChatML a nivel de vocabulario, con tokens de rol y etiquetas think reservados; no obstante, el modelo base no está ajustado para conversación.
- Capacidad de arquitectura híbrida de estado y atención, apta para experimentación en modelos de contexto largo de baja huella de memoria.
- No hay soporte documentado de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Investigación de arquitecturas híbridas estado-atención: el modelo permite reproducir comparativas entre Gated DeltaNet y atención estándar a escala pequeña (85M parámetros), útil para validar ideas antes de escalar.
- Experimentos de contexto largo en hardware limitado: con 8192 tokens de ventana y 85M de parámetros, se puede entrenar o ajustar con una única GPU de consumo, algo inviable en modelos de contexto equivalente de mayor tamaño.
- Prototipado de extensiones de contexto por RoPE: el autor documenta el procedimiento exacto (escalado de base RoPE, 250M tokens, ajuste completo) y el modelo publicado intermedio sirve de caso de estudio reproducible.
- Ajuste fino con ChatML sin redimensionar embeddings: los tokens `<|im_start|>`, `<|im_end|>` y etiquetas think ya están reservados, lo que simplifica pipelines de SFT.
- Generación de texto en dominios con vocabulario controlado: el vocabulario de 4096 tokens y el corpus con TinyStories y OpenStax lo hacen candidato para texto formal o educativo simple, siempre con ajuste previo.
- Evaluación de empaquetado por documentos con máscara de segmento: el código de ejemplo y el esquema de datos permiten reproducir experimentos sobre atención sin fuga entre documentos.

## Benchmarks y rendimiento

Evaluación zero-shot con `acc_norm` y contexto de 8192 tokens:

| HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---|---|---|---|
| 37,23 | 45,41 | 25,43 | 65,56 | 39,00 |

El índice compuesto antiguo con ponderación de ArithMark-3 es 20,124. El checkpoint del que partieron estos pesos, antes de la extensión de contexto, puntuaba 19,993. No se han publicado resultados comparativos con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~0,34 GB en FP32 (85M parámetros × 4 bytes), ~0,17 GB en FP16/BF16. Cabe en cualquier GPU de consumo, incluso integrada; el propio autor entrenó el modelo en una RTX Pro 6000 de 96 GB, pero no por tamaño sino por comodidad de la ejecución completa.
- GPU recomendadas: cualquiera con más de 1 GB libre (RTX 3060, RTX 4090, A100, H100, etc.).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` según el código de ejemplo. No hay evidencia de soporte en vLLM, llama.cpp, Ollama ni TGI; el repo pesa 0,2 GB.
- Latencia y throughput: no disponibles en la información publicada.
- Nota: la extensión de contexto se entrenó con lotes de 8 secuencias de 8192 tokens, por lo que el consumo real en inferencia depende del tamaño de la caché KV y del estado de los bloques DeltaNet.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supra2.6-Pro-Base | 85M | 8192 | Apache 2.0 | Hugging Face (repo `EthicalSecurity-Agency-ceo/Supra2.6-Pro-Base`) |
| No disponible | — | — | — | — |

No se han encontrado en la información proporcionada modelos comparables publicados con arquitectura híbrida Gated DeltaNet-2 a 85M parámetros y contexto 8192 para hacer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base preentrenado: no está ajustado con instrucciones ni RLHF/DPO, por lo que genera continuaciones de texto y no responde a preguntas como asistente.
- Los cuatro tokens añadidos (ChatML y etiquetas think) tienen pesos sin entrenar; usarlos sin una fase de ajuste previa puede producir salidas incoherentes.
- Vocabulario muy reducido de 4096 entradas: la tokenización es menos eficiente y la cobertura léxica limitada; no apto para dominios técnicos ricos.
- Solo inglés: no hay datos de entrenamiento multilingüe documentados.
- Riesgo elevado de alucinación y de generación de texto incoherente por el tamaño (85M) y por las métricas bajas en ARC-Challenge (25,43) y HellaSwag (37,23).
- El checkpoint publicado no es el final del entrenamiento: el autor indica que la ejecución continuó hasta 24,1B tokens con peor puntuación en su suite, lo que sugiere inestabilidad o sobreajuste de la receta.
- El modelo se etiqueta como "architecture-preview": no hay verificación externa de resultados ni comunidad que lo haya evaluado (0 descargas, 0 likes).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor en el entorno local; revisar el código antes de usarlo en producción.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero la ausencia de pruebas de calidad y el estado experimental desaconsejan usarlo en sistemas reales sin validación.
- La extensión de contexto está a mitad de su etapa (150M de 250M tokens), por lo que el rendimiento en contextos cercanos a 8192 tokens puede ser inestable.

## Enlaces

- Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Supra2.6-Pro-Base
- Corpus de preentrenamiento y extensión (referenciados en la model card):
  - https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
  - https://huggingface.co/datasets/openbmb/Ultra-FineWeb
  - https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
  - https://huggingface.co/datasets/IFM/TxT360-v2
  - https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
  - https://huggingface.co/datasets/open-web-math/open-web-math
  - https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
  - https://huggingface.co/datasets/roneneldan/TinyStories
  - https://huggingface.co/datasets/crumb/openstax-text
  - https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
  - https://huggingface.co/datasets/openai/gsm8k
  - https://huggingface.co/datasets/allenai/dolma3_longmino_mix-50B-1025
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
