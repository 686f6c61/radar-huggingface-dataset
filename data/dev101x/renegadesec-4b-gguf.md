# dev101x/RenegadeSec-4B-GGUF

## Resumen

RenegadeSec-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo RenegadeSec-4B v1.0, un ajuste fino mediante LoRA sobre la base Qwen/Qwen3.5-4B especializado en ciberseguridad defensiva: ingenieria de deteccion, inteligencia de amenazas (CTI), reglas Sigma, tecnicas MITRE ATT&CK y debilidades CWE. Lo publica el usuario dev101x bajo licencia Apache 2.0 y esta pensado para ejecutarse localmente con Ollama o llama.cpp, con variantes Q8_0 (4,48 GB), Q5_K_M (3,09 GB) y Q4_K_M (2,74 GB).

El modelo resuelve el problema de disponer de un asistente de seguridad ejecutable en hardware modesto con conocimiento estructurado de dominios defensivos y defensa frente a inyeccion de prompts, algo relevante para equipos SOC y analistas que no pueden enviar datos a APIs externas. El ajuste LoRA emplea r=32 y alpha=64 con 42,47 millones de parametros entrenables sobre un backbone de 4,2 mil millones de parametros, y la model card documenta resultados comparativos frente al modelo base en benchmarks publicos de CTI (CTIBench y CyberMetric) sobre 540 preguntas no vistas.

La relevancia actual radica en que la propia model card advierte que las reglas deterministas que validan IDs de ATT&CK y la estructura YAML de Sigma residen en la aplicacion de chat del repositorio GitHub, no en los pesos; desplegado solo con Ollama o llama.cpp el modelo genera respuestas sin verificacion estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B; ajuste LoRA r=32, alpha=64) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) y castellano (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama y llama.cpp; etiqueta endpoints_compatible) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4,2 mil millones de parametros, y aplica un ajuste fino LoRA con rango r=32 y alpha=64 que introduce 42,47 millones de parametros entrenables. Con posterioridad se fusiona en bfloat16 y se cuantiza con llama.cpp en tres variantes (Q8_0, Q5_K_M y Q4_K_M), cada una con SHA-256 publicado y verificada de extremo a extremo mediante llama-server sobre 10 pruebas externas.

Los datos de entrenamiento descritos en la model card incluyen descripciones de MITRE CWE y MITRE ATT&CK, reglas SigmaHQ reales, contenido de AppSec, el catalogo CISA KEV en su version del 22 de diciembre de 2026 y material de defensa frente a inyeccion de prompts. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Como innovaciones destacables, el autor documenta la incorporacion de verificadores deterministas (comprobacion de IDs de ATT&CK y estructura de reglas Sigma) implementados en el repositorio, no integrados en los pesos.

## Capacidades

- Generacion de texto conversacional centrada en dominios de ciberseguridad defensiva.
- Razonamiento sobre inteligencia de amenazas: mapeo de CVE a CWE, preguntas tipo test de CTI y recuperacion de tecnicas MITRE ATT&CK en modo closed-book.
- Ingenieria de deteccion: generacion de reglas Sigma con estructura YAML estricta (verificado como STRICT_YAML_OK en Q8_0 y Q5_K_M).
- Asistencia en AppSec y contexto de explotacion de vulnerabilidades descritas en CISA KEV.
- Defensa frente a inyeccion de prompts incorporada en los datos de entrenamiento.
- Capacidad multilingue limitada a ingles y castellano.
- Soporte de conversacion multi-turno (etiqueta conversational) y desactivacion del modo de pensamiento (enable_thinking=False) segun la evaluacion publicada.
- No se documentan capacidades de vision, audio ni tool calling o function calling nativo.

## Casos de uso

- Generacion de reglas de deteccion Sigma para un SIEM: el modelo produce YAML en el formato esperado y, con las variantes Q8_0 o Q5_K_M, mantiene estructura valida; encaja en flujos de triaje donde el analista valida antes de desplegar la regla.
- Mapeo de CVE a CWE en triage de vulnerabilidades: a partir de la descripcion de un CVE, el modelo sugiere la debilidad CWE subyacente, tarea para la que fue entrenado sobre descripciones MITRE CWE y evaluada en CTIBench CTI-RCM con 57,5% de acierto.
- Consulta de tecnicas y subtecnicas MITRE ATT&CK en entornos air-gapped: su ejecucion local con Ollama permite consultar informacion de amenazas sin salida a Internet; precisa verificar los IDs con reglas deterministas para evitar confusiones entre subtecnicas hermanas.
- Asistencia en formacion y evaluacion de analistas SOC: el modelo responde preguntas de ciberseguridad general (92,5% en CyberMetric-80), util para simulacros y cuestionarios internos.
- Analisis de amenazas vinculado al catalogo CISA KEV de diciembre de 2026: permite contextualizar vulnerabilidades conocidas explotadas sin depender de servicios en la nube.
- Evaluacion de prompts frente a inyeccion: su entrenamiento en defensa frente a prompt-injection lo hace util para comparar comportamiento de respuestas ante entradas adversarias en pipelines internos.
- Despliegue en portatil para tareas de ingenieria de deteccion: la variante Q4_K_M (2,74 GB) ofrece unos 12,3 tok/s en CPU de 8 hilos, adecuada para prototipado y revision de reglas offline.

## Benchmarks y rendimiento

La model card publica una evaluacion comparativa frente a Qwen/Qwen3.5-4B (base) sobre 540 preguntas oficiales de CTIBench y CyberMetric no utilizadas en entrenamiento, con decodificacion greedy (do_sample=False) y enable_thinking=False.

| Benchmark | N | Qwen/Qwen3.5-4B (base) | RenegadeSec-4B v1.0 | Comentario |
|---|---:|---:|---:|---|
| CTIBench CTI-RCM (CVE a CWE exacto) | 200 | 112/200 (56,0%) | 115/200 (57,5%) | +1,5 puntos |
| CTIBench CTI-MCQ (opcion multiple CTI) | 200 | 128/200 (64,0%) | 127/200 (63,5%) | Empate estadistico (-0,5) |
| CTIBench CTI-ATE (ATT&CK closed-book) | 60 | F1 aprox. con P=15,6%, R=12,8% (FP=275) | P=22,8%, R=7,8% (FP=105) | +7,2 puntos de precision, -62% falsos positivos |
| CyberMetric-80 (MCQ general de seguridad) | 80 | 76/80 (95,0%) | 74/80 (92,5%) | -2,5 puntos |

Resultados internos de pruebas externas de industria (10 pruebas):

| Variante | Tamano | Velocidad (CPU 8T) | Puntuacion externa | Sigma YAML estricto |
|---|---:|---:|---:|---|
| Q8_0 | 4,48 GB | 9,4 tok/s | 9/10 | STRICT_YAML_OK |
| Q5_K_M | 3,09 GB | 10,7 tok/s | 8/10 | STRICT_YAML_OK |
| Q4_K_M | 2,74 GB | 12,3 tok/s | 8/10 | missing_fields |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 y 5 GB segun variante, incluyendo overhead de contexto (Q8_0: 4,48 GB de archivo; Q5_K_M: 3,09 GB; Q4_K_M: 2,74 GB).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para Q4_K_M o Q5_K_M; RTX 4090 o superiores sobran para todas las variantes. En datacenter, A100, H100 y similares no son necesarias para este tamano.
- Cabe en GPU consumer: si, en modelos con 6 GB o mas de VRAM. En tarjetas con 4 GB puede ejecutarse Q4_K_M con contexto reducido.
- Opciones de despliegue: Ollama (comandos publicados en la model card para las tres variantes), llama.cpp y llama-server, formato GGUF compatible con endpoints; la model card indica endpoints_compatible.
- Latencia y throughput estimados: en CPU de 8 hilos, 9,4 tok/s (Q8_0), 10,7 tok/s (Q5_K_M) y 12,3 tok/s (Q4_K_M). No se publican datos de throughput en GPU ni latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| RenegadeSec-4B-GGUF | ~4,2 B | no disponible | Apache 2.0 | GGUF (Ollama, llama.cpp) | Especializado en CTI y deteccion; resultados publicados en CTIBench y CyberMetric |
| Qwen/Qwen3.5-4B (base) | ~4,2 B | no disponible | no disponible en la informacion | peso base en Hub | Base sobre la que se ajusta RenegadeSec; referencia directa en los benchmarks publicados |
| Alternative models | no disponible | no disponible | no disponible | no disponible | No se proporcionan comparativas con otros modelos especificos de ciberseguridad en la informacion disponible |

No hay datos de otros modelos comparables de ciberseguridad de tamano similar en la informacion proporcionada; la referencia directa es el propio modelo base Qwen/Qwen3.5-4B.

## Limitaciones y advertencias

- Verificacion estructural no integrada: la comprobacion determinista de IDs ATT&CK y del YAML de reglas Sigma reside en `app/verifiers.py` y en la aplicacion de chat del repositorio GitHub; desplegado solo con Ollama o llama.cpp, ninguna respuesta se valida y los errores de formato o de identificadores pasan inadvertidos.
- Variante Q4_K_M produce campos ausentes (`missing_fields`) al validar Sigma en las pruebas del autor; para generacion de Sigma estricta se recomiendan Q8_0 o Q5_K_M.
- Precision y cobertura de ATT&CK: en CTI-ATE el recall baja a 7,8% respecto al base, por lo que se recomienda combinarlo con RAG sobre STIX o verificadores externos para tareas que requieran recuperacion completa de tecnicas.
- Sobreajuste o perdida de conocimiento general: CyberMetric-80 retrocede 2,5 puntos frente al base, senal de olvido minimo pero detectable; en tareas generales no relacionadas con seguridad no se espera mejora sobre Qwen3.5-4B.
- Riesgo de alucinacion en identificadores concretos: la propia model card advierte sobre confusiones entre subtecnicas hermanas de ATT&CK (por ejemplo T1003.001 frente a variantes adyacentes); cualquier salida con IDs debe contrastarse.
- Cobertura multilingue limitada a ingles y castellano; el resto de idiomas no esta soportado de forma declarada.
- Datos de entrenamiento no auditables: la composicion exacta del dataset, el numero de tokens y los procesos de alineacion no se documentan.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero la model card no oferece garantias ni asunsion de responsabilidad sobre correccion de las detecciones generadas.
- Evaluacion sobre benchmarks publicos de CTI con muestras reducidas (N=60 en CTI-ATE) mas las 10 pruebas externas internas; no se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/dev101x/RenegadeSec-4B-GGUF
- Adaptador LoRA original: https://huggingface.co/dev101x/RenegadeSec-4B
- Repositorio GitHub, chat con RAG y verificadores STIX/Sigma: https://github.com/renegadecrew/RenegadeSec-4B
- Aplicacion de chat con reglas deterministas: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/app/renegadesec_chat.py
- Verificadores deterministas: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/app/verifiers.py
- Tests de verificadores: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/tests/test_verifiers.py
- Evaluacion publica 540: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/eval/eval_public_540.json
- CTIBench: https://github.com/xashru/cti-bench
- CyberMetric: https://github.com/cybermetric/CyberMetric
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
