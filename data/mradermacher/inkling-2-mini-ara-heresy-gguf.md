# mradermacher/Inkling-2-Mini-ARA-heresy-GGUF

## Resumen

Inkling-2-Mini-ARA-heresy-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo MuXodious/Inkling-2-Mini-ARA-heresy, publicada por el usuario mradermacher. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts) y 26.070.385.152 parametros totales, derivado de un modelo base que ha sido sometido a un proceso de "abliteration" o "decensoring" (etiquetado como heretic, uncensored, decensored y abliterated). El modelo esta pensado para generacion conversacional y procesamiento conjunto de imagen y texto.

La relevancia de esta publicacion es practica: mradermacher ofrece el modelo original en una bateria de cuantizaciones GGUF (desde Q2_K de 11,0 GB hasta Q8_0 de 27,9 GB), lo que permite ejecutarlo en hardware muy diverso mediante llama.cpp y herramientas compatibles. El repositorio incluye tambien los ficheros mmproj (multi-modal supplement) necesarios para el procesamiento de imagenes, en versiones Q8_0 y f16.

La licencia declarada es Apache 2.0 y el unico idioma indicado es el ingles. El modelo base es MuXodious/Inkling-2-Mini-ARA-heresy, y esta ficha describe la version cuantizada, por lo que las capacidades tecnicas dependen del modelo original. No se dispone de informacion sobre el contexto maximo, los datos de entrenamiento ni los resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; versiones i1 (imatrix) en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |
| Tamano del repo | 190,5 GB |
| Modelo base | MuXodious/Inkling-2-Mini-ARA-heresy |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura MoE (mixture of experts) con capacidades multimodales de tipo image-text-to-text. El modelo base es MuXodious/Inkling-2-Mini-ARA-heresy, del que no se detallan en la informacion proporcionada ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se especifica el numero de parametros activos por token ni el mecanismo de enrutamiento de expertos.

El rasgo tecnico mas destacable es el proceso de "abliteration" o "decensoring" aplicado al modelo base, que segun las etiquetas de la model card (heretic, uncensored, decensored, abliterated) busca eliminar o reducir los mecanismos de rechazo y filtrado aprendidos durante el alineamiento. La publicacion de mradermacher anade una capa de cuantizacion estatica en GGUF generada con convert_type hf y quantize_version 2, con soporte multimodal mediante ficheros mmproj separados. Se ofrece ademas un repositorio paralelo con cuantizaciones ponderadas/imatrix (i1) para quienes priorizan la calidad por tamano.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada (requiere cargar el fichero mmproj correspondiente en llama.cpp).
- Razonamiento y generacion de codigo: capacidad esperable en un modelo de 26B parametros, aunque no se documenta explicitamente en la informacion disponible.
- Comportamiento "uncensored"/"abliterated": el modelo base ha sido modificado para reducir rechazos y respuestas de tipo moralizante.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto con instrucciones de texto y generar descripciones o extracciones, gracias al pipeline image-text-to-text y a los ficheros mmproj incluidos.
- Asistentes conversacionales sin filtros restrictivos: util para investigacion sobre comportamiento de modelos abliterated, evaluacion de sesgos y estudios de seguridad, donde interesa observar respuestas sin rechazos.
- Despliegue en hardware modesto: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB) permiten ejecutar un modelo de 26B parametros en GPUs de consumo con 24 GB de VRAM mediante llama.cpp.
- Analisis de imagenes en local: al ser GGUF y ejecutable con llama.cpp, permite montar un pipeline de vision-lenguaje completamente offline, sin depender de APIs externas.
- Prototipado rapido de aplicaciones multimodales: la variedad de cuantizaciones (desde Q2_K de 11,0 GB) facilita probar el modelo en entornos con recursos limitados antes de escalar a la version f16 o al modelo base.
- Generacion de descripciones y alt-text: para catalogos de imagenes o accesibilidad web, usando la entrada image-text-to-text con instrucciones en ingles.
- Fine-tuning o experimentation sobre el modelo base: el repositorio original en transformers permite partir del modelo sin cuantizar para tareas de ajuste, mientras que las GGUF sirven para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~11,0 GB
  - Q3_K_S: ~12,7 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,3 GB
  - IQ4_XS: ~14,9 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_S: ~18,7 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
  - mmproj: 0,4 GB (Q8_0) o 0,7 GB (f16), adicionales si se usa vision
- GPU recomendadas: para Q4_K_M y superiores, GPUs con 24 GB o mas (RTX 3090, RTX 4090, A10G, L4 con offload); para Q8_0, A100 40 GB o H100. Las cuantizaciones Q2_K a Q3_K_L pueden caber en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4 o Q5, y en GPUs de 16 GB con cuantizaciones bajas y contexto limitado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI si se dispone del formato transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MoE multimodal de ~26B parametros con variante abliterated) ni datos de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-ARA-heresy-GGUF | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Multimodal, abliterated, solo ingles |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration/decensoring: puede generar contenido que los modelos alineados rechazarian, lo que implica riesgos de seguridad y de cumplimiento en entornos productivos.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- No se documentan datos de entrenamiento, contexto maximo ni benchmarks, lo que dificulta evaluar su calidad real frente a alternativas.
- Riesgo de alucinacion inherente a los modelos generativos; sin benchmarks publicados no puede cuantificarse.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; mradermacher recomienda Q4_K_S o Q4_K_M como equilibrio velocidad/calidad.
- El repositorio ocupa 190,5 GB; descargar todas las cuantizaciones no es necesario, conviene seleccionar solo la variante deseada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base modificado puede arrastrar obligaciones o caveats no documentados en la informacion disponible.
- El uso de vision requiere cargar el fichero mmproj adicional; sin el, el modelo funciona solo como texto.
- La fecha de creacion indicada (2026-11-30) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-ARA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/Inkling-2-Mini-ARA-heresy
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Inkling-2-Mini-ARA-heresy-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Inkling-2-Mini-ARA-heresy-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
