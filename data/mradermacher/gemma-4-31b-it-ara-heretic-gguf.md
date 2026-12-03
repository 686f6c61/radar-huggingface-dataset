# mradermacher/gemma-4-31B-it-ARA-heretic-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-ARA-heretic-GGUF` es una coleccion de cuantizaciones GGUF del modelo `richardyoung/gemma-4-31B-it-ARA-heretic`, una variante "heretic" (abliterated/decensored) de Gemma 4 de 31B en su version instruct. El trabajo de cuantizacion lo firma mradermacher, mientras que la modificacion del comportamiento de rechazo procede de Richard J. Young, Ph.D., que la publica como herramienta para investigacion en seguridad de IA y red-teaming. El modelo base subyacente es Gemma 4 de Google, distribuido bajo la licencia de Gemma 4.

El modelo cuenta con 30.697.345.596 parametros (aproximadamente 30,7B) y se distribuye en formato GGUF para inferencia local eficiente mediante llama.cpp y derivados. El repositorio incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de ficheros `mmproj` que indican soporte multimodal (vision), con un tamano total de repositorio de 213,9 GB.

Su relevancia actual radica en que permite ejecutar un modelo de ~31B con capacidades conversacionales y multimodales en hardware de consumo o servidores modestos, a costa de asumir los riesgos de un modelo al que se le ha eliminado total o parcialmente el comportamiento de rechazo. La licencia declarada en la ficha de Hugging Face es Apache 2.0, aunque la model card remite a la licencia especifica de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | Apache 2.0 (ficha HF); la model card enlaza a la licencia de Gemma 4 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento. Se sabe que el modelo base es Gemma 4 de 31B en variante instruct, y que la modificacion "heretic" implica una tecnica de eliminacion o reduccion de rechazos (abliteration/decensoring) aplicada por Richard J. Young. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento adicionales tras la modificacion.

El trabajo de mradermacher consiste en la cuantizacion estatica del modelo original a GGUF, con versiones ponderadas/imatrix disponibles en un repositorio separado (`gemma-4-31B-it-ARA-heretic-i1-GGUF`). La presencia de ficheros `mmproj` sugiere que el modelo conserva capacidad multimodal (vision) del Gemma 4 original, aunque no se detalla el alcance.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversacional).
- Capacidades multimodales: los ficheros `mmproj` indican soporte de entrada de imagen, aunque no se especifica el alcance exacto.
- Comportamiento "decensored"/abliterated: reduccion o eliminacion de rechazos ante peticiones que un modelo alineado rechazaria.
- Orientado a investigacion en seguridad de IA y red-teaming, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara ingles (`en`).
- Modo "thinking" o razonamiento explicito: no disponible.

## Casos de uso

- Investigacion en seguridad de IA: el modelo esta disenado para estudiar comportamientos de rechazo y su eliminacion, permitiendo a investigadores analizar como responde un modelo sin capa de rechazo ante prompts sensibles en entornos controlados.
- Red-teaming y evaluacion de robustez: util para probar defensas y filtros de sistemas que integren LLMs, generando respuestas que un modelo alineado bloquearia y midiendo la eficacia de las salvaguardas.
- Experimentacion personal en local: gracias a las cuantizaciones Q4_K_S/Q4_K_M (17,9-18,8 GB) puede ejecutarse en estaciones de trabajo con GPU de consumo alta gama o CPU con RAM suficiente mediante llama.cpp.
- Docencia y cursos sobre alineamiento: permite ilustrar de forma practica que es la abliteration y como afecta al comportamiento del modelo, comparando con el Gemma 4 original.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un espectro amplio de quants (Q2_K a Q8_0) para estudiar el impacto de la cuantizacion en calidad y comportamiento, con graficas de perplejidad referenciadas.
- Pruebas de pipelines multimodales: los ficheros `mmproj` permiten experimentar con entrada de imagen en un modelo de ~31B en hardware modesto, evaluando latencia y calidad frente a alternativas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una grafica comparativa de perplejidad entre tipos de cuantizacion (enlace externo), sin cifras concretas de MMLU, HumanEval, GSM8K u otras tareas.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero aproximado):
  - Q2_K: ~12,0 GB
  - Q3_K_S: ~13,9 GB; Q3_K_M: ~15,4 GB; Q3_K_L: ~16,7 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_S: ~17,9 GB; Q4_K_M: ~18,8 GB (recomendados por el autor)
  - Q5_K_S: ~21,4 GB; Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
  - mmproj (vision): ~0,9 GB (Q8_0) o ~1,3 GB (f16)
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) puede alojar hasta Q5_K_M con margen limitado; RTX 3090 (24 GB) similar. Para Q6_K y Q8_0 se requiere mas VRAM o descarga a CPU.
  - Profesional/datacenter: A100 40/80 GB, H100, L40S, RTX 6000 Ada para Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con Q2_K/Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. La ficha indica `endpoints_compatible` en los tags.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-ARA-heretic-GGUF (este) | ~30,7B | no disponible | GGUF | Apache 2.0 / Gemma 4 | Variante abliterated, multimodal (mmproj), cuantizaciones Q2-Q8 |
| richardyoung/gemma-4-31B-it-ARA-heretic | ~30,7B | no disponible | safetensors (presumible) | Apache 2.0 / Gemma 4 | Modelo original sin cuantizar del que deriva este |
| Gemma 4 31B it (original de Google) | ~31B | no disponible | safetensors, GGUF (via terceros) | Gemma 4 License | Modelo alineado con rechazos intactos |
| Otras variantes "heretic" de la familia Gemma | no disponible | no disponible | GGUF | variable | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo "decensored"/abliterated: la eliminacion de rechazos implica que puede generar contenido danino, sesgado o inapropiado sin filtros; no es apto para uso en produccion orientada al publico general.
- La model card restringe explicitamente el uso a investigacion en seguridad de IA, red-teaming, docencia y experimentacion personal, con un formulario de acceso en el modelo original.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la falta de benchmarks publicados.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no especificada: no se puede planificar el uso en tareas de contexto largo sin verificar empiricamente.
- Licencia: la ficha indica Apache 2.0, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene verificar los terminos aplicables antes de un uso comercial.
- El modelo base subyacente (Gemma 4) puede tener restricciones de uso adicionales que prevalecen sobre la licencia declarada en el repo de cuantizacion.
- La cuantizacion degrada la calidad respecto al modelo original; las versiones Q2_K y Q3_K_M se marcan como de menor calidad.
- No se dispone de informacion sobre sesgos especificos, evaluaciones de seguridad ni resultados de red-teaming publicados.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/gemma-4-31B-it-ARA-heretic-GGUF
- Modelo base original: https://huggingface.co/richardyoung/gemma-4-31B-it-ARA-heretic
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/gemma-4-31B-it-ARA-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-ARA-heretic-GGUF
- CV de Richard J. Young: https://cv.deepneuro.ai
- Perfil de Richard J. Young en HF: https://huggingface.co/richardyoung
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
