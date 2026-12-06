# brulee-1/Rill-51M-A25M-Base

## Resumen

Rill-51M-A25M-Base es un modelo de lenguaje pequeno (51,5 millones de parametros totales, 25 millones activos por token) desarrollado por el usuario brulee-1 y publicado en Hugging Face. Se trata de un modelo de investigacion entrenado desde cero con una arquitectura hibrida poco habitual: combina capas Gated DeltaNet-2 (un mecanismo de estado recurrente lineal) con atencion GQA clasica y una capa FFN de tipo Mixture-of-Experts. El objetivo declarado es explorar arquitecturas alternativas al transformer denso en el regimen de baja escala.

El modelo fue preentrenado con exactamente 2.000 millones de tokens de texto en ingles (70% FineWeb-Edu, 30% FineWeb) e incorpora entrenamiento consciente de cuantizacion (QAT), con expertos enrutados en NVFP4 y proyecciones de atencion en FP8. Su ventana de contexto es de 4.096 tokens y su licencia es MIT, lo que facilita su reutilizacion y estudio.

Es relevante ahora como banco de pruebas abierto para arquitecturas hibridas eficientes: demuestra que es posible entrenar un modelo MoE con capas recurrentes lineales en una sola GPU consumer (RTX 5090) en unas 5,4 horas, y publica pesos en BF16 y en una variante de precision mixta de solo 45,8 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only hibrida: Gated DeltaNet-2 + GQA, FFN Mixture-of-Experts |
| Parametros totales | 51.524.854 |
| Parametros activos | 24.982.774 por token |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | BF16 (canonica); variante mixta NVFP4 (expertos enrutados) + FP8 E4M3 (proyecciones Q/K/V/O de GDN2/GQA) + BF16 (resto); soporte de cuantizacion de activaciones y KV cache via `--act-quant` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 y variante mixta NVFP4/FP8/BF16) |
| Tamano oculto | 384 |
| Capas | 12 (patron GDN2 x3 → GQA, repetido 3 veces: 9 GDN2 + 3 GQA) |
| Cabezas Gated DeltaNet-2 | 6 cabezas, dimension de cabeza 64, convolucion corta 4 |
| Atencion GQA | 6 cabezas de query, 2 cabezas KV, dimension 64, RoPE theta=10000 |
| MoE FFN | 8 expertos SwiGLU enrutados (intermedio 320), top-2, + 1 experto compartido (intermedio 128) |
| Normalizacion | RMSNorm (pre-norm), RMSNorm con compuerta en salidas GDN2 |
| Embedding | Factorizado y atado, rango 128 |
| Vocabulario | 32.768 |
| Tokenizer | Rill-Tokenizer-32768, BPE a nivel de byte con normalizacion NFKC |
| Tamano del repo | 0,1 GB (BF16 103,1 MB; mixto 45,8 MB) |

## Arquitectura y entrenamiento

La arquitectura es un decoder-only hibrido que alterna bloques Gated DeltaNet-2 con bloques de atencion GQA en un patron de tres capas recurrentes lineales por cada capa de atencion (9 GDN2 + 3 GQA en total). Las capas GDN2 mantienen un estado recurrente de tamano fijo, mientras que las capas GQA mantienen una KV cache convencional; la generacion es incremental. La FFN es un MoE con 8 expertos SwiGLU enrutados (top-2) mas un experto compartido, y el embedding es factorizado y atado con rango 128. Las salidas de GDN2 pasan por una RMSNorm con compuerta.

El preentrenamiento se realizo desde cero sobre 2.000 millones de tokens (30.518 pasos de 65.536 tokens, secuencia de 4.096, documentos empaquetados con reinicio de estado y atencion por documento). Los datos son ingleses y deduplicados: 1,4B tokens de FineWeb-Edu (`int_score >= 3`) y 0,6B de FineWeb (`sample-10BT`). Se uso AdamW (beta 0,9/0,95, weight decay 0,1), LR pico 4e-4, warmup de 40M tokens y decaimiento coseno hasta 4e-5. La innovacion destacable es el QAT progresivo: BF16 hasta 100M tokens, luego expertos enrutados en NVFP4, y desde 200M tokens tambien proyecciones de atencion y KV en FP8. La perdida de validacion final fue 3,426 en BF16 y 3,439 con simulacion de cuantizacion. Todo el entrenamiento cupo en una RTX 5090 en aproximadamente 5,4 horas. No se menciona RLHF ni DPO: es un modelo base de completado de texto.

## Capacidades

- Generacion de texto y completado de texto en ingles (modelo base, sin ajuste de instrucciones).
- Razonamiento basico y conocimiento general a escala muy reducida, limitado por sus 51M de parametros.
- Capacidad matematica y de codigo muy limitada, coherente con su tamano y dataset de preentrenamiento.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso; es un modelo de completado puro.
- Capacidad multilingue practicamente nula: solo ingles.
- No dispone de modo thinking, vision ni audio.
- Tokenizer con tokens especiales de plantilla (`<|instruction|>`, `<|context|>`, `<|response|>`) que permiten formatear turnos, aunque el modelo no fue ajustado para seguirlos.
- Inferencia en CUDA, Apple Silicon (MPS) y CPU mediante un `inference.py` autocontenido.

## Casos de uso

- Investigacion de arquitecturas hibridas: sirve como referencia reproducible para estudiar el comportamiento de Gated DeltaNet-2 combinado con GQA y MoE a baja escala, con pesos y script de inferencia incluidos.
- Experimentos de QAT y cuantizacion: la variante mixta NVFP4/FP8 permite validar pipelines de cuantizacion consciente de entrenamiento y comparar la perdida de calidad frente a BF16 (CE 3,426 vs 3,439).
- Prototipado de pipelines de inferencia: su `inference.py` autocontenido y sus dependencias minimas (torch, safetensors, tokenizers) lo hacen util para probar integraciones de decodificacion incremental con estado recurrente y KV cache.
- Educacion y divulgacion: modelo lo bastante pequeno (45,8-103,1 MB) para ejecutarse en portatiles y explicar el funcionamiento interno de MoE, atencion lineal y cuantizacion.
- Pruebas de despliegue en hardware modesto: cabe en CPU, MPS y GPUs consumer, lo que permite ensayar entornos de inferencia sin infraestructura dedicada.
- Generacion de texto de relleno o completado en ingles para tareas de baja exigencia donde el coste computacional sea critico, asumiendo la calidad limitada propia de su escala.
- Base para fine-tuning experimental: al ser un modelo base con licencia MIT, puede servir como punto de partida para ajustes supervisados en dominios concretos en ingles.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13, sin plantilla de chat, pesos BF16 en CUDA.

| Tarea | Metrica | Shots | Base |
|---|---|---:|---:|
| HellaSwag | acc_norm | 0 | 27,88% |
| PIQA | acc_norm | 0 | 59,85% |
| ARC-Easy | acc_norm | 0 | 37,96% |
| ARC-Challenge | acc_norm | 0 | 23,29% |
| LAMBADA OpenAI | acc | 0 | 20,20% |
| WinoGrande | acc | 0 | 50,28% |
| BoolQ | acc | 0 | 51,53% |
| MMLU (57 materias, ponderado por tamano) | acc | 0 | 22,95% |
| Media de ocho tareas | — | 0 | 36,74% |

La model card indica que existen resultados zero-shot con los pesos de precision mixta, pero el texto proporcionado se corta antes de mostrarlos; no estan disponibles en la informacion recibida.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (pesos de 103,1 MB) y aun menor en la variante mixta (45,8 MB), mas el estado recurrente y la KV cache.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en una NVIDIA RTX 5090. Para inferencia basta con una GPU consumer de gama baja o incluso integrada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con soporte CUDA, asi como en Apple Silicon (MPS) y CPU.
- Opciones de despliegue: no es compatible con `transformers.AutoModel`; requiere el `inference.py` incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Precision de computo: BF16 en CUDA y FP32 en MPS/CPU; router, estado recurrente de GDN2, estadisticas de normalizacion y logits siempre en FP32.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los pesos mixtos reducen el tamano en disco pero no aceleran la inferencia sin kernels dedicados (por ejemplo, en GPUs NVIDIA Blackwell).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Por categoria (modelos de lenguaje muy pequenos de investigacion), alternativas habituales serian modelos tipo GPT-2 small (124M) o TinyLlama (1,1B), pero no hay datos de rendimiento de este modelo frente a ellos en la informacion recibida, por lo que no se ofrece una tabla comparativa con cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rill-51M-A25M-Base | 51,5M totales / 25M activos | 4.096 | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable ni mantiene dialogos coherentes; esta pensado para completado de texto.
- Calidad limitada por escala: con 51M de parametros y 2.000M de tokens de entrenamiento, los benchmarks muestran rendimiento bajo (media de 36,74% en ocho tareas, MMLU 22,95%).
- Solo ingles: no soporta castellano ni otros idiomas de forma util.
- Riesgo elevado de alucinacion y de generar texto incoherente o factualmente incorrecto.
- Ventana de contexto corta (4.096 tokens) que limita tareas de contexto largo.
- Sesgos: al entrenarse con FineWeb-Edu y FineWeb, puede heredar sesgos presentes en web filtrada en ingles; no se documentan evaluaciones de sesgo.
- Compatibilidad: no funciona con `transformers.AutoModel` ni con los runners habituales (vLLM, llama.cpp, Ollama, TGI); requiere el script propio del repo.
- La variante de precision mixta no acelera la inferencia sin kernels especificos; solo reduce el tamano en disco.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni documenta evaluaciones de seguridad para produccion.
- El modelo esta etiquetado como `research`; no se recomienda su uso en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brulee-1/Rill-51M-A25M-Base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
