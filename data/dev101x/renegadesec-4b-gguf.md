# dev101x/RenegadeSec-4B-GGUF

## Resumen

RenegadeSec-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo RenegadeSec-4B, un ajuste fino mediante LoRA (r=32, alpha=64, 42,47 millones de parametros entrenables) sobre Qwen/Qwen3.5-4B. Lo desarrolla el usuario dev101x y esta especializado en ciberseguridad: ingenieria de deteccion, inteligencia de amenazas (CTI), reglas Sigma, tecnicas MITRE ATT&CK y debilidades CWE.

El modelo resuelve la necesidad de un asistente de seguridad ejecutable en local, con 4.205.751.296 parametros totales y pesos publicados en tres cuantizaciones (Q8_0, Q5_K_M y Q4_K_M) listas para Ollama y llama.cpp. Su relevancia actual radica en que ofrece un rendimiento cercano al modelo base en benchmarks publicos de CTI mientras reduce falsos positivos en la prediccion de tecnicas ATT&CK, todo bajo licencia Apache 2.0 y con soporte para ingles y castellano.

La model card advierte de forma explicita de que los archivos GGUF contienen solo el modelo: las reglas deterministas que validan registros, identificadores ATT&CK y la estructura de las reglas Sigma viven en la aplicacion de chat del repositorio de GitHub, no en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, ajuste LoRA) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles, castellano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta con un adaptador LoRA de rango 32 y alpha 64, con 42,47 millones de parametros entrenables. El adaptador se fusiona en bfloat16 y despues se cuantiza con llama.cpp en tres variantes (Q8_0, Q5_K_M y Q4_K_M), cada una verificada por SHA-256 y probada de extremo a extremo con llama-server sobre el mismo conjunto de 10 pruebas externas de la industria.

Los datos de entrenamiento citados en la model card incluyen descripciones de MITRE CWE y ATT&CK, reglas reales de SigmaHQ, contenido de AppSec, el catalogo CISA KEV con fecha 2026.12.22 y datos de defensa frente a inyeccion de prompts. No se indica el numero total de tokens de entrenamiento ni la composicion porcentual del dataset. Tampoco se documenta si hubo RLHF o DPO. La model card menciona que existe un adaptador previo de rango 16 (usado por la aplicacion de chat, con 296/300 en la prueba grounded) que no tiene archivos GGUF publicados; los GGUF provienen del adaptador de rango 32, que obtiene 216/300 en esa misma prueba frente a 212/300 del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y castellano.
- Razonamiento especializado en ciberseguridad: ingenieria de deteccion, inteligencia de amenazas y respuesta a incidentes.
- Prediccion de CWE exacto a partir de CVE (tarea CTI-RCM de CTIBench).
- Preguntas de opcion multiple sobre CTI (tarea CTI-MCQ).
- Identificacion de tecnicas MITRE ATT&CK en modo closed-book (tarea CTI-ATE), con menor tasa de falsos positivos que el modelo base.
- Generacion de reglas Sigma en YAML; las cuantizaciones Q8_0 y Q5_K_M mantienen YAML estricto valido en las pruebas externas, mientras que Q4_K_M presenta campos ausentes.
- Defensa frente a inyeccion de prompts, segun los datos de entrenamiento declarados.
- Soporte de etiquetas think: la evaluacion publica se realizo con enable_thinking=False, por lo que el comportamiento con razonamiento activado no esta documentado.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes multi-paso.

## Casos de uso

- Triage de vulnerabilidades: dado un CVE, el modelo propone el CWE correspondiente. En CTIBench CTI-RCM acierta 115 de 200 casos (57,5%), superando al modelo base en 1,5 puntos, por lo que es util como primer filtro en colas de revision.
- Generacion de reglas de deteccion Sigma: con la cuantizacion Q8_0 o Q5_K_M produce YAML estricto valido en las pruebas externas, lo que permite borradores de reglas que despues se validan con el verificador determinista del repositorio.
- Analisis de tecnicas MITRE ATT&CK en modo offline: con una precision del 22,8% (frente al 15,6% del base) y un 62% menos de falsos positivos, sirve para enriquecer informes internos siempre que se combine con RAG sobre STIX o verificadores.
- Cuestionarios y formacion en seguridad: obtiene 74/80 (92,5%) en CyberMetric-80, adecuado para responder preguntas tecnicas de seguridad en herramientas de estudio o soporte interno.
- Asistente local de seguridad en portatil: la variante Q4_K_M ocupa 2,74 GB y corre a 12,3 tok/s en CPU de 8 hilos, viable en equipos sin GPU dedicada.
- Clasificacion de incidentes en ingles y castellano: el soporte bilingue permite atender alertas y documentacion en ambos idiomas dentro de un SOC.
- Filtro previo a revision humana en pipelines de threat intelligence: reduce el volumen de alertas que llegan al analista, aunque requiere verificar los identificadores ATT&CK con reglas deterministas.

## Benchmarks y rendimiento

Evaluacion sobre 540 preguntas publicas sin tocar, con decodificacion greedy (do_sample=False) y enable_thinking=False, comparando Qwen/Qwen3.5-4B base frente a RenegadeSec-4B v1.0:

| Benchmark | N | Qwen/Qwen3.5-4B (base) | RenegadeSec-4B v1.0 | Diferencia |
|---|---:|---:|---:|---|
| CTIBench CTI-RCM (CVE a CWE exacto) | 200 | 112/200 (56,0%) | 115/200 (57,5%) | +1,5 puntos |
| CTIBench CTI-MCQ (4 opciones) | 200 | 128/200 (64,0%) | 127/200 (63,5%) | -0,5 puntos |
| CTIBench CTI-ATE (ATT&CK closed-book) | 60 | P=15,6% / R=12,8% (FP=275) | P=22,8% / R=7,8% (FP=105) | +7,2 puntos de precision, -62% falsos positivos |
| CyberMetric-80 (MCQ general de seguridad) | 80 | 76/80 (95,0%) | 74/80 (92,5%) | -2,5 puntos |

Pruebas externas por cuantizacion (10 pruebas de la industria, llama-server):

| Archivo | Cuantizacion | Tamano | Velocidad (CPU 8 hilos) | Puntuacion externa | Sigma YAML estricto |
|---|---|---:|---:|---:|---|
| RenegadeSec-4B-v1.0-Q8_0.gguf | Q8_0 | 4,48 GB | 9,4 tok/s | 9/10 | STRICT_YAML_OK |
| RenegadeSec-4B-v1.0-Q5_K_M.gguf | Q5_K_M | 3,09 GB | 10,7 tok/s | 8/10 | STRICT_YAML_OK |
| RenegadeSec-4B-v1.0-Q4_K_M.gguf | Q4_K_M | 2,74 GB | 12,3 tok/s | 8/10 | missing_fields |

Prueba grounded sobre registros suministrados (adaptador r=32): 216/300 frente a 212/300 del modelo base. El adaptador r=16 de la aplicacion de chat obtiene 296/300, pero no tiene GGUF publicados y los GGUF no se midieron con esa prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB para Q8_0, 3,1 GB para Q5_K_M y 2,8 GB para Q4_K_M, mas el overhead de contexto y la cache KV.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q8_0; 4 GB bastan para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 y superiores; las variantes Q5_K_M y Q4_K_M caben incluso en GPUs de 4 GB.
- Opciones de despliegue: Ollama (ollama run hf.co/dev101x/RenegadeSec-4B-GGUF:Q8_0), llama.cpp y llama-server; el repositorio cita endpoints compatibles.
- Latencia y throughput: 9,4 tok/s (Q8_0), 10,7 tok/s (Q5_K_M) y 12,3 tok/s (Q4_K_M) en CPU de 8 hilos. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CTI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RenegadeSec-4B-GGUF | 4,21 mil millones | no disponible | CTI-RCM 57,5%; CyberMetric-80 92,5% | Apache 2.0 | GGUF (Q8_0, Q5_K_M, Q4_K_M) |
| Qwen/Qwen3.5-4B (base) | ~4 mil millones | no disponible | CTI-RCM 56,0%; CyberMetric-80 95,0% | no disponible en la informacion | pesos completos y cuantizaciones |
| Adaptador RenegadeSec-4B (r=16, sin GGUF) | 4,21 mil millones | no disponible | 296/300 en prueba grounded | Apache 2.0 | solo adaptador LoRA |

La comparativa con otros modelos especializados en ciberseguridad de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos GGUF contienen solo el modelo: sin los verificadores deterministas del repositorio, las respuestas no se validan y pueden contener identificadores ATT&CK o campos Sigma incorrectos.
- La cuantizacion Q4_K_M produce reglas Sigma con campos ausentes (missing_fields), por lo que no es adecuada si se necesita YAML estricto.
- La tarea CTI-ATE pierde recall: baja del 12,8% del base al 7,8%, aunque reduce los falsos positivos un 62%. Para alta cobertura hay que combinarla con RAG sobre STIX o verificadores.
- Riesgo de alucinacion en identificadores exactos de subtecnicas ATT&CK (por ejemplo, distinguir T1003.001 de sus hermanas); la model card recomienda verificacion determinista.
- La prueba grounded con los pesos GGUF es debil: 216/300 frente a 212/300 del base, lejos de los 296/300 del adaptador r=16 usado por la aplicacion de chat.
- Olvido moderado en conocimiento general de seguridad: CyberMetric-80 cae 2,5 puntos respecto al base.
- El modelo solo cubre ingles y castellano; no hay datos sobre otros idiomas.
- No se documenta la longitud de contexto soportada, lo que impide planificar cargas de trabajo con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion al redistribuir.
- El comportamiento con las etiquetas think activadas no esta evaluado: todos los benchmarks se hicieron con enable_thinking=False.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/dev101x/RenegadeSec-4B-GGUF
- Adaptador LoRA (dev101x/RenegadeSec-4B): https://huggingface.co/dev101x/RenegadeSec-4B
- Repositorio GitHub con RAG 2026 y verificadores STIX/Sigma: https://github.com/renegadecrew/RenegadeSec-4B
- Aplicacion de chat con reglas deterministas: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/app/renegadesec_chat.py
- Verificadores: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/app/verifiers.py
- Pruebas de verificadores: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/tests/test_verifiers.py
- Resultados de evaluacion publica (540 preguntas): https://github.com/renegadecrew/RenegadeSec-4B/blob/main/eval/eval_public_540.json
- Resultados de la prueba grounded de adaptadores: https://huggingface.co/dev101x/RenegadeSec-4B/blob/main/eval/held300_adapters.json
- CTIBench: https://github.com/xashru/cti-bench
- CyberMetric: https://github.com/cybermetric/CyberMetric
