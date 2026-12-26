# mradermacher/Super-Carangas-4B-GGUF

## Resumen

Super-Carangas-4B-GGUF es la version cuantizada en formato GGUF del modelo base Carangueijo-Labs/Super-Carangas-4B, publicada por el usuario mradermacher. Se trata de un modelo orientado a conversacion, con especial atencion al portugues de Brasil y al ingles, que hereda de su model card etiquetas relacionadas con programacion en el espacio de pesos (weight-space programming) y destilacion. El objetivo de esta publicacion es ofrecer pesos listos para inferencia local en llama.cpp y entornos compatibles con GGUF, sin necesidad de reproducir el proceso original de cuantizacion.

El modelo base cuenta con 4.205.751.296 parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos de aproximadamente 4B. La licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas. La relevancia de esta ficha radica en que existe una coleccion amplia de cuantizaciones (desde Q2_K hasta f16) que permite ejecutar el modelo en hardware de consumo, y en que la documentacion disponible es limitada: la model card del repositorio cuantizado no describe arquitectura, contexto ni datos de entrenamiento del modelo base.

El repositorio tiene un tamano total de 39,2 GB e incluye 12 ficheros GGUF distintos, ademas de variantes ponderadas/imatrix publicadas en un repositorio separado. No se proporcionan datos de benchmarks ni de rendimiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer segun la libreria transformers; no se detalla en la model card) |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existen variantes imatrix/weighted en repositorio aparte) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna del modelo base. Los metadatos del Hub indican la libreria transformers y la etiqueta base_model apunta a Carangueijo-Labs/Super-Carangas-4B, pero no se especifica si se trata de un transformer denso, un MoE u otra variante. El tamano de parametros (4,2B) y el nombre del modelo sugieren un modelo de aproximadamente 4B, pero la arquitectura concreta figura como no disponible.

Respecto al entrenamiento, las etiquetas del repositorio incluyen "weight-space-programming", "distillation" y "carangueijo-labs", lo que sugiere que el modelo base pudo haberse obtenido mediante tecnicas de programacion en el espacio de pesos y destilacion a partir de otro modelo, aunque no se documenta el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Esta publicacion es unicamente un proceso de cuantizacion estatica (quantize_version 2, segun los comentarios de la model card) sobre los pesos del modelo base, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto en formato conversacional, segun la etiqueta "conversational" del repositorio.
- Soporte de portugues de Brasil y portugues general, asi como ingles.
- Capacidades de razonamiento, codigo o matematicas: no documentadas en la informacion disponible.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" aparece en los metadatos del Hub, lo que indica que puede servirse a traves de infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Chat conversacional en portugues de Brasil: el modelo esta etiquetado como conversacional y declara soporte de pt-br, por lo que puede utilizarse en asistentes de dialogo para usuarios brasileiros ejecutandose localmente con llama.cpp.
- Inferencia en portatil o equipo de escritorio sin GPU dedicada: las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permiten ejecutar el modelo en CPU con un consumo de memoria muy reducido.
- Despliegue en servidores modestos con GPU de consumo: la variante Q4_K_M (2,8 GB) es la recomendada por el autor como "fast, recommended" y encaja en tarjetas con 6-8 GB de VRAM.
- Prototipado rapido de aplicaciones conversacionales: al estar en formato GGUF, se puede integrar con llama.cpp, Ollama o servidores compatibles sin configurar un entorno de transformers completo.
- Traduccion y generacion de texto bilingue portugues-ingles: el modelo declara ambos idiomas, por lo que puede utilizarse en tareas de redaccion o traduccion asistida dentro de esos dos idiomas.
- Experimentacion con tecnicas de destilacion y programacion en el espacio de pesos: las etiquetas del repositorio lo vinculan a estas tecnicas, lo que lo hace util como objeto de estudio para investigadores interesados en esos metodos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la precision en la calidad de salida en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano del fichero GGUF (aproximada, sin contar overhead de contexto):
  - Q2_K: ~2,1 GB
  - Q3_K_S: ~2,2 GB
  - Q3_K_M: ~2,4 GB
  - Q3_K_L: ~2,6 GB
  - Q4_K_S / IQ4_XS: ~2,7 GB
  - Q4_K_M: ~2,8 GB
  - Q5_K_S: ~3,1 GB
  - Q5_K_M: ~3,2 GB
  - Q6_K: ~3,6 GB
  - Q8_0: ~4,6 GB
  - f16: ~8,5 GB
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de las cuantizaciones, las variantes Q4_K_M y Q5_K_M caben en GPU de consumo como RTX 3060 12 GB, RTX 4060 8 GB o RTX 4090; la variante f16 requiere al menos 8,5 GB solo de pesos.
- Cabe en consumer GPU: si, practicamente todas las cuantizaciones salvo f16 en tarjetas de menos de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el repositorio tambien indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que no es posible realizar una comparativa cuantitativa fiable. A continuacion se ofrece una comparativa estructural con alternativas de tamano similar en formato GGUF, marcando los datos no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Rendimiento |
|---|---|---|---|---|---|
| Super-Carangas-4B-GGUF | ~4,2B | no disponible | Apache 2.0 | Si (12 variantes) | no disponible |
| Alternativas de ~4B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: no se han identificado en la informacion disponible modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- La model card del repositorio cuantizado no documenta la arquitectura, la longitud de contexto ni los datos de entrenamiento del modelo base, lo que dificulta evaluar su idoneidad para tareas que requieran contexto largo.
- Solo se declaran soporte para portugues e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasa de alucinacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; el autor recomienda Q4_K_M o superiores para uso general.
- La variante Q3_K_M aparece marcada como "lower quality" en la tabla del repositorio.
- La variante f16 (8,5 GB) se describe como "overkill" para la mayoria de usos.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo derivado de Carangueijo-Labs/Super-Carangas-4B conviene verificar que la licencia del modelo base sea compatible (se declara apache-2.0 en los metadatos).
- No se garantiza el soporte de tool calling, agentes o razonamiento multi-paso, ya que no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Super-Carangas-4B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B
- Variantes imatrix/weighted: https://huggingface.co/mradermacher/Super-Carangas-4B-i1-GGUF
- Pagina de vision general del modelo: https://hf.tst.eu/model#Super-Carangas-4B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
