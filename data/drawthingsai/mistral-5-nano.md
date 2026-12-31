# drawthingsai/Mistral-5-Nano

## Resumen

Mistral 5 Nano Preview (familia NemoChonk, variante 95B) es un modelo multimodal de tipo mixture-of-experts desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. Con 95,2B de parámetros totales y solo 6,7B activos por token, acepta entradas de texto e imagen y genera texto, con una ventana de contexto de 1M de tokens. Es el primer modelo preentrenado conjuntamente por ambas compañías bajo esa coalición.

Su relevancia radica en la relación entre capacidad y coste de servicio: según la model card, iguala el rendimiento de modelos frontera de código abierto con una huella de hardware de una sola GPU H100 o H200 en FP8. Incorpora un mecanismo de esfuerzo de razonamiento configurable por petición (low, high, max), orientado a cargas de producción de alto volumen como copilotos, generación de código, traducción y flujos agénticos de contexto largo. Es una versión Preview, publicada en un repositorio de terceros (drawthingsai) con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles internos de capas y atención no disponibles |
| Parámetros totales | 95,2B |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | MXFP4 (precisión indicada en la model card); otros formatos no disponibles |
| Idiomas soportados | Aproximadamente 50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como "other") |
| Formato de pesos | No disponible (la model card no detalla safetensors ni GGUF) |

Otros datos de la model card: tokenizador n4-v6 con vocabulario de aproximadamente 262k tokens; modalidades texto e imagen de entrada, texto de salida; esfuerzo de razonamiento low/high/max (por defecto high); hardware requerido 1x H100 o 1x H200 en FP8.

## Arquitectura y entrenamiento

La model card describe un paquete mixture-of-experts con 95,2B de parámetros totales y 6,7B activos, lo que reduce el coste de inferencia por token frente a modelos densos de tamaño comparable. El tokenizador n4-v6 eleva el vocabulario a unos 262k tokens, coherente con la cobertura de ~50 idiomas. La entrada multimodal (texto e imagen) se procesa con salida exclusivamente textual; no se detalla el encoder visual ni el mecanismo de proyección.

No hay información pública en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO u otras fases de alineamiento, ni sobre innovaciones concretas como decodificación especulativa o atención lineal. El modelo se presenta como el primer preentrenamiento conjunto de Mistral AI y NVIDIA dentro de la Nemotron Coalition, pero no se especifican los detalles técnicos de esa colaboración. Sí se documenta un control explícito de "esfuerzo de razonamiento" (low/high/max) seleccionable por petición, que sugiere variantes de cómputo de razonamiento en el propio modelo.

## Capacidades

- Generación de texto en aproximadamente 50 idiomas, con cobertura declarada de lenguas europeas, asiáticas, de Oriente Medio y varias indias (hindi, bengalí, tamil, telugu, canarés, malayalam, marati, guyaratí, urdu, oriya).
- Entrada multimodal: compresión de texto e imagen, con salida en texto.
- Razonamiento multi-paso con esfuerzo configurable por petición: low para baja latencia, high por defecto, max para tareas complejas.
- Agentes y flujos multi-paso sobre ventanas de 1M de tokens, con instrucciones explícitas de descomposición de tareas y definición de herramientas.
- Soporte de uso en vLLM (etiqueta de la ficha y compilación implícita en el nombre del repositorio).
- Uso de few-shot prompting para forzar estructuras de salida.
- Muestreo recomendado por el autor: temperature=1.0, top_p=1.0, min_p=0.005.
- Capacidades de código y agentes de codificación evaluadas en benchmarks de Terminal-Bench, SWE-Atlas y FrontierCode (ver sección de rendimiento).
- No se documentan capacidades de audio, vídeo, tool calling nativo con esquema JSON ni función de "thinking mode" explícita más allá del esfuerzo de razonamiento.

## Casos de uso

- Atención al cliente y copilotos en producción: el modelo gestiona conversaciones multi-turno con ventanas de hasta 1M de tokens, suficiente para arrastrar historial extenso y documentación de producto sin truncar; los 6,7B de parámetros activos mantienen el coste por llamada bajo en volumen alto según el autor.
- Generación de código en pipelines de CI/CD: los resultados de Terminal-Bench 4.1 (25,8 en el harness Mistral Vibe, 32,8 en el índice general de Artificial Analysis) lo sitúan como opción para agentes de reparación de código y automatización de tareas de terminal.
- Revisión de seguridad ofensiva/defensiva asistida: la model card incluye resultados preliminares en Cyber Index (CWE-Bench, DeepsecBench, CyberGym), lo que lo hace candidato para triaje de hallazgos de escáneres y parcheo de debilidades en código fuente.
- Traducción y localización multilingüe: con ~50 idiomas soportados y un vocabulario de 262k tokens, se puede usar en flujos de traducción técnica y de soporte sin depender de modelos específicos por idioma.
- Procesamiento de documentos largos y PDF técnicos: la ventana de 1M tokens permite analizar manuales, normativas o informes completos en una sola pasada; el benchmark GDP.pdf (23,6) avala una competencia razonable aunque no líder en este tipo de tareas.
- Investigación y fine-tuning local: con 6,7B de parámetros activos y soporte en una H100/H200, un grupo de investigación puede ejecutar y ajustar el modelo sin clúster dedicado.
- Agentes autónomos con herramientas: la model card recomienda descomponer tareas en pasos explícitos y definir las herramientas disponibles; el buen resultado en AutomationBench-AA (70,2) respalda uso en automatización de procesos.
- Asistencia visual básica: al aceptar imagen y texto, puede emplearse en descripción de capturas, extracción de información de diagramas o soporte técnico con pantallazos, aunque no hay benchmarks específicos de visión reportados.

## Benchmarks y rendimiento

### Artificial Analysis Intelligence Index v5.0.2

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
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

Nota del autor: los recuentos de parámetros son los reportados por cada fabricante; en Qwen4 35B A3B se excluyen 20B de embedding n-gram y 2B de cabeza MTP, y en Qwen3.8-Flash-Next 51B de embedding y 4B de cabeza MTP.

### Artificial Analysis Coding Agent Index v2.1

Media de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0, ejecutados en harness de agente de código.

| Benchmark | Mistral 5 Nano Preview (Max) Mistral Vibe | GLM-5.3-Flash (Max) Mistral Vibe | Inkling 2 Small | Qwen4 35B A3B | Qwen3.8-Flash-Next |
|---|---|---|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 | – | – | – |
| Terminal-Bench 4.1 | 25,8 | 34,3 | – | – | – |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 | – | – | – |
| FrontierCode 2.0 | 19,2 | 18,8 | – | – | – |

El autor indica que Artificial Analysis no ha publicado puntuaciones del Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next; GLM-5.3-Flash (320B totales, 18B activos) se incluye como referencia de un modelo considerablemente mayor.

### Artificial Analysis Cyber Index v1

Resultados preliminares; media de tres evaluaciones de seguridad defensiva (CWE-Bench-AA, DeepsecBench-AA con F2 y CyberGym-E2E-AA). La información proporcionada corta la tabla en la columna de GLM-5.3-Flash, por lo que no se reproducen cifras numéricas de esta sección.

## Requisitos de hardware

- Hardware de referencia declarado por el autor: 1x H100 o 1x H200 en FP8.
- Precisión de los pesos publicados: MXFP4, con 95,2B de parámetros totales; el peso en memoria a 4 bits rondaría los 48 GB más overhead, aunque el autor recomienda servir en FP8 sobre una GPU de 80 GB o superior.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) según los requisitos declarados; no se documentan variantes GGUF ni cuantizaciones de menor bit para ese escenario.
- Opciones de despliegue: vLLM es la única etiqueta de serving documentada en la ficha; no hay confirmación de soporte en llama.cpp, Ollama, TGI ni otros runtimes.
- Latencia y throughput: no disponibles. La model card solo cualifica el esfuerzo low como "respuestas más rápidas" y max como "razonamiento más exhaustivo", sin cifras de tokens por segundo.
- El control de esfuerzo de razonamiento (low/high/max) permite ajustar cómputo por petición, lo que en la práctica actúa como mecanismo de gestión de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros totales/activos | Contexto | Intelligence Index (AA v5.0.2) | Licencia | Disponibilidad indicada |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview | 95,2B / 6,7B | 1M tokens | 35,6 | Mistral 5 Ecosystem Open-Weight | Repo drawthingsai, 0 descargas |
| Inkling 2 Small | 594B / 17B | No disponible | 30,7 | No disponible | No disponible |
| Qwen4 35B A3B | 35B / 3B (+20B embedding n-gram, 2B MTP) | No disponible | 24,7 | No disponible | No disponible |
| Qwen3.8-Flash-Next | 125B / 6B (+51B embedding n-gram, 4B MTP) | No disponible | 28,2 | No disponible | No disponible |
| GLM-5.3-Flash (Max) | 320B / 18B | No disponible | No disponible (solo Coding Agent Index: 36,8) | No disponible | No disponible |

Mistral 5 Nano lidera en casi todos los subíndices del Intelligence Index salvo GDP.pdf, AA-Omniscience Accuracy y HLE-Diamond, donde Inkling 2 Small obtiene mejores cifras. En Coding Agent Index queda por detrás de GLM-5.3-Flash (31,1 frente a 36,8) pese a ser mucho menor. No se dispone de datos de contexto, licencia ni disponibilidad de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Es una versión Preview: el autor no garantiza estabilidad de pesos, API ni comportamiento entre revisiones.
- El repositorio consultado pertenece a drawthingsai, no a mistralai, y registra 0 descargas y 0 likes; conviene verificar procedencia y checksums antes de un despliegue en producción.
- Licencia "Mistral 5 Ecosystem Open-Weight License": es una licencia propia, no Apache 2.0 ni MIT; las condiciones concretas de uso comercial deben revisarse en LICENSE.md antes de integrar el modelo en productos.
- El autor declara explícitamente que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: la métrica AA-Omniscience Non-hallucination (82,4) es buena, pero AA-Omniscience Accuracy (19,7) es la segunda más baja de la comparativa, lo que sugiere cobertura factual limitada y necesidad de RAG en dominios específicos.
- Cobertura multilingüe declarada de ~50 idiomas, pero no hay benchmarks por idioma; el rendimiento relativo en lenguas minoritarias (ga, mt, or, ne) no está verificado.
- Capacidades de visión sin evaluación cuantitativa reportada en la model card.
- Hardware exigente para un modelo de 6,7B activos: requiere H100/H200, lo que descarta despliegues en infraestructura de consumo.
- El formato de pesos y la compatibilidad con cuantizaciones alternativas no están documentados.
- No se han publicado datos sobre sesgos, toxicidad ni alineamiento en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drawthingsai/Mistral-5-Nano
- Organización Mistral AI en Hugging Face (enlace promocionado en la model card): https://huggingface.co/mistralai
- Licencia: LICENSE.md dentro del repositorio del modelo (referenciado en la model card)
- No se han encontrado en la información proporcionada papers, blogs técnicos, repositorios de código ni demos adicionales.
