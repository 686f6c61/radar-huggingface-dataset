# mradermacher/Azazel-24B-GGUF

## Resumen

Azazel-24B-GGUF es la versión cuantizada en formato GGUF del modelo Azazel-24B, desarrollado originalmente por el usuario c4tdr0ut y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje conversacional de aproximadamente 23.570 millones de parámetros (23,57 B), orientado a tareas de diálogo en inglés. La ficha disponible no documenta la arquitectura interna, los datos de entrenamiento ni los benchmarks, por lo que la información técnica detallada es muy limitada.

La relevancia de esta publicación radica en su empaquetado: mradermacher ofrece un conjunto completo de cuantizaciones estáticas (desde Q2_K hasta Q8_0) que permiten ejecutar un modelo de ~24 B en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio ocupa 161,4 GB en total, con ficheros individuales que van desde 9,0 GB (Q2_K) hasta 25,2 GB (Q8_0).

Al no publicarse datos sobre licencia, idiomas soportados, longitud de contexto ni arquitectura, esta ficha debe tratarse como una referencia de despliegue del modelo base más que como una evaluación de capacidades. Para cualquier uso en producción es imprescindible consultar la model card del modelo original (c4tdr0ut/Azazel-24B) antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: c4tdr0ut/Azazel-24B) |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en el repo Azazel-24B-i1-GGUF |
| Idiomas soportados | en (ingles), segun la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en formato transformers/safetensors |
| Tamano del repositorio | 161,4 GB (todas las cuantizaciones) |
| Descargas | 791 |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Azazel-24B en la documentacion proporcionada. El recuento de parametros (23,57 B) y el nombre sugieren un transformer denso de aproximadamente 24 B de parametros, pero no se confirma si emplea atencion completa, atencion lineal, mezcla de expertos u otra variante. Tampoco se documentan el numero de capas, la dimension oculta, el numero de cabezas de atencion ni el vocabulario.

Respecto al entrenamiento, la model card del repositorio GGUF no incluye informacion sobre el volumen de tokens, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion. La unica informacion tecnica disponible se refiere al proceso de cuantizacion: mradermacher indica que las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1) y que las variantes ponderadas con imatrix se publican por separado en el repositorio Azazel-24B-i1-GGUF. No se documenta ninguna innovacion arquitectonica ni tecnica de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- No se documentan capacidades de razonamiento, codigo, matematicas o vision en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card declara unicamente ingles ("en"); no se confirman otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad declarada con "endpoints_compatible", lo que sugiere uso mediante endpoints de inferencia estandar.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (14,4 GB) o Q5_K_M (16,9 GB) el modelo cabe en GPUs de consumo con 16-24 GB de VRAM, lo que permite ejecutar un modelo de ~24 B en local sin depender de la nube.
- Prototipado de asistentes conversacionales en ingles: al estar etiquetado como "conversational", puede emplearse para validar flujos de dialogo multi-turno antes de invertir en modelos mayores o con licencia comercial clara.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite medir el impacto de la compresion en la perplejidad y la calidad de respuesta sobre el mismo modelo base.
- Inferencia en CPU con llama.cpp: las versiones Q2_K (9,0 GB) y Q3_K_S (10,5 GB) permiten ejecucion en equipos sin GPU dedicada, util para entornos de desarrollo o pruebas de integracion.
- Servicio de inferencia autoalojado: mediante llama.cpp server o vLLM (con soporte GGUF) se puede exponer el modelo como API compatible con OpenAI para aplicaciones internas en ingles.
- Experimentacion en investigacion: sirve como punto de partida para estudiar el comportamiento de un modelo de ~24 B con cuantizacion agresiva, aunque la falta de documentacion sobre entrenamiento limita la interpretabilidad de los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead de contexto):
  - Q2_K: ~9,0 GB de pesos; ~10-11 GB con contexto moderado.
  - Q4_K_M: ~14,4 GB de pesos; ~16-17 GB con contexto moderado.
  - Q5_K_M: ~16,9 GB de pesos; ~18-19 GB con contexto moderado.
  - Q6_K: ~19,4 GB de pesos; ~21-22 GB con contexto moderado.
  - Q8_0: ~25,2 GB de pesos; ~27-28 GB con contexto moderado.
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para las mismas cuantizaciones; A100 40 GB o H100 para Q6_K y Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas para Q4_K_S/Q4_K_M; en 24 GB para Q5_K_M y Q6_K. Las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama.cpp server, y cualquier runtime compatible con GGUF. Para las variantes imatrix, usar el repositorio Azazel-24B-i1-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion fiable con alternativas de tamano similar (por ejemplo, modelos densos de 24 B). Se recomienda consultar la model card de c4tdr0ut/Azazel-24B para obtener contexto adicional antes de establecer comparaciones.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre arquitectura, entrenamiento y alineacion: no es posible evaluar sesgos, robustez ni calidad esperada.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no se puede estimar la fiabilidad factual del modelo.
- Limitacion idiomatica: la model card declara solo ingles; el uso en castellano no esta respaldado por la documentacion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base (c4tdr0ut/Azazel-24B) antes de cualquier despliegue en produccion.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas (documentos extensos, conversaciones prolongadas).
- Cuantizaciones agresivas: Q2_K y Q3_K_M pueden degradar notablemente la calidad; la propia model card advierte "lower quality" en Q3_K_M y recomienda Q4_K_S/Q4_K_M como opciones rapidas y Q8_0 como mejor calidad.
- Modelo de nicho con pocas descargas (791) y un solo "like": escasa validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-11-26): conviene verificar la vigencia y procedencia del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Azazel-24B-GGUF
- Modelo base: https://huggingface.co/c4tdr0ut/Azazel-24B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Azazel-24B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Azazel-24B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
