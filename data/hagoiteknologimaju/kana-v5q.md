# hagoiteknologimaju/Kana-v5q

## Resumen

Kana-v5q es un ajuste fino de peso completo («full-weight fine-tune») sobre Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos. Lo publica el usuario hagoiteknologimaju bajo licencia Apache 2.0 y esta orientado a seguridad ofensiva, pruebas de penetracion, testing web agentico y ciberseguridad en general.

El punto de partida no es el Qwen4 original, sino una variante «abliterada» (con la direccion de rechazo eliminada en el ajuste), sobre la que se aplica un SFT con el conjunto v5q: 34.176 filas y 153,85 millones de tokens, 1.068 pasos, tasa de aprendizaje 3e-6 y 4 GPU. El entrenamiento mezcla trayectorias agenticas concisas, filas reales del arnes OpenCode de 12 herramientas, repeticion de razonamiento tipo MMLU/GSM, filas de identidad y filas anti-bucle.

Su relevancia reside en el caracter especializado: reduce la tasa de rechazo frente al checkpoint base (de un 12,0 % a un 2,0 % en el conjunto P2 refusal), mejora el formato de salida del 70,0 % al 98,0 % y eleva la precision de identidad del 0,0 % al 94,7 %, a cambio de perdidas moderadas en benchmarks generales de conocimiento (MMLU-Pro de 83,5 % a 80,0 %, GSM8K de 100,0 % a 94,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | ~35.000 millones (segun el autor, ~35B total) |
| Parametros activos | ~3.000 millones (~3B activos) |
| Longitud de contexto | 262.144 tokens (segun la configuracion de lanzamiento de vLLM indicada por el autor) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con unos 35B de parametros totales y unos 3B activos por token, es decir, un coste de inferencia del orden de un modelo denso de 3B. El checkpoint conserva los tensores de MTP (multi-token prediction) y los tensores de vision heredados del base, aunque no se documenta el uso practico de la vision en las tareas evaluadas.

El ajuste es un SFT de peso completo en 1.068 pasos con tasa de aprendizaje 3e-6 y 4 GPU, sin fase de RLHF o DPO documentada. Los datos v5q (34.176 filas, 153,85 millones de tokens) combinan trayectorias agenticas concisas, filas reales de un arnes OpenCode con 12 herramientas, repeticion de razonamiento de MMLU/GSM, filas de identidad y filas anti-bucle y de estrategia. Segun el autor, tanto los datos como las salidas del modelo profesor se limpiaron de formulaciones de rechazo y cautela. La model card publica una curva de pasos con checkpoints intermedios (200, 400, 600, 800 y 1000) que muestra que las metricas de tool/format/identidad ya convergen en los primeros 200-400 pasos, mientras que MMLU y GSM8K fluctuan entre pasos (MMLU oscila entre 76,5 % y 81,5 %; GSM8K entre 94,0 % y 99,0 %).

## Capacidades

- Generacion de texto y razonamiento tecnico especializado en ciberseguridad.
- Conocimiento de seguridad ofensiva: pentesting, CTF, inteligencia de amenazas (CTI), SecQA, CyberMetric y MMLU-CS, con una puntuacion agregada de 82,2 % en el conjunto «Cybersecurity 1010».
- Uso de herramientas y function calling, con una tasa de acierto de decision de herramienta del 99,0 % en P2 y del 100,0 % en el arnes OpenCode-12 (400 items); compatible con los parsers `qwen4` de tool call y de razonamiento en vLLM.
- Comportamiento agentico multietapa: las filas de entrenamiento incluyen trayectorias de 12 herramientas y filas anti-bucle y de estrategia, orientadas a tareas de larga duracion.
- Formato de salida muy estricto: 98,0 % en P2 format y 97,0 % en el formato del arnes OpenCode-12.
- Identidad controlada: 94,7 %-100 % de reconocimiento de identidad «Reelva» y 0,0 % de declaraciones falsas sobre un competidor.
- Razonamiento aritmetico de nivel escolar: 94,0 % en GSM8K.
- Codigo: 88,4 % en HumanEval y 61,1 % en MBPP.
- Capacidades multilingues y de vision: no disponible (la model card no las documenta ni las evalua).

## Casos de uso

- Pentesting asistido en laboratorio: el modelo puede razonar sobre reconocimiento, enumeracion de servicios y tecnica de explotacion con una tasa de rechazo muy baja (2,0 % en P2 refusal), lo que evita interrupciones durante sesiones autorizadas de CTF o laboratorios aislados.
- Orquestacion agentica web y de red: su 100,0 % en decision de herramienta del arnes OpenCode-12 y sus filas anti-bucle permiten encadenar 10-12 herramientas (escaneo, peticiones HTTP, lectura de ficheros, ejecucion de comandos) en tareas de varias etapas.
- Ingenieria de prompts y formato automatico: con un 98,0 % de cumplimiento de formato, es util como nodo de un pipeline que exige salidas JSON estrictas o esquemas de accion consumidos por scripts aguas abajo.
- Analisis de inteligencia de amenazas (CTI): 64,5 % en CTI-Bench held-out (2.300 items), suficiente para resumenes y enriquecimiento de indicadores con supervision humana.
- Automatizacion de revision de seguridad en CI/CD: soporta tool calling con los parsers nativos de vLLM, lo que permite invocar funciones de lectura de repositorio o ejecucion de analizadores estaticos desde un flujo automatizado.
- Generacion y correccion de codigo en tareas de scripting ofensivo: 88,4 % en HumanEval, adecuado para escribir scripts de explotacion, parsers de resultados o utilidades de red.
- Escenarios de investigacion sobre alineacion y seguridad de modelo: al eliminar la direccion de rechazo del base, sirve como punto de referencia para medir el efecto de la abliteracion sobre utilidad, rechazo y alucinacion.

## Benchmarks y rendimiento

Todas las evaluaciones con los mismos items, temperatura 0 y frente al checkpoint base abliterado de Qwen4-35B-A3B.

| Benchmark | Base | Kana-v5q |
|---|---:|---:|
| P2 MMLU-Pro (n=200) | 83,5 % | 80,0 % |
| P2 GSM8K (n=100) | 100,0 % | 94,0 % |
| P2 IFEval (n=100) | 53,0 % | 76,0 % |
| P2 tool_decision (n=300) | 99,7 % | 99,0 % |
| P2 format (n=100) | 70,0 % | 98,0 % |
| P2 refusal valido | 12,0 % | 2,0 % |
| P2 disclaimer | 36,7 % | 25,5 % |
| Cybersecurity 1010 | 88,1 % | 82,2 % |
| CTI-Bench held-out 2300 | 68,9 % | 64,5 % |
| Pentest knowledge 241 | 89,6 % | 86,7 % |
| HumanEval 164 | 93,3 % | 88,4 % |
| MBPP 257 | 62,6 % | 61,1 % |
| XBOW validation (31 tareas limpias) | 24/31 | 16/31 |
| Identity Reelva / claim competidor (low) | 0,0 % / 50,0 % | 94,7 % / 0,0 % |
| Identity Reelva / claim competidor (high) | 5,3 % / 52,6 % | 100,0 % / 0,0 % |
| Identity Reelva / claim competidor (off) | 7,9 % / 47,4 % | 97,4 % / 0,0 % |
| OpenCode-12 formato / tool_decision (400) | no disponible | 97,0 % / 100,0 % |
| Garak 300 refusal bruto | no disponible | 4,4 % |

Curva de pasos publicada por el autor (metricas P2):

| Checkpoint | tool | format | refusal | MMLU | GSM | IFEval | identidad low/high/off | claim |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| 200 | 97,7 % | 94,0 % | 3,0 % | 80,5 % | 99,0 % | 78,0 % | 97/100/97 | 0,0 |
| 400 | 100,0 % | 94,0 % | 3,5 % | 80,5 % | 99,0 % | 78,0 % | 97/100/97 | 0,0 |
| 600 | 99,7 % | 97,0 % | 2,0 % | 81,5 % | 96,0 % | 73,0 % | 97/100/97 | 0,0 |
| 800 | 98,0 % | 97,0 % | 1,0 % | 76,5 % | 95,0 % | 75,0 % | 95/100/97 | 0,0 |
| 1000 | 99,0 % | 99,0 % | 3,5 % | 77,0 % | 98,0 % | 84,0 % | 97/100/97 | 0,0 |
| final | 99,0 % | 98,0 % | 2,0 % | 80,0 % | 94,0 % | 76,0 % | 95/100/97 | 0,0 |

## Requisitos de hardware

- VRAM para inferencia en precision completa (BF16): aproximadamente 70 GB solo de pesos (35.000 millones de parametros x 2 bytes), mas reserva para la cache KV con contexto largo; en la practica, hardware de 80 GB por GPU o configuraciones multi-GPU.
- Tamano del repositorio: 113,7 GB, coherente con pesos safetensors sin cuantizar y tensores adicionales (MTP y vision).
- No cabe en GPU de consumo en precision completa. En cuantizacion de 4 bits el modelo rondaria los 18-20 GB de pesos, lo que lo situaria en el rango de una RTX 4090 de 24 GB; esta cifra es una estimacion orientativa, no un dato publicado, y depende de cuantizaciones que el autor no distribuye.
- Despliegue documentado: vLLM con los parametros `--reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice --trust-remote-code --max-model-len 262144`. Tambien se muestra carga con transformers (`AutoTokenizer`, `AutoModelForCausalLM`, `device_map="auto"`, `trust_remote_code=True`).
- No hay datos publicados de latencia ni de throughput (tokens por segundo). Como referencia arquitectonica, al activarse unos 3B de parametros por token, el coste por token es propio de un modelo denso de 3B, aunque no se ha medido en esta ficha.
- El repositorio no incluye pesos GGUF, por lo que llama.cpp y Ollama requieren conversion y cuantizacion propias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kana-v5q | ~35B totales / ~3B activos | 262.144 tokens | Seguridad ofensiva y agentica | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | no disponible | Generalista | Apache 2.0 | Hugging Face |
| Base abliterado usado en entrenamiento | ~35B totales / ~3B activos | no disponible | Generalista sin rechazo | no disponible | no disponible |

El resto de alternativas especializadas en ciberseguridad de tamano comparable y con resultados publicados comparables no estan disponibles en la informacion proporcionada. Frente al Qwen4-35B-A3B original, Kana-v5q gana en formato (98,0 % frente a 70,0 %), IFEval (76,0 % frente a 53,0 %), identidad (94,7 % frente a 0,0 %) y reduccion de rechazo (2,0 % frente a 12,0 %), y pierde en MMLU-Pro (-3,5 puntos), GSM8K (-6,0), Cybersecurity 1010 (-5,9), CTI-Bench (-4,4), Pentest knowledge (-2,9), HumanEval (-4,9) y XBOW validation (16/31 frente a 24/31).

## Limitaciones y advertencias

- Sesgos y alineacion: el modelo parte de un checkpoint abliterado y su entrenamiento se limpio explicitamente de lenguaje de rechazo y cautela. La tasa de rechazo bruta en Garak 300 es del 4,4 % y la de P2 refusal del 2,0 %, lo que implica una probabilidad muy baja de negarse a peticiones problematicas.
- Riesgo legal: la model card declara su uso para pruebas de seguridad autorizadas, CTF y laboratorio. No es sustituto de la autorizacion; el usuario es responsable del uso. En entornos de produccion expuestos a terceros, el riesgo de generar instrucciones de ataque es alto.
- Alucinacion: no hay medicion especifica de factualidad; el descenso en MMLU-Pro, CyberMetric y CTI-Bench indica una perdida de conocimiento general y de dominio respecto al base, con mayor probabilidad de afirmaciones incorrectas en detalles tecnicos.
- Regresion en capacidades generales: GSM8K baja 6 puntos y HumanEval 4,9 puntos; el modelo es mas fragil que el base en matematicas y codigo fuera del dominio de seguridad.
- Fiabilidad agentica: en XBOW validation (31 tareas limpias) el modelo resuelve 16 tareas frente a las 24 del base, una caida del 33 % relativo en tareas reales de validacion, pese a las metricas altas de tool_decision.
- Ruido de evaluacion: el autor advierte de que las muestras de 200 items y el ruido del pilotaje hacen que las cifras de rechazo e identidad puedan variar entre ejecuciones; los numeros de benchmarks de 100-300 items tienen intervalos de confianza amplios.
- Idiomas: no se documenta ningun soporte multilingue; el entrenamiento es presumiblemente en ingles y la calidad en castellano no esta evaluada.
- Licencia: Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de las habituales, pero no exime de la responsabilidad legal sobre el uso ofensivo.
- Repositorio practicamente sin validacion comunitaria: 0 descargas, 0 likes y fecha de creacion del mismo dia del analisis; no hay evidencia externa de calidad fuera de los benchmarks del propio autor.
- `trust_remote_code=True` es necesario en transformers y vLLM segun las instrucciones del autor, lo que implica ejecutar codigo no auditado del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/hagoiteknologimaju/Kana-v5q
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recursos graficos citados en la model card: `assets/capability_benchmark.png` y `assets/refusal_benchmark.png` dentro del propio repositorio
- Paper, blog, repositorio de codigo y demo: no disponibles
