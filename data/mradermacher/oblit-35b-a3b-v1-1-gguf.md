# mradermacher/Oblit-35B-A3B-v1.1-GGUF

## Resumen

Oblit-35B-A3B-v1.1-GGUF es la version cuantizada en formato GGUF del modelo Oblit-35B-A3B-v1.1, publicado por el usuario mradermacher en Hugging Face. Se trata de una conversion estatica (convert_type: hf) del modelo original alojado en el repositorio oblitai/Oblit-35B-A3B-v1.1, generada con una herramienta de cuantizacion que produce multiples variantes de precision (Q2_K a Q8_0, IQ4_XS y x-f16).

El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos, aunque estos datos no estan verificados en la informacion disponible y no deben inferirse del recuento de parametros del repositorio. El repositorio tiene un tamano de 1,5 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia de esta ficha radica en que permite ejecutar el modelo en entornos locales mediante llama.cpp y derivados (Ollama, LM Studio), aunque la ausencia de model card detallada, licencia e idiomas limita su evaluacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | no disponible (el nombre indica 35B, sin verificar) |
| Parametros activos | no disponible (el nombre indica A3B, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo original en la documentacion proporcionada. La model card de esta version cuantizada unicamente indica metadatos del proceso de conversion: quantize_version 2, output_tensor_quantised 1, convert_type hf, y la lista de cuantizaciones generadas. No se especifica si emplea atencion estandar, atencion lineal, SSM o una arquitectura hibrida.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El modelo base referenciado es oblitai/Oblit-35B-A3B-v1.1, pero no se ha incluido su model card en la informacion disponible.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- No hay confirmacion de soporte de tool calling ni function calling.
- No hay confirmacion de capacidades de agente o razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No hay informacion sobre modos especiales (thinking, vision, audio).
- El unico dato tecnico verificable es que el modelo puede ejecutarse en formato GGUF mediante motores compatibles con llama.cpp.

## Casos de uso

- Ejecucion local en estaciones de trabajo: al estar en formato GGUF con cuantizaciones desde Q2_K hasta Q8_0, el modelo puede cargarse en llama.cpp o LM Studio para pruebas de inferencia offline sin depender de APIs externas.
- Despliegue en servidores con GPU consumer: las variantes Q4_K_M e IQ4_XS permiten reducir el uso de memoria frente a x-f16, lo que facilita ejecutar el modelo en equipos con VRAM limitada, siempre que el tamano real de pesos se confirme antes de produccion.
- Integracion en Ollama: el formato GGUF es directamente compatible con Ollama, lo que permite exponer el modelo como servicio local para prototipos de aplicaciones de texto.
- Evaluacion comparativa de cuantizaciones: al ofrecer 12 variantes de precision, el repositorio sirve para medir el impacto de la cuantizacion en calidad y latencia antes de elegir una version para produccion.
- Pipelines de investigacion reproducibles: el formato GGUF y la conversion estatica facilitan la replicacion de experimentos en entornos sin acceso a GPUs de datacenter.
- Pruebas de integracion en CI: puede usarse como modelo de sustitucion en tests que validen el comportamiento de un pipeline de inferencia local, aunque no se recomienda para decisiones de calidad sin benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (1,5 GB) no refleja el tamano de los pesos del modelo, ya que el recuento de parametros no esta verificado y el repo puede contener solo metadatos o una parte de las cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; depende del tamano real de los pesos, que no se ha podido determinar.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF (por ejemplo, llama-cpp-python). No se ha confirmado compatibilidad con vLLM ni TGI para esta version.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos de arquitectura, parametros verificados, contexto ni rendimiento que permitan comparar este modelo con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no se puede confirmar si se permite uso comercial.
- No hay model card del modelo original en la informacion proporcionada, lo que impide conocer sesgos, datos de entrenamiento y limitaciones conocidas.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano de pesos ni los requisitos de VRAM a partir del nombre "35B-A3B".
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validacion por parte de la comunidad.
- Al ser una conversion cuantizada de terceros, la calidad puede diferir de la del modelo original, especialmente en las variantes de menor precision (Q2_K, Q3_K_S).
- No se ha documentado el soporte de idiomas; no se recomienda asumir un rendimiento multilingue sin evaluacion previa.
- Riesgo de alucinacion: no cuantificado por falta de benchmarks.
- La fecha de creacion del repositorio (2026-12-23) y la ausencia de documentacion adicional impiden verificar el estado de mantenimiento del proyecto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Oblit-35B-A3B-v1.1-GGUF
- Modelo original referenciado: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
