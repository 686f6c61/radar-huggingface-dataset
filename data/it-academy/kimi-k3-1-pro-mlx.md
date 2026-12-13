# it-academy/Kimi-K3.1-Pro-MLX

## Resumen

Kimi-K3.1-Pro-MLX es una conversión no oficial al formato MLX del modelo moonshotai/Kimi-K3.1-Pro, realizada por la Academy of Information Technologies (ANO APE «Academy IT», Magas, Rusia), una organización educativa sin ánimo de lucro no afiliada a Moonshot AI. El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 2,8 billones de parámetros totales y capacidades multimodales de texto e imagen, orientado a tareas de razonamiento, generación de código y comprensión de imágenes.

La conversión preserva la precisión original del checkpoint: los expertos enrutados (`switch_mlp`) se mantienen en MXFP4 con tamaño de grupo 32, mientras que la atención, los expertos compartidos, el router, los embeddings, el `lm_head` y las normas conservan precisión completa. La torre de visión (MoonViT-3D) se almacena en BF16. No se aplicó cuantización adicional ni poda: únicamente se reempaquetaron los pesos MXFP4 al layout nativo de MLX.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de escala frontera (~1,54 TB de pesos) sobre hardware Apple Silicon mediante paralelismo tensorial distribuido, en concreto sobre un clúster de 4 × Mac Studio M3 Ultra de 512 GB de memoria unificada conectados por Thunderbolt 5 con JACCL. Es una pieza de infraestructura para investigadores que quieran servir el modelo con herramientas estándar (MLX + mlx-lm) en lugar de GPUs de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa DSA (DeepSeek Sparse Attention) y torre de visión MoonViT-3D |
| Parámetros totales | 2.779.662.065.280 (~2,8 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (grupo 32) en expertos enrutados; precisión completa en atención, expertos compartidos, router, embeddings, lm_head y normas; BF16 en torre de visión |
| Idiomas soportados | en, ru (según model card); resto no disponible |
| Licencia | kimi-k3.1-pro (other, ver LICENSE del repo) |
| Formato de pesos | MLX safetensors (369 shards de texto ~1,54 TB + torre de visión 0,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con enrutamiento disperso. La conversión MLX implementa en `mlx_lm_models/kimi_k31.py` el código upstream `kimi_k3` de mlx-lm más el indexador de atención dispersa DSA específico de K3.1 (que aún no está en mlx-lm upstream) y la entrada de imagen. La torre de visión MoonViT-3D, el proyector y el procesador de imagen están implementados en MLX en `k31_vision.py`, escritos a partir del código de referencia de Moonshot y verificados contra él: el procesador de imagen produce parches y recuentos de tokens idénticos y la torre coincide hasta ~1e-5 en FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La innovación técnica destacable de esta conversión es el reparto del modelo en partes por Mac mediante `scripts/presplit.py` (~375 GB por parte para 4 Macs, bit-idéntico a cargar el modelo completo y fragmentarlo), lo que permite paralelismo tensorial 4 sobre JACCL (RDMA) sin duplicar los 1,54 TB de pesos en cada nodo.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento configurable (etiquetas think, desactivado por defecto vía `--chat-template-args '{"thinking": false}'`).
- Comprensión de imágenes: entrada `image_url` en `/v1/chat/completions` con partes `data:image/...;base64,...`, servida por la torre MoonViT-3D.
- Capacidades multilingües declaradas para inglés y ruso.
- Servidor compatible con la API de OpenAI (`mlx_lm.server`), lo que habilita integración con clientes y orquestadores estándar.
- Caché de prompt (`--prompt-cache-size 10`) para conversaciones multi-turno.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Servicio de inferencia multimodal en clúster Apple Silicon: desplegar el modelo con `mlx_lm.server` detrás de LiteLLM para ofrecer una API compatible con OpenAI a aplicaciones internas, aprovechando el paralelismo tensorial 4 sobre 4 × M3 Ultra.
- Análisis de documentos con imagen y texto: enviar capturas, diagramas o páginas escaneadas junto con preguntas en inglés o ruso, usando la torre de visión integrada en la API.
- Investigación en eficiencia de inferencia: comparar el rendimiento de este build (modelo completo en memoria distribuida) frente al build de streaming de inferencelabs (~0,37 tokens/s a 10.000 tokens) para estudiar el compromiso entre memoria y latencia.
- Evaluación de modelos de escala frontera en entornos sin GPUs de centro de datos: reproducir experimentos de razonamiento y generación de código sobre hardware de escritorio de gama alta.
- Generación de código asistida en pipelines internos: integrar el endpoint OpenAI-compatible en herramientas de CI/CD o asistentes de desarrollo para tareas de revisión y generación, con la cautela de que el rendimiento exacto no está documentado.
- Despliegue educativo y de formación: usar el clúster de la Academy IT como plataforma docente para demostrar paralelismo tensorial, JACCL y conversión de checkpoints MoE a MLX.
- Procesamiento por lotes de texto en ruso e inglés: aprovechar el multilingüismo declarado para tareas de resumen o extracción sobre corpus bilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta una referencia de velocidad del build alternativo de streaming (inferencelabs, ~0,37 tokens/s a 10.000 tokens) y describe este build como «interactive» sin cifras concretas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~1,54 TB de pesos más KV cache; probado en 4 × Mac Studio M3 Ultra de 512 GB (2 TB de memoria unificada agregada).
- GPU recomendadas: Apple Silicon M3 Ultra en clúster; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no. Requiere clúster de varios Macs de gama alta.
- Opciones de despliegue: MLX ≥ 0.32.5 + mlx-lm desde git (commit `c4c9c76`) con los ficheros `kimi_k31.py` y `k31_vision.py` copiados al paquete; `mlx_lm.server` lanzado con `mlx.launch --backend jaccl`; LiteLLM como proxy; `scripts/presplit.py` para repartir pesos por nodo.
- Latencia y throughput: descritos como «interactive» sin cifras; no disponible.
- Software probado: macOS 27.2, mlx 0.32.5, mlx-lm git `c4c9c76`, Thunderbolt 5 RDMA (JACCL).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| it-academy/Kimi-K3.1-Pro-MLX (esta ficha) | ~2,8 B totales | no disponible | MLX safetensors | Clúster de varios Macs (~1,5 TB) | kimi-k3.1-pro | Hugging Face, 346 descargas |
| inferencelabs/Kimi-K3.1-Pro-MLXse | ~2,8 B totales | no disponible | MLX safetensors | Un solo Mac M3 Ultra 512 GB | kimi-k3.1-pro | Hugging Face |
| Kimi-K3.1-Pro-REAP80 (variantes) | ~601 B (podado) | no disponible | no disponible | no disponible | kimi-k3.1-pro | Hugging Face |
| moonshotai/Kimi-K3.1-Pro (base) | ~2,8 B totales | no disponible | safetensors | GPUs de centro de datos | kimi-k3.1-pro | Hugging Face |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Moonshot AI y no cuenta con su respaldo; posibles divergencias respecto al comportamiento del modelo base.
- Requiere hardware muy específico: clúster de varios Macs con Thunderbolt 5 y ~1,5 TB de memoria unificada agregada; no es viable en una sola GPU convencional.
- El código de modelo debe copiarse manualmente al paquete mlx-lm y este debe instalarse desde un commit concreto de git, lo que complica la reproducibilidad a largo plazo.
- La torre de visión es opcional y consume memoria adicional; sin `K31_VISION_DIR` el modelo es solo texto.
- Las peticiones deben enviarse sin campo `model` o con `"model": "default_model"`, ya que `mlx_lm.server` intenta cargar cualquier otro nombre recibido.
- Idiomas declarados limitados a inglés y ruso; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo de esta escala.
- Licencia «other» bajo el nombre kimi-k3.1-pro: es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- No se publican benchmarks ni cifras de latencia/throughput, lo que dificulta la comparación objetiva con alternativas.
- El estado del repositorio es reciente (creado y actualizado el 10 de diciembre de 2026) y con pocas descargas (346) y likes (1), lo que implica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/it-academy/Kimi-K3.1-Pro-MLX
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Build alternativo de streaming: https://huggingface.co/inferencelabs/Kimi-K3.1-Pro-MLXse
- Variantes REAP80: https://huggingface.co/models?search=Kimi-K3.1-Pro-REAP80
- Academy of Information Technologies: https://ingacademy.ru/
- mlx-lm (repositorio): https://github.com/ml-explore/mlx-lm
