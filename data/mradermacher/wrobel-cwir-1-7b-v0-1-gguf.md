# mradermacher/Wrobel-Cwir-1.7B-v0.1-GGUF

## Resumen

Wrobel-Cwir-1.7B-v0.1-GGUF es la version cuantizada en formato GGUF del modelo FabrykaAI/Wrobel-Cwir-1.7B-v0.1, un modelo de lenguaje bilingue polaco-ingles de 1.728.801.600 parametros. La cuantizacion la realiza mradermacher, un conocido repositor de cuantizaciones GGUF en Hugging Face, y esta pensada para ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama y motores compatibles con GGUF.

El modelo pertenece a la familia Wrobel/Cwir de Fabryka AI y SlayerLab, etiquetada con liquid, lfm3 y custom_code, lo que sugiere una arquitectura de tipo Liquid Foundation Model (LFN) con codigo personalizado en lugar de un transformer estandar. El modelo base ha sido ajustado con SFT (supervised fine-tuning) para comportamiento instructivo/conversacional, manteniendo el bilingueismo polaco-ingles.

La relevancia de este repositorio es practica: ofrece 12 variantes de cuantizacion (desde Q2_K de 0,9 GB hasta f16 de 3,6 GB) que permiten desplegar un modelo de 1.7B en GPUs de 4-8 GB de VRAM o incluso en CPU, con la opcion Q4_K_M (1,2 GB) recomendada por el autor. El repositorio acumula 1456 descargas y se actualizo por ultima vez el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (lfm3), codigo personalizado (`custom_code`) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | pl, en |
| Licencia | lfm1.0 (etiquetada como `other` con `license_link` a LICENSE) |
| Formato de pesos | GGUF (repositorio de cuantizacion); modelo base en formato transformers/HF |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `liquid` y `lfm3`, ademas de incluir `custom_code`, lo que indica que el modelo base emplea una arquitectura de tipo Liquid Foundation Model (LFM) con implementacion personalizada que no carga con transformers sin `trust_remote_code`. No se proporcionan detalles sobre el numero de capas, dimensiones, mecanismo de atencion o si incorpora atencion lineal o mecanismos recurrentes continuos. Tampoco se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si consta es la etapa de post-entrenamiento: el tag `sft` y `instruct` indican que el modelo base paso por supervised fine-tuning para tareas instructivas y conversacionales. El modelo es bilingue (polaco e ingles) y esta desarrollado por Fabryka AI en colaboracion con SlayerLab, con nombres "Wrobel" y "Cwir" que apuntan a un proyecto polaco. La cuantizacion la realiza mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, generando cuantizaciones estaticas (no ponderadas/imatrix; el autor indica que las weighted/imatrix no estan disponibles de momento).

## Capacidades

- Generacion de texto conversacional bilingue polaco-ingles.
- Comportamiento instructivo tras SFT (formato de chat conversacional).
- Razonamiento y respuesta a instrucciones en contexto de dialogo.
- Procesamiento de texto en dos idiomas: polaco (pl) e ingles (en).
- Inferencia con formato GGUF mediante llama.cpp, Ollama y motores compatibles.
- No consta soporte explicito de tool calling ni function calling en la informacion disponible.
- No consta soporte de vision, audio ni modalidades no textuales.
- No consta un modo de razonamiento explicito ni etiquetas think.
- Compatible con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Atencion al cliente en polaco: el modelo puede gestionar conversaciones multi-turno en polaco e ingles, aprovechando el SFT instructivo para respuestas coherentes; su tamano de 1.7B y las cuantizaciones Q4 permiten desplegarlo en VPS modestos.
- Asistentes locales en terminal: mediante Ollama o llama.cpp con el archivo Q4_K_M (1,2 GB), se puede ejecutar un asistente bilingue en portatiles sin GPU dedicada.
- Traduccion asistida polaco-ingles: aunque no se especifica calidad de traduccion, el bilingueismo nativo (pl, en) lo hace apto para tareas de traduccion y reescritura en entornos con recursos limitados.
- Prototipado de chatbots en Fabryka AI/SlayerLab: el formato `custom_code` y la arquitectura liquid permiten experimentar con inferencia de bajo coste en modelos no transformer.
- Procesamiento de documentos en polaco en entornos privados: al ejecutarse localmente con GGUF, se puede resumir o clasificar correspondencia en polaco sin enviar datos a la nube.
- Educacion y demos offline: util para demos en dispositivos sin conexion, con cuantizaciones Q2_K (0,9 GB) o Q3_K_S (1,0 GB) para hardware muy restringido.
- Generacion de codigo basica en contextos bilingues: con un modelo de 1.7B las capacidades de codigo seran limitadas, pero puede servir para autocompletado sencillo y snippets en proyectos polacos/ingleses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,9 GB (Q2_K) y ~1,9 GB (Q8_0) para los pesos; el f16 ocupa 3,6 GB. Hay que sumar el overhead de contexto (no disponible la ventana de contexto) y el KV cache, por lo que los quants Q4 suelen requerir 2-3 GB efectivos.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM (GTX 1660, RTX 3050, RTX 3060, RTX 4090 de sobra) para cuantizaciones Q4-Q8; A100/H100 no son necesarias.
- Cabe en consumer GPU: si, ampliamente; incluso en GPUs integradas y en CPU (el Q4_K_M de 1,2 GB puede correr en RAM).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y cualquier motor con soporte GGUF; el modelo base se puede usar con transformers (requiere `trust_remote_code`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada. En CPU moderna con Q4 se espera una generacion usable para un modelo de 1.7B, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.1-GGUF | 1,7B | no disponible | lfm1.0 | GGUF en HF (mradermacher) |
| Modelo base FabrykaAI/Wrobel-Cwir-1.7B-v0.1 | 1,7B | no disponible | lfm1.0 | HF (transformers, custom_code) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la busqueda proporcionada; la comparativa queda limitada al propio modelo base de Fabryka AI.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un modelo bilingue polaco-ingles, el rendimiento fuera de esos idiomas sera previsiblemente bajo.
- Riesgo de alucinacion: inherente a un modelo de 1.7B; no hay evaluaciones publicadas de fidelidad.
- Limitaciones de contexto: la longitud de contexto no se indica en la informacion disponible, por lo que no se puede garantizar soporte de contextos largos.
- Restricciones de licencia: licencia `lfm1.0` (etiquetada como `other`); hay que revisar el LICENSE enlazado antes de uso comercial, ya que no se detallan los terminos en la model card.
- Caveat importante: el modelo usa `custom_code`, por lo que la carga con transformers requiere `trust_remote_code` y auditar el codigo; las cuantizaciones estaticas no incluyen weighted/imatrix, lo que puede afectar la calidad en los quants mas bajos (Q2_K, Q3_K_S).
- El repositorio es una cuantizacion de terceros (mradermacher), no el modelo oficial; cualquier cambio o actualizacion del modelo base puede no reflejarse.
- No se han publicado benchmarks ni evaluaciones de seguridad; para produccion se recomienda evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wrobel-Cwir-1.7B-v0.1-GGUF
- Modelo base: https://huggingface.co/FabrykaAI/Wrobel-Cwir-1.7B-v0.1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Wrobel-Cwir-1.7B-v0.1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del cuantizador (nethype GmbH): https://www.nethype.de/
