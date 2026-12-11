# keras/pythia_14m_en

## Resumen

Pythia 14M es el miembro de menor tamaño de la familia Pythia, un conjunto de modelos de lenguaje desarrollados por EleutherAI con el objetivo de facilitar la investigación sobre el entrenamiento, el escalado y la interpretabilidad de los transformers. Esta versión concreta, publicada por el equipo de Keras en el Hub bajo el identificador `keras/pythia_14m_en`, es una implementación del modelo original adaptada al ecosistema Keras Hub, lo que permite cargarlo y ejecutarlo directamente con esa librería.

El modelo cuenta con aproximadamente 14 millones de parámetros, una ventana de contexto de 2048 tokens y está entrenado exclusivamente en inglés sobre el corpus Pile. Su relevancia no reside en su capacidad de generar texto de calidad, sino en su utilidad como banco de pruebas: al ser un modelo pequeño y con checkpoints intermedios publicados por EleutherAI, es adecuado para experimentos de interpretabilidad, análisis de curvas de escalado y validación de pipelines de entrenamiento e inferencia en entornos con recursos muy limitados.

La ficha se basa en la información disponible en el Hub, que es escasa: la model card del repositorio de Keras está prácticamente vacía y no se especifican licencia ni idiomas en los metadatos. Los datos técnicos que se indican a continuación provienen de las características conocidas de la familia Pythia original, no de una model card detallada en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX), adaptado a Keras Hub |
| Parametros totales | 14 millones (aproximado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (según la familia Pythia original) |
| Tipos de cuantizacion | no disponible en este repositorio; la familia original admite fp16, int8 y cuantizaciones GGUF en otras distribuciones |
| Idiomas soportados | inglés (según el sufijo `_en`); no confirmado en los metadatos |
| Licencia | no disponible en los metadatos del repositorio |
| Formato de pesos | pesos Keras (formato nativo de Keras Hub); no disponible en safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de estilo GPT-NeoX, con atención causal estándar y sin mecanismos de atención lineal ni mezclas de expertos. El modelo original de EleutherAI se entrenó sobre el corpus Pile (aproximadamente 300 000 millones de tokens en su versión completa), con un tokenizador BPE y un vocabulario de unos 50 000 tokens. La variante de 14M es la más pequeña de la familia y se entrenó con el mismo pipeline que el resto de tamaños, lo que permite comparaciones controladas entre escalas.

No se dispone de información específica sobre el proceso de conversión a Keras Hub ni sobre si se aplicaron técnicas de alineación adicionales (RLHF, DPO) en esta versión. La familia Pythia original no incluye ajuste por instrucciones ni por preferencias humanas; es un modelo base entrenado únicamente con modelado de lenguaje autoregresivo. Cualquier uso conversacional requeriría fine-tuning posterior.

## Capacidades

- Generación de texto autoregresiva en inglés, con calidad limitada por el tamaño del modelo.
- Razonamiento básico y completado de texto; no es fiable para tareas de razonamiento multi-paso.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para uso agéntico ni para razonamiento multi-paso.
- Capacidades multilingües muy limitadas o inexistentes (entrenamiento en inglés).
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Útil como modelo de referencia para experimentos de interpretabilidad y para validar pipelines de Keras Hub.

## Casos de uso

- Pruebas de integración en Keras Hub: sirve para verificar que el pipeline de carga, tokenización e inferencia funciona antes de escalar a modelos mayores de la misma familia.
- Experimentos de interpretabilidad: al ser un modelo de 14M parámetros, es viable analizar activaciones y atención neurona a neurona en hardware modesto.
- Validación de curvas de escalado: permite comparar métricas de perplejidad con los checkpoints intermedios publicados por EleutherAI para estudiar el efecto del tamaño.
- Docencia y formación: adecuado para explicar el funcionamiento interno de un transformer decoder-only sin requerir GPU de gama alta.
- Generación de texto de relleno en pruebas de sistemas: útil para poblar pipelines de NLP con salidas sintéticas en entornos de test.
- Benchmarking de infraestructura: sirve para medir latencia y throughput de frameworks (Keras, ONNX, etc.) con un modelo mínimo que aísla el coste del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU consumer: sí, en modelos como GTX 1050, RTX 3050, RTX 4090 o incluso en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: Keras Hub (nativo), y potencialmente exportación a ONNX o TFLite; no hay pesos GGUF ni safetensors en este repositorio, por lo que llama.cpp, Ollama o vLLM no son opciones directas sin conversión.
- Latencia y throughput estimados: no disponibles; por el tamaño, la latencia sería de milisegundos por token en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| keras/pythia_14m_en | ~14M | 2048 | no disponible | Keras Hub |
| EleutherAI/pythia-14m | ~14M | 2048 | Apache 2.0 (familia original) | Hugging Face (transformers) |
| EleutherAI/pythia-70m | ~70M | 2048 | Apache 2.0 | Hugging Face (transformers) |
| GPT-2 small | ~124M | 1024 | MIT | Hugging Face (transformers) |

## Limitaciones y advertencias

- Calidad de generación muy baja: con 14M parámetros, las salidas son incoherentes más allá de unas pocas palabras.
- Riesgo elevado de alucinación y de repetir patrones del corpus de entrenamiento.
- Entrenado únicamente en inglés; no es adecuado para castellano ni otros idiomas.
- No alineado con instrucciones ni con preferencias humanas; no debe usarse en producción conversacional sin fine-tuning.
- Licencia no especificada en los metadatos: conviene verificar los términos antes de cualquier uso comercial.
- La model card del repositorio está prácticamente vacía; la información técnica procede de la familia Pythia original y puede no coincidir exactamente con esta conversión.
- No hay pesos en formatos estándar (safetensors, GGUF) en este repositorio, lo que limita su uso fuera de Keras Hub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/pythia_14m_en
- Modelo original de EleutherAI: https://huggingface.co/EleutherAI/pythia-14m
- Paper de Pythia: https://arxiv.org/abs/2304.01373
- Repositorio de Pythia en GitHub: https://github.com/EleutherAI/pythia
- Documentación de Keras Hub: https://keras.io/keras_hub/
