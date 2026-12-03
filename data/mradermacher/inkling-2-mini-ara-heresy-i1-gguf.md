# mradermacher/Inkling-2-Mini-ARA-heresy-i1-GGUF

## Resumen

Inkling-2-Mini-ARA-heresy-i1-GGUF es una cuantizacion GGUF del modelo MuXodious/Inkling-2-Mini-ARA-heresy, publicada por el usuario mradermacher, especializado en generar versiones cuantizadas de modelos open source. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades multimodales (image-text-to-text), derivado de la familia Inkling-2-Mini y sometido a un proceso de "abliteration" o "decensoring" que elimina total o parcialmente los mecanismos de rechazo y alineacion de seguridad del modelo original. El resultado se comercializa bajo las etiquetas heretic, uncensored, decensored y abliterated.

El modelo cuenta con 26.070.385.152 parametros totales (aproximadamente 26.000 millones) segun los pesos en safetensors, y esta disenado para tareas conversacionales y de vision-lenguaje. La cuantizacion i1 emplea tecnicas de imatrix (importance matrix) para preservar la calidad en tasas de compresion agresivas, ofreciendo un rango de cuantizaciones que va desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB).

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales en un mismo artefacto: arquitectura MoE de gran tamano, capacidad multimodal y eliminacion de salvaguardas. Esto lo hace interesante para investigacion sobre alineacion y seguridad, pero tambien plantea riesgos importantes para despliegues en produccion. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |
| Tamano del repositorio | 311,6 GB |
| Modelo base | MuXodious/Inkling-2-Mini-ARA-heresy |
| Cuantizador | mradermacher |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con soporte multimodal (procesamiento conjunto de imagen y texto), segun indican las etiquetas `moe` e `image-text-to-text` del repositorio. No se dispone de informacion detallada sobre el numero de expertos, la estrategia de enrutamiento, la dimension oculta ni el numero de capas. Tampoco se documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion en el modelo original.

La innovacion principal de esta publicacion no reside en la arquitectura, sino en el proceso de cuantizacion y en la modificacion del comportamiento del modelo. La cuantizacion i1 utiliza una importance matrix (imatrix) generada especificamente para este modelo, lo que permite mantener una perplejidad mas baja en cuantizaciones de baja tasa de bits (IQ2, IQ3) en comparacion con las cuantizaciones estaticas equivalentes. El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) que suprime los comportamientos de negativa aprendidos durante el alineamiento. No se documenta el metodo exacto ni el grado de supresion alcanzado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de imagenes y texto combinados (image-text-to-text), lo que permite describir imagenes, responder preguntas sobre contenido visual y extraer informacion de capturas o documentos escaneados.
- Razonamiento de tipo MoE con activacion dispersa de expertos, lo que en teoria reduce el coste computacional por token frente a un modelo denso del mismo tamano.
- Comportamiento "descencerado": el proceso de abliteration elimina o reduce los rechazos ante peticiones que el modelo original denegaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como el proceso de abliteration afecta a la distribucion de respuestas y a la calibracion de rechazos, comparando el modelo base con la version modificada en experimentos controlados.
- Analisis de documentos con imagenes en ingles: al ser image-text-to-text, puede procesar facturas, formularios o capturas de pantalla y extraer texto estructurado, siempre que el despliegue se haga en un entorno aislado y con revision humana.
- Generacion de contenido creativo sin filtros: escritura de ficcion, dialogos o guiones donde el modelo original aplicaria restricciones de contenido; util en entornos editoriales con politicas de moderacion propias.
- Prototipado rapido en local con llama.cpp u Ollama: las cuantizaciones IQ2 e IQ3 (entre 9,7 y 13,0 GB) permiten ejecutar el modelo en GPUs de consumo con 12-16 GB de VRAM, lo que facilita pruebas de concepto sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 variantes i1, lo que permite medir el impacto de la tasa de bits en la perplejidad y en la calidad de las respuestas para un mismo modelo, util para decidir el compromiso optimo en produccion.
- Red teaming y pruebas de robustez: al carecer de salvaguardas, sirve como sujeto de prueba para sistemas de moderacion, clasificadores de toxicidad y pipelines de filtrado que necesitan un modelo generador de contenido adversario.
- Traduccion y resumen de material visual en ingles: descripcion de graficos, diagramas tecnicos o imagenes medicas (con las cautelas propias de un modelo no validado clinicamente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9 y 10 GB para i1-IQ2_XXS (9,7 GB) e i1-IQ2_XS (10,2 GB); entre 12 y 14 GB para i1-IQ3_S (12,7 GB) e i1-IQ3_M (13,0 GB); entre 14 y 15 GB para i1-IQ4_XS (14,5 GB); entre 16 y 18 GB para i1-Q4_K_S (16,2 GB) e i1-Q4_K_M (17,6 GB); entre 19 y 24 GB para i1-Q5_K_M (20,0 GB) e i1-Q6_K (23,6 GB).
- GPU recomendadas: para las cuantizaciones IQ2 e IQ3, una RTX 4090 (24 GB) o RTX 4080 (16 GB) es suficiente; para Q4_K_M y superiores, se recomienda RTX 4090, A6000 (48 GB) o A100 (40/80 GB) si se busca contexto largo o lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas para las cuantizaciones IQ2/IQ3, y en tarjetas de 16-24 GB para Q4 y Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion CUDA. No se documenta soporte en vLLM ni TGI para el formato GGUF de este repositorio.
- Latencia y throughput estimados: no disponibles. Al ser un MoE, el throughput dependera del numero de parametros activos por token, dato no publicado.
- Nota: el modelo es multimodal; los ficheros mmproj necesarios para procesar imagenes se encuentran en el repositorio estatico enlazado (mradermacher/Inkling-2-Mini-ARA-heresy-GGUF), no en este repositorio i1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-ARA-heresy-i1 (este) | 26,07 B (MoE) | no disponible | texto + imagen | Apache 2.0 | Version abliterated, solo ingles, cuantizaciones i1 |
| Inkling-2-Mini-ARA-heresy (base) | 26,07 B (MoE) | no disponible | texto + imagen | Apache 2.0 | Modelo original sin cuantizar; mantiene alineamiento |
| Inkling-2-Mini-ARA-heresy-GGUF (estatico) | 26,07 B (MoE) | no disponible | texto + imagen | Apache 2.0 | Cuantizaciones estaticas del mismo autor, incluye mmproj |
| Alternativas MoE multimodales de ~25 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El proceso de abliteration suprime los rechazos de seguridad, pero no garantiza la ausencia total de respuestas daninas ni elimina los sesgos presentes en los datos de entrenamiento originales. La supresion puede ser parcial y dependiente del prompt.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de calibracion para este modelo.
- Idiomas: solo se declara ingles. El uso en castellano no esta soportado oficialmente y previsiblemente degradara la calidad.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas ni en documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base incorpora modificaciones de comportamiento que pueden contravenir las politicas de uso de la plataforma o de los proveedores de inferencia. El despliegue comercial de un modelo sin salvaguardas conlleva riesgos legales y reputacionales bajo el Reglamento de IA de la UE y normativas equivalentes.
- El modelo base no ha sido validado para usos de alto riesgo (medico, legal, financiero). La ausencia de rechazos agrava este riesgo porque el modelo puede responder con aparente seguridad a preguntas fuera de su competencia.
- El repositorio ocupa 311,6 GB; descargar todas las cuantizaciones no es necesario, pero conviene verificar el espacio en disco y la integridad de los ficheros multi-parte.
- No se documenta el numero de parametros activos del MoE, lo que impide estimar con precision el coste real de inferencia por token.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Inkling-2-Mini-ARA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/Inkling-2-Mini-ARA-heresy
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Inkling-2-Mini-ARA-heresy-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-ARA-heresy-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e3944228
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
