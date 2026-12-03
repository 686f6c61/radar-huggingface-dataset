# Maryam033/gpt2-wikitext-finetuned

## Resumen

GPT-2 WikiText Demo es un ajuste fino del modelo GPT-2 original de OpenAI sobre el conjunto de datos WikiText-2, publicado por el usuario Maryam033 en Hugging Face. Se trata de un modelo de generacion de texto autoregresivo de tipo decoder-only transformer, con 124.439.808 parametros totales, lo que corresponde a la variante GPT-2 de tamano base (124M). El modelo se distribuye en formato safetensors con licencia MIT y un tamano de repositorio de 0,5 GB.

El proposito declarado del modelo es servir como demostracion de generacion de texto mediante una interfaz Gradio, permitiendo al usuario introducir una frase inicial y ajustar parametros de decodificacion como max tokens, temperatura, top-k y top-p. El ajuste sobre WikiText-2, un corpus de articulos de Wikipedia, orienta el modelo hacia la generacion de texto enciclopedico y de estilo formal en ingles.

La relevancia de este modelo es principalmente educativa y de demostracion: no compite con modelos de gran escala, sino que ilustra el flujo completo de ajuste fino de un modelo pequeno sobre un dataset concreto y su despliegue en una aplicacion interactiva. No se dispone de informacion sobre el proceso de entrenamiento, hiperparametros, numero de tokens vistos ni evaluaciones de rendimiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124.439.808 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el GPT-2 base usa 1024 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el dataset WikiText-2 es predominantemente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a GPT-2, un transformer decoder-only con atencion causal y mecanismo de atencion multi-cabeza. El modelo tiene 124.439.808 parametros, lo que coincide con la configuracion estandar de GPT-2 base (12 capas, 12 cabezas de atencion, dimension de embedding de 768). No se dispone de informacion sobre modificaciones arquitectonicas respecto al GPT-2 original.

En cuanto al entrenamiento, la model card indica unicamente que el modelo fue ajustado sobre WikiText-2 (Salesforce/wikitext), un corpus de articulos de Wikipedia. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF o DPO, ni los hiperparametros utilizados (tasa de aprendizaje, batch size, numero de epocas). Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresivo a partir de un prompt inicial.
- Ajuste orientado a texto enciclopedico y de estilo formal gracias al entrenamiento sobre WikiText-2.
- Control de la generacion mediante parametros de decodificacion: max tokens, temperatura, top-k y top-p.
- Interfaz Gradio de demostracion para pruebas interactivas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue explicita; el dataset de ajuste es predominantemente en ingles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Demostracion educativa de generacion de texto: el modelo sirve para ilustrar en un aula o tutorial como funciona un transformer autoregresivo y como los parametros de decodificacion afectan a la salida.
- Prototipado rapido de interfaces Gradio: al incluir un `app.py` con controles de temperatura, top-k y top-p, sirve como plantilla para desplegar demos de generacion de texto.
- Generacion de texto de estilo enciclopedico: el ajuste sobre WikiText-2 lo hace adecuado para producir parrafos con registro formal en ingles, util para pruebas de continuacion de texto.
- Pruebas de pipelines de inferencia: por su tamano reducido (124M parametros), es util para validar integraciones con librerias como transformers o para comparar estrategias de decodificacion.
- Experimentacion con ajuste fino: sirve como punto de partida para investigar el efecto del ajuste sobre datasets pequenos y como referencia base antes de escalar a modelos mayores.
- Educacion sobre sesgos y limitaciones: su naturaleza de demostracion permite analizar como un modelo pequeno entrenado sobre Wikipedia reproduce sesgos y alucinaciones, util en formacion sobre riesgos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,5 GB para los pesos, mas memoria para activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para los pesos.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, asi como en CPU.
- GPU recomendadas para produccion: no aplica; el modelo es de demostracion y no requiere hardware dedicado.
- Opciones de despliegue: transformers (PyTorch), Gradio (incluido en el repositorio), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta dicha conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT-2 WikiText Demo (este modelo) | 124,4M | No disponible | MIT | Hugging Face |
| GPT-2 base (OpenAI) | 124M | 1024 tokens | MIT | Hugging Face |
| GPT-2 medium (OpenAI) | 355M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82M | 1024 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano, ya que no se dispone de datos de rendimiento del modelo evaluado. El modelo comparte arquitectura y tamano con GPT-2 base, diferenciandose unicamente por el ajuste fino sobre WikiText-2.

## Limitaciones y advertencias

- Modelo de demostracion: no esta disenado para uso en produccion ni para tareas de alta exigencia.
- Riesgo elevado de alucinacion: al ser un modelo pequeno (124M parametros), la coherencia y factualidad del texto generado son limitadas.
- Sesgos conocidos: al entrenarse sobre Wikipedia en ingles, puede reproducir sesgos presentes en ese corpus, aunque no se documentan analisis especificos.
- Limitaciones de idioma: el ajuste se realizo sobre un corpus predominantemente en ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no se confirma en la informacion; el GPT-2 base soporta 1024 tokens, lo que limita la generacion de textos largos con coherencia.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el modelo no ofrece garantias de calidad para dicho uso.
- Falta de documentacion: no se detallan hiperparametros, datos de entrenamiento ni evaluaciones, lo que dificulta la reproducibilidad.
- Sin soporte documentado de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maryam033/gpt2-wikitext-finetuned
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
