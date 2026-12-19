# EthicalSecurity-Agency-ceo/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF

## Resumen

Qwen2.5-Coder-7B-Instruct-abliterated-GGUF es una cuantizacion en formato GGUF del modelo huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated, una variante "abliterated" (sin las capas de rechazo aplicadas mediante la tecnica de abliteration) del modelo Qwen2.5-Coder-7B-Instruct de Alibaba. El repositorio esta alojado por el usuario EthicalSecurity-Agency-ceo y las cuantizaciones han sido generadas por bartowski usando llama.cpp (release b4058) con la opcion imatrix.

El modelo base cuenta con 7.615.616.512 parametros (aproximadamente 7,6 mil millones) y esta disenado para generacion de texto y codigo en ingles, con soporte de conversacion multi-turno mediante el formato de prompt ChatML con etiquetas im_start e im_end. La variante abliterated elimina los mecanismos de rechazo del modelo original, lo que permite generar contenido que el modelo base rechazaria.

Este repositorio es relevante para desarrolladores que necesitan ejecutar un modelo de codigo de 7B en hardware consumer mediante llama.cpp, LM Studio u otros motores compatibles con GGUF, con la particularidad de que la version abliterated ofrece menos restricciones en las respuestas. El repo ocupa 121,1 GB en total debido a la gran cantidad de archivos cuantizados disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | f16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q3_K_XL, Q4_K_S, Q4_0, Q4_0_8_8, Q4_0_4_8, Q4_0_4_4, IQ4_XS, Q3_K_L (lista parcial) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parametros desarrollado por Alibaba para tareas de generacion de codigo y texto. Sobre este modelo, huihui-ai aplico la tecnica de abliteration, que consiste en identificar y neutralizar las direcciones de activacion responsables del rechazo de solicitudes, produciendo una variante sin censura ("uncensored").

Las cuantizaciones GGUF han sido generadas por bartowski con llama.cpp release b4058 utilizando el metodo imatrix, que emplea un dataset de calibracion para mejorar la precision de las cuantizaciones de baja precision. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original. Las cuantizaciones Q4_0_8_8, Q4_0_4_8 y Q4_0_4_4 estan optimizadas para inferencia en ARM y requieren soporte de instrucciones especificas (sve, i8mm), por lo que no deben usarse en Mac ni Windows.

## Capacidades

- Generacion de texto y codigo en ingles.
- Conversacion multi-turno con formato de prompt ChatML (etiquetas im_start e im_end).
- Generacion de codigo en multiples lenguajes de programacion (heredado de Qwen2.5-Coder).
- Razonamiento y resolucion de problemas de programacion.
- Variante abliterated: menor probabilidad de rechazo ante solicitudes que el modelo base rechazaria.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o capacidades multimodales en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU consumer usando la cuantizacion Q4_K_M (4,68 GB) o Q5_K_M (5,44 GB) mediante llama.cpp o LM Studio, ofreciendo autocompletado y generacion de codigo sin depender de la nube.
- Generacion de codigo en pipelines de desarrollo: al ser una variante abliterated, puede utilizarse en entornos donde se necesita generar codigo sin las restricciones de rechazo del modelo original, por ejemplo para pruebas de seguridad o analisis de vulnerabilidades.
- Chat conversacional en ingles: con el formato de prompt ChatML, el modelo gestiona conversaciones multi-turno en ingles para asistencia tecnica general.
- Investigacion en seguridad de IA: la variante abliterated permite estudiar el comportamiento de modelos sin capas de rechazo, comparando respuestas con el modelo original para analizar sesgos y mecanismos de seguridad.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q3_K_L (4,09 GB) o IQ4_XS (4,22 GB) permiten ejecutar el modelo en equipos con 8 GB de RAM o VRAM.
- Evaluacion de cuantizaciones: el repositorio ofrece 17 variantes de cuantizacion, lo que permite comparar la degradacion de calidad entre f16 (15,24 GB) y las versiones de baja precision para seleccionar el equilibrio optimo entre tamano y rendimiento.
- Prototipado rapido con LM Studio: el formato GGUF y el formato de prompt documentado facilitan la carga directa en LM Studio para pruebas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: f16 requiere aproximadamente 15,24 GB; Q8_0 unos 8,10 GB; Q6_K unos 6,25 GB; Q5_K_M unos 5,44 GB; Q4_K_M unos 4,68 GB; Q3_K_L unos 4,09 GB; IQ4_XS unos 4,22 GB. A estos valores hay que anadir la memoria para el contexto KV cache.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por el tamano de las cuantizaciones, una RTX 4090 (24 GB) puede ejecutar f16 con holgura y Q8_0 sin problemas; una RTX 3060 (12 GB) puede ejecutar Q6_K o Q5_K_M; una GPU de 8 GB puede ejecutar Q4_K_M o IQ4_XS.
- Cabe en GPU consumer: si, en cuantizaciones de Q4_K_M o inferiores en GPUs de 8 GB o mas; Q5_K_M y Q6_K en GPUs de 8-12 GB; f16 en GPUs de 16 GB o mas.
- Opciones de despliegue: llama.cpp (release b4058 o superior), LM Studio, y cualquier motor compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: las cuantizaciones Q4_0_8_8, Q4_0_4_8 y Q4_0_4_4 estan optimizadas para ARM (requieren sve o i8mm) y no deben usarse en Mac ni Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-abliterated-GGUF (este) | 7,6B | No disponible | Apache 2.0 | GGUF | Variante abliterated, 17 cuantizaciones |
| Qwen2.5-Coder-7B-Instruct (original) | 7,6B | No disponible | Apache 2.0 | safetensors, GGUF | Modelo base con capas de rechazo activas |
| huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated | 7,6B | No disponible | Apache 2.0 | safetensors | Modelo base abliterated sin cuantizar |
| Otros modelos de codigo de 7B (p. ej. CodeLlama-7B) | 7B | No disponible | Licencia propia | safetensors, GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer comparaciones de rendimiento con modelos alternativos.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo del modelo original, lo que puede producir respuestas ante solicitudes que el modelo base rechazaria. Esto conlleva riesgos de generar contenido inapropiado, peligroso o ilegal si no se aplican filtros externos.
- Riesgo de alucinacion: como todo modelo de lenguaje de 7B, puede generar codigo o texto incorrecto con apariencia de correccion. No se han publicado datos de evaluacion en la informacion disponible.
- Limitacion de idioma: el modelo esta etiquetado unicamente para ingles (en), por lo que su rendimiento en castellano u otros idiomas puede ser deficiente.
- Longitud de contexto: no se especifica en la informacion proporcionada, por lo que no se puede garantizar el rendimiento en contextos largos.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el uso de la variante abliterated en produccion conlleva responsabilidad legal y etica sobre el contenido generado.
- Las cuantizaciones de baja precision (Q3_K_L, IQ4_XS) degradan la calidad respecto a f16; para tareas de codigo critico se recomienda Q5_K_M o superior.
- Las cuantizaciones optimizadas para ARM (Q4_0_8_8, Q4_0_4_8, Q4_0_4_4) no son compatibles con Mac ni Windows.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El modelo base abliterated no ha sido entrenado especificamente para tareas de seguridad; su comportamiento en dominios sensibles es impredecible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated
- Licencia del modelo base: https://huggingface.co/huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated/blob/main/LICENSE
- llama.cpp: https://github.com/ggerganov/llama.cpp/
- Release de llama.cpp b4058: https://github.com/ggerganov/llama.cpp/releases/tag/b4058
- Dataset de calibracion imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- LM Studio: https://lmstudio.ai/
- Repositorio original de cuantizaciones de bartowski: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
