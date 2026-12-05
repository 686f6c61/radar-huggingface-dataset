# KdaiP/ModernBERT-CJE-tiny

## Resumen

ModernBERT-CJE-tiny es un codificador de texto ligero para chino, japones e ingles desarrollado por KdaiP. Se trata de un checkpoint destilado a partir de ModernBERT-CJE-large mediante inicializacion basada en activaciones y destilacion de relaciones, y esta pensado para generar representaciones contextuales de tokens en tareas downstream de PLN, sistemas de sintesis de voz (TTS) y otras aplicaciones que consumen caracteristicas textuales.

El modelo emplea la arquitectura ModernBERT con 6 capas de transformer y un tamano oculto de 256, lo que da un backbone de 4,525 millones de parametros. El repositorio incluye la cabeza de modelado de lenguaje enmascarado (masked language modeling) y el tokenizador, con un total de 19.496.960 parametros en los pesos safetensors.

Es relevante por su perfil de eficiencia: un encoder multilingue de muy bajo coste computacional que puede ejecutarse en CPU o en GPU de consumo, util como componente de extraccion de caracteristicas en pipelines de TTS y en tareas de PLN donde el coste de inferencia es critico. La licencia MIT facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 19.496.960 (repo safetensors); backbone 4,525 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT, un transformer encoder con mejoras de eficiencia respecto a BERT clasico (atencion optimizada y soporte de secuencias largas en la familia original). En este checkpoint concreto se emplean 6 capas de transformer con un tamano oculto de 256, configuracion propia de un modelo "tiny" orientado a extraccion de caracteristicas.

El entrenamiento se basa en destilacion desde ModernBERT-CJE-large, combinando inicializacion basada en activaciones y destilacion de relaciones. El modelo se presenta como masked language model y como extractor de caracteristicas, y esta especializado en los idiomas chino, japones e ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de representaciones contextuales de tokens (feature extraction) con salida de dimension 256.
- Modelado de lenguaje enmascarado (fill-mask) mediante la cabeza incluida en el repositorio.
- Procesamiento multilingue de chino, japones e ingles.
- Extraccion de caracteristicas textuales para sistemas de sintesis de voz (TTS).
- Codificacion de secuencias para tareas downstream de PLN (clasificacion, similitud, etiquetado).
- Compatible con la libreria transformers y con endpoints compatibles.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de caracteristicas para TTS: el modelo genera embeddings contextuales de tokens que alimentan el codificador de un sistema de sintesis de voz, aprovechando su bajo coste y su cobertura de chino, japones e ingles.
- Clasificacion de texto multilingue: se puede usar como encoder congelado o afinado para tareas de clasificacion en los tres idiomas, dado su tamano reducido y su licencia MIT.
- Busqueda semantica y similitud de frases: las representaciones de tokens permiten construir embeddings de oraciones mediante pooling para recuperacion de informacion en corpus CJE.
- Etiquetado de secuencias (NER, POS): el encoder proporciona representaciones por token adecuadas para tareas de etiquetado en entornos con recursos limitados.
- Prototipado rapido en CPU: al tener solo 4,525 M de parametros en el backbone, permite iterar en local sin GPU dedicada.
- Preprocesamiento en pipelines de PLN: actua como codificador intermedio en sistemas mayores donde se necesita baja latencia y poco consumo de memoria.
- Relleno de huecos (fill-mask) para tareas auxiliares de aumento de datos o validacion linguistica en los tres idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 19,5 M de parametros totales, los pesos en fp32 ocupan aproximadamente 78 MB y en fp16 unos 39 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo sin problema e incluso puede ejecutarse en CPU con latencia aceptable para lotes pequenos.
- Opciones de despliegue: transformers (referencia), y potencialmente servidores compatibles con la API de transformers; no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-CJE-tiny | 19,5 M totales (4,525 M backbone) | no disponible | zh, ja, en | MIT | Hugging Face |
| ModernBERT-CJE-large | no disponible | no disponible | zh, ja, en | MIT (segun repo) | Hugging Face |
| BERT-base multilingue | ~178 M | 512 tokens | multilingue | Apache 2.0 | Hugging Face |
| DistilBERT multilingue | ~135 M | 512 tokens | multilingue | Apache 2.0 | Hugging Face |

La comparativa con BERT-base y DistilBERT multilingue se ofrece como referencia de categoria (encoders multilingues ligeros); no se dispone de datos de rendimiento comparativo para ModernBERT-CJE-tiny en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; se desconoce el comportamiento diferencial entre los tres idiomas.
- Riesgo de alucinacion en la cabeza de fill-mask: las predicciones de tokens enmascarados pueden ser incorrectas, especialmente fuera de dominio.
- Cobertura linguistica limitada a chino, japones e ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- Longitud de contexto no documentada; el ejemplo de uso trunca a 512 tokens, por lo que secuencias mas largas pueden quedar fuera.
- Modelo destilado de un modelo "large": puede perder matices respecto al profesor en tareas complejas.
- No esta disenado para generacion de texto libre ni para razonamiento multi-paso; su uso previsto es la extraccion de caracteristicas y el fill-mask.
- La licencia MIT permite uso comercial, pero se recomienda verificar los terminos del modelo profesor y de los datos de destilacion en el repositorio de GitHub.
- El numero de descargas (163) y de likes (1) es bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KdaiP/ModernBERT-CJE-tiny
- Modelo profesor (large): https://huggingface.co/KdaiP/ModernBERT-CJE-large
- Codigo fuente y detalles de entrenamiento: https://github.com/KdaiP/ModernBERT-CJE
- Licencia: https://github.com/KdaiP/ModernBERT-CJE/blob/main/LICENSE
