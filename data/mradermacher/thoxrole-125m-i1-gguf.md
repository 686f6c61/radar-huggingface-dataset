# mradermacher/ThoxRole-125M-i1-GGUF

## Resumen

ThoxRole-125M-i1-GGUF es la version cuantizada en formato GGUF del modelo ThoxRole-125M, desarrollado por Thox-ai y cuantizado por mradermacher mediante tecnicas de imatrix (importance matrix). Se trata de un modelo de lenguaje de pequeno tamano, con aproximadamente 123,6 millones de parametros, disenado para su despliegue en dispositivos locales y entornos edge (on-device, local-first), segun las etiquetas de la model card.

El modelo base pertenece a la familia ThoxMini/ThoxRole y esta orientado a tareas de rol y conversacion en ingles, con licencia Apache 2.0. Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en hardware muy modesto (incluso CPU), lo que facilita su integracion en aplicaciones locales, asistentes embebidos y pipelines sin dependencia de la nube.

La ficha se centra en la version GGUF publicada por mradermacher, que incluye mas de veinte variantes de cuantizacion (desde IQ1_S hasta Q6_K) con tamanos que oscilan entre 0,1 GB y 0,2 GB por archivo, lo que permite ajustar el equilibrio entre calidad y recursos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, segun la libreria transformers) |
| Parametros totales | 123.587.328 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (formato i1) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Thox-ai/ThoxRole-125M mas alla de que se distribuye mediante la libreria transformers, lo que sugiere una arquitectura transformer estandar. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version aqui descrita es una cuantizacion realizada por mradermacher con cuantizacion de tipo "i1" (imatrix), que emplea una matriz de importancia para mejorar la calidad de las cuantizaciones de baja precision. Se ofrecen tanto cuantizaciones estaticas (en el repositorio hermano ThoxRole-125M-GGUF) como cuantizaciones ponderadas por imatrix en este repositorio. El archivo imatrix.gguf se proporciona para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto en ingles, orientada a tareas de rol y conversacion (segun el nombre ThoxRole y las etiquetas thox, ThoxMini).
- Disenado para despliegue on-device y edge, con requisitos de recursos muy reducidos.
- Compatible con Ollama y con el ecosistema GGUF (llama.cpp y derivados), segun las etiquetas ollama y gguf.
- Soporte de ejecucion local-first y en entornos meshstack/thoxos, segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada al ingles (idioma declarado: en).

## Casos de uso

- Asistentes conversacionales embebidos en aplicaciones de escritorio o moviles: el modelo, con 123,6 M de parametros y cuantizaciones de 0,1 a 0,2 GB, puede ejecutarse en CPU o GPU integrada para mantener conversaciones de rol o chat basico sin conexion a la nube.
- Prototipado rapido de pipelines de generacion de texto en local: gracias a su reducido tamano y a la disponibilidad de multiples cuantizaciones, es adecuado para pruebas de concepto en entornos de desarrollo con recursos limitados.
- Integracion en dispositivos IoT o sistemas embebidos con capacidad de computo restringida: las variantes IQ1/IQ2 permiten cargar el modelo en memoria muy limitada, aunque con menor calidad.
- Educacion y experimentacion con modelos de lenguaje: su tamano reducido facilita el estudio de tecnicas de cuantizacion (imatrix, Q_K, IQ) y la comparacion de calidad entre variantes.
- Generacion de respuestas en aplicaciones de chat local-first: las etiquetas local-first y thoxos indican que el modelo esta pensado para entornos donde la privacidad y la ausencia de dependencia de servicios externos son prioritarias.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye el archivo imatrix.gguf y mas de veinte variantes, lo que permite a investigadores comparar el impacto de distintas cuantizaciones sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,1 GB y 0,2 GB segun la cuantizacion elegida (los archivos GGUF oscilan entre 0,1 GB en IQ1_S/IQ1_M y 0,2 GB en el resto de variantes).
- GPU recomendadas: no se especifican; por el tamano del modelo, es ejecutable en CPU y en GPU de gama baja o integradas.
- Cabe en cualquier GPU consumer, incluidas las mas modestas, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama), y cualquier runtime compatible con GGUF. La model card remite a los README de TheBloke para instrucciones de uso de GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa rigurosa. Como referencia de categoria, el modelo compite con otros modelos de ~125 M de parametros en formato GGUF orientados a edge, pero no se han facilitado datos de alternativas concretas.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Al tratarse de un modelo de 123,6 M de parametros, su capacidad de razonamiento, conocimiento factual y coherencia en tareas complejas es limitada en comparacion con modelos de mayor tamano; el riesgo de alucinacion es elevado.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "mostly desperate".
- No se documentan datos sobre sesgos, composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO), lo que impide evaluar sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Thox-ai/ThoxRole-125M.
- No se especifica la longitud de contexto soportada, lo que supone una incertidumbre importante para casos de uso con conversaciones largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ThoxRole-125M-i1-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxRole-125M
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ThoxRole-125M-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#ThoxRole-125M-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
