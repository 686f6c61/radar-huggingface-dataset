# divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx

## Resumen

Llama-3.3-70B-Instruct-abliterated-8bit-mlx es una cuantizacion en 8 bits, en formato MLX, del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez deriva del Llama-3.3-70B-Instruct de Meta. El autor de esta publicacion es divinetribe, y el objetivo es ofrecer una version "abliterated" (sin los mecanismos de rechazo habituales) del modelo de 70.000 millones de parametros, optimizada para ejecutarse en Apple Silicon mediante la libreria MLX y mlx-lm.

La variante abliterated elimina, mediante tecnicas de edicion de pesos, la direccion de representacion asociada al rechazo, lo que reduce las negativas del modelo ante peticiones sensibles. Esta cuantizacion a 8 bits busca hacer viable la inferencia local en equipos Mac con memoria unificada, manteniendo un compromiso entre calidad y consumo de memoria.

Es relevante para desarrolladores e investigadores que trabajan con modelos locales en macOS, que necesitan un modelo grande con capacidad conversacional multilingue (ocho idiomas declarados) y que requieren control sobre el comportamiento de rechazo para tareas de investigacion, redaccion o analisis sin filtros restrictivos. La licencia es la Llama 3.3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.3), decodificador autoregresivo; derivado del Llama-3.3-70B-Instruct |
| Parametros totales | 70B (segun la nomenclatura del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits en formato MLX |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License Agreement) |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 8 bits del checkpoint huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez parte de Llama-3.3-70B-Instruct de Meta. La arquitectura base es un transformer de tipo decodificador con 70.000 millones de parametros, orientado a generacion de texto y conversacion. La cuantizacion a 8 bits se realiza en formato MLX, pensado para ejecucion nativa en Apple Silicon (chips M1/M2/M3/M4) con memoria unificada, y se consume mediante la libreria mlx-lm.

El proceso de "abliteration" consiste en identificar y suprimir la direccion de activacion asociada al comportamiento de rechazo en los pesos del modelo, de modo que este deja de negarse sistematicamente ante determinadas peticiones. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original de Llama 3.3 (numero de tokens, composicion), ni sobre si el proceso de abliteration incluyo ajuste posterior con RLHF, DPO o fine-tuning supervisado. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion y la edicion de pesos mencionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento general y comprension de instrucciones complejas.
- Generacion y analisis de codigo (heredado de Llama 3.3 Instruct).
- Matematicas y resoluciedad de problemas de varios pasos.
- Capacidades multilingues en ocho idiomas declarados: ingles, frances, italiano, portugues, hindi, espanol, tailandes y aleman.
- Comportamiento sin filtros de rechazo ("uncensored"/"abliterated") para peticiones que el modelo original rechazaria.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, uso de agentes, vision, audio ni modo de pensamiento ("thinking").

## Casos de uso

- Investigacion academica sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando respuestas frente a la version original oficial y analizando sesgos y riesgos.
- Evaluacion de cuantizaciones en Apple Silicon: sirve como caso de prueba para medir perdida de calidad de la cuantizacion a 8 bits en MLX frente al modelo en precision completa, mediante benchmarks propios.
- Redaccion y creacion de contenido sin restricciones editoriales: para autores que necesitan borradores sobre temas sensibles (ficcion, narrativa de conflicto, temas legales) sin negativas del modelo, en un entorno local.
- Procesamiento y resumen de documentos largos multilingues: con soporte para ocho idiomas y ventana de contexto (longitud no disponible), util para equipos que trabajan con documentacion tecnica o legal en varios idiomas.
- Desarrollo de asistentes locales en macOS: integrable via mlx-lm en aplicaciones de escritorio que requieren privacidad de datos, sin depender de APIs externas.
- Generacion de codigo en entornos de desarrollo local: puede usarse como asistente de programacion en editores que soportan modelos locales, aprovechando la memoria unificada de los Mac.
- Analisis de conversaciones y extraccion de informacion: con capacidad conversacional multi-turno, adecuado para pipelines de analisis de texto donde se necesita un modelo grande sin filtros excesivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada en la informacion proporcionada; el tamano del repositorio es de 75,0 GB, lo que orienta sobre el espacio en disco necesario para los pesos en 8 bits.
- GPU recomendadas: no disponible; el modelo esta orientado a Apple Silicon (macOS) con memoria unificada mediante MLX, segun las etiquetas del repositorio (apple-silicon, macbook, on-device).
- Cabe en consumer GPU: no se documenta soporte para GPU consumer NVIDIA en esta publicacion; el formato es MLX, especifico de Apple. Se requiere un Mac con memoria unificada suficiente, aunque no se proporcionan cifras exactas.
- Opciones de despliegue: mlx-lm (libreria declarada del modelo); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 70B | no disponible | 8 bits MLX | llama3.3 | Apple Silicon (MLX) |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B | no disponible | no disponible | llama3.3 | no disponible |
| Llama-3.3-70B-Instruct (Meta) | 70B | no disponible en esta ficha | no disponible | llama3.3 | multiplataforma |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o eticamente problemático sin advertir; debe usarse con supervision y en entornos controlados.
- Riesgo de alucinacion: como cualquier LLM, puede inventar datos; la ausencia de filtros no reduce este riesgo.
- La informacion disponible no detalla el contexto maximo soportado ni el impacto exacto de la cuantizacion a 8 bits sobre la calidad.
- Restricciones de licencia: la Llama 3.3 Community License exige mostrar "Built with Llama" y mantener la atribucion; si el producto supera 700 millones de usuarios activos mensuales, se requiere licencia adicional de Meta.
- El modelo base es un derivado de terceros (huihui-ai), por lo que la trazabilidad del proceso de abliteration no esta documentada en la informacion proporcionada.
- Compatibilidad limitada a entornos Apple Silicon con MLX; no se documenta despliegue en otras plataformas.
- No se documentan capacidades de tool calling, agentes o vision, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx
- Modelo base en Hugging Face: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Documentacion de Llama: https://www.llama.com/docs/overview
- Politica de uso aceptable de Llama 3.3: https://www.llama.com/llama3_3/use-policy
- Descarga de Llama: https://www.llama.com/llama-downloads
