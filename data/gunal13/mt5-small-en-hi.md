# Gunal13/mt5-small-en-hi

## Resumen

mt5-small-en-hi es un ajuste fino (fine-tuning) del modelo multilingüe google/mt5-small, publicado por el usuario Gunal13 en Hugging Face. Se trata de un modelo encoder-decoder de tipo text2text-generation orientado, por su nombre, a la traducción entre inglés (en) e hindi (hi), aunque la model card no documenta explícitamente la tarea ni el conjunto de datos empleado. El modelo cuenta con 300.176.768 parámetros totales y se distribuye bajo licencia Apache 2.0.

El modelo hereda la arquitectura mT5 (transformer encoder-decoder con tokenizador SentencePiece multilingüe) de Google, que cubre más de 100 idiomas. El ajuste se realizó durante una sola época con un total de 6.250 pasos, batch efectivo de 32 y optimizador Adafactor, alcanzando una pérdida de validación de 2,4828. No se han publicado métricas de calidad de traducción (BLEU, chrF, COMET) ni detalles sobre el corpus de entrenamiento.

Su relevancia es limitada: se trata de un experimento de ajuste con muy pocas descargas y sin documentación, por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción. Resulta útil como referencia de bajo coste computacional para experimentos de traducción en o desde hindi con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 300.176.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (mT5-small admite hasta 512 tokens de entrada/salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible (el nombre sugiere ingles e hindi; el modelo base es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de google/mt5-small, un transformer encoder-decoder con atención completa y tokenizador SentencePiece compartido entre más de 100 idiomas. La variante small de mT5 emplea 8 capas en encoder y decoder, dimensión de modelo de 512 y 6 cabezas de atención, lo que da lugar a los 300 millones de parámetros observados en los safetensors.

El entrenamiento se realizó durante 1 época (6.250 pasos) con learning rate 5e-4, batch de entrenamiento de 8 con 4 pasos de acumulación (batch efectivo 32), scheduler lineal con 500 pasos de warmup y optimizador Adafactor. La pérdida de validación descendió de 3,0271 en el paso 1.000 a 2,4828 al final. No se documenta el dataset, el número de tokens de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá de las propias de mT5.

## Capacidades

- Generación de texto condicionada (text2text) mediante el pipeline de transformers.
- Traducción automática presumiblemente entre inglés e hindi, según indica el nombre del modelo (no verificado con métricas).
- Capacidad multilingüe heredada del modelo base mT5, que cubre más de 100 idiomas, aunque el ajuste puede haber degradado el rendimiento en idiomas no vistos durante el fine-tuning.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Traducción inglés-hindi de bajo coste: el modelo puede desplegarse en CPU o GPU modesta para traducir frases y párrafos cortos, dado su reducido tamaño de 300 millones de parámetros.
- Prototipado de pipelines de traducción: sirve como baseline rápido en experimentos de traducción automática antes de escalar a modelos mayores.
- Generación de subtítulos o textos bilingües: útil para tareas de text2text donde la ventana de 512 tokens sea suficiente.
- Ajuste adicional (fine-tuning) sobre dominios específicos: al ser un modelo pequeño y con licencia permisiva, es apto como punto de partida para especializar en jerga técnica o médica en hindi.
- Investigación académica sobre mT5: permite estudiar el efecto de un ajuste corto (1 época) sobre un modelo multilingüe preentrenado.
- Despliegue en entornos con recursos limitados: cabe en GPUs de consumo y en CPU, lo que facilita demos y pruebas offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara un model-index sin resultados y únicamente reporta la pérdida de validación final (2,4828) y la curva de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB (300 M parámetros × 4 bytes).
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB.
- VRAM estimada en int8: aproximadamente 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, T4, A100 y H100 sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), Hugging Face Inference Endpoints, TGI (Text Generation Inference) y ONNX Runtime; no hay pesos GGUF publicados para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gunal13/mt5-small-en-hi | 300 M | 512 (heredado de mT5) | apache-2.0 | Hugging Face, 4 descargas |
| google/mt5-small | 300 M | 512 | apache-2.0 | Hugging Face, ampliamente usado |
| Helsinki-NLP/opus-mt-en-hi | ~77 M | 512 | cc-by-4.0 | Hugging Face, muy usado en traducción |
| facebook/nllb-200-distilled-600M | 600 M | 1024 | cc-by-nc-4.0 (no comercial) | Hugging Face |

El modelo de Gunal13 no aporta métricas que permitan comparar su calidad frente a alternativas consolidadas como opus-mt-en-hi o NLLB; su principal ventaja es la licencia Apache 2.0, que permite uso comercial sin restricciones, a diferencia de NLLB.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset, la tarea exacta ni los idiomas reales del ajuste.
- No hay métricas de calidad de traducción (BLEU, chrF, COMET), por lo que no se puede verificar el rendimiento real.
- Riesgo de alucinación y de traducciones incorrectas, especialmente fuera del par inglés-hindi o en textos largos.
- La ventana de contexto está limitada a 512 tokens, insuficiente para documentos extensos.
- El ajuste de una sola época puede provocar un olvido catastrófico parcial de las capacidades multilingües del modelo base.
- Solo 4 descargas y 0 likes: no hay evidencia de uso en producción ni validación por la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluación hace desaconsejable su uso en producción sin una validación propia.
- No se publican pesos cuantizados (GGUF) ni versiones optimizadas para despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gunal13/mt5-small-en-hi
- Modelo base google/mt5-small: https://huggingface.co/google/mt5-small
- Paper de mT5: https://arxiv.org/abs/2010.11934
