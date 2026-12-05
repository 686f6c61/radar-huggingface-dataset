# iamtatsuki05/Llama-JP-1B-PT-stage1

## Resumen

Llama-JP-1B-PT-stage1 es un modelo de lenguaje decoder-only de tipo Llama, desarrollado por Tatsuki Okada (usuario iamtatsuki05) y presentado como parte de la serie MIREI. Se trata de un checkpoint de preentrenamiento (stage 1) que continúa desde el modelo inicial iamtatsuki05/Llama-JP-1B-init y se entrena sobre el corpus japonés hotchpotch/fineweb-2-edu-japanese, acumulando aproximadamente 18.000 millones de tokens vistos con ventanas de contexto de 1.024 tokens durante el preentrenamiento.

El modelo cuenta con 1.407.538.944 parámetros totales (unos 1,4B), dimensión de embedding de 1792 y un tokenizador SentencePiece con vocabulario de 102.400 entradas, lo que supone una cobertura léxica amplia para japonés. Está pensado como base generativa para tareas posteriores en japonés (fine-tuning, ajuste instructivo, tareas de generación), no como un modelo listo para uso conversacional directo.

Su relevancia actual reside en dos factores: por un lado, la licencia MIT, poco habitual en modelos de este tamaño, que permite uso comercial sin restricciones relevantes; por otro, forma parte de un estudio comparativo (paper arXiv 2611.41554) sobre arquitecturas encoder frente a decoder para embeddings de frases, lo que lo convierte en una pieza de investigación reproducible más que en un producto final. El contexto máximo declarado es de 8.192 tokens, aunque el preentrenamiento se realizó con ventanas de 1.024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 1.407.538.944 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (maximo declarado); preentrenado con ventanas de 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bfloat16) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |
| Dimension de embedding | 1792 |
| Tokenizador | SentencePiece, vocabulario 102.400 |
| Codificacion posicional | RoPE |
| Modelo base | iamtatsuki05/Llama-JP-1B-init |
| Dataset de entrenamiento | hotchpotch/fineweb-2-edu-japanese |
| Tokens vistos en preentrenamiento | ~18B |
| Tamano del repo | 2,8 GB |
| Descargas | 277 |
| Fecha de creacion | 2026-08-31 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia Llama, con dimensión de embedding de 1792, codificación posicional rotatoria (RoPE) y tokenizador SentencePiece de 102.400 tokens. El modelo parte del checkpoint iamtatsuki05/Llama-JP-1B-init y se somete a una fase de preentrenamiento continuado (stage 1) sobre el corpus japonés hotchpotch/fineweb-2-edu-japanese, un dataset derivado de FineWeb-2 con filtrado educativo. El volumen de entrenamiento declarado es de aproximadamente 18.000 millones de tokens observados, lo que supone una ratio de unos 12,8 tokens por parámetro, moderada para los estándares actuales.

Un detalle técnico relevante es la discrepancia entre la longitud de contexto usada en entrenamiento (1.024 tokens) y la máxima declarada en la model card (8.192 tokens). Esto implica que, aunque el modelo acepte secuencias de hasta 8.192 tokens por configuración, no ha sido entrenado con esa ventana y su rendimiento en contextos largos será previsiblemente degradado. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste instructivo alguno: se trata de un checkpoint puramente de preentrenamiento. Tampoco se detalla la composición exacta del dataset, el número de épocas, la configuración de hardware ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en japonés: continuación de texto libre a partir de un prompt, con temperatura y top-p configurables.
- Modelo base para fine-tuning: sirve como punto de partida para ajuste supervisado, DPO o tareas específicas en japonés.
- Cobertura léxica amplia en japonés gracias al vocabulario de 102.400 tokens, que reduce la fragmentación de caracteres kanji y kana.
- Capacidad de modelado de lenguaje general (predicción del siguiente token) entrenada sobre corpus educativo filtrado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo thinking, visión, audio ni otras modalidades.
- Capacidades multilingües: limitadas al japonés según la model card; no se declara competencia en otros idiomas.

## Casos de uso

- Fine-tuning para clasificación o etiquetado de textos japoneses: el checkpoint sirve como inicialización para tareas downstream (análisis de sentimiento, categorización de documentos) aprovechando el preentrenamiento sobre corpus educativo japonés.
- Generación de texto japonés en entornos con recursos limitados: con 1,4B parámetros cabe en GPU de consumo y permite prototipado rápido de aplicaciones de generación sin infraestructura dedicada.
- Base para ajuste instructivo: el modelo puede someterse a SFT con pares instrucción-respuesta en japonés para construir un asistente conversacional específico de dominio.
- Investigación en arquitecturas encoder frente a decoder: forma parte de la serie MIREI comparada con ModernBERT-JP-1B-PT-stage1 en el paper asociado, útil para reproducir experimentos de embeddings de frases.
- Completado de texto y autocompletado en herramientas de escritura japonesa: con prompts cortos y generación controlada (temperatura 0,8, top-p 0,9 según el ejemplo del autor).
- Generación de datos sintéticos en japonés: el modelo puede producir corpus de texto para aumentar datasets de entrenamiento de otros sistemas, siempre con revisión humana por el riesgo de alucinación.
- Experimentación académica con licencia permisiva: la licencia MIT permite usar el modelo en proyectos docentes y de investigación sin las restricciones de licencias tipo Llama Community.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, JGLUE ni ninguna otra evaluación cuantitativa, y el paper citado (arXiv 2611.41554) se centra en embeddings de frases, no en rendimiento generativo de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 4-5 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5 GB de pesos; en 4 bits, unos 0,8 GB (aunque el repo no publica versiones GGUF, la conversión es viable con llama.cpp).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090); para despliegue en servidor, A100 o H100 no son necesarias por el tamaño reducido, pero permiten mayor throughput con batching.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y superiores; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (versión >= 4.51.0), accelerate >= 1.6.0, flash-attn >= 2.7.3, text-generation-inference (el tag endpoints_compatible está presente), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-JP-1B-PT-stage1 | 1,4B | 8.192 (entrenado a 1.024) | Japones | MIT | Checkpoint de preentrenamiento, sin benchmarks publicados |
| ModernBERT-JP-1B-PT-stage1 | ~1B (no confirmado) | no disponible | Japones | no disponible | Misma receta de entrenamiento; arquitectura encoder, orientado a embeddings |
| Modelos Llama base de 1B-3B | 1B-3B | 4.096-8.192 | Multilingue | Llama Community License | Mayor cobertura idiomática, pero licencia mas restrictiva que MIT |

La comparación cuantitativa de rendimiento no es posible porque ninguno de los modelos de la serie MIREI publica benchmarks generativos en la información disponible. La ventaja diferencial de este checkpoint frente a alternativas de tamaño similar es la licencia MIT y su especialización en japonés; la desventaja es la ausencia de evaluación pública y de ajuste instructivo.

## Limitaciones y advertencias

- Modelo exclusivamente de preentrenamiento: no ha pasado por RLHF, DPO ni SFT, por lo que no sigue instrucciones de forma fiable y puede generar continuaciones incoherentes o repetitivas.
- Contexto efectivo limitado: aunque declare 8.192 tokens, el entrenamiento se hizo con ventanas de 1.024, por lo que el rendimiento en contextos largos no está garantizado.
- Riesgo de alucinación elevado: al ser un modelo base sin alineación, puede producir afirmaciones factualmente incorrectas con fluidez.
- Sesgos: el corpus FineWeb-2 filtrado educativamente puede arrastrar sesgos de la web japonesa; no se documenta ninguna mitigación.
- Monolingüe en la práctica: solo se declara japonés; el uso en castellano u otros idiomas producirá resultados deficientes.
- Licencia MIT: permisiva para uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre el cumplimiento de normativas de datos.
- Sin benchmarks públicos: no es posible evaluar su calidad relativa frente a otros modelos sin ejecutar evaluaciones propias.
- Tokenizador de 102.400 entradas: aunque mejora la cobertura del japonés, aumenta el tamaño de la capa de embeddings y puede complicar la conversión a algunos formatos.
- Fecha de creación futura (2026-08-31) según los metadatos: conviene verificar la vigencia y el estado del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Llama-JP-1B-PT-stage1
- Modelo base: https://huggingface.co/iamtatsuki05/Llama-JP-1B-init
- Modelo hermano (ModernBERT): https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-PT-stage1
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
