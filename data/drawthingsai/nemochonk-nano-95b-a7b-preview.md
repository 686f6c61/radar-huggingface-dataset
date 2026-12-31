# drawthingsai/NemoChonk-Nano-95B-A7B-Preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo imagen-texto a texto publicado por drawthingsai bajo el nombre comercial Mistral 5 Nano Preview, dentro de la familia NemoChonk y resultado del primer preentrenamiento conjunto entre Mistral y NVIDIA a través de la Nemotron Coalition. Emplea una arquitectura de mezcla de expertos (MoE) con 95,2.000 millones de parámetros totales y solo 6.700 millones activos por token, lo que reduce el coste de inferencia manteniendo un rendimiento comparable a modelos frontera de mayor tamaño.

La relevancia del modelo radica en su relación entre capacidades y huella de hardware: cabe en una única GPU H100 o H200 con precisión MXFP4, ofrece una ventana de contexto de 1 millón de tokens y acepta entradas de texto e imagen. La card destaca que está diseñado para cargas de producción de alto volumen como chat, copilotos, generación de código, resumen, traducción en aproximadamente 50 idiomas y flujos agénticos de larga duración.

Además, el modelo permite ajustar el esfuerzo de razonamiento por petición (low, high, max), lo que permite intercambiar latencia por precisión según el caso de uso. El repositorio ocupa 55,2 GB y tiene 2 likes y 0 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) |
| Parámetros totales | 95,2B |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | MXFP4; el autor indica FP8 para H100/H200 |
| Idiomas soportados | ~50 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | no disponible |

Otros datos de la card: tokenizador n4-v6 con un vocabulario aproximado de 262.000 tokens; modalidades de entrada texto e imagen y salida de texto; esfuerzo de razonamiento configurable (bajo, alto por defecto, máximo).

## Arquitectura y entrenamiento

El modelo presenta una arquitectura de mezcla de expertos con 95,2B de parámetros totales y 6,7B activos por token. La card no detalla el número de expertos, la estructura exacta del capa MoE ni el mecanismo de enrutamiento. El tokenizador es n4-v6, con un vocabulario de aproximadamente 262.000 tokens. La precisión declarada es MXFP4 y la card indica que el modelo corre en una H100 o H200 en FP8.

En cuanto al entrenamiento, la única información proporcionada es que se trata del primer modelo preentrenado conjuntamente por Mistral y NVIDIA mediante la Nemotron Coalition. La card no incluye datos sobre volumen de tokens, composición del dataset, fases de RLHF/DPO ni innovaciones técnicas concretas de atención o decodificación especulativa.

## Capacidades

- Generación de texto con razonamiento ajustable en tres niveles (low, high y max) seleccionables por petición.
- Entrada multimodal de texto e imagen con salida de texto.
- Ventana de contexto de 1 millón de tokens para documentos extensos y sesiones agénticas prolongadas.
- Soporte de idiomas de forma multilingüe en aproximadamente 50 idiomas, incluyendo español, inglés, francés, alemán, portugués, italiano, japonés, coreano, ruso, chino, árabe y una larga lista de lenguas adicionales.
- Capacidades orientadas a agentes y razonamiento multi-paso, evaluadas en la card con Terminal-Bench 4.1, SWE-Atlas-QnA-AA y AutomationBench-AA.
- Generación de código y tareas de agente de programación, evaluadas con FrontierCode 2.0.
- Precaución: la card no menciona explícitamente el soporte de tool calling o function calling como función documentada, aunque recomienda definir las herramientas que el modelo puede invocar en flujos agénticos.
- La card menciona que los benchmarks incluyen evaluaciones de seguridad defensiva (CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA), pero no se incluyen los resultados completos en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1 millón de tokens, manteniendo el historial completo de la interacción sin resumir ni truncar. El esfuerzo de razonamiento bajo permite respuestas rápidas en consultas sencillas.
- Generación de código en producción: con 6,7B de parámetros activos y soporte de agente de programación evaluado en Terminal-Bench 4.1 y FrontierCode 2.0, puede integrarse en pipelines de CI/CD para revisión, corrección y generación de parches.
- Copilotos de desarrollo: uso en IDE o asistentes interactivos donde la latencia importa, ajustando el esfuerzo a "low" para autocompletado y a "high" o "max" para tareas de refactorización compleja.
- Análisis de documentos extensos: el contexto de 1 millón de tokens permite procesar contratos, informes técnicos o repositorios de documentación completos, con entrada de imágenes para páginas escaneadas o diagramas.
- Traducción multilingüe: cubre aproximadamente 50 idiomas, incluyendo lenguas de bajos recursos como nepalí, serbio, letón, maltés, tamil, telugu y bengalí, útil para localización de contenido en mercados amplios.
- Flujos agénticos de automatización: en escenarios de ejecución de tareas multi-paso (Terminal-Bench 4.1 y AutomationBench-AA), el modelo puede descomponer el trabajo y llamar a herramientas definidas en el system prompt.
- Investigación y ajuste fino local: al caber en una sola H100 o H200, investigadores pueden desplegar y afinar el modelo sin infraestructura distribuida, con licencia de pesos abiertos.
- Tareas de seguridad defensiva: la card menciona evaluaciones de detección y parcheo de vulnerabilidades (CWE-Bench, CyberGym), por lo que podría aplicarse a triaje de hallazgos de escáneres de seguridad.

## Benchmarks y rendimiento

Los datos provienen del Artificial Analysis Intelligence Index v5.0.2 y de los índices de agentes de codificación y ciberseguridad de la card.

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
|---|---|---|---|---|
| Intelligence Index total (AA v5.0.2) | **35,6** | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | **54,6** | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | **70,2** | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | **25,2** | 15,6 | 15,6 |
| FrontierCode 2.0-AA | **28,2** | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | **32,8** | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | **18,1** | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | **40,0** | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | **33,8** | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | **82,4** | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | **28,7** | 11,1 | 16,3 |

### Coding Agent Index v2.1

| Benchmark | Nano Preview (Max) con Mistral Vibe | GLM-5.3-Flash (Max) 320B/18B con Mistral Vibe |
|---|---|---|
| Coding Agent Index total | 31,1 | **36,8** |
| Terminal-Bench 4.1 | 25,8 | **34,3** |
| SWE-Atlas-QnA-AA | 48,4 | **57,3** |
| FrontierCode 2.0 | **19,2** | 18,8 |

Artificial Analysis no ha publicado puntuaciones del Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next. Las cifras de parámetros son las declaradas por cada fabricante; los 35B de Qwen4 excluyen su embedding n-gram de 20B y una cabeza MTP de 2B, y los 125B de Qwen3.8 excluyen un embedding n-gram de 51B y una cabeza MTP de 4B.

### Cyber Index v1

La card indica que estos resultados son preliminares y define el índice como la media equiponderada de CWE-Bench-AA, DeepsecBench-AA (F2) y CyberGym-E2E-AA. Los valores numéricos no están completos en la información disponible; solo aparece la cabecera comparativa con Nano Preview (95,2B/6,7B), GLM-5.3-Flash (320B/18B) e Inkling 2 Small, sin cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 55,2 GB y la card indica precisión MXFP4 y ejecución en FP8, lo que sirve de orientación para el tamaño de pesos.
- Hardware recomendado: 1x H100 o 1x H200 según la card. El modelo está orientado a caber en una sola GPU.
- GPU de consumo: no hay información sobre si cabe en RTX 4090 u otras GPU de consumo, aunque el tamaño del repositorio (55,2 GB) indica que no cabría en tarjetas de 24 GB sin cuantización adicional no documentada.
- Opciones de despliegue: la etiqueta de la card incluye vLLM. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Resultado destacado | Licencia |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview | 95,2B | 6,7B | 1M tokens | Intelligence Index 35,6 | Mistral 5 Ecosystem Open-Weight License |
| Inkling 2 Small | 594B | 17B | no disponible | Intelligence Index 30,7 | no disponible |
| Qwen4 35B A3B | 35B | 3B | no disponible | Intelligence Index 24,7 | no disponible |
| Qwen3.8-Flash-Next | 125B | 6B | no disponible | Intelligence Index 28,2 | no disponible |
| GLM-5.3-Flash | 320B | 18B | no disponible | Coding Agent Index 36,8 | no disponible |

Nano Preview obtiene el mejor Intelligence Index (35,6) con solo 6,7B activos, por delante de modelos mucho mayores como Inkling 2 Small (594B/17B) y GLM-5.3-Flash (320B/18B), aunque en el Coding Agent Index este último alcanza 36,8 frente a 31,1 en el mismo arnés de Artificial Analysis (Mistral Vibe). Los contextos de los modelos comparados no se detallan en la información disponible.

## Limitaciones y advertencias

- La card declara explícitamente que el modelo no está diseñado para diagnóstico médico, asesoría legal ni decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: en AA-Omniscience v1.1, la precisión es 19,7 y la tasa de no-alucinación 82,4, lo que indica que, aunque el modelo evita respuestas incorrectas disfrazadas de seguras en esta evaluación, su conocimiento factual objetivo es limitado.
- En tareas de conocimiento (HLE-Diamond 24,6, AA-Omniscience Accuracy 19,7) es superado por Inkling 2 Small (28,7 y 33,8), lo que sugiere un techo de conocimiento factual menor en preguntas de alta dificultad.
- En tareas de agente de código, GLM-5.3-Flash lo supera en Terminal-Bench 4.1 (34,3 frente a 25,8) y SWE-Atlas-QnA-AA (57,3 frente a 48,4).
- La licencia es "other" (Mistral 5 Ecosystem Open-Weight License); las condiciones comerciales no se detallan en la información disponible, por lo que debe revisarse el LICENSE.md antes de uso en producción.
- La ventana de 1 millón de tokens, aunque amplia, suele sufrir degradación de atención en el centro del contexto en modelos con arquitecturas similares; no hay datos específicos sobre el rendimiento en contextos largos en la card.
- La cobertura de idiomas declara ~50 lenguas, pero no se realizan evaluaciones por idioma.
- No hay información sobre sesgos, alineación (RLHF/DPO) ni controles de seguridad documentados.
- Es una versión Preview, por lo que no se garantiza soporte ni continuidad de la serie.
- La primera aparición de resultados de Cyber Index está marcada como preliminar y sin cifras completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drawthingsai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio relacionado de Mistral en Hugging Face (mencionado en la card): https://huggingface.co/mistralai
- Licencia: LICENSE.md dentro del repositorio del modelo
- No se han encontrado en la información disponible otros enlaces a papers, blogs, demos o repositorios adicionales.
