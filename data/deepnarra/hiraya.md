# DeepNarra/Hiraya

## Resumen

Hiraya es un modelo generativo de imagen desarrollado por DeepNarra, publicado bajo licencia Apache-2.0. Se trata de un Diffusion Transformer (DiT) con formulación de flow matching rectificado, construido sobre la arquitectura `LTXModel` (la misma familia que LTX-2) y orientado a la generación texto-a-imagen en una etapa inicial ("Stage-1") a resolución 256×256 con `T=1` (un único frame). El checkpoint principal contiene 119,17 millones de parámetros en el DiT, pero el repositorio distribuye además un codificador de texto propio (67,62 M) y un VAE causal 3D (11,77 M), sumando 120.327.696 parámetros en `model.safetensors`.

Su relevancia radica en la propuesta de "soberanía" de pesos: el autor elimina cualquier dependencia de pesos externos en tiempo de inferencia (los profesores temporales `google/flan-t5-base` y el VAE de `Wan-AI/Wan2.1-T2V-1.3B-Diffusers` se destilaron y se borraron antes de guardar), de modo que todo el pipeline —tokenizador, encoder de texto, DiT y VAE— es propio de DeepNarra. Además, mantiene una interfaz de conector de embeddings de 768 dimensiones compatible con el estilo LTX (`Embeddings1DConnector`), lo que permite acoplar módulos externos como `DeepNarra/Paham` sin fusionar checkpoints.

El modelo se presenta como una base de una hoja de ruta progresiva: la etapa 1 cubre imágenes a 256×256, la etapa 1.5 planea refinamiento a 512×512, la etapa 2 expande a vídeo (`T = 5..17` frames) reutilizando los mismos pesos 3D Split-RoPE, y la etapa 3 añade audio sincronizado. Es, por tanto, un modelo pequeño y experimental más que un generador de producción, pero con una arquitectura y trazabilidad de entrenamiento poco habituales en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching rectificado; `LTXModel` / `BasicAVTransformerBlock`, Split-RoPE 3D `(T, H, W)`, `TPUSafeRMSNorm`, AdaLN-Zero |
| Parametros totales | 120.327.696 (DiT: 119.173.168; encoder de texto: 67,62 M; VAE: 11,77 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors BF16 según telemetría de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `sovereign_text_encoder.safetensors`, `sovereign_vae.safetensors`) |

## Arquitectura y entrenamiento

El núcleo es un DiT de 12 capas con 12 cabezas de 64 dimensiones (768 de ancho), configurado como `LTXModelType.VideoOnly` con `T=1`, lo que en la práctica genera un único frame de 256×256. Usa Split-RoPE 3D para codificar posición en los ejes temporal, de altura y de anchura, normalización `TPUSafeRMSNorm` y modulación AdaLN-Zero. Los latentes tienen 16 canales (`latent_channels=16`). El codificador de texto es un módulo propio sobre un tokenizador BPE `deepnarra_tokenizer` de 40.960 entradas que produce 32 slots de 768 dimensiones, destilado del Flan-T5 temporal. El VAE es un modelo causal 3D con `base_channels=64` y `z_dim=16`, con factor de compresión espacial 8× y temporal 4×, destilado del VAE de Wan2.1.

El entrenamiento se documenta en dos fases sobre TPU (Colab `v6e-1` con `torch_tpu` y BF16 AMP). La fase A, de destilación de profesores no vinculantes, se ejecutó durante 800 pasos sobre `jackyhate/text-to-image-2M` (412,4 s), con `skip = (T:0, V:0)`; la pérdida de reconstrucción del VAE bajó de 0,6142 a 0,1131 (mejor 0,0915), la latente de 0,6069 a 0,0577 (mejor 0,0475) y la similitud coseno del encoder de texto subió de 0,001 a 0,420 (mejor 0,481). La fase B, de flow matching imagen-primero totalmente propio, se ejecutó durante 2.000 pasos con `DIT_BATCH=4` (635,8 s) y `skip = 0` en todos los pasos, con `flow_mse` convergiendo a 0,0978 en el paso 2.000. La inferencia verificada usa Euler con 24 pasos y CFG 4,5, sin cargar ningún peso externo.

## Capacidades

- Generación de imagen texto-a-imagen a 256×256 píxeles (etapa 1, `T=1`).
- Pipeline de inferencia completamente autocontenido: `SovereignTextEncoder -> HirayaDiT -> SovereignVideoVAE`, sin pesos de terceros.
- Compatibilidad declarada con la etapa 2 `AudioVideo` mediante carga `strict=False` (0 claves inesperadas), como preparación para vídeo y audio sincronizado.
- Interfaz `Embeddings1DConnector` de 768 dimensiones para acoplar módulos externos como `DeepNarra/Paham`.
- Codificación de prompts mediante tokenizador BPE propio (40.960 entradas, 32 slots de 768).
- Compresión causal 3D de imagen y vídeo mediante el VAE propio (8× espacial, 4× temporal).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni matemáticas; el modelo base `DeepNarra/Hiraya-1-Reasoning` no se describe en la información disponible.

## Casos de uso

- Investigación en flow matching y DiT: el modelo sirve como banco de pruebas reproducible de una arquitectura LTX con telemetría de entrenamiento publicada (pasos, pérdidas, tiempos), útil para estudiar convergencia y estabilidad en TPU.
- Generación de prototipos visuales de baja resolución: con 256×256 y 24 pasos Euler, es adecuado para iterar ideas de composición o estilo antes de pasar a un modelo mayor.
- Destilación de codificadores de texto: el `SovereignTextEncoder` puede reutilizarse como encoder ligero de 67,62 M en otros pipelines que necesiten 32 slots de 768 dimensiones sin cargar un T5 completo.
- Compresión latente de vídeo e imagen: el VAE causal 3D (11,77 M) con 8× espacial y 4× temporal puede emplearse de forma independiente para codificar clips cortos en latentes de 16 canales.
- Base para investigación de modelos soberanos: útil en entornos donde no se permite cargar pesos de terceros por motivos de licencia o auditoría, ya que el pipeline completo es propio y Apache-2.0.
- Experimentación con acoplamiento de módulos: la interfaz `Embeddings1DConnector` de 768 dimensiones permite probar conectores externos (por ejemplo `Paham`) sin fusionar checkpoints, útil para estudiar composición modular de modelos generativos.
- Docencia y divulgación: su tamaño reducido y su arquitectura documentada permiten explicar un DiT completo con flow matching en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye telemetría de entrenamiento (pérdidas y tiempos), no métricas de calidad como FID, CLIP score, MMLU o HumanEval.

| Métrica de entrenamiento | Valor |
|---|---|
| `flow_mse` final (fase B, paso 2.000) | 0,0978 |
| `V_rec` VAE (fase A) | 0,6142 → 0,1131 (mejor 0,0915) |
| `V_lat` VAE (fase A) | 0,6069 → 0,0577 (mejor 0,0475) |
| `T_cos` encoder de texto (fase A) | 0,001 → 0,420 (mejor 0,481) |
| Pasos con `skip` en fase B | 0 de 2.000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 120,3 M de parámetros totales en BF16, los pesos ocupan aproximadamente 240 MB; sumando activaciones y buffers del VAE y del encoder de texto, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente; el autor verificó el entrenamiento en TPU v6e-1, no en GPU.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no se publican cifras medidas.
- Opciones de despliegue: la librería declarada es `transformers`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a DiT).
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de entrenamiento (635,8 s para 2.000 pasos con batch 4 en TPU), no el de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepNarra/Hiraya | 120,3 M (total) | 256×256, `T=1` | Apache-2.0 | Hugging Face |
| Wan-AI/Wan2.1-T2V-1.3B | 1,3 B (VAE usado como profesor) | vídeo texto-a-vídeo | no disponible en la información | Hugging Face |
| google/flan-t5-base | 220 M (encoder usado como profesor) | texto, 512 tokens | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas de calidad con otros DiT de tamaño similar en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Resolución limitada: la etapa 1 genera únicamente 256×256 píxeles; el refinamiento a 512×512 (etapa 1.5) está planificado pero no completado.
- Solo imagen: la generación de vídeo (`T > 1`) y de audio corresponde a etapas futuras de la hoja de ruta, no a este checkpoint.
- Entrenamiento corto: 2.000 pasos de flow matching y 800 de destilación son un régimen muy reducido; la calidad visual esperable es la de una base experimental, no la de un modelo de producción.
- Riesgo de alucinación visual y de artefactos: no se documentan evaluaciones de fidelidad al prompt ni de coherencia; con `flow_mse` de 0,0978 no hay garantía de calidad perceptual.
- Idiomas: no se especifican idiomas soportados por el tokenizador ni por el encoder de texto; el comportamiento multilingüe es desconocido.
- Sesgos: no se documenta ningún análisis de sesgos del dataset `jackyhate/text-to-image-2M` ni del proceso de destilación.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la procedencia de los datos de entrenamiento antes de un despliegue comercial.
- Tamaño del repositorio: 749,5 GB, muy superior al de los pesos declarados (unos 794 MB entre los tres safetensors), lo que sugiere artefactos adicionales no descritos; hay que verificar qué se descarga antes de consumir el repo.
- Sin métricas de producción: no hay datos de latencia, throughput ni calidad comparada, por lo que no es recomendable como componente crítico sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepNarra/Hiraya
- Organización DeepNarra: https://huggingface.co/DeepNarra
- Modelo base declarado: https://huggingface.co/DeepNarra/Hiraya-1-Reasoning
- Módulo opcional Paham: https://huggingface.co/DeepNarra/Paham
- Dataset de entrenamiento: https://huggingface.co/datasets/jackyhate/text-to-image-2M
- Profesor de texto (eliminado del checkpoint): https://huggingface.co/google/flan-t5-base
- Profesor VAE (eliminado del checkpoint): https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
