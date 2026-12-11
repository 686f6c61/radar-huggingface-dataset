# loeee/log-analysis-slm-3b-GGUF

## Resumen

log-analysis-slm-3b-GGUF es un modelo de lenguaje pequeno (SLM) de 3.085.938.688 parametros, ajustado a partir de Qwen/Qwen2.5-3B-Instruct y publicado por el usuario loeee como proyecto de fin de estudios (capstone). Su proposito es cubrir de extremo a extremo el analisis de logs en local: parsing de plantillas de log, deteccion de anomalias, diagnostico de fallos, resumen de incidentes y traduccion de lenguaje natural a SQL sobre logs. No requiere un LLM alojado en tiempo de inferencia.

El modelo se entrena en dos fases sobre el modelo base: primero un LoRA SFT sobre 431 ejemplos de profesor filtrados por compatibilidad, despues DPO sobre pares de preferencia minados a partir de fallos (semilla 42), y finalmente se fusiona y se cuantiza a q8_0. Se distribuye como GGUF de 3,3 GB pensado para ejecutarse en CPU con llama.cpp, lo que lo hace relevante para entornos de AIOps con recursos limitados y requisitos de privacidad.

La relevancia actual reside en su enfoque practico: un unico modelo de 3B sustituye a un LLM hospedado para tareas de observabilidad, con resultados medidos en benchmarks publicos (LogEval, Loghub-2.0, BGL) y una licencia de investigacion que restringe el uso comercial. No obstante, sus limitaciones documentadas (calibracion deficiente, baja precision en diagnostico, vulnerabilidad a inyeccion de prompts y cuantizacion q4_k_m rota) condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (recomendada); q4_k_m documentada como rota |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen Research License), solo uso no comercial |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parametros. Sobre esa base se aplica un LoRA SFT con 431 ejemplos de profesor generados por un LLM alojado a partir de benchmarks publicos de logs (Loghub, Loghub-2.0, LogEval, BGL), filtrados por validez de esquema, acuerdo con etiquetas publicas, ejecucion SQL y fundamentacion de resumenes. Posteriormente se aplica DPO sobre pares de preferencia minados a partir de fallos (semilla 42), y el adaptador resultante se fusiona con el modelo base y se cuantiza a q8_0.

No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de las fuentes citadas. Todas las etiquetas de profesor y juez son generadas por maquina, y no se usaron logs privados ni propietarios. La innovacion principal no es arquitectonica sino de receta: un pipeline SFT+DPO de bajo coste sobre un modelo de 3B que cubre cinco tareas de observabilidad con un unico conjunto de prompts condicionados por tarea.

## Capacidades

- Parsing de plantillas de log (log template parsing) sobre lineas crudas.
- Deteccion de anomalias en secuencias de log.
- Diagnostico de fallos (fault diagnosis) a partir de sintomas en logs.
- Resumen de incidentes (incident summarization) con fundamentacion en las lineas de origen.
- Traduccion de lenguaje natural a SQL (text-to-SQL) sobre tablas de logs.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-3B-Instruct.
- Integracion con llama.cpp mediante llama-server y con el servicio de analisis del proyecto (API /analyze, /query, /task/{task}).
- Soporte de etiquetas think heredado del modelo base (no documentado especificamente para este ajuste).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Monitorizacion de logs en produccion con AIOps: el modelo procesa ventanas de logs crudos (por ejemplo BGL) y genera alertas de anomalia; segun la model card detecta todas las alertas gold en 10 ventanas de 100 lineas con F1 de linea 0,72, aunque con 76 falsos positivos por 1.000 lineas.
- Analisis de incidentes en local sin enviar datos a la nube: al ejecutarse en CPU con llama.cpp q8_0, permite desplegar el analisis en entornos con requisitos de privacidad o sin conectividad, usando el servicio del proyecto que inyecta los prompts condicionados por tarea.
- Consulta en lenguaje natural sobre logs almacenados: la tarea text-to-SQL alcanza 0,97 de ejecucion SQL en datos retenidos, lo que permite a operadores formular preguntas en ingles y obtener consultas ejecutables sobre tablas de logs.
- Resumen automatico de incidentes para equipos de guardia: el modelo condensa lineas de log relevantes en un resumen fundamentado, reduciendo el tiempo de triaje manual antes de la revision humana.
- Parsing y normalizacion de plantillas de log para pipelines de ingesta: con 0,68 en LogEval y 0,64 en Loghub-2.0 (esta ultima columna inflada por solapamiento con entrenamiento), puede preprocesar logs heterogeneos antes de almacenarlos o indexarlos.
- Diagnostico asistido de fallos como primera linea de soporte: aunque la precision es baja (0,28), puede generar hipotesis de causa raiz que un ingeniero valida, siempre con humano en el bucle.
- Prototipado e investigacion en SLM para observabilidad: al publicarse los adaptadores LoRA de todas las ejecuciones y semillas, sirve como base reproducible para experimentar con SFT+DPO en tareas de logs.

## Benchmarks y rendimiento

Resultados en datos retenidos segun la model card. Las medias de tres semillas corresponden al modelo GPU (bf16); el build desplegado es la semilla 42.

| Modelo | LogEval parsing | Loghub-2.0 parsing* | Anomaly F1 | Diagnosis | SQL exec. | Composite |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-3B-Instruct (base) | 0,36 | 0,25 | 0,11 | 0,25 | 0,55 | 0,304 |
| 3B SFT | 0,71 | 0,64 | 0,19 | 0,29 | 0,96 | 0,557 |
| 3B SFT+DPO (receta de este modelo) | 0,68 | 0,64 | 0,26 | 0,28 | 0,97 | 0,566 |
| deepseek-v4-flash, zero-shot (alojado) | 0,60 | 0,58 | no disponible | 0,36 | 0,50 | no disponible |

\*35 de las 120 filas de entrenamiento de parsing repiten una linea retenida de Loghub-2.0, por lo que esta columna esta inflada para todos los modelos ajustados.

En CPU con el build q8_0: composite de benchmark 0,495 frente a 0,564 en GPU (intervalos de confianza solapados). De extremo a extremo sobre logs crudos de BGL (10 ventanas de 100 lineas, guard activado): encuentra todas las alertas gold, con F1 de linea 0,72 y 76 falsos positivos por 1.000 lineas, tardando 4-8 minutos por cada 100 lineas en CPU. En streaming en vivo sigue el ritmo real de BGL con alertas unos minutos tarde, y se queda atras durante rafagas.

## Requisitos de hardware

- VRAM estimada: el build q8_0 ocupa 3,3 GB en disco y esta pensado para inferencia en CPU; en GPU requiere aproximadamente 4 GB de VRAM en q8_0.
- GPU recomendadas: no especificadas en la model card; por tamano, cualquier GPU consumer con 4-6 GB o mas (por ejemplo RTX 3060, RTX 4060, RTX 4090) puede alojar el build q8_0.
- Cabe en GPU consumer: si, en modelos con al menos 4 GB de VRAM en q8_0.
- Opciones de despliegue: llama.cpp (llama-server con `-hf loeee/log-analysis-slm-3b-GGUF:Q8_0`), y el servicio del proyecto (`python -m capstone.api --backend openai --base-url http://127.0.0.1:8080`). No se documentan vLLM ni TGI para este build.
- Latencia y throughput: en CPU, 4-8 minutos por cada 100 lineas de log de extremo a extremo; mantiene el ritmo de streaming de BGL con alertas unos minutos tarde y se queda atras en rafagas. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (composite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| log-analysis-slm-3b (este modelo) | 3,09B | no disponible | 0,566 (GPU bf16); 0,495 (CPU q8_0) | qwen-research (no comercial) | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,09B | no disponible | 0,304 | qwen-research | safetensors y GGUF en Hugging Face |
| deepseek-v4-flash (alojado, zero-shot) | no disponible | no disponible | no disponible (parsing 0,60; diagnosis 0,36; SQL 0,50) | no disponible | API alojada |

La comparativa se limita a los modelos incluidos en la model card. No se dispone de datos de otros SLM especializados en analisis de logs para una comparacion adicional.

## Limitaciones y advertencias

- Calibracion: la confianza declarada por el modelo esta mal calibrada (ECE de diagnostico aproximadamente 0,46), por lo que no debe interpretarse como probabilidad fiable.
- Diagnostico: precision baja (0,28) que no mejora con entrenamiento ni con escala; las hipotesis de causa raiz deben validarse manualmente.
- Inyeccion de prompts: el modelo sigue instrucciones inyectadas en el texto de los logs. El guard del proyecto bloquea los ataques que su escaner detecta, pero un ataque parafraseado disenado para evadir el escaner tiene exito.
- Cuantizacion: la cuantizacion estandar q4_k_m de este modelo esta rota; debe usarse q8_0.
- Generalizacion: la evaluacion de anomalias es en distribucion y cubre tipos de alerta de BGL vistos en entrenamiento; el rendimiento fuera de esa distribucion no esta medido.
- Revision humana: los hallazgos son orientativos; debe mantenerse un humano en el bucle para decisiones operativas.
- Licencia: Qwen Research License, solo uso no comercial; no apta para produccion comercial sin autorizacion.
- Idioma: solo ingles segun la model card.
- Dependencia de prompts: el modelo se entreno con un pack de prompts fijos condicionados por tarea y funciona mejor a traves del servicio del proyecto, no en uso directo generico.
- Datos de entrenamiento: todas las etiquetas de profesor y juez son generadas por maquina, lo que puede propagar errores del profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loeee/log-analysis-slm-3b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Adaptadores LoRA (todas las ejecuciones y semillas): https://huggingface.co/loeee/log-analysis-slm-adapters
- Codigo, servicio y paper: https://github.com/loeeeee/capstone-log-analysis-slm
- llama.cpp: https://github.com/ggml-org/llama.cpp
