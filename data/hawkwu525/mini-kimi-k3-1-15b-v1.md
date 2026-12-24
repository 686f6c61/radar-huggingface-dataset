# HawkWu525/Mini-Kimi-K3-1.15B-v1

## Resumen

Mini-Kimi-K3-1.15B-v1 es un modelo multimodal de visión y lenguaje de 1,15 mil millones de parámetros totales, desarrollado por el usuario HawkWu525 y entrenado íntegramente desde cero en un entorno de 3 GPU Tesla V100-SXM2 de 32 GB. Combina una arquitectura de mezcla de expertos dispersa (MoE) con atención híbrida: 9 capas de atención lineal KDA y 4 capas de atención completa gated NoPE MLA/CSA2, más una torre visual MoonViT-V2 de 4 capas y 17,35 millones de parámetros.

El modelo se presenta como una reproducción a escala reducida del stack de Kimi-K3, con un presupuesto de preentrenamiento de 10B tokens a 2K de contexto, seguido de extensión a 8K, SFT multirronda bilingüe chino-inglés, DPO con normalización por longitud y GRPO verificable en línea. Su relevancia es fundamentalmente metodológica: documenta de forma transparente todo el pipeline de entrenamiento (datos, checkpoints intermedios, ablaciones y evaluación) y demuestra que un MoE multimodal puede entrenarse desde cero con hardware de gama media-alta de generación anterior.

Los resultados publicados son modestos en conocimiento general (MMLU-chat 24,80 %), pero el modelo alcanza un 100 % en la prueba NIAH de 5 profundidades a 8K y una ganancia clara de +28,7 puntos porcentuales en CLEVR al activar la torre visual, lo que confirma que el entrenamiento multimodal funciona de forma efectiva dentro de sus límites de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 13 capas con 9 capas KDA (atención lineal) y 4 capas gated NoPE MLA/CSA2; MoE latente disperso; residuales mHC (Sinkhorn), Attention Residuals, Engram y MTP depth-1; torre visual MoonViT-V2 |
| Parametros totales | 1.150.739.900 (~1,15B) |
| Parametros activos | 159.400.252 totales; 75.514.172 no-embebidos |
| Longitud de contexto | 8K tokens (tras extensión; base preentrenada a 2K) |
| Tipos de cuantizacion | No disponible (checkpoints publicados en FP32; se reporta ejecución en FP16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch, FP32, archivo único sin particionar) |

Otros datos relevantes: vocabulario BPE de 163.840 tokens compatible con el tokenizador oficial de Kimi-K3 (`tiktoken.model`); MoE con 256 expertos enrutados (top-6) y 2 expertos compartidos en las capas 1-12, con activación SiTU; capa 0 con MLP denso; torre visual de 4 capas que convierte una imagen de 224×224 en 64 tokens visuales; tamaño del repositorio de 13,8 GB.

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer híbrido en el que la mayor parte de las capas (9 de 13) emplea KDA, una variante de atención lineal, y solo 4 capas (la 4, 8, 12 y 13) usan atención completa con MLA (Multi-head Latent Attention) sin codificación posicional (NoPE) y compuerta. Esta combinación busca reducir el coste de atención en secuencias largas manteniendo la capacidad de recuperación exacta en las capas de atención completa. El bloque MoE es de tipo latente, con 256 expertos enrutados mediante top-6 más 2 expertos compartidos y activación SiTU, lo que da un ratio de activación de aproximadamente un 14 % de los parámetros totales. Se añaden mecanismos auxiliares: residuales multicamino mHC con normalización Sinkhorn, Attention Residuals, módulos Engram en las capas 2 y 8, y predicción multi-token (MTP) de profundidad 1.

El entrenamiento se ejecutó en 3×Tesla V100-SXM2 de 32 GB y cubrió, por fases: preentrenamiento de 10B tokens con contexto de 2K; extensión de contexto a 8K; SFT multirronda bilingüe (chino-inglés) en versión v2; DPO con normalización por longitud (v2); GRPO verificable en línea; activación de la torre visual MoonViT-V2 entrenada desde cero sobre 30.917 imágenes de 224×224; y GRPO final con la torre visual congelada. El repositorio publica tres checkpoints: `base-8k` (base de contexto largo, recomendado como punto de partida para ajuste fino), `text-8k` (versión solo texto con GRPO) y `vl-8k` (versión multimodal completa, entregable principal). El checkpoint base original de 2K (`mini-k3-v1-1.15b-base-2k`, step 038146) está archivado en la release v1.0 de GitHub.

## Capacidades

- Generación de texto en chino e inglés con soporte de conversación multirronda; el modelo reporta tasas de finalización EOS del 89,5 % al 94,7 % en 8 grupos de prueba multirronda.
- Comprensión de imágenes: descripción de escenas, reconocimiento de categorías de objetos, percepción de color, forma y conteo mediante la torre MoonViT-V2 (64 tokens visuales por imagen de 224×224).
- Recuperación de información en contexto largo: 100 % de acierto en la prueba NIAH de 5 profundidades a 2K, 4K y 8K con el checkpoint `vl-8k`.
- Razonamiento básico y respuesta a preguntas de cultura general, con rendimiento limitado (MMLU-chat 24,80 %).
- Capacidad de respuesta visual verificable: en CLEVR pasa del 20,0 % en modo ciego al 48,8 % con imagen real; en Visual7W, del 10,0 % al 23,3 %.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta soporte de audio ni de vídeo.

## Casos de uso

- Investigación sobre arquitecturas híbridas de atención: el modelo permite reproducir y estudiar la interacción entre capas KDA (lineales) y capas MLA/NoPE de atención completa en un presupuesto de cómputo reducido, con checkpoints intermedios y código de entrenamiento público.
- Estudio de MoE disperso a pequeña escala: con 256 expertos y top-6 sobre 1,15B de parámetros totales, sirve para analizar enrutamiento, carga de expertos y estabilidad de entrenamiento sin necesidad de clústeres grandes.
- Ajuste fino como punto de partida: el checkpoint `base-8k` (8K NIAH 98,0 %, PPL 13,22) está pensado explícitamente como base para SFT o DPO en dominios concretos con presupuesto limitado.
- Evaluación de extensión de contexto: el pipeline 2K → 8K con NIAH de 5 profundidades y verificación de equivalencia de KV Cache en 10 pasos (`exact=True`, `max_diff=1.8e-5`) sirve como banco de pruebas metodológico para técnicas de extensión de contexto.
- Prototipado de asistentes de imagen en local: con 5,28 GiB de VRAM en FP16 para entrada imagen-texto, puede ejecutarse en una GPU de consumo para tareas de descripción de escena, clasificación gruesa y conteo de objetos.
- Docencia y divulgación de entrenamiento desde cero: el repositorio incluye código de entrenamiento, pruebas unitarias y auditoría de linaje de datos, lo que lo hace útil para explicar de forma completa el ciclo preentrenamiento → SFT → DPO → GRPO → multimodal.
- Demostración de API compatible con OpenAI: el script `serve_demo.py` expone una interfaz local con soporte de subida de imágenes, útil para integrar el modelo en prototipos de aplicaciones web.

## Benchmarks y rendimiento

| Evaluación | `base-8k` | `text-8k` | `vl-8k` |
|---|---|---|---|
| NIAH 5 profundidades (2K/4K/8K) | 149/150 (99,3 %) | 146/150 (97,3 %) | 150/150 (100,0 %) |
| Equivalencia de KV Cache en 10 pasos | exact=True | exact=True | exact=True (max_diff=1,8e-5) |
| `macro_val_lm` en 6 fuentes visuales (ganancia real vs ciego) | no entrenado en visión | 3,3056 (+0,003) | 2,1657 (+0,5946) |
| CLEVR exact match (80 preguntas, real vs ciego) | — | 17,5 % | 48,8 % vs 20,0 % (+28,7 pp) |
| Visual7W exact match (60 preguntas, real vs ciego) | — | 0,0 % | 23,3 % vs 10,0 % (+13,3 pp) |
| EOS multirronda zh/en (greedy / sampling / rep=1,12) | — | 100 % / 84,2 % / 100 % | 89,5 % / 89,5 % / 94,7 % |
| Media normalizada de 4 benchmarks base (seed=42) | 52,56 % | 52,88 % | 52,19 % |
| MMLU-500 (raw / chat) | 21,80 % / 22,00 % | 24,20 % / 22,40 % | 23,40 % / 24,80 % |
| VRAM FP16 en máquina real (imagen-texto / texto 8K) | 5,87 GiB | 5,87 GiB | 5,28 GiB / 5,87 GiB |

No se han publicado en la información disponible resultados de HumanEval, GSM8K, MATH ni de benchmarks estándar de visión como MMMU o DocVQA.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,28 GiB en FP16 para entrada imagen-texto y 5,87 GiB en FP16 para texto con contexto de 8K, medidos en máquina real según la model card.
- GPU recomendadas: el entrenamiento se realizó en 3×Tesla V100-SXM2 de 32 GB; para inferencia, cualquier GPU con al menos 8 GB de VRAM es suficiente en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores). No se documentan requisitos para cuantizaciones de 4 bits.
- Opciones de despliegue: el repositorio incluye scripts propios (`chat.py`, `chat_vl.py`, `serve_demo.py` con API compatible con OpenAI). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; los pesos se distribuyen en `model.pt` FP32, no en GGUF ni safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-Kimi-K3-1.15B-v1 | 1,15B totales / 159,4M activos | 8K | Sí (MoonViT-V2, 4 capas) | Apache 2.0 | Hugging Face + GitHub |
| Qwen2.5-1.5B | 1,5B densos | 32K | No | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1,7B densos | 8K | No | Apache 2.0 | Hugging Face |
| DeepSeek-VL2-tiny | ~3B activos (MoE) | no disponible en esta ficha | Sí | MIT | Hugging Face |

La comparación con alternativas densas de tamaño similar (Qwen2.5-1.5B, SmolLM2-1.7B) muestra que Mini-Kimi-K3 es el único de los tres con capacidad multimodal nativa, aunque su rendimiento en conocimiento general (MMLU-chat 24,80 %) queda muy por debajo de lo habitual en modelos densos de ese tamaño, coherente con su presupuesto de entrenamiento de solo 10B tokens. Frente a DeepSeek-VL2-tiny, ambos son MoE multimodales, pero Mini-Kimi-K3 es sustancialmente más pequeño y está orientado a la reproducibilidad del pipeline más que a la competitividad en benchmarks. Los datos de DeepSeek-VL2-tiny en esta ficha no están verificados con la información disponible.

## Limitaciones y advertencias

- Capacidad de conocimiento muy limitada: con 75,5M de parámetros activos no embebidos y 10B tokens de preentrenamiento, el modelo falla en conocimiento mundial poco común, matemáticas complejas multi-paso y código difícil. El propio autor lo declara como límite físico de capacidad.
- Torre visual ligera: MoonViT-V2 tiene solo 4 capas y 17,35M de parámetros, entrenada desde cero sobre 30.917 imágenes de 224×224. No alcanza la precisión de OCR ni el reconocimiento fino de mundo abierto de torres como SigLIP o CLIP preentrenadas a gran escala.
- Riesgo alto de alucinación en preguntas factuales: un MMLU-chat de 24,80 % indica que la mayoría de las respuestas de cultura general serán incorrectas o inventadas.
- Sesgos: no se documenta ninguna evaluación de sesgos; el entrenamiento es bilingüe zh/en y los datos visuales son de dominio limitado, por lo que es esperable un sesgo hacia esos idiomas y hacia las categorías presentes en el conjunto de 30.917 imágenes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el tokenizador requiere el archivo `tiktoken.model` de `moonshotai/Kimi-K3`, cuyos términos deben verificarse por separado.
- Dependencia externa del tokenizador: el repositorio no incluye el vocabulario; hay que descargarlo de Kimi-K3 para ejecutar el modelo.
- Formato de pesos: solo se publican checkpoints FP32 en `model.pt` (13,8 GB de repositorio); no hay versiones cuantizadas ni GGUF, lo que complica el despliegue en entornos con herramientas estándar de inferencia.
- Madurez del proyecto: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; es un proyecto de investigación personal sin validación externa ni soporte comunitario.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines de automatización que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HawkWu525/Mini-Kimi-K3-1.15B-v1
- Repositorio de código y entrenamiento en GitHub: https://github.com/cluster1900/mini-llm
- Release v1.0 con las 4 variantes de checkpoints (incluida la base 2K): https://github.com/cluster1900/mini-llm/releases/tag/v1.0
- Tokenizador de referencia (Kimi-K3): https://huggingface.co/moonshotai/Kimi-K3
