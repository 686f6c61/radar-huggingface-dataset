# Maracuya4263/curru-embed-4b

## Resumen

curru-embed-4b es un modelo de embeddings especializado en ciberseguridad, desarrollado por Maracuya4263 como parte del proyecto Curru (herramienta de apoyo a analistas SOC). Se construye mediante un ajuste fino con LoRA (rango 64, aproximadamente 132 M de parámetros entrenables) sobre el modelo base Qwen/Qwen3-Embedding-4B, con el objetivo de que una descripción breve de comportamiento (un título de alerta, una frase de analista o un fragmento de informe de amenazas) quede proxima al vector de la tecnica MITRE ATT&CK que describe.

El modelo resuelve un problema concreto: la recuperacion de tecnicas ATT&CK a partir de texto libre en ingles y espanol, tarea que los embeddings genericos resuelven de forma imprecisa. Solo se ajusta el lado de la consulta (query); los 706 documentos de tecnicas se embeben con el modelo base a partir de un texto enriquecido por tecnica. Con 4.021.774.336 parametros totales, se distribuye en safetensors fusionados (8,0 GB) y en cuantizaciones GGUF Q8_0 (4,3 GB, recomendada) y Q4_K_M (2,5 GB), bajo licencia Apache-2.0.

Es relevante ahora porque ofrece una alternativa ligera y desplegable en local (llama.cpp, servidor de embeddings) para pipelines de triaje en SOC, con evaluacion publicada tanto en conjuntos sinteticos como en un benchmark independiente anotado por humanos (AnnoCTR), y con advertencias explicitas sobre la inflacion de sus metricas en dominios compartidos con el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de Qwen3-Embedding-4B) con adaptador LoRA fusionado |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa -c 1024) |
| Tipos de cuantizacion | Q8_0 (4,3 GB), Q4_K_M (2,5 GB); safetensors en precision completa (8,0 GB) |
| Idiomas soportados | en, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-4B, un encoder transformer de 4B parametros orientado a sentence-similarity, y se ajusta con LoRA de rango 64 (aproximadamente 132 M de parametros entrenables) para alinear consultas con documentos ATT&CK. El adaptador se fusiona en los pesos finales. Un detalle tecnico clave: solo se ajusta el lado de la consulta; los 706 documentos de tecnicas (ATT&CK Enterprise v20.1) se embeben con el modelo base a partir de un texto enriquecido que incluye nombre, descripcion, tacticas, plataformas, hasta 5 ejemplos de procedimiento y un analitico de deteccion. Las consultas deben llevar un prefijo de instruccion exacto para que los vectores sean comparables con los documentos.

El entrenamiento consistio en 1 epoca, 819 pasos, sobre una A100, con una duracion de aproximadamente 24 minutos y una perdida final de entrenamiento de 0,835. El conjunto de datos tiene 26.187 ejemplos: 4.094 ejemplos en ingles del primer conjunto del proyecto, 2.344 consultas estilo operador escritas por un LLM, 17.108 ejemplos de procedimiento de ATT&CK v20.1 (texto publico de MITRE; 111 eliminados por solapamiento con el conjunto de test de TRAM) y 2.641 frases de los 74 informes de desarrollo de TRAM. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares consulta-documento.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (feature-extraction, sentence-similarity).
- Mapeo de descripciones de comportamiento, titulos de alerta y frases de informes a tecnicas MITRE ATT&CK Enterprise v20.1.
- Soporte bilingue ingles y espanol, con rendimiento medido en ambos idiomas (el espanol solo mediante examenes sinteticos).
- Recuperacion top-k sobre un corpus de 706 tecnicas, con resultados publicados de top-1 y top-10.
- Uso como componente de ranking en pipelines de triaje SOC, no como clasificador autonomo.
- Compatible con endpoints de embeddings (tag endpoints_compatible) y con llama.cpp mediante `--embedding --pooling last`.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo de embeddings puro.

## Casos de uso

- Triaje de alertas en un SOC: dado el titulo de una alerta, el modelo devuelve las tecnicas ATT&CK mas probables para que el analista las revise, reduciendo el tiempo de clasificacion manual. Es adecuado porque se entreno especificamente sobre titulos de alerta y consultas estilo operador.
- Enriquecimiento de informes de amenazas: al procesar un informe, cada frase se embebe y se compara con los vectores de tecnicas para etiquetar automaticamente el contenido con tecnicas ATT&CK, que luego un analista valida.
- Busqueda semantica sobre la base ATT&CK: permite consultar la base de tecnicas en lenguaje natural ("movimiento lateral via RDP") y recuperar las tecnicas relevantes sin conocer la nomenclatura exacta.
- Construccion de reglas de deteccion: a partir de la descripcion de una regla, el modelo sugiere la tecnica objetivo, lo que ayuda a mapear reglas SIEM a ATT&CK y a detectar huecos de cobertura.
- Clasificacion de tickets de seguridad: en un helpdesk de seguridad, las descripciones de incidentes se pueden mapear a tecnicas para priorizar y enrutar casos segun el tactic afectado.
- Despliegue local en entornos air-gapped: al distribuirse en GGUF Q8_0 (4,3 GB) y ejecutarse con llama.cpp, puede correr en infraestructura sin conexion, requisito habitual en equipos de seguridad que no pueden enviar datos a APIs externas.
- Analisis de corpus historicos: procesar en lote informes y alertas almacenadas para construir un mapa de tecnicas observadas por periodo, apoyando la evaluacion de la postura defensiva.

## Benchmarks y rendimiento

Evaluacion con top-k = la tecnica correcta aparece entre las k mejores de 706.

| Examen | Naturaleza | top-1 | top-10 |
|---|---|---|---|
| Consultas de operador, espanol, 120 | sintetico (escrito por LLM) | 55,8 % | 92,5 % [86,4-96,0] |
| Titulos de alerta, espanol, 120 | sintetico (escrito por LLM) | 40,8 % | 88,3 % [81,4-92,9] |
| Ambos conjuntos en espanol, 240 (referencia en precision completa) | sintetico | 48,3 % | 90,4 % |
| TRAM test, 75 informes reservados | informes humanos, mismo dominio que parte del entrenamiento | 77,3 % [74,3-80,6] | 97,1 % [95,6-98,5] |
| AnnoCTR, 3.219 frases, 138 tecnicas | independiente, anotado por humanos, nunca visto en entrenamiento | 18,9 % [16,5-21,3] | 64,1 % [61,1-67,4] |

Efecto de la cuantizacion (medido sobre las 240 consultas en espanol, comparando vectores con el modelo en precision completa en GPU): Q8_0 mantiene el mismo top-1/3/10 (48,3 / 76,7 / 90,4 %) con similitud de vectores de 0,9997; Q4_K_M obtiene 45,4 / 76,2 / 90,0 % con similitud 0,981.

La cifra de AnnoCTR es la referencia para generalizacion y es modesta. El modelo anterior de 4B alcanzo 82,3 % top-10 cuando la consulta era solo el fragmento anotado, lo que indica que parte de la brecha proviene de la construccion de la consulta. La convencion de AnnoCTR etiqueta conceptos genericos (macros, JavaScript) con la tecnica padre T1059, lo que cuesta aproximadamente 9-10 puntos de exactitud. La cifra de TRAM esta inflada por dominio compartido: para el 63,2 % de las frases de test de TRAM el ejemplo de entrenamiento mas cercano tiene la misma etiqueta (similitud mediana 0,79).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con Q8_0 y 2,5-3 GB con Q4_K_M, incluyendo overhead de contexto; el modelo en precision completa requiere unos 8-9 GB.
- GPU recomendadas: A100 (usada en el entrenamiento), H100, o cualquier GPU consumer con al menos 6 GB de VRAM para Q8_0.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090, etc.) usando Q8_0; Q4_K_M cabe en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp con `llama-server -m q4b-Q8_0.gguf --embedding --pooling last -c 1024`; compatible con endpoints de embeddings; el adaptador LoRA permite reconstruir el modelo fusionado o generar otras cuantizaciones desde el modelo base publico.
- Latencia y throughput: no disponible en la informacion proporcionada (el entrenamiento de 819 pasos en una A100 duro aproximadamente 24 minutos, pero no se publican cifras de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| curru-embed-4b | 4,02 B | no disponible | Apache-2.0 | ATT&CK, en/es | safetensors + GGUF en HF |
| Qwen/Qwen3-Embedding-4B (base) | 4,02 B | no disponible | Apache-2.0 | Embeddings genericos multilingues | HF |
| Modelo 4B previo del proyecto Curru | 4 B | no disponible | no disponible | ATT&CK | no disponible |

La comparacion directa con el modelo base no se ha publicado en la informacion disponible, salvo la referencia indirecta al modelo previo de 4B (82,3 % top-10 en AnnoCTR con consulta de fragmento anotado). No se dispone de datos de benchmarks de Qwen3-Embedding-4B en esta ficha.

## Limitaciones y advertencias

- Solo cubre ATT&CK Enterprise v20.1; otras versiones requieren regenerar los vectores de documentos.
- El espanol es mas debil que el ingles en pipelines anteriores; los examenes en espanol son sinteticos y comparten el estilo del generador, por lo que no validan rendimiento real en produccion.
- Las tecnicas de Resource Development (preparacion fuera de la red de la victima) no son observables por un SOC y fueron la principal fuente de etiquetas inventadas en los datos de entrenamiento.
- Dificultad para distinguir una tecnica de su subtecnica; se espera tener que revisar el top-k.
- Las etiquetas de los examenes sinteticos no fueron validadas por expertos: dos jueces LLM ciegos encontraron 7 de 120 etiquetas de operador y 14 de 120 de alerta sin soporte, y en una muestra de 150 consultas de entrenamiento un 4,0 % de etiquetas sin soporte (Wilson 95 %: 1,8-8,5 %) y un 18 % ambiguas.
- La cifra de TRAM (97,1 % top-10) no debe citarse como precision general por el solapamiento de dominio descrito.
- Riesgo de alucinacion de etiquetas: el modelo propone tecnicas, no las verifica; su uso previsto es ranking asistido con revision humana.
- No es un clasificador automatico de incidentes, no atribuye ataques a actores y no detecta nada por si mismo: solo embebe texto.
- La licencia Apache-2.0 cubre los pesos; el codigo de Curru es un proyecto separado bajo AGPL-3.0-or-later. Conviene reverificar la licencia del modelo base antes de redistribuir.
- Las consultas deben llevar el prefijo de instruccion exacto; sin el, los vectores no coinciden con los de ATT&CK distribuidos con Curru.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maracuya4263/curru-embed-4b
- Repositorio del proyecto Curru: https://github.com/Maracuya4263/curru
- Datasheet de datos de entrenamiento: https://github.com/Maracuya4263/curru/blob/main/docs/DATASHEET.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
