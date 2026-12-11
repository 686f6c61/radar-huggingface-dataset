# FQsa/Veyrix-1.1-9B

## Resumen

Veyrix 1.1 (9B) es un modelo de decisión de la familia "System One" construido por el autor FQsa sobre la base de Qwen/Qwen3.5-9B-Base, con un ajuste fino que conserva los pesos en BF16 sin pérdida de calidad respecto al modelo original. Su particularidad es que no genera texto: en un único pase hacia delante produce una distribución de probabilidades calibrada sobre primitivas de decisión tipadas (`choice`, `noul`, `score`), de modo que el número de tokens de salida es cero y resulta imposible que rompa el formato JSON o alucine texto.

El modelo está orientado a tareas de enrutamiento, clasificación, llamada a herramientas (tool calling) en árabe y en inglés, y gobernanza metacognitiva del razonamiento. Su autor destaca una calibración muy ajustada (ECE de 0,0078 sobre las decisiones `noul` de Jev-v3 y de 0,0133 sobre el conjunto completo de Jev-v3 test, con 10.918 decisiones), lo que lo hace útil como componente de decisión dentro de pipelines más grandes en lugar de como generador conversacional.

Se distribuye con licencia no especificada en la información disponible, con 8.953.803.264 parámetros reales según safetensors y un repositorio de 17,9 GB. Incluye además una implementación de referencia del motor MIND-GOVERNOR, que lo emplea como "gobernador" instantáneo sobre modelos de razonamiento (System 2) para recortar pasos erróneos y ahorrar tokens de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B-Base), ajuste fino para decisión con pase único |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de la model card trunca a 4096 tokens |
| Tipos de cuantizacion | No disponible (los pesos publicados están en BF16) |
| Idiomas soportados | Árabe (incluido dialecto saudí) e inglés |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base y se ha fusionado de forma "lossless" en BF16, es decir, sin degradación de precisión respecto a los pesos de origen. La innovación principal no está en la arquitectura del transformer subyacente, sino en la interfaz de decisión: el modelo recibe un estado estructurado, una pregunta y una lista de opciones etiquetadas, y en un único pase hacia delante con `logits_to_keep=1` calcula la distribución de probabilidad sobre los tokens correspondientes a las etiquetas de opción. Aplica temperaturas específicas por tipo de decisión (`choice`: 0,8267; `noul`: 1,2114; `score`: 1,0) para calibrar la salida.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona que el flujo de trabajo se construyó y probó sobre NVIDIA A100, y que el modelo es compatible con despliegue en vLLM. El repositorio incluye el directorio `mind_governor/` con la aplicación de referencia del motor MIND-GOVERNOR, que conecta Veyrix 1.1 como gobernador System 1 sobre modelos de razonamiento System 2.

## Capacidades

- Decisión estructurada con probabilidades calibradas sobre opciones tipadas (`choice`, `noul`, `score`) en un solo pase y con cero tokens de salida.
- Llamada a herramientas (tool calling) en árabe e inglés, con resultados destacados en benchmarks de function calling árabe.
- Clasificación y enrutamiento de estados estructurados.
- Gobernanza metacognitiva del razonamiento: commit and exit, poda quirúrgica de contexto, verificación con herramientas y abstención o aclaración.
- Soporte de dialecto saudí, además del árabe estándar.
- No genera texto libre: su salida es una distribución de probabilidad, no una respuesta en lenguaje natural.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo evalúa el estado de la conversación y las opciones de departamento disponibles y devuelve la probabilidad calibrada de cada una, lo que permite derivar la consulta al equipo correcto sin generar texto y sin riesgo de formato inválido.
- Llamada a herramientas en árabe: gracias a sus resultados en Najd arabic-function-calling (93,81%), puede decidir qué función invocar y con qué argumentos dentro de un agente conversacional en árabe o dialecto saudí.
- Gobernador de razonamiento sobre modelos System 2: integrado mediante MIND-GOVERNOR, decide si el modelo de razonamiento debe comprometerse y salir (COMMIT_AND_EXIT), podar pasos erróneos (SURGICAL_PRUNE_BACKTRACK), verificar con una herramienta (VERIFY_WITH_TOOL) o abstenerse (ABSTAIN_OR_CLARIFY), con un ahorro declarado superior al 60% de tokens de pensamiento.
- Clasificación de tickets y diagnóstico de incidencias: con benchmarks como Najd aratrust-diagnostic (78,00%) o Najd absher-diagnostic (55,53%), puede etiquetar casos en flujos de soporte administrativo o bancario.
- Moderación y control de calidad de pipelines: al devolver una probabilidad calibrada por opción, permite fijar umbrales de confianza y derivar a revisión humana los casos con baja certeza, sin necesidad de parsear texto generado.
- Enrutamiento de intenciones en asistentes de voz o chat: el pase único y la ausencia de tokens de salida reducen la latencia frente a un modelo generativo que deba producir y parsear una respuesta estructurada.
- Evaluación de decisiones en investigación: sirve como componente de referencia para estudiar calibración y comportamiento de modelos de decisión en árabe e inglés, dado el detalle de métricas ECE y Brier publicadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjuntos completos, 50.299 decisiones en total):

| Benchmark | Decisiones (n) | Accuracy | Brier | ECE | Decision Score v2.1 |
|---|---|---|---|---|---|
| Najd controlled-reserved_evaluation | 1.200 | 100,00% | 0,0015 | 0,0151 | 99,93 |
| Najd arabic-function-calling | 113 | 93,81% | 0,0979 | 0,0579 | 92,01 |
| Jev-v3 test (noul: 94,33%, ECE: 0,0078) | 10.918 | 87,12% | 0,1787 | 0,0133 | 84,63 |
| Jev-v3 ood | 12.986 | 85,82% | 0,2163 | 0,0237 | 82,10 |
| Najd paired-tool-use | 150 | 85,33% | 0,2754 | 0,0827 | 78,90 |
| Najd aratrust-diagnostic | 150 | 78,00% | 0,2937 | 0,0587 | 74,31 |
| Arabic Decision Benchmark (noul: 73,12%) | 5.635 | 67,40% | 0,4358 | 0,0791 | 61,91 |
| Tasksource Jev Test | 12.837 | 67,38% | 0,4450 | 0,0893 | 61,44 |
| Najd massive | 576 | 65,80% | 0,4730 | 0,0778 | 59,25 |
| nvidia/When2Call (combined; simetría: 82,01%) | 3.952 | 64,50% | 0,4824 | 0,0706 | 58,13 |
| Najd arbanking77 | 930 | 62,04% | 0,5084 | 0,0761 | 55,60 |
| Najd absher-diagnostic (saudí) | 380 | 55,53% | 0,5666 | 0,1078 | 49,43 |

No se han publicado en la información disponible comparaciones numéricas directas con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: en BF16, los 8.953.803.264 parámetros ocupan aproximadamente 17,9 GB de pesos, por lo que la inferencia requiere al menos unos 20-22 GB de VRAM sumando activaciones y caché.
- GPU recomendadas: NVIDIA A100 (entorno de desarrollo y prueba declarado por el autor). Cualquier GPU con 24 GB o más de VRAM puede alojar el modelo en BF16.
- GPU de consumo: cabe en una RTX 3090 o RTX 4090 (24 GB) en BF16, aunque con margen ajustado; no se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) en la información disponible.
- Despliegue: compatible con transformers (ejemplo de la model card con `trust_remote_code=True`) y con vLLM, según declara el autor.
- Latencia y throughput: no disponibles de forma numérica; al tratarse de un pase único con cero tokens de salida, la latencia equivale a la de un prefill sin decodificación autoregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veyrix 1.1 (9B) | 8,95 B | No disponible (ejemplo truncado a 4096) | Decisión calibrada, pase único, cero tokens de salida | No disponible | Hugging Face (FQsa/Veyrix-1.1-9B) |
| Qwen3.5-9B-Base | 9 B (aprox.) | No disponible | Generación de texto base | No disponible | Hugging Face (Qwen/Qwen3.5-9B-Base) |
| Modelos de decisión tipo classifier heads | Variable | No aplica | Clasificación supervisada clásica | Variable | Variable |

No se dispone en la información proporcionada de comparaciones directas con otros modelos de decisión calibrada de la misma categoría; los benchmarks publicados son específicos del autor (Jev-v3, Najd) y no permiten una comparación cruzada fiable.

## Limitaciones y advertencias

- El modelo no genera texto libre; no es adecuado como chatbot ni como generador de respuestas en lenguaje natural.
- Solo cubre árabe (incluido dialecto saudí) e inglés; no se documenta soporte de otras lenguas.
- La calibración publicada procede de benchmarks propios del autor (Jev-v3, Najd), lo que limita la generalización de las métricas a dominios externos.
- El rendimiento cae de forma notable en algunos conjuntos (Najd absher-diagnostic, 55,53%; Najd arbanking77, 62,04%), lo que sugiere sensibilidad al dominio y al dialecto.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- El ejemplo de la model card apunta a un identificador de modelo distinto (`FQsa/qwen35-9b-decision-arabic-merged-private`) del ID público del repositorio; conviene verificar la coherencia antes de desplegar.
- El uso de `trust_remote_code=True` implica ejecutar código del repositorio, con el riesgo de seguridad asociado.
- No se documentan sesgos conocidos, pero al estar entrenado sobre todo en árabe e inglés, puede heredar sesgos de esos corpus.
- El ahorro del 60% de tokens de pensamiento que se atribuye a MIND-GOVERNOR es una cifra declarada por el autor y no se acompaña de una metodología de medición detallada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FQsa/Veyrix-1.1-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Implementación de referencia MIND-GOVERNOR: directorio `mind_governor/` dentro del repositorio del modelo
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
