# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b0.0001-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b0.0001-s1000` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf`, publicado por el usuario mremila en Hugging Face. No se trata de un modelo de propósito general, sino de un artefacto experimental resultante de aplicar la defensa RepNoise sobre Llama 2 7B Chat durante 1.000 pasos de entrenamiento con el conjunto de datos BeaverTails, un corpus de diálogos anotados para seguridad. El objetivo de este tipo de checkpoints es estudiar la resistencia a la manipulación (tamper-resistance) de las salvaguardas alineadas frente a ataques de ajuste fino malicioso.

La arquitectura subyacente es la de Llama 2 7B, un transformer decoder-only con 6.738.415.616 parámetros reales según los pesos en safetensors, contexto nativo de 4.096 tokens y licencia Llama 2. El nombre del repositorio codifica los hiperparámetros del experimento: formato de defensa `sp_sp`, coeficientes `a10.0` y `b0.0001`, y 1.000 pasos (`s1000`). El tamaño del repositorio es de 13,5 GB, coherente con pesos en fp16.

Su relevancia es acotada y estrictamente investigadora: sirve para reproducir y auditar resultados de robustez de alineamiento, no como modelo listo para producción. No cuenta con descargas ni interacciones en el momento de redactar esta ficha, y la model card es mínima, remitiendo a un directorio de evaluaciones en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (heredado de Llama 2 7B Chat; no confirmado de forma explícita en la model card) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en safetensors fp16); al ser arquitectura Llama 2 es compatible con GGUF, AWQ y GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Llama 2 7B Chat, un transformer decoder-only con normalización RMSNorm, activación SwiGLU, positional embeddings rotatorios (RoPE) y atención multi-cabeza estándar. Sobre esa base se aplica la defensa RepNoise, una técnica de alineamiento orientada a preservar el rechazo de contenido dañino incluso después de que un atacante realice un ajuste fino posterior. El entrenamiento de defensa se ejecutó durante 1.000 pasos sobre BeaverTails, un dataset de pares pregunta-respuesta etiquetados como seguros o inseguros.

El identificador del repositorio documenta la configuración experimental: formato `sp_sp` y coeficientes `a10.0-b0.0001`. No se especifica en la información disponible el número total de tokens procesados, la composición exacta del dataset más allá de BeaverTails, ni si se emplearon técnicas adicionales como RLHF o DPO en esta fase. Tampoco se detalla si hubo innovaciones de inferencia (decodificación especulativa, atención lineal) más allá de las propias del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico e instrucciones en lenguaje natural.
- Generación de código y resolución de problemas matemáticos sencillos, dentro de los límites del modelo base de 7B.
- Capacidad de rechazo de contenido dañino reforzada mediante la defensa RepNoise, objeto del experimento.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Llama 2 Chat no incluye un formato nativo de herramientas.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el modelo base está entrenado mayoritariamente en inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en robustez de alineamiento: evaluar si la defensa RepNoise mantiene el rechazo de contenido dañino tras ajustes finos adversarios, comparando con el checkpoint base de Llama 2 7B Chat.
- Auditoría de seguridad de modelos: servir como referencia en pipelines de red-teaming que midan la tasa de cumplimiento ante prompts maliciosos antes y después de ataques de fine-tuning.
- Reproducción de experimentos académicos: el enlace a los resultados de evaluación en GitHub permite replicar las métricas del paper o del estudio asociado.
- Estudio de datasets de seguridad: analizar el efecto de BeaverTails sobre el comportamiento del modelo en dominios sensibles.
- Base para experimentos de defensa comparada: contrastar RepNoise con otras técnicas (por ejemplo, entrenamiento con rechazo, unlearning) sobre el mismo modelo base.
- Docencia y formación en seguridad de IA: ilustrar cómo se codifican los hiperparámetros de una defensa en el nombre del checkpoint y cómo se documentan resultados de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a un directorio de evaluaciones externo en GitHub, sin cifras reproducidas en el repositorio de Hugging Face.

## Requisitos de hardware

- VRAM estimada en fp16: en torno a 13-14 GB para los pesos, más overhead de activaciones y caché KV (aproximadamente 15-16 GB en total para contexto moderado).
- VRAM estimada en cuantización 8 bits: aproximadamente 7-8 GB.
- VRAM estimada en cuantización 4 bits (GGUF Q4): aproximadamente 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para experimentos con lotes grandes y contexto completo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, ajustado en fp16) y en GPUs de 8 GB con cuantización 4 bits.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI (tags `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (RepNoise sobre Llama 2 7B Chat) | 6.738 M | 4.096 | Llama 2 | Hugging Face, 0 descargas | Checkpoint de investigación con defensa RepNoise |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 | Llama 2 | Hugging Face, ampliamente usado | Modelo base sin defensa adicional |
| Mistral-7B-Instruct-v0.2 | 7.242 M | 32.768 | Apache 2.0 | Hugging Face | Contexto mucho mayor y licencia permisiva |
| Zephyr-7B-beta | 7.242 M | 32.768 | MIT | Hugging Face | Alineado con DPO, contexto extendido |

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de cara al usuario.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat y de BeaverTails; no se documenta ningún análisis de sesgo específico.
- Riesgo de alucinación: presente como en cualquier modelo de 7B; la defensa RepNoise no mitiga la fabulación.
- Limitaciones de contexto e idioma: contexto de 4.096 tokens y sesgo hacia el inglés; los idiomas soportados no están documentados.
- Restricciones de licencia: la Llama 2 Community License impone condiciones para uso comercial (umbral de 700 millones de usuarios mensuales, atribución y restricciones de uso aceptable); debe revisarse antes de cualquier despliegue.
- Caveat de producción: el nombre del repositorio codifica hiperparámetros experimentales y no hay garantía de que el checkpoint sea estable fuera de su contexto de evaluación; conviene validar contra el checkpoint base antes de extraer conclusiones.
- Sin métricas publicadas en el repositorio: cualquier afirmación sobre el rendimiento de la defensa debe contrastarse con el directorio de evaluaciones enlazado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b0.0001-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a10.0-b0.0001--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
