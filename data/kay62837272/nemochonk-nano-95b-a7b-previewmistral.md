# Kay62837272/NemoChonk-Nano-95B-A7B-PreviewMistral

## Resumen

Mistral 5 Nano Preview (NemoChonk 95B) es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition, lo que lo convierte en el primer modelo preentrenado conjuntamente por ambas companias. Con 95.200 millones de parametros totales y solo 6.700 millones activos por token, ofrece un equilibrio poco habitual entre capacidad y coste de inferencia: el modelo cabe en una unica GPU H100 o H200 en precision FP8.

El modelo acepta texto e imagen como entrada y genera texto, con una ventana de contexto de 1 millon de tokens y un tokenizador n4-v6 de aproximadamente 262.000 entradas de vocabulario. Incorpora un mecanismo de esfuerzo de razonamiento configurable por peticion (low, high, max), lo que permite ajustar latencia frente a precision segun el caso de uso.

Su relevancia actual radica en que combina un rendimiento declarado de nivel frontera en indices de inteligencia, agentes de codigo y ciberseguridad con un despliegue economicamente viable en produccion de alto volumen. El repositorio ocupa 63,3 GB y la model card lo orienta a desarrolladores y empresas que necesitan capacidades de lenguaje y vision en una huella de GPU reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, multimodal texto-imagen |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precision declarada); FP8 para el hardware de referencia |
| Idiomas soportados | Aproximadamente 50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | No disponible (repositorio de 63,3 GB; no se detalla el formato de fichero) |
| Tokenizador | n4-v6, ~262.000 entradas de vocabulario |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware de referencia | 1x H100 o 1x H200 (FP8) |

## Arquitectura y entrenamiento

La informacion disponible confirma una arquitectura de mezcla de expertos con 95,2B de parametros totales y 6,7B activos, junto con un tokenizador propio de ~262k entradas y soporte multimodal de entrada (texto e imagen). El modelo fue preentrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition, siendo el primer lanzamiento fruto de esa colaboracion.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Tampoco se especifica la estrategia de atencion empleada para sostener la ventana de 1M tokens. Estos datos figuran como no disponibles.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo configurable por peticion (low, high, max).
- Comprension de imagenes combinada con texto (image-text-to-text): el modelo recibe imagenes y genera texto.
- Generacion y analisis de codigo, con evaluaciones publicadas en Terminal-Bench, FrontierCode y SWE-Atlas.
- Razonamiento matematico y cientifico de multiples pasos, evaluado en CritPt v2 Hard y Terminal-Bench-Science.
- Flujos agenticos y razonamiento multi-paso: la model card recomienda descomponer tareas en pasos explicitos y definir las herramientas que el modelo puede invocar.
- Capacidades multilingues en aproximadamente 50 idiomas, incluyendo espanol, catalan no listado pero si ga, y un conjunto amplio de lenguas indoeuropeas, asiaticas, semiticas y dravidicas.
- Contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades defensivas de ciberseguridad segun el Cyber Index: deteccion y parcheo de debilidades (CWE-Bench-AA), triaje de hallazgos de escaneres (DeepsecBench-AA) y reproduccion y parcheo de bugs de seguridad de memoria (CyberGym-E2E-AA).
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible, aunque la guia de prompting para flujos agenticos sugiere invocacion de herramientas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de interacciones y documentacion asociada sin truncamiento, con esfuerzo de razonamiento bajo para llamadas sensibles a la latencia.
- Generacion de codigo en produccion: su rendimiento en Terminal-Bench 4.1 (32,8) y FrontierCode 2.0-AA (28,2) lo hace adecuado para asistentes de programacion y pipelines de revision de codigo; el coste de 6,7B parametros activos permite alto volumen.
- Agentes de codigo de multiples pasos: el modelo esta evaluado en arneses de agentes de codigo (Mistral Vibe) con SWE-Atlas-QnA-AA de 48,4, por lo que puede integrarse en flujos de resolucion de incidencias sobre repositorios.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar informes, contratos o expedientes completos en una sola pasada, con capacidad de entrada de imagenes para documentos escaneados.
- Traduccion y localizacion multilingue: con aproximadamente 50 idiomas soportados y esfuerzo de razonamiento configurable, es util para traduccion de contenido tecnico y localizacion de productos.
- Copilotos con entrada visual: al aceptar imagenes como entrada, puede asistir en tareas como interpretacion de capturas de pantalla, diagramas o documentacion tecnica ilustrada.
- Triaje de seguridad defensiva: sus resultados en evaluaciones de ciberseguridad permiten usarlo como apoyo en revision de codigo fuente para deteccion y parcheo de vulnerabilidades, siempre con revision humana.
- Investigacion y ajuste fino local: al caber en una H100/H200 y publicarse bajo licencia de pesos abiertos, es viable para experimentacion academica y fine-tuning en un solo nodo.

## Benchmarks y rendimiento

### Artificial Analysis Intelligence Index v5.0.2

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B total / 6,7B activos | Inkling 2 Small 594B total / 17B activos | Qwen4 35B A3B (xhigh) 35B total / 3B activos | Qwen3.8-Flash-Next 125B total / 6B activos |
|---|---|---|---|---|
| Intelligence Index total | 35,6 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | 18,1 | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | 40,0 | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | 33,8 | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | 82,4 | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | 28,7 | 11,1 | 16,3 |

Nota de la model card: los recuentos de parametros son los reportados por cada fabricante. Los 35B de Qwen4 35B A3B excluyen 20B de embedding n-gram y 2B de cabeza MTP; los 125B de Qwen3.8-Flash-Next excluyen 51B de embedding n-gram y 4B de cabeza MTP.

### Artificial Analysis Coding Agent Index v2.1

Media ponderada de tres evaluaciones agenticas de codigo ejecutadas en arneses de agente: Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0.

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B / 6,7B (Mistral Vibe) | GLM-5.3-Flash (Max) 320B / 18B (Mistral Vibe) |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

Artificial Analysis no ha publicado aun puntuaciones del Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next. GLM-5.3-Flash se incluye como referencia por ser un modelo abierto considerablemente mayor (320B totales, 18B activos frente a 95,2B y 6,7B de Nano).

### Artificial Analysis Cyber Index v1

Resultados preliminares. Media ponderada de tres evaluaciones de seguridad defensiva partiendo de codigo fuente: CWE-Bench-AA (deteccion y parcheo de debilidades), DeepsecBench-AA (triaje de hallazgos de escaneres, F2) y CyberGym-E2E-AA (deteccion, reproduccion y parcheo de bugs de seguridad de memoria). La informacion disponible de esta tabla esta incompleta: solo se muestran las cabeceras y los nombres de los modelos comparados (Mistral 5 Nano Preview y GLM-5.3-Flash), sin las cifras.

## Requisitos de hardware

- VRAM estimada: la model card indica que el modelo se sirve en una unica GPU H100 o H200 en precision FP8; el repositorio ocupa 63,3 GB, lo que da una referencia practica del espacio de almacenamiento de pesos en MXFP4.
- GPU recomendadas: 1x H100 o 1x H200 (requisito declarado por el autor). No se especifica VRAM exacta ni configuraciones multi-GPU.
- GPU de consumo: no se indica compatibilidad con GPU de consumo (RTX 4090, etc.) en la informacion disponible; el requisito declarado es una GPU de centro de datos.
- Opciones de despliegue: el tag `vLLM` figura en los metadatos del repositorio, por lo que vLLM es el servidor de inferencia referenciado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mistral 5 Nano Preview | 95,2B | 6,7B | 1M tokens | 35,6 | Mistral 5 Ecosystem Open-Weight License | Pesos abiertos en Hugging Face |
| Inkling 2 Small | 594B | 17B | No disponible | 30,7 | No disponible | Referenciado en la model card |
| Qwen4 35B A3B (xhigh) | 35B (excluye 20B embedding n-gram y 2B MTP) | 3B | No disponible | 24,7 | No disponible | Referenciado en la model card |
| Qwen3.8-Flash-Next | 125B (excluye 51B embedding n-gram y 4B MTP) | 6B | No disponible | 28,2 | No disponible | Referenciado en la model card |
| GLM-5.3-Flash (Max) | 320B | 18B | No disponible | No disponible | No disponible | Referenciado en la model card |

Mistral 5 Nano lidera el Intelligence Index entre los modelos comparados con 35,6 puntos, pese a tener menos parametros totales que Inkling 2 Small (594B) y Qwen3.8-Flash-Next (125B) y menos activos que Inkling 2 Small (17B). En el Coding Agent Index, GLM-5.3-Flash supera a Nano (36,8 frente a 31,1) con mas del triple de parametros activos. Las cifras de contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La propia model card declara que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: en AA-Omniscience v1.1 el modelo obtiene 19,7 de precision, el segundo peor de la comparativa, aunque su tasa de no alucinacion es la mas alta (82,4). Es decir, responde con cautela pero con conocimiento factual limitado en ese conjunto.
- El modelo es una version Preview y el autor no garantiza estabilidad de comportamiento ni de la API entre versiones.
- Licencia: Mistral 5 Ecosystem Open-Weight License (campo `license: other`). No se detallan en la informacion disponible las restricciones concretas para uso comercial; debe revisarse el fichero LICENSE.md antes de desplegar en produccion.
- El requisito de hardware declarado (H100 o H200) excluye el despliegue en GPU de consumo sin cuantizacion adicional no documentada.
- No se documentan sesgos conocidos, limitaciones por idioma dentro de los ~50 soportados, ni comportamiento en contextos cercanos al limite de 1M tokens.
- La tabla del Cyber Index esta incompleta en la informacion disponible, por lo que no pueden verificarse los resultados de seguridad defensiva.
- El modelo solo genera texto; no produce imagenes, audio ni otros formatos de salida.

## Enlaces

- Hugging Face: https://huggingface.co/Kay62837272/NemoChonk-Nano-95B-A7B-PreviewMistral
- Organizacion Mistral en Hugging Face (referenciada en la model card): https://huggingface.co/mistralai
- Licencia (referenciada en la model card): LICENSE.md dentro del repositorio
- No se han encontrado en la informacion disponible enlaces a papers, blogs tecnicos, repositorios de codigo ni demos adicionales.
