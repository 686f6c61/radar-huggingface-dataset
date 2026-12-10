# Danish0411/SmolLM2-FT-MyDataset

## Resumen

SmolLM2-FT-MyDataset es un ajuste fino (fine-tuning) supervisado del modelo base SmolLM2-135M de Hugging Face, publicado por el usuario Danish0411. Se trata de un modelo de generacion de texto de pequeno tamano (134,5 millones de parametros) entrenado con la libreria TRL (Transformer Reinforcement Learning) mediante SFT (Supervised Fine-Tuning) sobre un dataset no documentado en la model card. El modelo se enmarca dentro del curso "smol-course" de Hugging Face, concretamente en el modulo 1, lo que sugiere que su proposito es didactico mas que de produccion.

El modelo hereda la arquitectura del SmolLM2-135M original, un transformer decoder-only disenado para ejecutarse en dispositivos con recursos limitados. Su relevancia practica es muy limitada: se trata de un artefacto de aprendizaje con cero descargas y cero likes en el momento de la consulta, sin informacion sobre el dataset de entrenamiento, los idiomas soportados ni la licencia. No obstante, resulta util como ejemplo de flujo de trabajo de fine-tuning con TRL y como caso de estudio de modelos pequenos ajustados para tareas conversacionales.

Dado que la model card no proporciona detalles sobre la composicion del dataset, el numero de tokens de entrenamiento ni los hiperparametros utilizados, cualquier evaluacion de su rendimiento real debe considerarse provisional. La ficha se completa con los datos disponibles y se indica explicitamente "no disponible" donde falta informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | HuggingFaceTB/SmolLM2-135M |
| Framework de entrenamiento | TRL 0.15.0, SFT |
| Tamano del repositorio | 0,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del SmolLM2-135M, un transformer decoder-only de 134,5 millones de parametros. La model card no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion) ni las innovaciones tecnicas del base; esta informacion deberia consultarse en la model card del modelo original de Hugging Face. El ajuste se realizo mediante SFT con TRL 0.15.0, sobre Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset (el nombre "MyDataset" sugiere un conjunto de datos propio o de ejemplo), ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan hiperparametros como learning rate, batch size, numero de epocas o estrategia de enmascaramiento de perdida. El modelo esta etiquetado como "conversational", lo que indica que el dataset de ajuste contenia turnos de dialogo en formato chat, pero no se aporta ningun ejemplo ni estadistica del mismo.

## Capacidades

- Generacion de texto autoregresiva en formato conversacional (pipeline text-generation).
- Soporte de entrada en formato chat mediante lista de mensajes con roles (user/assistant), segun el ejemplo de la model card.
- Capacidad de razonamiento y codigo: no documentada especificamente; al derivar de SmolLM2-135M, se esperan capacidades muy limitadas en estos ambitos.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Experimentacion educativa con TRL: el modelo sirve como ejemplo reproducible de un pipeline de SFT completo, util para quienes siguen el smol-course de Hugging Face y quieren comparar su propio ajuste con uno publicado.
- Pruebas de integracion en pipelines de transformers: al ser un modelo pequeno con pesos safetensors, permite validar rapidamente flujos de carga, tokenizacion y generacion en entornos de desarrollo sin coste de GPU.
- Demostraciones de generacion conversacional en entornos con recursos muy limitados: sus 134,5 millones de parametros permiten ejecutarlo en CPU o en GPUs de gama baja para prototipos de chatbots triviales.
- Evaluacion comparativa de tecnicas de fine-tuning: util como baseline ajustado frente al SmolLM2-135M original para medir el efecto del SFT en tareas de dialogo.
- Generacion de texto de relleno en tests de UI: para validar interfaces de chat que consumen un endpoint compatible con text-generation-inference sin depender de un modelo grande.
- Docencia y talleres: como caso de estudio de model cards incompletas y de la importancia de documentar datasets y licencias en modelos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 540 MB solo para pesos (134,5 M parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 270 MB para pesos; en cuantizacion de 8 bits, unos 135 MB; en 4 bits, unos 70 MB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien cabe en GPUs integradas y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (etiqueta endpoints_compatible), llama.cpp y Ollama si se genera una version GGUF (no publicada en el repo), vLLM (compatible con arquitectura Llama-like, sujeto a verificacion).
- Latencia y throughput estimados: no disponibles; por el tamano, se espera una latencia de decenas de milisegundos por token en GPU consumer y de cientos de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolLM2-FT-MyDataset (este) | 134,5 M | no disponible | no disponible | Hugging Face, 0 descargas | Ajuste SFT didactico, sin benchmarks |
| HuggingFaceTB/SmolLM2-135M | 135 M | 8.192 tokens (segun model card del base) | Apache 2.0 (segun model card del base) | Hugging Face, muy popular | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face | Mayor capacidad, requiere mas recursos |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face | Mas grande, mejor rendimiento general |

La comparativa con el modelo base es la mas relevante: el ajuste no documenta mejoras medibles y carece de la informacion de licencia y contexto que si ofrece el original. Para uso en produccion, el SmolLM2-135M oficial es la opcion preferible salvo que se conozca y valide el dataset de ajuste.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar la calidad, diversidad ni posibles sesgos incorporados.
- Licencia no disponible: no se puede garantizar el uso comercial; en ausencia de licencia explicita, deben aplicarse las condiciones por defecto del autor y, en su caso, las del modelo base.
- Idiomas no documentados: no se puede asumir soporte multilingue; probablemente herede el sesgo hacia ingles del base.
- Riesgo elevado de alucinacion: con 134,5 millones de parametros, la coherencia en conversaciones largas y la precision factica son muy limitadas.
- Longitud de contexto no confirmada: aunque el base soporta 8.192 tokens, el ajuste podria haber alterado el comportamiento en contextos largos sin documentarlo.
- Cero descargas y cero likes: no hay evidencia de uso real ni validacion por parte de la comunidad.
- Modelo didactico: no esta pensado para produccion; su uso en sistemas reales requeriria una evaluacion exhaustiva previa.
- Sin benchmarks publicados: imposible comparar su rendimiento con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Danish0411/SmolLM2-FT-MyDataset
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Repositorio TRL: https://github.com/huggingface/trl
- Curso smol-course de Hugging Face: https://github.com/huggingface/smol-course
