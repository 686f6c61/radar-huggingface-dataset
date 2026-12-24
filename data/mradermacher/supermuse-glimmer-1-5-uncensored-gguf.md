# mradermacher/SuperMuse-Glimmer-1.5-Uncensored-GGUF

## Resumen

SuperMuse-Glimmer-1.5-Uncensored-GGUF es la conversion a formato GGUF del modelo SuperMuse-Glimmer-1.5-Uncensored, publicado por el usuario Jiunsong en Hugging Face y cuantizado por mradermacher. El modelo base es un modelo multimodal de arquitectura muse-glimmer, con pesos completos de 27.854.794.240 parametros (aproximadamente 27,9 mil millones), afinado mediante SFT y aprendizaje por refuerzo, y con una variante "uncensored" que relaja los filtros de contenido del modelo original. Esta version GGUF facilita su ejecucion en entornos locales con llama.cpp, Ollama o interfaces compatibles con GGUF, cosa que no ocurre con los pesos originales en formato transformers.

El modelo esta orientado a conversacion en ingles, con soporte multimodal (se distribuyen ficheros mmproj para el proyector visual), y ha sido entrenado o evaluado con conjuntos de datos como GSM8K, MBPP y BigBench, lo que sugiere interes en razonamiento matematico, generacion de codigo y tareas de evaluacion general. La licencia Apache 2.0 permite uso comercial, aunque su etiqueta "uncensored" introduce cautelas eticas y de cumplimiento que deben valorarse antes de desplegarlo en produccion.

Con cerca de 4.900 descargas y actualizaciones recientes (diciembre de 2026), la ficha es relevante para desarrolladores que quieran probar un modelo de ~28B en hardware de consumo o servidores modestos mediante cuantizacion, con opciones desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse-glimmer (multimodal; detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (base original en formato transformers/HF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta "muse-glimmer" y la naturaleza multimodal del modelo. El pipeline declarado en el Hub es de aprendizaje por refuerzo (reinforcement-learning), y las etiquetas indican que el modelo base paso por SFT (supervised fine-tuning) y RL, ademas de ser un modelo fusionado (merged). Se desconoce si emplea un transformer estandar, una arquitectura hibrida o un diseno con atencion lineal, asi como el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas como RLHF o DPO mas alla de la etiqueta generica de reinforcement learning.

Los datasets referenciados en los metadatos son openai/gsm8k (razonamiento matematico), google-research-datasets/mbpp (programacion en Python) y tasksource/bigbench (evaluacion general de habilidades). Estos datos aparecen como datasets de entrenamiento o evaluacion, pero la model card no explicita su rol. La variante "uncensored" implica un proceso de afinado cuyo objetivo es reducir los rechazos del modelo en temas sensibles; no se documentan los metodos concretos empleados.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno (etiqueta "conversational").
- Capacidades multimodales: se proporcionan ficheros mmproj (Q8_0 y f16) para el proyector visual, lo que habilita entrada de imagenes en entornos que soporten este formato con llama.cpp.
- Razonamiento matematico y resolucion de problemas, inferido de la inclusion de GSM8K en los metadatos.
- Generacion de codigo Python, inferida de la inclusion de MBPP.
- Evaluacion general de habilidades cognitivas y linguisticas, inferida de BigBench.
- Ajuste por SFT y aprendizaje por refuerzo, lo que sugiere alineacion conversacional.
- Variante "uncensored": menor tendencia a rechazar peticiones, orientada a usos sin filtros de contenido.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- **Asistente conversacional local en ingles**: el modelo puede ejecutarse con llama.cpp u Ollama usando cuantizaciones Q4_K_M (17 GB) o Q5_K_M (19,9 GB) en una estacion de trabajo con GPU de 24 GB, ofreciendo una alternativa privada y sin dependencia de la nube para dialogo en ingles.
- **Generacion de codigo Python asistida**: la referencia a MBPP sugiere capacidad para resolver problemas de programacion. Puede integrarse en un asistente de codigo local para completar funciones o explicar fragmentos, con la cautela de que no se documenta soporte de tool calling.
- **Tutoria matematica y resolucion de problemas**: la inclusion de GSM8K indica entrenamiento o evaluacion en problemas aritmeticos de varios pasos. Un uso realista es un tutor que resuelva y explique problemas de matematica de nivel escolar en ingles.
- **Analisis de imagenes en local**: gracias a los ficheros mmproj, el modelo puede procesar imagenes acompanadas de texto (por ejemplo, describir diagramas o capturas) en entornos de escritorio con llama.cpp y el adaptador multimodal, sin enviar datos a servidores externos.
- **Investigacion sobre alineacion y censura**: al ser una variante "uncensored" con licencia Apache 2.0 y pesos abiertos, sirve como objeto de estudio para comparar el comportamiento del modelo base frente al afinado sin filtros en tareas sensibles.
- **Prototipado de aplicaciones conversacionales sin coste de API**: con 4.916 descargas y formato GGUF, es util para que desarrolladores prueben interfaces de chat o pipelines de RAG en ingles antes de pasar a modelos en produccion.
- **Evaluacion comparativa de cuantizaciones**: el repositorio ofrece doce variantes de cuantizacion con tamanos desde 10,8 GB hasta 29,7 GB, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo de ~27,9B.
- **Generacion de contenido creativo sin restricciones**: la naturaleza "uncensored" lo hace adecuado para escritura creativa o guiones donde los modelos estandar rechazan ciertos temas, siempre que se cumplan las politicas legales y eticas del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los metadatos mencionan los datasets gsm8k, mbpp y bigbench, pero no se incluyen puntuaciones numericas.

## Requisitos de hardware

- **VRAM estimada para inferencia (solo pesos, sin contar contexto ni KV cache)**:
  - Q2_K (10,8 GB): aproximadamente 11-12 GB de VRAM.
  - Q3_K_M (13,8 GB): aproximadamente 14-15 GB.
  - Q4_K_M (17,0 GB) y Q4_K_S (16,2 GB): aproximadamente 17-18 GB.
  - Q5_K_M (19,9 GB): aproximadamente 20-21 GB.
  - Q6_K (23,0 GB): aproximadamente 23-24 GB.
  - Q8_0 (29,7 GB): aproximadamente 30-31 GB.
  - El proyector multimodal anade 2,2 GB (mmproj-Q8_0) o 3,9 GB (mmproj-f16) si se usa vision.
- **GPU recomendadas**: para Q8_0 y Q6_K, una NVIDIA A100 40GB o H100 80GB permite margen amplio; para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) resulta suficiente con contexto moderado; para Q3_K_M o Q2_K, GPUs de 16 GB como RTX 4080 o RTX 4060 Ti funcionan con contexto reducido.
- **Cabe en GPU de consumo**: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) con cuantizaciones Q4_K_M o inferiores. En tarjetas de 16 GB solo caben Q2_K o Q3_K_S con contexto limitado.
- **Opciones de despliegue**: llama.cpp (nativo para GGUF), Ollama (importando el GGUF), LM Studio, text-generation-webui. vLLM y TGI no soportan GGUF de forma directa; habria que usar los pesos originales en formato transformers, lo que requiria mucha mas VRAM (mas de 55 GB en fp16).
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SuperMuse-Glimmer-1.5-Uncensored-GGUF (este) | ~27,9B | no disponible | Apache 2.0 | GGUF + mmproj | Multimodal, SFT+RL, variante uncensored |
| SuperMuse-Glimmer-1.5-Uncensored (base) | ~27,9B | no disponible | Apache 2.0 | transformers/HF | Mismo modelo en precision original |
| SuperMuse-Glimmer-1.5-Uncensored-i1-GGUF | ~27,9B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas/imatrix de mradermacher |
| Modelos comparables de ~27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan analisis de sesgos; al ser un modelo afinado en ingles y sin documentacion de composicion del dataset, se desconocen sesgos de genero, raza o idioma.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion. Como todo modelo generativo de este tamano, puede producir afirmaciones incorrectas con apariencia de certeza, especialmente fuera de los dominios vistos en GSM8K, MBPP o BigBench.
- **Limitaciones de idioma**: solo se declara soporte de ingles ("en"). El rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- **Variante "uncensored"**: el afinado para reducir rechazos implica que el modelo puede generar contenido sensible, ofensivo o inapropiado. Su uso en produccion exige filtros adicionales y revision de cumplimiento normativo (por ejemplo, regulacion de contenido en la UE).
- **Contexto desconocido**: no se especifica la longitud de contexto. Con cuantizaciones grandes y contexto largo, el consumo de KV cache puede superar las estimaciones de VRAM, especialmente en GPU de 24 GB.
- **Licencia Apache 2.0**: permite uso comercial y modificaciones, pero no exime del cumplimiento de leyes aplicables al contenido generado y de las condiciones de los datasets de entrenamiento (GSM8K, MBPP, BigBench pueden tener sus propias licencias).
- **Formatos GGUF y multimodal**: el soporte de vision con mmproj depende de la version de llama.cpp o del cliente utilizado; no todas las interfaces interpretan correctamente los ficheros mmproj.
- **Documentacion escasa**: la model card no incluye arquitectura detallada, datos de entrenamiento ni benchmarks, por lo que cualquier decision de produccion deberia ir precedida de evaluaciones propias.

## Enlaces

- Hugging Face (mradermacher/SuperMuse-Glimmer-1.5-Uncensored-GGUF): https://huggingface.co/mradermacher/SuperMuse-Glimmer-1.5-Uncensored-GGUF
- Modelo base (Jiunsong/SuperMuse-Glimmer-1.5-Uncensored): https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored
- Cuantizaciones imatrix (mradermacher/SuperMuse-Glimmer-1.5-Uncensored-i1-GGUF): https://huggingface.co/mradermacher/SuperMuse-Glimmer-1.5-Uncensored-i1-GGUF
- Pagina de vista general de cuantizaciones (hf.tst.eu): https://hf.tst.eu/model#SuperMuse-Glimmer-1.5-Uncensored-GGUF
- README de referencia sobre GGUF (TheBloke/KafkaLM-70B-German-V0.1-GGUF): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Sitio de nethype GmbH: https://www.nethype.de/
