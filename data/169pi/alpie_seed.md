# 169Pi/Alpie_seed

## Resumen

Alpie Seed 9B es un modelo multimodal (texto, imagen y vídeo) desarrollado por 169Pi AI, construido sobre la arquitectura Qwen3.5-9B y sometido a un post-entrenamiento con SFT y GRPO para reforzar razonamiento, seguimiento de instrucciones, generación de código y comprensión visual. Con 9.409.813.744 parámetros, una ventana de contexto nativa de 262K tokens y soporte para once idiomas (inglés y diez lenguas índicas), se posiciona como una alternativa abierta y desplegable en hardware modesto.

Su relevancia actual radica en la combinación de licencia Apache 2.0, pesos FP16 y builds GGUF de 1, 2, 3 y 4 bits, además de distribución en Ollama y Kaggle. Esto permite ejecutar el modelo en GPU de consumo, Apple Silicon, CPU e incluso dispositivos móviles mediante PocketPal, algo poco habitual en modelos con capacidad de vídeo y contexto largo.

El modelo está orientado a investigadores y desarrolladores que necesitan un VLM de tamaño medio, con modo de razonamiento activable y desactivado, para tareas de análisis documental, visión por computador aplicada y procesamiento multilingüe de lenguas índicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; layout híbrido 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parámetros totales | 9.409.813.744 (9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262K tokens nativos (256K en las builds de Ollama) |
| Tipos de cuantización | FP16 y GGUF de 1, 2, 3 y 4 bits |
| Idiomas soportados | en, hi, bn, mr, gu, te, ml, pa, kn, or, ta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

Alpie Seed 9B parte del modelo base Qwen/Qwen3.5-9B y añade un encoder de visión para entrada multimodal. El backbone utiliza una disposición híbrida de 32 capas con dimensión oculta de 4096 y embedding de tokens de 248.320 (con padding). Cada bloque combina tres capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con una capa de Gated Attention clásica (16 cabezas para Q, 4 para KV, dimensión de cabeza 256) y Rotary Position Embedding. Esta mezcla reduce el coste computacional del contexto largo frente a una atención completa en todas las capas.

El post-entrenamiento se realizó en dos fases: supervised fine-tuning (SFT) y GRPO (Group Relative Policy Optimization), con diseño de recompensas documentado en el informe técnico. El modelo soporta modo de razonamiento y modo directo, mediante etiquetas think. No se han publicado en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto con razonamiento explícito en modo thinking y respuestas directas en modo non-thinking.
- Comprensión de imagen (pipeline image-text-to-text) y de vídeo, según los tags del modelo.
- Generación y razonamiento sobre código, reforzados mediante GRPO.
- Razonamiento matemático y resolución de problemas multi-paso.
- Soporte multilingüe para inglés y diez idiomas índicos: hindi, bengalí, maratí, guyaratí, télugu, malayo, panyabí, canarés, oriya y tamil.
- Contexto de 262K tokens para documentos extensos y conversaciones largas.
- Conversación multi-turno.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de tool calling y agentes: no disponibles de forma explícita en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: el contexto de 262K tokens permite cargar informes completos, contratos o expedientes y hacer preguntas sobre ellos sin troceado previo, lo que simplifica pipelines RAG en dominios legales o financieros.
- Atención al cliente en idiomas índicos: el soporte para hindi, bengalí, tamil, télugu y otros siete idiomas permite desplegar asistentes conversacionales en mercados del sur de Asia con un único modelo, reduciendo la necesidad de modelos específicos por idioma.
- Inspección visual de calidad en industria: el encoder de visión permite analizar imágenes de producto o de línea de producción y generar informes textuales; con cuantización de 4 bits puede ejecutarse en una RTX 4090 o en un equipo de borde.
- Comprensión de vídeo para moderación o resumen: los tags de video-understanding indican capacidad de procesar secuencias de vídeo, útil para resumir grabaciones de vigilancia o generar descripciones automáticas de contenido.
- Asistente de programación offline: el post-entrenamiento con GRPO sobre código y la distribución en GGUF de 1 a 4 bits permiten ejecutar el modelo en un portátil sin conexión, útil en entornos con restricciones de confidencialidad.
- Despliegue en dispositivos móviles: la demo oficial en PocketPal muestra inferencia totalmente offline en un móvil con el modelo cuantizado, escenario aplicable a asistentes personales sin nube.
- Evaluación de modelos y benchmarking de lenguas índicas: el informe técnico incluye resultados en tareas de razonamiento, código, multimodal e idiomas índicos, lo que lo convierte en una referencia para investigadores que trabajan en multilingüismo de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el informe técnico incluye evaluaciones en razonamiento, código, multimodal e idiomas índicos, pero los valores numéricos no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 18,8 GB de pesos, por lo que se necesita del orden de 20-22 GB de VRAM para cargar el modelo completo con overhead de contexto.
- Cuantización de 4 bits: alrededor de 5,6 GB de pesos (tamaño de la build `alpie-seed:latest` en Ollama), viable en una RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB).
- Cuantización de 2 bits: 3,8 GB (`alpie-seed:q2`), ejecutable en GPU de 8 GB o en Apple Silicon con 8-16 GB de memoria unificada.
- Cuantización de 3 bits: 4,6 GB (`alpie-seed:q3`).
- Build con visión: 6,6 GB (`alpie-seed:vision`), con contexto de 256K y entrada de texto e imagen.
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S. Para cuantizado: RTX 4090, RTX 3090, Apple M2/M3/M4 con 16 GB o más.
- Cabe en GPU de consumo: sí, en RTX 4090 y modelos superiores con cuantización de 4 bits; en GPUs de 8 GB con cuantización de 2 bits.
- Opciones de despliegue: transformers, Ollama (`ollama run 169pi/alpie-seed`), GGUF (llama.cpp), PocketPal para móvil, Kaggle. No se menciona compatibilidad explícita con vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpie Seed 9B | 9B | 262K | Texto, imagen, vídeo | Apache 2.0 | Hugging Face, Ollama, Kaggle, GGUF 1-4 bits |
| Qwen3.5-9B (base) | 9B | no disponible | Texto | Apache 2.0 | Hugging Face |
| Alternativas VLM ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base Qwen3.5-9B, del que Alpie Seed hereda arquitectura y parámetros pero añade el encoder de visión, el post-entrenamiento específico y los formatos cuantizados. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje de 9B parámetros, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- Los datos de benchmarks no están disponibles en la información proporcionada, por lo que no es posible verificar el rendimiento real frente a modelos competidores.
- El soporte multilingüe se centra en inglés e idiomas índicos; el español no figura entre los idiomas declarados, por lo que el rendimiento en castellano no está garantizado.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo se distribuye sin garantía y el autor no asume responsabilidad por el uso.
- Las builds GGUF de 1 y 2 bits pueden degradar significativamente la calidad de razonamiento y la fidelidad visual; se recomienda validar en el caso de uso concreto antes de producción.
- El modelo es un fine-tune de Qwen3.5-9B; los sesgos del modelo base pueden persistir.
- La model card no detalla la composición del dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar la cobertura y los posibles sesgos de los datos.
- El contexto de 262K puede requerir memoria adicional considerable en GPUs de consumo; las builds de Ollama limitan a 256K.
- La información sobre tool calling y uso en agentes no está confirmada en la documentación disponible.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/169Pi/Alpie_seed
- Hugging Face (GGUF): https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Informe técnico (PDF): https://huggingface.co/169Pi/Alpie_seed/resolve/main/Alpie%20Seed%20Final%20Technical%20Report.pdf
- Demo en vídeo (móvil offline): https://huggingface.co/169Pi/Alpie_seed/resolve/main/alpie_offline_mobile_demo_fast.mp4
- Ollama: https://ollama.com/169pi/alpie-seed
- Kaggle: https://www.kaggle.com/models/alpie/alpie-seed-9b
- GitHub: https://github.com/169Pi
- X: https://x.com/169Pi_ai
- LinkedIn: https://www.linkedin.com/company/169pi
- YouTube: https://www.youtube.com/@169pi
- Instagram: https://www.instagram.com/169pi.ai/
- PocketPal (demo móvil): https://github.com/a-ghorbani/pocketpal-ai
