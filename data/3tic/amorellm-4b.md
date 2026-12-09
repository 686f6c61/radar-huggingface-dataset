# 3tic/AmoreLLM-4B

## Resumen

AmoreLLM-4B es un modelo de traducción especializado en novelas ligeras (light novels) desarrollado por el usuario 3tic. Se trata de un ajuste fino del modelo base Qwen/Qwen3-4B-Base, entrenado en dos fases: primero un ajuste supervisado (SFT) que dio lugar a Orion-Qwen3-4B-SFT-v2608, y posteriormente una fase de aprendizaje por refuerzo (RL) sobre ese checkpoint. El resultado es un modelo compacto de 4.022 millones de parámetros orientado a la traducción de contenido narrativo chino.

El modelo hereda la arquitectura transformer densa de la familia Qwen3, con una ventana de contexto que no se detalla en la información disponible. Su relevancia radica en la especialización vertical: en lugar de competir como modelo generalista, se posiciona como una herramienta ligera para pipelines de traducción de light novels, un nicho con demanda creciente en comunidades de traducción de manga, anime y novelas web.

La licencia Apache 2.0 y el formato safetensors facilitan su integración en entornos de producción. Sin embargo, la información publicada es muy escasa: no hay datos de benchmarks, composición del dataset de entrenamiento ni detalles sobre la fase de RL, lo que limita la evaluación rigurosa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer denso de aproximadamente 4.000 millones de parámetros. Sobre esa base se aplicó un ajuste supervisado (SFT) que produjo el checkpoint intermedio Orion-Qwen3-4B-SFT-v2608, y posteriormente una fase de aprendizaje por refuerzo (RL) cuyo algoritmo, dataset y recompensas no se especifican en la model card. La model card únicamente indica que el modelo resultante es "ligero" y con "buenos resultados" en su dominio, sin aportar métricas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset (aunque la etiqueta "lightnovel" sugiere corpus de novelas ligeras), ni sobre técnicas de optimización como decodificación especulativa o atención lineal. Tampoco se detalla si la fase de RL empleó RLHF, DPO u otro método.

## Capacidades

- Traducción de texto, con especialización declarada en novelas ligeras (light novels) chinas.
- Generación de texto narrativo en el dominio de ficción y literatura serializada.
- Herencia de las capacidades del modelo base Qwen3-4B, aunque no se documenta su preservación tras el ajuste.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara chino; el resto no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Traducción de novelas ligeras chinas a otros idiomas: el modelo está ajustado específicamente sobre corpus de light novels, por lo que maneja terminología, nombres propios y registros narrativos propios del género mejor que un modelo generalista del mismo tamaño.
- Localización de series de novelas web: su tamaño compacto permite procesar volúmenes completos por capítulos en pipelines batch, con coste de inferencia reducido frente a modelos de mayor tamaño.
- Pre-traducción asistida para traductores humanos: genera un borrador automático que el traductor revisa y pule, acelerando el flujo de trabajo editorial.
- Integración en plataformas de lectura: al ser un modelo de 4B, puede desplegarse en infraestructura modesta y servir traducciones bajo demanda a lectores de comunidades de fans.
- Traducción de diálogos y subtítulos derivados de obras originales: el ajuste en narrativa facilita mantener coherencia de voz entre personajes en textos dialogados.
- Fine-tuning posterior para otros pares de idiomas: al estar bajo Apache 2.0 y en safetensors, sirve como punto de partida para adaptar la traducción chino→X a dominios concretos.
- Experimentación académica en RL para traducción: el checkpoint intermedio SFT y el final permiten estudiar el efecto de la fase de RL en tareas de traducción especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para los pesos (4.022 millones de parámetros), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090 o RTX 3090 para inferencia en FP16 de instancia única.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090, RTX 4080 y, con cuantización, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles en teoría con el formato, aunque no se documenta la disponibilidad de pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmoreLLM-4B | 4.022 M | no disponible | Traducción de light novels (zh) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | ~4.000 M | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Orion-Qwen3-4B-SFT-v2608 | ~4.000 M | no disponible | SFT intermedio del mismo linaje | no disponible | Hugging Face |

La comparativa se limita al linaje del propio modelo, ya que no se dispone de datos de rendimiento que permitan contrastarlo con alternativas de traducción de la misma categoría. No disponible información comparativa adicional.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada que respalde la afirmación de "buenos resultados" de la model card.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni los procesos de filtrado, por lo que no pueden evaluarse sesgos de género, culturales o de estilo.
- Riesgo de alucinación: inherente a los modelos generativos; en traducción puede manifestarse como adición de contenido no presente en el original o alteración de nombres propios.
- Limitaciones de idioma: solo se declara chino como idioma; el comportamiento en otros idiomas no está verificado.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar la traducción de capítulos largos sin truncamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base debe verificarse por si impone condiciones adicionales.
- Madurez: 37 descargas y 0 likes en el momento de la consulta; sin validación comunitaria ni mantenimiento documentado.
- Fase de RL opaca: no se especifican el algoritmo, las recompensas ni los posibles efectos de alineación indeseados.
- Para producción: se recomienda evaluar manualmente en el par de idiomas objetivo antes de desplegar, dado que no hay métricas de calidad publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3tic/AmoreLLM-4B
- Checkpoint intermedio SFT: https://huggingface.co/3tic/Orion-Qwen3-4B-SFT-v2608
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
