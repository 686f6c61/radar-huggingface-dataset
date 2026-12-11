# Chirag080/spam-classifier

## Resumen
Chirag080/spam-classifier es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario Chirag080 en Hugging Face. Segun la model card, se ha entrenado mediante Supervised Fine-Tuning (SFT) con la libreria TRL, partiendo de la base instructiva de Qwen2.5 de 1.500 millones de parametros. El nombre sugiere un proposito de clasificacion de spam, aunque la model card no documenta el conjunto de datos, la tarea exacta ni el formato de salida esperado.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con un contexto nativo de 32.768 tokens en la version base (dato no confirmado en la model card del ajuste). El repositorio tiene un tamano de 0.0 GB, lo que indica que los pesos no estan subidos o que el repositorio esta vacio; las descargas y likes son cero. La licencia no esta declarada de forma explicita (el campo `licence: license` es un marcador de posicion sin valor juridico).

La relevancia de esta ficha es limitada: se trata de un experimento personal sin documentacion tecnica, sin benchmarks y sin pesos verificables. Se incluye por completitud, pero no se recomienda su uso en produccion sin una validacion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (aproximado, segun modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (la base Qwen2.5 soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (campo `licence: license` sin valor) |
| Formato de pesos | safetensors (tag del repositorio) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal, RoPE y normalizacion RMSNorm, entrenado originalmente por Alibaba Qwen. El ajuste se ha realizado con TRL 1.18.0, Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3, segun la model card.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni hiperparametros como learning rate, batch size o numero de epocas. La unica innovacion tecnica documentada es el uso de SFT con TRL. No hay informacion sobre el dataset de spam ni sobre el formato de las etiquetas.

## Capacidades
- Generacion de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Presunta clasificacion de spam (por el nombre del modelo), aunque no se documenta el formato de salida ni las clases.
- Soporte de chat multi-turno mediante el template de Qwen2.5 (la model card muestra un ejemplo con `pipeline` y mensajes con rol `user`).
- Capacidades multilingues heredadas del modelo base (Qwen2.5 soporta varios idiomas, pero no se confirma en esta ficha).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en el ajuste.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso
- Filtrado de correo no deseado en un prototipo: el modelo podria clasificar mensajes como spam o ham si el ajuste se ha realizado con ese objetivo, aunque no hay validacion publicada.
- Moderacion de comentarios en foros: uso potencial para etiquetar contenido sospechoso, previa evaluacion del autor.
- Clasificacion de SMS fraudulentos: escenario plausible por el nombre del modelo, sin datos que lo confirmen.
- Experimentacion academica: util como ejemplo de SFT con TRL sobre un modelo pequeno para aprender el flujo de fine-tuning.
- Generacion de respuestas conversacionales: el modelo base conserva capacidad de chat, aunque el ajuste puede haber degradado esta habilidad.
- Pruebas de integracion con `transformers.pipeline`: la model card incluye un ejemplo funcional de uso con `text-generation`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 3 GB para los pesos (1.5B parametros x 2 bytes).
- VRAM estimada en cuantizacion 8-bit: aproximadamente 1.5-2 GB; en 4-bit: aproximadamente 1-1.5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) para fp16; A100 o H100 no son necesarias por el tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 4 GB o mas.
- Opciones de despliegue: transformers (pipeline), vLLM, llama.cpp (si se generan pesos GGUF), Ollama (previa conversion), TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chirag080/spam-classifier | 1.5B | no disponible | no disponible | Repositorio sin pesos visibles (0.0 GB) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Publico en Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B | 32.768 tokens | Apache 2.0 | Publico en Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | Publico en Hugging Face |

## Limitaciones y advertencias
- Repositorio con tamano de 0.0 GB: los pesos pueden no estar disponibles o el repositorio estar incompleto.
- Licencia no declarada de forma valida: no se puede garantizar el uso comercial.
- Sin documentacion del dataset de entrenamiento: riesgo de sesgos desconocidos y de sobreajuste a un dominio concreto.
- Riesgo de alucinacion y de degradacion de las capacidades conversacionales del modelo base tras el SFT.
- Sin benchmarks ni evaluacion publicada: rendimiento real desconocido.
- Sin idiomas declarados: el soporte multilingue no esta garantizado.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.
- El ejemplo de la model card usa una pregunta generica de viaje en el tiempo, no una tarea de spam, lo que sugiere que la model card es una plantilla autogenerada por TRL sin personalizar.

## Enlaces
- Hugging Face: https://huggingface.co/Chirag080/spam-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
