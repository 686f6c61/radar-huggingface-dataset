# DeepLearnPhysics/panda-v2-instance.wand-sk-like

## Resumen

panda-v2-instance.wand-sk-like es un modelo de segmentación de instancias para nubes de puntos (point clouds) en el ámbito de la física de partículas, desarrollado por el grupo DeepLearnPhysics. Se trata del cabezal de segmentación de instancias del detector Panda V2 (`panda-detector-v2m1`), construido sobre el encoder `panda-v2.wand-sk-like`, que fue preentrenado en el conjunto WAND SK-like. El modelo está adaptado mediante LoRA (rango 16) y ajustado de forma conjunta con el cabezal sobre todos los eventos etiquetados de WAND SK-like.

El modelo resuelve el problema de asignar, para cada punto de una nube de puntos de un detector de partículas, un identificador de instancia, una clase y una confianza. Es relevante porque forma parte de la línea de trabajo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv:2609.00611), que propone aprendizaje de representaciones a nivel de sensor aplicable tanto a física de altas energías como a física nuclear.

Con 60.122.830 parámetros totales y un tamaño de repositorio de 0,2 GB, el modelo se distribuye en formato safetensors bajo la librería `pimm` (particle-imaging-models). No es un modelo de lenguaje: no genera texto ni soporta conversación, sino que produce salidas estructuradas de segmentación sobre datos de sensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector Panda V2, `panda-detector-v2m1`, con encoder `panda-v2.wand-sk-like` y cabezal de segmentación de instancias; adaptación LoRA de rango 16) |
| Parametros totales | 60.122.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo sobre nubes de puntos, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de física de partículas, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del detector Panda V2, con un encoder preentrenado (`panda-v2.wand-sk-like`) sobre el conjunto WAND SK-like y un cabezal de segmentación de instancias (`panda-detector-v2m1`). La adaptación se realiza mediante LoRA de rango 16 sobre el encoder, y el ajuste fino se lleva a cabo de forma conjunta con el cabezal sobre todos los eventos etiquetados de WAND SK-like. Los pesos publicados corresponden al mejor checkpoint de validación de la ejecución `panda-v2-wand-nall-nomix-nersc`, evaluado sobre el split de test del artículo.

El modelo opera sobre nubes de puntos derivadas de sensores de detectores de partículas, no sobre texto. La información disponible no detalla el número de tokens ni la composición exacta del dataset de entrenamiento más allá de la referencia a WAND SK-like. El uso de LoRA reduce el número de parámetros entrenables y permite adaptar el encoder preentrenado de forma eficiente. El modelo soporta backend de atención FlashAttention, con la opción de usar `attention_backend="torch"` en GPUs que no lo soporten.

## Capacidades

- Segmentación de instancias sobre nubes de puntos: asigna a cada punto un identificador de instancia, una clase y una confianza mediante `model.postprocess(output)`.
- Procesamiento de eventos de detectores de partículas en el dominio de la física de altas energías y nuclear.
- Extracción de representaciones a nivel de sensor a partir del encoder preentrenado.
- Adaptación eficiente mediante LoRA (rango 16) sobre el encoder base.
- Integración con la librería `pimm` para carga y ejecución (`pimm.from_pretrained`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Segmentación de eventos en detectores de partículas: el modelo asigna identificadores de instancia a cada punto de la nube de puntos de un evento, permitiendo separar las trazas o depósitos correspondientes a distintas partículas en un mismo evento.
- Análisis de datos de WAND SK-like: al estar ajustado sobre todos los eventos etiquetados de este conjunto, es adecuado para tareas de segmentación en datos con la misma distribución que el conjunto de entrenamiento.
- Reconstrucción de vértices y trazas: la asignación por punto de clase y confianza facilita la agrupación de puntos en instancias para la reconstrucción posterior de la geometría del evento.
- Etiquetado asistido de nuevos datos: las salidas de instancia y confianza pueden usarse como preetiquetado para acelerar la anotación manual de eventos en experimentos similares.
- Investigación en aprendizaje de representaciones a nivel de sensor: sirve como componente reutilizable del encoder `panda-v2.wand-sk-like` para transferencia a otras tareas de física de partículas.
- Evaluación comparativa de detectores: al ser el checkpoint puntuado en el test del artículo, permite reproducir y comparar resultados con otras configuraciones del detector Panda V2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 60,1 M de parámetros en safetensors y un repositorio de 0,2 GB, la huella de pesos es reducida (del orden de cientos de MB en precisión completa), por lo que la VRAM necesaria vendrá dominada por el tamaño de los lotes de nubes de puntos y no por los pesos.
- GPU recomendadas: no disponible. El modelo admite ejecución en CUDA (`device="cuda"`) y usa FlashAttention cuando está disponible; en GPUs sin FlashAttention debe pasarse `attention_backend="torch"`.
- Cabe en GPU consumer: muy probablemente sí, dado el reducido número de parámetros, aunque no se dispone de cifras oficiales de VRAM.
- Opciones de despliegue: librería `pimm` (particle-imaging-models) mediante `pimm.from_pretrained`; no se documentan otros runners (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (segmentación de instancias en nubes de puntos para física de partículas) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo específico de dominio: entrenado y ajustado sobre WAND SK-like; su rendimiento fuera de esa distribución de datos no está documentado.
- No es un modelo de lenguaje: no genera texto, no soporta conversación, tool calling ni agentes.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución; es necesario contactar con el autor antes de usarlo en producción.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de asignaciones de instancia erróneas o de baja confianza en eventos atípicos o con solapamiento de partículas.
- Sesgos conocidos: no documentados; podrían existir sesgos derivados de la composición del conjunto WAND SK-like.
- Requiere seguir las transformaciones de evaluación de `configs/panda/v2/wand-sk-like/instance-panda-v2m1-0a-lora.py` en el repositorio `pimm` para preparar las entradas correctamente.
- Dependencia de FlashAttention para el backend por defecto; en GPUs sin soporte debe configurarse `attention_backend="torch"`, con posible impacto en rendimiento.
- Popularidad muy baja (80 descargas, 0 likes) y creado recientemente: menor validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.wand-sk-like
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.wand-sk-like
- Repositorio pimm (particle-imaging-models): https://github.com/DeepLearnPhysics/particle-imaging-models
- Dataset WAND SK-like: https://huggingface.co/datasets/DeepLearnPhysics/wand-sk-like
- Artículo (arXiv): https://arxiv.org/abs/2609.00611
