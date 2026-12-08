# mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-i1-GGUF

## Resumen

Qwen3.5-2B-Uncensored-Heretic-Peymandc-i1-GGUF es una cuantizacion en formato GGUF del modelo Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc, publicada por el usuario mradermacher. Se trata de una variante "abliterated" o "decensored" de un modelo de la familia Qwen 3.5, en la que se ha eliminado o atenuado la capa de rechazo (refusal) mediante tecnicas de abliteration, y que ademas incorpora capacidades de vision segun los tags del repositorio (vision-language-model). El modelo base cuenta con 1.881.825.088 parametros (aproximadamente 1,88 mil millones).

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un modelo de tan solo 2B: capacidades multimodales (vision), un proceso de desbloqueo de contenido (abliteration) y una amplia bateria de cuantizaciones GGUF con tecnicas i1/imatrix, pensadas para ejecucion local en hardware modesto. El repositorio pesa 26,1 GB en total, aunque las cuantizaciones individuales oscilan entre 0,9 GB y 1,4 GB en los rangos mostrados.

La licencia declarada es Apache 2.0. El autor de la cuantizacion es mradermacher, mientras que el modelo base fue publicado por Peymandc. No se dispone de informacion sobre el contexto maximo, la composicion del dataset de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag qwen3_5, presumiblemente transformer con vision) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ1_M, imatrix |
| Idiomas soportados | en (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); safetensors en el modelo base |
| Tamano del repo | 26,1 GB (todas las cuantizaciones) |
| Vision | si (mmproj en repositorio estatico) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base. Los tags indican la familia qwen3_5, lo que sugiere una arquitectura transformer derivada de la serie Qwen 3.5, con soporte de vision (vision-language-model). El modelo base ha sido sometido a un proceso de abliteration o decensoring (tags heretic, uncensored, decensored, abliterated), que tipicamente consiste en identificar y suprimir direcciones de activacion asociadas al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion se ha realizado con tecnicas i1 (imatrix) y weighted/imatrix quants, que emplean una matriz de importancia para preservar mejor la calidad en tasas de bits bajas. Existe un repositorio estatico paralelo con cuantizaciones no-i1 y los ficheros mmproj para la parte de vision.

## Capacidades

- Generacion de texto conversacional en ingles (idioma declarado: en).
- Capacidades de vision: el tag vision-language-model y la mencion a ficheros mmproj indican soporte de entrada de imagenes, aunque no se detalla la resolucion ni el formato.
- Modelo "uncensored"/"abliterated": menor tendencia a rechazar peticiones que el modelo base original.
- Conversacion multi-turno (tag conversational).
- Orientado a ejecucion local (tag local-llm).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte de castellano.

## Casos de uso

- Asistente conversacional local en ingles: el modelo, con ~1,88 B de parametros y cuantizaciones de 1,3-1,4 GB en Q4, puede ejecutarse en portatiles y equipos sin GPU dedicada para mantener conversaciones multi-turno de caracter general.
- Procesamiento de imagenes en local: gracias a la componente de vision y los ficheros mmproj, puede emplearse para describir imagenes, extraer texto o responder preguntas sobre capturas, sin enviar datos a la nube.
- Prototipado de aplicaciones sin filtros de contenido: util para investigadores que necesitan estudiar el comportamiento de modelos sin capa de rechazo, por ejemplo en analisis de sesgos o evaluacion de robustez.
- Generacion de texto creativo sin restricciones: escenarios de escritura de ficcion o guiones donde el modelo base podria negarse y esta variante no.
- Despliegue en entornos con recursos limitados: con cuantizaciones IQ2/IQ3 cercanas a 1 GB, cabe en dispositivos con 2-4 GB de RAM/VRAM, adecuado para demos y pruebas de concepto.
- Educacion e investigacion sobre cuantizacion: el repositorio ofrece una matriz completa de cuantizaciones (de IQ1_S a Q6_K) que permite comparar calidad y velocidad en funcion del tamano, util para estudiar el impacto de la cuantizacion en modelos multimodales pequenos.
- Filtrado y clasificacion de contenido en local: al no depender de API externa, puede integrarse en pipelines que requieran privacidad para procesar texto e imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB en cuantizaciones IQ2-Q4; en torno a 2,0-2,5 GB en Q6_K; el modelo completo en FP16 rondaria los 3,8 GB.
- La componente de vision (mmproj) anade un consumo adicional no cuantificado en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en la mayoria de tarjetas actuales e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; los tags indican endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-Heretic-Peymandc-i1-GGUF (este) | ~1,88 B | no disponible | si | Apache 2.0 | GGUF |
| Modelo base Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc | ~1,88 B | no disponible | si | Apache 2.0 | safetensors |
| Cuantizaciones estaticas mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF | ~1,88 B | no disponible | si (incluye mmproj) | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparado con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated"/"uncensored": la supresion de la capa de rechazo puede aumentar la probabilidad de generar contenido danino, ofensivo o inexacto; no es adecuado para aplicaciones de produccion orientadas al publico general sin filtros adicionales.
- Riesgo de alucinacion elevado por su tamano reducido (~1,88 B); la calidad factual sera inferior a la de modelos de mayor escala.
- Idioma: solo se declara ingles; no hay evidencia de buen rendimiento en castellano.
- Longitud de contexto desconocida; no se debe asumir una ventana amplia.
- Las cuantizaciones de muy baja tasa de bits (IQ1, IQ2, Q2_K) degradan notablemente la calidad, segun advierte el propio autor en la tabla de cuantizaciones.
- La componente de vision requiere ficheros mmproj del repositorio estatico; su ausencia en este repositorio puede impedir el uso multimodal si solo se descarga de aqui.
- Licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede implicar riesgos legales o de reputacion segun el contexto de uso.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado mayoritariamente en ingles, es probable que herede sesgos culturales y linguisticos de ese corpus.
- El repositorio completo pesa 26,1 GB; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-i1-GGUF
- Modelo base: https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-2B-Uncensored-Heretic-Peymandc-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
