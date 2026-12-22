# mradermacher/Bayaan-4B-GGUF

## Resumen

Bayaan-4B es un modelo de lenguaje bilingue urdu-ingles de 4.022.468.096 parametros, desarrollado por Asadbuilds y distribuido en formato GGUF por mradermacher. Esta construido sobre la arquitectura Qwen3 y entrenado con el dataset GanjinaUrdu, con especial atencion al urdu en escritura nastaliq y a tareas conversacionales. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de este lanzamiento radica en que cubre un nicho poco atendido: el urdu es un idioma con mas de 230 millones de hablantes y muy pocos modelos open source de tamano medio lo soportan con calidad. Al estar disponible en cuantizaciones GGUF desde 1,8 GB (Q2_K) hasta 8,2 GB (f16), puede ejecutarse en GPUs de consumo y en CPU, lo que facilita su despliegue en entornos con recursos limitados.

La ficha se centra en la version cuantizada publicada por mradermacher, que incluye 12 variantes de cuantizacion estatica (Q2_K a f16) y una version con cuantizacion ponderada/imatrix disponible en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base Asadbuilds/Bayaan-4B esta en formato transformers |

## Arquitectura y entrenamiento

El modelo base Asadbuilds/Bayaan-4B emplea una arquitectura transformer derivada de Qwen3, segun las etiquetas del repositorio. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (estandar o linear), ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF, DPO o SFT). El unico dato disponible sobre datos de entrenamiento es el dataset GanjinaUrdu (Asadbuilds/GanjinaUrdu), orientado al urdu.

La version publicada por mradermacher es una cuantizacion estatica del modelo base mediante herramientas de conversion a GGUF. No introduce cambios arquitectonicos; unicamente reduce la precision de los pesos para facilitar la inferencia en hardware limitado. Existe tambien una version con cuantizacion ponderada/imatrix (i1-GGUF) en un repositorio separado, que suele ofrecer mejor calidad por bit en cuantizaciones bajas.

## Capacidades

- Generacion de texto conversacional en urdu y en ingles, con enfasis en la escritura nastaliq.
- Razonamiento y respuesta a instrucciones en ambos idiomas.
- Capacidad de traduccion y cambio de codigo entre urdu e ingles, segun la etiqueta bilingual.
- Generacion de codigo y matematicas: no disponible de forma explicita en la informacion, aunque al derivar de Qwen3 es plausible que conserve parte de estas capacidades.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en urdu: el modelo puede gestionar conversaciones multi-turno en urdu e ingles, lo que lo hace adecuado para servicios de soporte dirigidos a comunidades paquistanies o de la diaspora. La cuantizacion Q4_K_M (2,6 GB) permite desplegarlo en servidores modestos.
- Traduccion urdu-ingles en documentos: util para traducir contenido administrativo, legal o periodistico entre ambos idiomas, aprovechando su entrenamiento bilingue.
- Generacion de contenido en nastaliq: redaccion de articulos, publicaciones o respuestas en escritura nastaliq para medios digitales o redes sociales.
- Asistentes educativos para estudiantes de urdu: explicacion de conceptos y resolucion de dudas en urdu, con la ventaja de que el modelo cabe en una GPU de consumo (por ejemplo, una RTX 3060 con 12 GB usando Q8_0 o f16).
- Prototipado en local con llama.cpp u Ollama: al estar en GGUF, se puede integrar en aplicaciones de escritorio o moviles sin depender de la nube, con cuantizaciones Q4_K_S de 2,5 GB.
- Investigacion en PLN para idiomas de bajos recursos: sirve como base para fine-tuning en urdu o en idiomas relacionados (por ejemplo, hindi o punjabi) gracias a su licencia Apache 2.0 y a su tamano manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con Q2_K (1,8 GB de pesos), 2,6-3,0 GB con Q4_K_M/Q5_K_M, 4,4 GB con Q8_0 y 8,2 GB con f16, mas el overhead de la ventana de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 permiten ejecutar Q8_0 o f16 con contexto amplio. En entornos de servidor, A100 o H100 no son necesarias para este tamano, pero pueden usarse para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas para cuantizaciones Q4; con 8 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en transformers, vLLM o TGI son opciones viables si se dispone de GPU con suficiente memoria.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bayaan-4B (esta ficha) | 4,02B | no disponible | urdu, ingles | Apache 2.0 | GGUF, transformers |
| Qwen3-4B (modelo base de referencia) | aproximadamente 4B | no disponible | multilingue | Apache 2.0 | safetensors, GGUF |
| Gemma 2 2B | 2,6B | 8K | multilingue | Gemma Terms | safetensors, GGUF |
| Llama 3.2 3B | 3,2B | 128K | multilingue | Llama 3.2 Community | safetensors, GGUF |

La comparativa con Qwen3-4B es la mas directa, ya que Bayaan-4B deriva de esa familia; sin embargo, no se dispone de datos de rendimiento comparativo en la informacion proporcionada. Frente a Gemma 2 2B y Llama 3.2 3B, Bayaan-4B ofrece un enfoque especifico en urdu que esos modelos no cubren con la misma profundidad, aunque su contexto y benchmarks no estan documentados aqui.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al entrenarse con un dataset centrado en urdu (GanjinaUrdu), puede presentar sesgos culturales o linguisticos propios de esa fuente.
- Riesgo de alucinacion: no cuantificado; como todo modelo de 4B, es probable que alucine en tareas de conocimiento factual, especialmente fuera de los dominios cubiertos por su entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a urdu e ingles, por lo que el rendimiento en otros idiomas sera previsiblemente bajo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion. La version f16 (8,2 GB) es excesiva para el tamano del modelo y no aporta mejoras practicas frente a Q8_0. No hay informacion sobre el tokenizador, la plantilla de chat ni el soporte de tool calling, por lo que conviene validar estos aspectos antes de integrarlo en pipelines de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Bayaan-4B-GGUF
- Modelo base: https://huggingface.co/Asadbuilds/Bayaan-4B
- Dataset: https://huggingface.co/datasets/Asadbuilds/GanjinaUrdu
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Bayaan-4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Bayaan-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
