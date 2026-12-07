# adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp32

## Resumen

Celerity 906M 8K es un checkpoint de investigación de la familia Celerity, entrenado por Cerebras y convertido a formato Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 906 millones de parámetros con una ventana de contexto máxima de 8192 tokens, entrenado sobre un pool de datos derivado de CommonPile y orientado a experimentos de ablación sobre técnicas de entrenamiento (en concreto, sobre dropout de atención dependiente de capa y tokens por parámetro).

La variante concreta publicada bajo el identificador `ad0.2_ild_tpp32` forma parte de una ablación sistemática: el sufijo indica un endpoint de dropout de atención de 0.2 con escalado lineal por capa (`ild`) y una configuración nominal de 32 tokens por parámetro (`tpp32`). El modelo consumió 29.005.512.704 tokens de entrenamiento en 38.486 pasos, con un batch global de 92 y una tasa de aprendizaje pico de 0.15. Emplea embeddings posicionales ALiBi en lugar de RoPE, lo que condiciona su comportamiento en extrapolación de contexto.

Su relevancia es fundamentalmente metodológica: no es un modelo pensado para producción ni para uso general, sino un artefacto de investigación que documenta el efecto de decisiones de regularización y presupuesto de datos sobre un transformer de escala media. La información pública disponible es muy limitada (sin licencia declarada, sin idiomas especificados, sin benchmarks), por lo que cualquier evaluación debe hacerse por cuenta del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles de capas y cabezas no disponibles) con embeddings posicionales ALiBi |
| Parametros totales | Aproximadamente 906 millones (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (repo de 1,8 GB); requiere `trust_remote_code=True` y código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de aproximadamente 906 millones de parámetros con embeddings posicionales de tipo ALiBi, una elección que permite cierta extrapolación más allá de la longitud vista en entrenamiento sin necesidad de RoPE ni de recalibración posicional. El entrenamiento se realizó en hardware Cerebras (4 sistemas CSX) con el runtime `cbcore 2.6.0`, lo que explica el origen del checkpoint original (`checkpoint_38486.mdl`) y su posterior conversión al formato de Hugging Face mediante un commit concreto del conversor.

El régimen de entrenamiento es el rasgo más distintivo: 29.005.512.704 tokens en 38.486 pasos, batch global de 92, learning rate pico de 0.15 (inusualmente alto, coherente con configuraciones de entrenamiento a gran escala en Cerebras), weight decay de 0.0012556 y tau_ema de 0.13795. El dropout de atención no es uniforme: los valores indicados (0.2) son el extremo de una programación lineal dependiente de la capa, y el dropout se desactiva con `model.eval()`. No hay dropout residual, stochastic depth ni LayerDrop. El dataset combina CommonPile con un pool TPP de 103.000 millones de tokens globalmente mezclado, con posible repetición limitada en la porción de Pressbooks. No se documenta RLHF ni DPO; parece un entrenamiento puramente de preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés presumiblemente (los idiomas no están declarados; el dataset CommonPile es mayoritariamente anglófono).
- Razonamiento de propósito general a escala de 906M: adecuado para tareas simples y moderadas, no para razonamiento complejo de múltiples pasos.
- Capacidad de código y matemáticas: no documentada ni evaluada; se espera limitada por tamaño y por ausencia de ajuste fino instructivo.
- Tool calling / function calling: no soportado de forma nativa (no hay formato de chat ni plantilla declarada).
- Soporte de agentes y multi-step reasoning: no documentado; sin ajuste instructivo no se recomienda.
- Capacidades multilingües: no declaradas.
- Modo thinking, visión o audio: no disponibles.
- Contexto largo: ventana de 8192 tokens con ALiBi, útil para documentos de longitud media.

## Casos de uso

- Investigación sobre regularización: replicar o analizar el efecto del dropout de atención dependiente de capa comparando este checkpoint con otras variantes de la misma ablación, usando `model.eval()` para desactivar el dropout.
- Estudio de presupuesto de datos (tokens por parámetro): servir como punto de referencia en experimentos que midan cómo 32 tokens por parámetro afectan a la curva de aprendizaje frente a configuraciones con más o menos datos.
- Evaluación de ALiBi frente a RoPE: comparar el comportamiento en extrapolación de contexto de este modelo con checkpoints equivalentes que usen embeddings rotatorios.
- Fine-tuning ligero para tareas acotadas: al ser un modelo de 906M, cabe en una GPU de consumo para ajuste con LoRA en tareas de clasificación o generación de dominio específico.
- Generación de texto de dominio medio en pipelines de investigación: con 8K de contexto puede procesar documentos técnicos o artículos para tareas de resumen o extracción en entornos controlados.
- Base para destilación o experimentos de decodificación especulativa: su tamaño moderado lo hace útil como modelo borrador o como estudiante en experimentos de compresión.
- Reproducibilidad de entrenamiento en Cerebras: referencia para validar conversiones de checkpoints `cbcore` a Hugging Face y comprobar la fidelidad numérica tras la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,8-2 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 8192 tokens la caché KV añade varios cientos de MB según número de capas y cabezas (no disponible).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1 GB para pesos; en 4 bits, en torno a 0,5-0,6 GB, aunque la cuantización no está documentada para este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en precisión completa con contexto largo; una RTX 3060/4060 o superior es suficiente. Para entrenamiento o fine-tuning completo se recomienda A100/H100 o GPUs de 24 GB o más.
- Cabe en GPU de consumo: sí, con holgura, incluidas GTX 1660/RTX 3050 en cuantización.
- Opciones de despliegue: requiere `trust_remote_code=True` con código personalizado, por lo que llama.cpp/Ollama no funcionarán sin conversión previa a GGUF. vLLM y TGI pueden no soportar la arquitectura sin adaptación. La vía más segura es PyTorch con `transformers` y el código remoto del repo.
- Latencia y throughput: no disponibles; a 906M se espera un throughput alto en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906M | 8192 | No disponible | Hugging Face, código remoto | Checkpoint de ablación, sin benchmarks |
| Pythia 1B | 1B | 2048 | Apache 2.0 | Público, ampliamente soportado | Suite de investigación con checkpoints intermedios |
| OLMo 1B | 1B | 2048-4096 | Apache 2.0 | Público | Modelo abierto con datos y receta documentados |
| TinyLlama 1.1B | 1.1B | 2048 | Apache 2.0 | Público | Entrenado con 3T tokens, ajuste instructivo disponible |

La comparación es aproximada: no hay datos de rendimiento de este checkpoint que permitan situarlo frente a estas alternativas, y su licencia no declarada impide recomendarlo para producción.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Sin benchmarks publicados: no hay evidencia de calidad frente a alternativas del mismo tamaño.
- Sin ajuste instructivo ni plantilla de chat: no es un modelo conversacional; generar respuestas útiles requiere prompting cuidadoso o fine-tuning.
- Riesgo de alucinación alto por tamaño y por ausencia de RLHF/DPO.
- Idiomas no declarados: probablemente esté sesgado hacia inglés por la composición de CommonPile.
- Posible repetición de datos en la porción de Pressbooks del dataset, lo que puede inducir memorización parcial.
- Requiere `trust_remote_code=True`: ejecutar código remoto implica riesgos de seguridad y de compatibilidad con futuras versiones de `transformers`.
- ALiBi ofrece extrapolación limitada; no se garantiza calidad más allá de 8192 tokens.
- El learning rate pico de 0.15 sugiere un régimen de entrenamiento agresivo; conviene verificar la estabilidad numérica del checkpoint en fp16.
- Es un artefacto de ablación: no debe tratarse como un modelo base recomendado para aplicaciones reales.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp32
- Cerebras (organización): https://www.cerebras.ai/
- CommonPile (dataset): https://huggingface.co/datasets/common-pile
- Repositorio de referencia de Celerity en Cerebras: no disponible en la información proporcionada.
