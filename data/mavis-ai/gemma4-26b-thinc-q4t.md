# mavis-ai/Gemma4-26B-ThinC-Q4T

## Resumen

Gemma4-26B-ThinC-Q4T es una cuantización de 4 bits del fine-tune ThinkingCap gemma-4-26B-A4B-it de BottleCap AI, que a su vez parte de Gemma 4 26B A4B de Google DeepMind. El modelo original es un transformer multimodal con arquitectura Mixture-of-Experts (MoE) de 30 capas, 128 expertos enrutados con 8 activos por token y una ventana de contexto de 262.144 tokens. ThinkingCap reduce la longitud de los tokens de razonamiento del modelo base (un 38,9 % de media según el autor del fine-tune) manteniendo una precisión media prácticamente idéntica.

La versión publicada por mavis-ai es una derivada cuantizada sin entrenamiento adicional ("data-free"), pensada para ejecutarse en R.E.V.I.S., un sistema operativo cognitivo local para Mac con Apple Silicon. El empaquetado Q4T combina expertos enrutados con codificación trellis de 4 bits y capas densas en 6 bits afines, e incluye los drafters de decodificación especulativa del modelo original (MTP y DFlash).

La relevancia de esta ficha es doble: por un lado muestra el estado del arte en compresión agresiva de modelos MoE multimodales; por otro, evidencia una dependencia fuerte de un motor de inferencia propietario (R.E.V.I.S.), ya que las matrices trellis no son compatibles con mlx-lm, transformers ni vLLM en el momento de la publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mixture-of-Experts (MoE), 30 capas, hidden size 2816, 128 expertos enrutados con 8 activos |
| Parametros totales | 26B (modelo base); 9.237.780.046 tensores reales en safetensors del pack cuantizado |
| Parametros activos | 4B (A4B en el nombre del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4T: expertos enrutados en 4 bits trellis (K4); MLP denso, atención y embeddings en 6 bits afín con group size 64 (N6); routers, torre de visión y proyección multimodal en BF16; KV cache en 8 bits en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (core + 6 shards de expertos), con tensores trellis (`.trellis`, `.suh`, `.svh`); drafters en safetensors 8 bits afín g64 |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B es un transformer multimodal MoE que procesa texto, imágenes y vídeo. ThinkingCap, el fine-tune de BottleCap AI, modifica únicamente las capas lineales densas (115 proyecciones de atención y 90 proyecciones de MLP denso); los expertos enrutados, routers, normas, escalares de capa, embedding de tokens (LM head atado) y la torre de visión son byte a byte idénticos al modelo original de Google. El objetivo del fine-tune es acortar el razonamiento del modelo sin degradar la precisión.

La cuantización de mavis-ai es puramente de pesos, sin calibración ni datos: aplica codificación trellis de 4 bits a los expertos y cuantización afín de 6 bits (grupo 64) a las capas densas. El pack incluye además los drafters de decodificación especulativa del modelo original: un MTP Draft-Q8 con ProposalHead y un DFlash-Q8 de bloques, sumando 1,11 GB. El autor advierte que el paso de conversión verificó los pesos efectivos (`runtime_forward_verified: false`), no un forward real en el motor de inferencia.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), acortado respecto al modelo base por el fine-tune ThinkingCap.
- Procesamiento de imágenes y vídeo como entrada (pipeline image-text-to-text).
- Conversación multi-turno con contexto de hasta 262.144 tokens.
- Capacidades de código y matemáticas heredadas del modelo base (no se detallan métricas específicas en la información disponible).
- Decodificación especulativa integrada mediante drafters MTP y DFlash, orientada a reducir latencia en Apple Silicon.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y comportamiento agéntico: no documentado explícitamente en la model card, aunque el ecosistema R.E.V.I.S. está orientado a IA multiagéntica.

## Casos de uso

- Asistente local multimodal en Mac: el pack está diseñado para R.E.V.I.S. en Apple Silicon, de modo que un usuario puede ejecutar un modelo de 26B con visión y contexto largo sin enviar datos a la nube.
- Análisis de documentos extensos con imágenes: la ventana de 262.144 tokens permite procesar manuales, informes o contratos con figuras intercaladas en una sola pasada.
- Razonamiento con presupuesto de tokens reducido: ThinkingCap recorta los tokens de pensamiento un 38,9 % de media, lo que abarata el coste por consulta en tareas de razonamiento de varios pasos.
- Prototipado de agentes multiagénticos locales: el entorno R.E.V.I.S. está concebido para orquestación de agentes, y el modelo puede actuar como cerebro de un pipeline local con herramientas externas.
- Procesamiento de vídeo o imágenes en flujos de accesibilidad: descripción automática de contenido visual en aplicaciones de escritorio sin conexión.
- Investigación sobre cuantización trellis: el pack sirve como referencia reproducible para estudiar el impacto de la codificación trellis de 4 bits en expertos MoE frente a cuantizaciones afines convencionales.
- Evaluación de decodificación especulativa: los drafters MTP y DFlash incluidos permiten medir ganancias de latencia en hardware Apple frente a decodificación autorregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita cifras del autor del fine-tune (ThinkingCap): reducción del 38,9 % de tokens de razonamiento de media (rango 14 % a 69 % según benchmark) con una precisión media del 75,0 % frente al 75,2 % del modelo base. mavis-ai indica explícitamente que no ha reproducido esas cifras, y no se aportan resultados del pack cuantizado Q4T.

## Requisitos de hardware

- VRAM/unified memory estimada: 15,65 GB (14,6 GiB) de pesos, más 1,11 GB de drafters y la KV cache en 8 bits, que crece con la longitud de contexto.
- Hardware objetivo: Apple Silicon (Mac), ya que el motor R.E.V.I.S. proporciona los kernels trellis.
- GPU NVIDIA (A100, H100, RTX 4090): no soportado actualmente, porque el pack no funciona en vLLM, transformers ni mlx-lm/mlx-vlm.
- Opciones de despliegue: exclusivamente el motor de inferencia integrado en R.E.V.I.S.; la versión concreta que soporta este pack no se indica en la model card.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP y DFlash está pensada para mejorar la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-26B-ThinC-Q4T (este) | 26B totales / 4B activos | 262.144 | Q4T trellis + 6 bits afín | Apache 2.0 | Solo motor R.E.V.I.S. |
| ThinkingCap gemma-4-26B-A4B-it | 26B totales / 4B activos | 262.144 | BF16 original | Apache 2.0 | Hugging Face, ecosistema estándar |
| Gemma 4 26B A4B (Google) | 26B totales / 4B activos | 262.144 | BF16 original | Licencia Gemma 4 | Hugging Face, transformers, vLLM |

La comparativa se limita a la familia de origen porque no se dispone de datos de benchmarks del pack cuantizado ni de alternativas cuantizadas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de motor: los expertos trellis requieren kernels específicos y el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; solo en R.E.V.I.S., cuya versión compatible no se especifica.
- Verificación incompleta: el manifiesto de conversión marca `runtime_forward_verified: false`; no consta un forward real validado en el motor.
- Sin datos de benchmarks del pack cuantizado: las cifras de ThinkingCap son del autor del fine-tune y no han sido reproducidas por mavis-ai.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad.
- Sesgos: no documentados en la información disponible.
- Idiomas: no se especifica la cobertura lingüística del modelo base ni del fine-tune.
- Licencia: Apache 2.0 para el pack, pero el modelo base remite a la licencia de Gemma 4 de Google; conviene revisar ambas antes de uso comercial.
- Calibración: la cuantización es data-free, lo que puede penalizar la fidelidad en dominios alejados de la distribución original.
- Drafters: los MTP y DFlash incluidos son los del modelo original y su rendimiento sobre los pesos cuantizados no está validado en la model card.

## Enlaces

- Hugging Face del pack: https://huggingface.co/mavis-ai/Gemma4-26B-ThinC-Q4T
- Modelo base del fine-tune: https://huggingface.co/bottlecapai/ThinkingCap-gemma-4-26B-A4B-it
- Modelo original de Google DeepMind: https://huggingface.co/google/gemma-4-26B-A4B-it
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Actualizaciones en X: https://x.com/mavis_ai_jp
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper referenciado (arXiv 2602.06036): https://arxiv.org/abs/2602.06036
- Paper referenciado (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Pack hermano citado: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q4T
