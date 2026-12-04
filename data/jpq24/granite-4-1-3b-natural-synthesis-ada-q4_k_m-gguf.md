# JPQ24/Granite-4.1-3B-Natural-Synthesis-ADA-Q4_K_M-GGUF

## Resumen

Granite-4.1-3B-Natural-Synthesis-ADA es un ajuste fino (fine-tune) del modelo base ibm-granite/granite-4.1-3b de IBM, publicado por el usuario JPQ24 en Hugging Face. El modelo parte de la arquitectura original de Granite 4.1 (transformer denso de 3.400 millones de parametros) y se entrena sobre un conjunto curado de solo 50 ejemplos conceptuales que combinan el pensamiento sistemico de Donella Meadows (obra *Thinking in Systems*) con un marco experimental denominado ADA 2.0, orientado a geometria de supervivencia y viabilidad de flujos. El resultado se distribuye unicamente como cuantizacion GGUF Q4_K_M generada con imatrix.

El objetivo declarado del autor es comprobar si un SFT conceptual muy pequeno puede orientar el razonamiento sistemico y agentico del modelo sin degradar sus capacidades generales de ciencia, fisica o conocimiento factual. Para ello publica comparativas A/B controladas frente al modelo base vanilla en la misma cuantizacion, con resultados mixtos: mejoras notables en tareas de razonamiento fisico y sistemas, pero una caida acusada en IFEval (adherencia a instrucciones de formato).

Es relevante ahora porque ejemplifica una tendencia practica: adaptaciones ligeras y de bajo coste sobre modelos abiertos pequenos, empaquetadas directamente en GGUF para despliegue local en hardware modesto (el autor reporta un footprint de aproximadamente 2,16 GiB y unos 55 tok/s en una GPU T4). No obstante, se trata de un experimento de nicho, no de un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de ibm-granite/granite-4.1-3b) |
| Parametros totales | 3.402.836.480 (3,4 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M con imatrix; embeddings/output atados preservados en Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo publicado: model-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Granite 4.1 3B de IBM: un transformer denso de 3,4 mil millones de parametros con embeddings de entrada y salida atados (tied embeddings). Sobre esa base, el autor aplica un ajuste fino supervisado (SFT) con un dataset propio de 50 ejemplos conceptuales (`dataset_50.jsonl`), estructurados como `query` → `<synthesis>...</synthesis>` → `final_answer`. El contenido mezcla el pensamiento sistemico de Donella Meadows con el marco ADA 2.0, que el autor describe como una geometria de supervivencia y viabilidad de flujos con matematica de nivel de grado y mapeos simbolicos canonicos documentados en `ADA_2.0.md`.

No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO; el autor describe el proceso como un SFT conceptual controlado de 50 ejemplos. La innovacion tecnica destacable es la cuantizacion: se genera un GGUF Q4_K_M mediante `--imatrix`, manteniendo los embeddings/output atados en Q8_0 para preservar calidad en esa parte del modelo. El paquete incluye ademas un `Modelfile` listo para Ollama y la documentacion teorica del marco ADA 2.0.

## Capacidades

- Generacion de texto y razonamiento conceptual orientado a sistemas, con un modo de "sintesis" intermedio delimitado por la etiqueta `<synthesis>` antes de la respuesta final.
- Razonamiento fisico y termodinamico de sistemas abiertos: el autor reporta mejoras en pruebas de viabilidad de flujos y termodinamica frente al modelo base.
- Planificacion agentica: dispatch de herramientas consciente de la viabilidad (evaluar margenes de recursos antes de emitir llamadas JSON) y planificacion de dependencias en forma de DAG.
- Diagnostico de sistemas de ingenieria: tormentas de reintentos en SRE, oscilaciones de autoescalado y patrones de sistemas como *Shifting the Burden* o *Accidental Adversaries*.
- Capacidades heredadas del Granite 4.1 3B de IBM: generacion de texto general, codigo, matematicas y conocimiento cientifico (verificadas parcialmente en los benchmarks del autor).
- Soporte de plantilla de chat de Granite (usada en la evaluacion IFEval).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- No se documenta soporte de vision, audio ni tool calling nativo mas alla del comportamiento agentico observado.

## Casos de uso

- Diagnostico de sistemas de produccion (SRE): el modelo puede analizar patrones de fallo como tormentas de reintentos u oscilaciones de autoescalado aplicando el marco de bucles de retroalimentacion de Meadows; el autor lo valida con un caso de prueba especifico con formato JSON correcto.
- Poda de hipotesis cientificas: en entornos de investigacion, el modelo aplica criterios de parsimonia y poder explicativo para filtrar hipotesis de primer principio, util como asistente de razonamiento en fase temprana.
- Razonamiento en estaciones de campo aisladas (air-gapped): su footprint de aproximadamente 2,16 GiB en Q4_K_M permite ejecutarlo en hardware modesto sin conexion, segun el autor.
- Planificacion de dependencias en pipelines: genera planes en forma de DAG con llamadas JSON limpias, adecuado para orquestacion de tareas en agentes automatizados.
- Dispatch de herramientas con conciencia de recursos: antes de invocar una herramienta, ejecuta una fase de sintesis para evaluar margenes de viabilidad, lo que puede reducir llamadas erroneas en agentes.
- Diagnostico de bucles de retroalimentacion ecologicos o de biorreactores: el autor valida casos de biorreactor y de retroalimentacion ecologica con adherencia de formato correcta.
- Prototipado educativo de pensamiento sistemico: util para experimentar con tecnicas de SFT conceptual de bajo coste sobre modelos abiertos, dado que el dataset y la documentacion ADA 2.0 se publican junto al modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor (Q4_K_M, lm-evaluation-harness + llama-cpp-python CUDA) frente al modelo base en BF16 y frente al base vanilla en la misma cuantizacion Q4_K_M:

| Benchmark | Este modelo (Q4_K_M) | Base BF16 (IBM) | Base vanilla Q4_K_M | Delta controlado |
|---|---|---|---|---|
| tinyWinogrande (5-shot IRT++) | 74,33 % | 55,9 % (0-shot mxfp8) | 75,00 % | -0,66 pts |
| tinyArc (25-shot IRT++) | 71,14 % | 65,02 % (ARC-C completo) | 64,62 % | +6,52 pts |
| tinyHellaswag (10-shot IRT++) | 76,49 % | 76,73 %–79,11 % | 74,22 % | +2,27 pts |
| MMLU College Biology (5-shot, 144) | 72,92 % | 67,02 % (MMLU global) | 70,83 % | +2,08 pts |
| MMLU Conceptual Physics (5-shot, 100) | 73,00 % | 67,02 % (MMLU global) | 73,00 % | 0,00 pts |
| IFEval-100 (Strict Avg) | 75,38 % | 82,30 % (541 prompts) | 84,37 % | -8,99 pts |
| IFEval-100 (4-metric Avg) | 77,45 % | — | 84,52 % | -7,07 pts |

Prueba de termodinamica de sistemas abiertos y viabilidad de flujos (17 items, temp=0,0):

| Metrica | Base vanilla Q4_K_M | Este modelo | Delta |
|---|---|---|---|
| Precision global (17 items) | 70,59 % (12/17) | 82,35 % (14/17) | +11,76 pts |
| Termodinamica de sistemas abiertos (T01–T12) | 58,33 % (7/12) | 75,00 % (9/12) | +16,67 pts |
| Fisica de flujos y viabilidad (T13–T17) | 100,00 % (5/5) | 100,00 % (5/5) | 0,00 pts |

Suite de casos reales retenidos (T4 GPU): 6/6 PASS, 55,4 tok/s de media, con generaciones de entre 154 y 321 tokens.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,16 GiB de footprint en Q4_K_M (dato del autor); el repo ocupa 4,3 GB en total incluyendo dataset y documentacion.
- GPU recomendadas: el autor valida en una NVIDIA T4; cualquier GPU consumer con 4 GB o mas de VRAM deberia poder ejecutarlo en Q4_K_M.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: Ollama (incluye `Modelfile` listo), llama.cpp / llama-cpp-python (usado en las evaluaciones), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Rendimiento: aproximadamente 55,4 tok/s de media en T4 segun el autor; no hay datos de latencia en otros aceleradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Granite-4.1-3B-ADA Q4_K_M) | 3,4 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tune de nicho, 50 ejemplos, orientado a sistemas y viabilidad |
| ibm-granite/granite-4.1-3b (base) | 3,4 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo general de IBM; referencia directa de esta ficha |
| ibm-granite/granite-4.1-3b-GGUF (vanilla Q4_K_M) | 3,4 B | no disponible | Apache 2.0 | GGUF | Usado como control A/B; mejor IFEval, peor razonamiento fisico en las pruebas del autor |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino se basa en solo 50 ejemplos, lo que limita la robustez y generalizacion del comportamiento adquirido; el autor lo describe explicitamente como experimental.
- Caida significativa en IFEval: -8,99 pts en la metrica estricta frente al base vanilla Q4_K_M, probablemente por deriva de formato introducida por el SFT. El autor no analizo el desglose de errores por muestra.
- El marco ADA 2.0 es un constructo experimental del autor, no una teoria consolidada; las respuestas que lo invocan no deben tomarse como conocimiento cientifico establecido.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad especificas; el SFT conceptual puede aumentar la propension a generar razonamientos plausibles pero no verificados.
- Idiomas soportados no documentados; la evaluacion se realizo en ingles.
- Longitud de contexto no documentada en la informacion disponible.
- Solo se distribuye la cuantizacion Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones publicadas, lo que limita el ajuste fino posterior o el despliegue en precision completa.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base de IBM; conviene revisar la licencia de Granite 4.1 para produccion.
- El rendimiento reportado en benchmarks es del propio autor y no ha sido replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JPQ24/Granite-4.1-3B-Natural-Synthesis-ADA-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- GGUF vanilla del base: https://huggingface.co/ibm-granite/granite-4.1-3b-GGUF
- Documentacion ADA 2.0: incluida en el repo como `ADA_2.0.md`
- Dataset de entrenamiento: incluido en el repo como `dataset_50.jsonl`
- Resultados del sondeo de termodinamica: incluidos en el repo como `open_thermo_probe_results.json`
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
