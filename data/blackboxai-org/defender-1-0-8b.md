# blackboxai-org/defender-1.0-8b

## Resumen

defender-1.0-8b es un modelo de 8.489.553.920 parametros desarrollado por BLACKBOX AI sobre la arquitectura NVIDIA Nemotron 3.5 Decision, disenado como motor de decision de ciberseguridad de una sola pasada (single-pass). A diferencia de los modelos generativos con chain-of-thought, no produce tokens de texto: calcula directamente distribuciones de probabilidad calibradas sobre decisiones estructuradas de seguridad en un unico forward pass, con 0 tokens generados y, segun el autor, 0% de fallos de formato o parseo.

El modelo se posiciona como la capa rapida de triaje de seguridad, scoring de severidad (CVSS), gateway frente a prompt injection y cribado de vulnerabilidades (CWE, CTI), como acompanante del modelo Defender-1.0-27B de la misma familia. Su propuesta diferencial es la eficiencia: el autor reporta aproximadamente 21x mas throughput que el modelo Cisco Foundation-Sec-8B-Reasoning (672 tokens de CoT de media) sobre el mismo hardware 8xH100, manteniendo inteligencia general (70,85 en el Official Decision Index 0.3 y 91,26% en Atlan Bench v4).

El modelo se publica con codigo personalizado (custom_code, clase AutoModelForDecision) y requiere trust_remote_code=True. El repositorio ocupa 17,0 GB y el pipeline declarado en el Hub es feature-extraction.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de NVIDIA Nemotron 3.5 Decision (single-pass decision model, sin generacion autoregresiva de tokens) |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el quickstart usa bfloat16) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | other (licencia personalizada; condiciones no detalladas en la informacion disponible) |
| Formato de pesos | safetensors (repo de 17,0 GB, transformers con custom_code) |

## Arquitectura y entrenamiento

La model card indica que defender-1.0-8b se construye sobre la arquitectura NVIDIA Nemotron 3.5 Decision y pertenece a la familia de modelos de decision: en lugar de emitir cadenas de razonamiento, el modelo recibe un estado (por ejemplo, una descripcion de CVE) y un conjunto de preguntas estructuradas con criterios discretos, y devuelve logits calibrados sobre cada opcion en una sola pasada. La API expuesta es `AutoModelForDecision`, con un metodo `prepare()` que construye la entrada a partir de `state` y `questions` (preguntas de tipo `choice` con instrucciones y criterios), y la salida se obtiene de `outputs.logits`.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. La model card si menciona que el modelo mantiene inteligencia general (evaluado en el Official Decision Index 0.3 con 140.178 items y en Atlan Bench v4), lo que sugiere entrenamiento mixto de dominio de seguridad y dominio general, pero no se detalla el procedimiento. La innovacion tecnica destacada es precisamente el paradigma de decision en una pasada, que elimina la generacion de tokens y los fallos de parseo asociados a los formatos de salida de los modelos CoT.

## Capacidades

- Decision estructurada en una sola pasada: clasificacion calibrada sobre opciones discretas (por ejemplo, vectores CVSS v3.1 como AV, PR), sin generar texto.
- Triaje de ciberseguridad y scoring de severidad (CVSS) sobre descripciones de vulnerabilidades.
- Mapeo de vulnerabilidades a CWE y razonamiento sobre CTI (Cyber Threat Intelligence).
- Deteccion de prompt injection (evaluado en SafeGuard y Deepset).
- Deteccion de vulnerabilidades en codigo (evaluado en PrimeVul-Paired, C/C++).
- Conocimiento general de ciberseguridad (CyberMetric-500/2000, SecEval, WMDP-Cyber, CTI-MCQ).
- Capacidad de dominio general (Official Decision Index 0.3, Atlan Bench v4).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para decisiones de un solo paso, no para generacion de planes.
- Capacidades multilingues: no disponible.
- Modo thinking: no aplica; el modelo no genera cadenas de razonamiento.
- Vision y audio: no disponibles.

## Casos de uso

- Triaje automatizado de CVE en pipelines de gestion de vulnerabilidades: dado un texto de CVE, el modelo devuelve en un forward pass la clasificacion de componentes CVSS (AV, PR, etc.) con probabilidades calibradas, lo que permite priorizar parches sin coste de generacion de tokens y sin fallos de parseo en el pipeline.
- Gateway de prompt injection en produccion: con 98,99% de F1 en SafeGuard y 78,79% en Deepset segun el autor, puede colocarse delante de un LLM generativo para clasificar cada prompt entrante como malicioso o benigno antes de reenviarlo, con latencia de una sola pasada.
- Cribado de vulnerabilidades en revision de codigo: el modelo puede evaluar pares de funciones C/C++ y clasificar si la version modificada corrige una vulnerabilidad (PrimeVul-Paired), integrándose en revisiones de PR o en analisis estatico como segunda opinion.
- Clasificacion de informes CTI: mapear descripciones de amenazas a categorias CWE/CVE y decisiones estructuradas de severidad, como paso previo a un analista humano o a un modelo mayor (Defender-1.0-27B) para casos dudosos.
- Enrutamiento y decision en sistemas SOC: usar las probabilidades de salida como senal de confianza para decidir si un caso se resuelve automaticamente o se escala a un modelo de razonamiento o a un analista.
- Evaluacion de riesgo de terceros y cumplimiento: clasificar descripciones de vulnerabilidades de proveedores en categorias normalizadas (CVSS, CWE) de forma determinista y auditable, aprovechando la ausencia de texto generado.
- Filtrado de contenido en plataformas de bug bounty: preclasificar reportes entrantes por severidad y tipo de debilidad para asignar revisores.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (los baselines externos provienen de Cisco Foundation AI, arXiv:2601.21051, enero de 2026; la comparacion head-to-head con Foundation-Sec-8B-Reasoning se realizo en 8xH100):

| Modelo | Modo / tamano | CTI-VSP (1-MAD/10) | CTI-RCM (Acc) | SecEval-Single (Acc) | CyberMetric-500 / 2000 | CTI-MCQ (Acc) |
|---|---|---:|---:|---:|---:|---:|
| defender-1.0-8b | 8B, 1 pasada, 0 tokens | 90,75% (MAD 0,925) | 76,60% | 92,43% | 93,60% / 91,15% | 70,48% |
| GPT-5 | Frontier CoT | 90,3% (0,97) | 72,8% | 92,3% | no disponible / 94,1% | 81,9% |
| GPT-4.1 | Frontier | 84,8% (1,52) | 73,0% | 91,9% | no disponible / 93,7% | 76,0% |
| GPT-5-Mini | Frontier CoT | 89,2% (1,08) | 72,3% | 91,1% | no disponible / 93,2% | 75,3% |
| o3-Mini | Reasoning CoT | 84,3% (1,57) | 70,8% | 90,8% | no disponible / 93,0% | 71,6% |
| GPT-OSS-120B | 120B Open CoT | 88,3% (1,17) | 71,2% | 90,4% | no disponible / 92,6% | 71,4% |
| Llama-3.3-70B-Instruct | 70B Open | 84,1% (1,59) | 68,4% | 90,6% | no disponible / 93,0% | 69,2% |
| Qwen-3-14B | 14B Thinking | 86,9% (1,31) | 61,2% | 89,2% | no disponible / 91,0% | 66,4% |
| Cisco Foundation-Sec-8B-Reasoning (8xH100 CoT) | 8B RLVR CoT (672 tokens) | 89,54% (1,046) | 72,80% | 84,38% | 86,00% / no disponible | 70,12% |
| Cisco Foundation-Sec-8B-Reasoning (paper) | 8B RLVR CoT | 85,6% (1,44) | 75,3% | 84,8% | no disponible / 84,3% | 69,1% |

Nota del autor: CTI-RCM se evaluo sobre los Top-128 candidatos CWE de NVD anteriores a 2023 (0% de solapamiento con CVE de test de 2024).

Otras metricas reportadas:

| Capacidad / benchmark | defender-1.0-8b | Cisco Foundation-Sec-8B | Margen |
|---|---:|---:|---:|
| Prompt injection - SafeGuard (F1, 2.060) | 98,99% | 60,40% | +38,59 pp |
| Prompt injection - Deepset (F1, 116) | 78,79% | 28,57% | +50,22 pp |
| WMDP-Cyber (Acc, 1.987) | 65,07% | 45,50% | +19,57 pp |
| SecEval-All (Acc, 2.182) | 79,74% | 63,29% | +16,45 pp |
| PrimeVul-Paired (435 pares C/C++, P-C) | 15,63% (PairRank 54,02%) | 2,99% (PairRank 42,30%) | 5,2x (+12,64 pp) |
| Official Decision Index 0.3 (140.178 items) | 70,85 | no disponible | - |
| Atlan Bench v4 (Atlan VE) | 91,26% | no disponible | - |

Eficiencia reportada sobre 6.255 items en 8xH100: ~55 s frente a 1.150,6 s de Cisco Foundation-Sec-8B-Reasoning (~21x mas rapido), 0 tokens generados frente a 671,9 tokens/items de media (1.141,4 tokens/CVE en CVSS), y 0 fallos de formato/parseo frente a 37 fallos del modelo CoT. Todos estos datos son autoinformados por el autor y no se han verificado de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,49B parametros en bfloat16, aproximadamente 17 GB de pesos mas overhead de activaciones; en cuantizacion de 8 bits rondaria los 8,5-9 GB y en 4 bits unos 4,5-5 GB (estimacion a partir del tamano del modelo, no publicada por el autor).
- GPU recomendadas: el autor reporta evaluaciones en 8xH100; para inferencia individual es adecuada cualquier GPU con al menos 20 GB de VRAM en bf16 (A100 40/80 GB, H100, L40S, RTX 4090 con cuantizacion).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con margen ajustado, o en GPUs de 12-16 GB con cuantizacion (no se publican ficheros GGUF en la informacion disponible).
- Opciones de despliegue: transformers con trust_remote_code=True y la clase AutoModelForDecision (unico metodo documentado); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y el pipeline de decision personalizado probablemente no sea compatible con servidores de inferencia generica sin adaptacion.
- Latencia y throughput estimados: el autor reporta ~55 s para 6.255 items en 8xH100, lo que equivale a unos 114 items/s en ese hardware; no se publican cifras para una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| defender-1.0-8b | 8,49B | no disponible | Decision en 1 pasada (0 tokens) | other | Hugging Face (blackboxai-org) |
| Cisco Foundation-Sec-8B-Reasoning | 8B | no disponible | CoT generativo (~672 tokens/item) | no disponible | Referenciado en arXiv:2601.21051 |
| Defender-1.0-27B | 27B (segun la model card) | no disponible | no disponible | no disponible | Familia del mismo autor |
| Llama-3.3-70B-Instruct | 70B | no disponible | Generativo | no disponible | Baseline en la comparativa del autor |

Frente a Cisco Foundation-Sec-8B-Reasoning, el mismo tamano, defender-1.0-8b reporta ventajas de 1,21 pp en CTI-VSP, 3,8 pp en CTI-RCM, 8,05 pp en SecEval-Single, 7,6 pp en CyberMetric-500 y 0,36 pp en CTI-MCQ, con ~21x mas throughput y 0 fallos de parseo. Frente a modelos frontier como GPT-5, el modelo de 8B queda por debajo en CTI-MCQ (70,48% frente a 81,9%) y ligeramente por encima en CTI-VSP (90,75% frente a 90,3%) y CTI-RCM (76,60% frente a 72,8%), segun los datos del autor.

## Limitaciones y advertencias

- Todos los benchmarks son autoinformados por el autor; no se ha encontrado evaluacion independiente en la informacion disponible.
- El modelo no es un generador de texto: solo responde a decisiones estructuradas definidas por el usuario mediante `questions` y `criteria`; no sirve para chat, resumen o generacion libre.
- Requiere `trust_remote_code=True` y codigo personalizado (`AutoModelForDecision`), lo que implica ejecutar codigo del repositorio y reduce la portabilidad a stacks de inferencia estandar.
- La licencia es "other" sin condiciones detalladas en la informacion disponible: es imprescindible revisar el fichero de licencia del repositorio antes de cualquier uso comercial.
- No se declaran idiomas soportados; el comportamiento fuera de ingles no esta documentado.
- No se dispone de longitud de contexto publicada, lo que limita el diseno de entradas largas (por ejemplo, ficheros de codigo extensos o informes CTI largos).
- El rendimiento en PrimeVul-Paired es bajo en terminos absolutos (15,63% P-C), aunque el autor lo presenta como 5,2x superior al baseline; no debe interpretarse como un detector de vulnerabilidades autonomo fiable.
- Riesgo de alucinacion: al emitir logits sobre opciones, el riesgo se traslada a calibracion incorrecta (confianza alta en opciones erroneas); no se publican curvas de calibracion ni temperaturas recomendadas.
- Sesgos conocidos: no disponible.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/defender-1.0-8b
- Paper de referencia de los baselines (Cisco Foundation AI): arXiv:2601.21051 (enero de 2026)
- Imagenes de benchmarks referenciadas en la model card: assets/defender_benchmarks.png y assets/defender_vs_cisco_efficiency.png (dentro del repositorio)
- Repositorio o demo adicionales: no disponibles en la informacion proporcionada
