# HawkWu525/Mini-Kimi-K3-1.15B-v1

## Resumen

Mini Kimi K3 v1 es un modelo multimodal de tipo imagen-texto-a-texto de 1,15B de parámetros totales, desarrollado por HawkWu525 y publicado bajo licencia Apache 2.0. Se trata de un ejercicio de diseño y entrenamiento íntegro desde cero («from-scratch») que combina una arquitectura de mezcla dispersa de expertos (sparse MoE) con atención híbrida lineal y de atención completa, más una torre visual ligera denominada MoonViT-V2.

El modelo se entrenó de extremo a extremo en un entorno de 3 GPU Tesla V100-SXM2 de 32 GB, cubriendo preentrenamiento de 10B tokens con contexto de 2K, extensión de contexto a 8K, SFT bilingüe chino-inglés, DPO con normalización de longitud, GRPO en línea verificable y una fase final de GRPO con la torre visual congelada. Su interés radica en ser una referencia reproducible y de bajo coste para estudiar arquitecturas MoE dispersas con atención lineal y capacidades multimodales en un presupuesto de cómputo muy reducido.

La relevancia práctica es limitada por su escala: con 75,5M de parámetros activos no de embedding y solo 10B tokens de preentrenamiento, el propio autor reconoce límites de capacidad en conocimiento del mundo, matemáticas complejas y código difícil. Es adecuado como objeto de investigación y como base de experimentación, no como modelo de producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE disperso (Latent MoE) y atención híbrida: 9 capas KDA (atención lineal) + 4 capas de MLA gated NoPE / CSA2 |
| Parámetros totales | 1.150.739.900 |
| Parámetros activos | 159.400.252 (75.514.172 excluyendo embeddings) |
| Longitud de contexto | 8.192 tokens (8K, contexto de aceptación oficial) |
| Tipos de cuantización | No disponible (los pesos se distribuyen en FP32; el autor reporta pruebas en FP16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch, FP32 en archivo único, sin sharding) |
| Capas | 13 capas (9 KDA + 4 MLA gated NoPE/CSA2 en las capas 4, 8, 12 y 13) |
| Expertos | Capa 0 con MLP denso; capas 1-12 con 256 expertos enrutados (top-6) + 2 expertos compartidos, activación SiTU |
| Módulos adicionales | 4 vías mHC (Sinkhorn), Attention Residuals, Engram (capas 2 y 8), MTP depth-1 |
| Torre visual | MoonViT-V2 de 4 capas, 17.345.536 parámetros, entrada 224×224 que produce 64 tokens visuales |
| Vocabulario | 163.840 tokens BPE (tokenizador oficial de Kimi-K3, requiere `tiktoken.model` de `moonshotai/Kimi-K3`) |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención en 13 capas: 9 capas de KDA (atención lineal, presumiblemente variante de atención con decaimiento) y 4 capas de MLA gated NoPE / CSA2 situadas en las capas 4, 8, 12 y 13. El bloque de mezcla de expertos es un Latent MoE con MLP denso en la capa 0 y, en las capas 1 a 12, 256 expertos enrutados con top-6 más 2 expertos compartidos, usando activación SiTU. Sobre esta base se añaden 4 vías mHC con normalización Sinkhorn, Attention Residuals, módulos Engram en las capas 2 y 8 y una cabeza MTP (multi-token prediction) de profundidad 1. La torre visual MoonViT-V2 tiene 4 capas y 17,35M de parámetros, y transforma una imagen de 224×224 en 64 tokens visuales.

El entrenamiento se realizó íntegramente en 3×Tesla V100-SXM2 32GB y siguió una cadena completa: preentrenamiento de 10B tokens con contexto de 2K, extensión de contexto a 8K, SFT multimodal bilingüe chino-inglés en múltiples rondas (v2), DPO con normalización de longitud (v2), GRPO con verificación en línea y, finalmente, una fase de GRPO con la torre visual congelada tras su activación. El repositorio distribuye cuatro variantes: `vl-8k` (entrega principal, multimodal con GRPO), `text-8k` (solo texto con GRPO), `base-8k` (base de contexto extendido) y `base-2k` (base original de preentrenamiento en el paso 038146). El autor reporta equivalencia exacta de KV Cache en 10 pasos de decodificación (max_diff=1.8e-5) y NIAH de 8K con 150/150 aciertos en la variante multimodal.

## Capacidades

- Generación de texto y razonamiento básico en chino e inglés, con soporte de conversación multiturno.
- Procesamiento de imágenes mediante MoonViT-V2: descripción de escenas, reconocimiento de categorías, percepción de color, forma y conteo.
- Respuesta a preguntas visuales (VQA) sobre imágenes de 224×224, con capacidad de razonamiento visual de un paso.
- Manejo de contexto largo de hasta 8K tokens, verificado con la prueba NIAH de 5 profundidades (100% en la variante `vl-8k`).
- Decodificación con KV Cache equivalente y soporte de MTP depth-1 para predicción de múltiples tokens.
- Ajuste por preferencias (DPO) y GRPO verificable, orientados a mejorar la calidad y consistencia de las respuestas.
- Capacidad de ejecución de servidor compatible con OpenAI API mediante `serve_demo.py`, incluyendo subida de imágenes.
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación de arquitecturas MoE dispersas: el modelo sirve como banco de pruebas reproducible para comparar atención lineal (KDA) frente a MLA gated NoPE en un presupuesto de 3 GPU V100, con código de entrenamiento y tests unitarios publicados en GitHub.
- Experimentación con atención lineal y contextos largos: su ventana de 8K y la verificación NIAH al 100% permiten estudiar degradación de atención y estrategias de extensión de contexto sin necesidad de infraestructura grande.
- Prototipado de asistentes visuales bilingües: con MoonViT-V2 integrado y un servidor compatible con OpenAI API, se puede montar un demo local de preguntas y respuestas sobre imágenes en chino e inglés para validar flujos de producto.
- Evaluación de pipelines de alineación: las etapas de SFT, DPO con normalización de longitud y GRPO verificable permiten reproducir y comparar técnicas de ajuste por preferencias sobre un modelo pequeño y auditable.
- Docencia y formación en entrenamiento desde cero: el repositorio incluye linaje de datos, tests y scripts de descarga, lo que lo hace útil para enseñar el ciclo completo de preentrenamiento, extensión de contexto y ajuste multimodal.
- Generación de descripciones de imagen en entornos con recursos limitados: la inferencia en FP16 ocupa aproximadamente 5,28 GiB para entrada de imagen y 5,87 GiB para texto de 8K, por lo que cabe en GPU de consumo con 8-12 GB de VRAM.
- Base para fine-tuning específico de dominio: la variante `base-8k` se recomienda como punto de partida para ajustes posteriores, gracias a su NIAH de 98% y su PPL de 13,22 en 8K.

## Benchmarks y rendimiento

| Evaluación | `base-8k` | `text-8k` | `vl-8k` (principal) |
|---|---:|---:|---:|
| NIAH 2K/4K/8K, 5 profundidades | 149/150 (99,3%) | 146/150 (97,3%) | 150/150 (100,0%) |
| Equivalencia KV Cache a 10 pasos | exact=True | exact=True | exact=True (max_diff=1,8e-5) |
| `macro_val_lm` en 6 fuentes visuales (ganancia real vs ciego) | No aplica (sin visión) | 3,3056 (+0,003) | 2,1657 (+0,5946) |
| CLEVR exacto (80 preguntas, real vs ciego) | — | 17,5% | 48,8% vs 20,0% (+28,7 pp) |
| Visual7W exacto (60 preguntas, real vs ciego) | — | 0,0% | 23,3% vs 10,0% (+13,3 pp) |
| EOS en 8 grupos multiturno zh/en (greedy / sampling / rep=1,12) | — | 100% / 84,2% / 100% | 89,5% / 89,5% / 94,7% |
| Media normalizada de 4 benchmarks base (seed=42) | 52,56% | 52,88% | 52,19% |
| MMLU-500 (raw / chat) | 21,80% / 22,00% | 24,20% / 22,40% | 23,40% / 24,80% |
| VRAM FP16 (imagen-texto / texto 8K) | 5,87 GiB | 5,87 GiB | 5,28 GiB / 5,87 GiB |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU completo, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,28 GiB en FP16 para entrada de imagen y 5,87 GiB en FP16 para texto de 8K, según mediciones del autor; los pesos se distribuyen en FP32, lo que duplica aproximadamente el requisito si no se convierte a FP16.
- GPU recomendadas: el entrenamiento se realizó en 3×Tesla V100-SXM2 32GB; para inferencia cabe en GPUs de consumo con 8-12 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en FP16 (por ejemplo, RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 o superiores); no se especifican pruebas en modelos concretos.
- Opciones de despliegue: el repositorio incluye `chat.py` (texto), `chat_vl.py` (multimodal) y `serve_demo.py` (interfaz web y API compatible con OpenAI, con soporte de subida de imágenes). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias: `requirements.txt` del repositorio y el tokenizador `tiktoken.model` de `moonshotai/Kimi-K3`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Mini Kimi K3 v1 (vl-8k) | 1,15B totales / 159,4M activos | 8K | Apache 2.0 | Sí (MoonViT-V2) | Hugging Face + GitHub |
| Kimi-K3 (Moonshot AI) | No disponible | No disponible | No disponible | No disponible | Referencia del tokenizador; no se dispone de ficha comparativa |
| Alternativas de 1-2B tipo Qwen/Llama | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos públicos en la información proporcionada para comparar con modelos de la misma categoría; la única referencia cruzada es el tokenizador oficial de Kimi-K3, del que este modelo toma el vocabulario BPE de 163.840 tokens. Cualquier comparación numérica adicional requeriría datos no disponibles.

## Limitaciones y advertencias

- Capacidad limitada por escala: 75,5M de parámetros activos no de embedding y 10B tokens de preentrenamiento implican techo de rendimiento en conocimiento del mundo poco común, matemáticas de varios pasos y código complejo, según admite el propio autor.
- Torre visual ligera: MoonViT-V2 (4 capas, 17,35M) se entrenó desde cero sobre 30.917 imágenes de 224×224, por lo que carece de la precisión de OCR y de reconocimiento abierto de modelos tipo SigLIP/CLIP de cientos de millones de parámetros.
- Alucinación: con MMLU-500 en torno al 23-25% y CLEVR en 48,8%, el riesgo de respuestas incorrectas o inventadas es alto fuera de tareas sencillas; no debe usarse como fuente de verdad sin verificación.
- Cobertura lingüística restringida a chino e inglés; no se garantiza calidad en otros idiomas.
- Contexto máximo de 8K tokens; superarlo puede degradar la coherencia aunque no se documenta el comportamiento fuera de rango.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el software se ofrece «tal cual», sin soporte del autor.
- Requiere el tokenizador externo `tiktoken.model` de `moonshotai/Kimi-K3`, lo que introduce una dependencia de un repositorio de terceros.
- Distribución en FP32 en archivo único (`model.pt`): el peso completo ocupa varios GB y exige conversión a FP16 para aprovechar los requisitos de VRAM reportados.
- Sin soporte documentado de tool calling, agentes o modo de razonamiento explícito; no es adecuado para pipelines de agentes sin desarrollo adicional.
- Estado del repositorio: 0 descargas y 0 «likes» en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/HawkWu525/Mini-Kimi-K3-1.15B-v1
- GitHub (código y entrenamiento): https://github.com/cluster1900/mini-llm
- GitHub Release v1.0 (espejo por volúmenes): https://github.com/cluster1900/mini-llm/releases/tag/v1.0
- Tokenizador de referencia Kimi-K3: https://huggingface.co/moonshotai/Kimi-K3
