# mradermacher/tyche-1-GGUF

## Resumen

tyche-1-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo tyche-1, desarrollado por el proyecto Tyche (tyche-space) y distribuida por mradermacher. El modelo base es un modelo de lenguaje de aproximadamente 26.070 millones de parametros orientado a computacion cientifica, con especial enfasis en astronomia y astrofisica: busqueda del Planeta Nueve, objetos transneptunianos, exoplanetas, datos multiwavelength, misiones como TESS y uso de librerias como astropy. La ficha de Hugging Face lo etiqueta como conversacional y compatible con endpoints.

Esta publicacion concreta no es el modelo original, sino un conjunto de pesos cuantizados en varios niveles (desde Q2_K hasta Q8_0, mas adaptadores multimodales mmproj) pensados para ejecucion local con llama.cpp y herramientas compatibles. El repositorio ocupa 190,5 GB e incluye 13 ficheros GGUF; la cuantizacion Q4_K_M ocupa 17,6 GB, lo que permite ejecutar un modelo de 26B en GPUs de consumo con suficiente VRAM. La licencia es Apache-2.0 y el unico idioma declarado es ingles.

Su relevancia actual radica en que ofrece una via practica de desplegar un modelo especializado en ciencia sobre hardware modesto, sin depender de APIs externas, algo util para investigacion reproducible y pipelines cientificos con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer con adaptador multimodal mmproj; detalles no publicados en la informacion disponible) |
| Parametros totales | 26.070.385.152 (~26,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas del modelo base tyche-space/tyche-1) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los metadatos del Hub indican 26.070.385.152 parametros y la presencia de un componente multimodal (los ficheros mmproj de 0,4 y 0,7 GB sugieren un codificador visual o multimodal anadido al modelo de lenguaje). Las etiquetas del repositorio mencionan nvfp4, sglang y retool, lo que apunta a soporte de inferencia optimizada y uso de herramientas, pero no se especifica el mecanismo exacto.

Tampoco se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras. Las etiquetas tematicas (astronomy, astrophysics, planet-nine, trans-neptunian-objects, exoplanets, tess, astropy, scientific-computing) indican que el entrenamiento o el ajuste se ha orientado a tareas astronomicas y de analisis de datos cientificos, probablemente mediante instrucciones y herramientas especificas del dominio. Esta publicacion de mradermacher es unicamente una conversion a GGUF mediante su pipeline de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generacion de texto conversacional en ingles, con orientacion a dominios cientificos.
- Razonamiento y resolucion de problemas de astronomia y astrofisica: interpretacion de datos, calculos orbitales, analisis de objetos transneptunianos y exoplanetas.
- Uso de herramientas (tool calling / function calling), segun la etiqueta retool del repositorio.
- Capacidades multimodales: la presencia de ficheros mmproj indica soporte de entrada de imagenes junto al texto, aunque no se detalla el alcance.
- Integracion con flujos de computacion cientifica, con menciones a astropy y datos de TESS.
- Compatibilidad con endpoints y con el ecosistema transformers (libreria declarada).
- Capacidad conversacional multi-turno (etiqueta conversational).
- No se documentan capacidades de agentes multi-paso, modo thinking ni soporte de audio en la informacion disponible.

## Casos de uso

- Analisis de datos astronomicos asistido: el modelo puede interpretar consultas sobre catalogos, efemerides y observaciones, y generar codigo con astropy para procesar datos de TESS o de estudios multiwavelength, gracias a su especializacion tematica.
- Busqueda y caracterizacion de objetos transneptunianos: ayuda a redactar y depurar scripts de filtrado, calculo de orbitas y comparacion de candidatos, integrandose en pipelines de investigacion reproducibles.
- Estudio de candidatos al Planeta Nueve: el modelo puede asistir en la formulacion de hipotesis, la revision de metodologias y la generacion de consultas sobre conjuntos de datos publicos.
- Asistente de documentacion cientifica: resumen y explicacion de articulos o notas tecnicas en ingles, con enfasis en terminologia astrofisica, para equipos de investigacion.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse via GGUF con llama.cpp, permite procesar datos de investigacion no publicados sin enviarlos a APIs externas, usando la cuantizacion Q4_K_M (17,6 GB) en una GPU de consumo.
- Prototipado de herramientas cientificas: generacion y correccion de codigo Python para analisis de imagenes y series temporales, aprovechando el soporte de tool calling para conectar con funciones locales.
- Educacion y divulgacion: respuestas conversacionales sobre conceptos de astronomia y misiones espaciales, en ingles, con un modelo desplegable en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~11,0 GB; Q3_K_S ~12,7 GB; Q3_K_M ~13,8 GB; Q3_K_L ~14,3 GB; IQ4_XS ~14,9 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,6 GB; Q5_K_S ~18,7 GB; Q5_K_M ~20,0 GB; Q6_K ~23,6 GB; Q8_0 ~27,9 GB. A estos valores hay que sumar el adaptador multimodal mmproj (0,4-0,7 GB) y la memoria de la cache KV.
- GPU recomendadas: para Q4_K_M o Q5_K_M, GPUs de 24 GB (RTX 3090, RTX 4090) o superiores; para Q8_0, GPUs de 32-40 GB o A100/H100 de 40/80 GB; en configuraciones multi-GPU o con offload a CPU, modelos como A100 80 GB o H100 permiten mayor contexto y throughput.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K y contexto reducido; en GPUs de 12 GB no cabe en VRAM completa y requeriria offload parcial a RAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y otros frontends compatibles con GGUF; el modelo base tambien es compatible con transformers y, segun las etiquetas, con sglang para inferencia en servidor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de contexto del modelo base que permitan una comparativa cuantitativa fiable. A modo orientativo por tamano y categoria:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| tyche-1-GGUF | ~26,1B | no disponible | Apache-2.0 | Si (13 cuantizaciones) | Especializado en astronomia/astrofisica, multimodal |
| Qwen2.5-32B-Instruct | ~32,8B | 32K (segun documentacion del modelo) | Apache-2.0 | Si | Generalista, no especializado en ciencia |
| Gemma 2 27B | ~27B | 8K (segun documentacion del modelo) | Gemma Terms | Si | Generalista, licencia con restricciones |
| Mistral Small 24B | ~24B | 32K (segun documentacion del modelo) | Apache-2.0 | Si | Generalista, orientado a instrucciones |

Los datos de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada; deben verificarse antes de usarse en produccion. No hay benchmarks publicados de tyche-1 en la informacion disponible para comparar rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no hay confirmacion de capacidades multilingues.
- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos generalistas del mismo tamano es desconocido.
- Riesgo de alucinacion en afirmaciones cientificas: al ser un modelo de lenguaje, puede generar referencias, datos o calculos plausibles pero incorrectos; en contextos de investigacion es obligatorio verificar resultados.
- La especializacion en astronomia puede reducir el rendimiento en tareas generales fuera de dominio.
- La cuantizacion introduce perdida de calidad respecto al modelo base; las cuantizaciones Q2_K y Q3_K estan marcadas como de menor calidad, y mradermacher no ha publicado cuantizaciones con imatrix (weighted), lo que puede afectar especialmente a los niveles bajos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base tyche-space/tyche-1 por si anaden restricciones adicionales.
- Los ficheros mmproj son necesarios para las capacidades multimodales; sin ellos el modelo funciona solo como modelo de texto.
- No se dispone de informacion sobre longitud de contexto maxima, sesgos conocidos ni politicas de seguridad del modelo base.
- El repositorio ocupa 190,5 GB; descargar todas las cuantizaciones no es necesario, basta con elegir una.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/tyche-1-GGUF
- Modelo base: https://huggingface.co/tyche-space/tyche-1
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#tyche-1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
