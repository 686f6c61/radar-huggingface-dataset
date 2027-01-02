# leshengzhang/EchoIDS

## Resumen

EchoIDS es un artefacto de reproducibilidad publicado en Hugging Face por Lesheng Zhang (Beihang University) asociado al articulo *"EchoIDS: Towards Label-Efficient and Fine-Grained Self-Improving IoT Intrusion Detection"*, publicado en el IEEE Internet of Things Journal. No es un modelo de lenguaje al uso: combina un codificador HGNN (heterogeneous graph neural network) entrenado con metric learning para deteccion de intrusiones en redes IoT, una memoria de prototipos por clase y un flujo agentico de RAG sobre una base de conocimiento CTI anotada con MITRE ATT&CK.

El sistema aborda dos problemas concretos: la deteccion fina (34 clases de ataque) y en abierto (aceptar nuevos ataques desconocidos sin reentrenamiento), y la atribucion de ataques emergentes mediante un flujo multiagente con rechazo fuera de la base de conocimiento y defensa frente a prompt injection indirecta. El repositorio incluye los pesos del modelo pequeno (checkpoint.pt, memoria de prototipos y columnas de features), scripts de entrenamiento/evaluacion y 11 PCAPs de ataques emergentes.

El interes actual reside en su enfoque label-efficient: con 5.714 etiquetas de familia frente a 160.000 de XG-NID obtiene 98,09% Macro-F1 a nivel de familia, y registra nuevas clases con solo M=10 muestras. El repositorio ocupa 0,1 GB y fue creado el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador HGNN (heterogeneous graph neural network) con metric learning por tripletas semi-hard; pipeline agentico RAG multiagente en la parte de atribucion |
| Parametros totales | no disponible (el repo indica "Small-Model Side"; no se publican recuentos de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre grafos de flujo de red; ventana de contexto rodante de 87 -> 59 dimensiones segun ablation) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint.pt (PyTorch); memoria de prototipos en memory.npz; feature_columns.json; CSVs de particiones; PCAPs |

## Arquitectura y entrenamiento

El lado de modelo pequeno usa un codificador HGNN sobre grafos heterogeneos construidos a partir de PCAP/CSV, con 85 features de flujo mas 2 adicionales (entropia y ascii_ratio) para un total de 87 dimensiones; solo se utiliza payload de transporte, descartando IP/MAC/TTL. El codificador se entrena con una objetivo de tripletas semi-hard con muestreo balanceado PK (B=200) y se congela tras el entrenamiento. La deteccion se apoya en una memoria de multi-prototipos por medoids (R=25), votacion distancia-ponderada k=5, umbrales p98 por clase y registro few-shot de nuevas clases con M=10.

La ablation de objetivos de entrenamiento muestra una clara superioridad del enfoque elegido: 96,09% Macro-F1 con tripletas semi-hard frente a 59,76% (CE+Softmax), 65,17% (CE+Proto), 80,55% (ProtoNet) y 81,49% (SupCon). El rechazador de deteccion en abierto tambien se compara: 95,86% Macro-F1 binario / 0,960 PR-AUC frente a 90,38% / 0,894 de EVT/OpenMax sobre el mismo HGNN congelado. La ablation de contexto rodante (87 -> 59 dimensiones) cae a 81,89% Macro-F1 global, con clases afectadas como BruteForce (98,12%), Spoofing (93,14%) y WebBased (90,76%).

El lado agentico incluye extraccion determinista de evidencia de trafico, recuperacion top-5 ponderada por IDF sobre una base de conocimiento CTI de 85 entradas anotadas con MITRE ATT&CK, un flujo multiagente de atribucion y verificacion, y una API de DeepSeek-V4.1-Flash con modo offline `--dry-run`. No se mencionan datos de RLHF o DPO.

## Capacidades

- Deteccion y clasificacion fina de trafico IoT malicioso en 34 clases de ataque (96,09% Macro-F1 en el conjunto de test del articulo).
- Clasificacion a nivel de familia de ataque en 8 familias (98,09% Macro-F1).
- Deteccion de ataques desconocidos (deteccion en abierto) con rechazo, 95,86% Macro-F1 binario y 0,960 PR-AUC.
- Registro few-shot de nuevas clases con M=10 muestras; evaluacion conjunta de 45 clases con 92,02% New-Class Macro-F1 y 95,37% Known-Class Macro-F1.
- Atribucion de ataques emergentes mediante flujo agentico RAG (98,08% flow F1, 97,83% window F1, 11/11 event accuracy en replay en vivo).
- Rechazo fuera de base de conocimiento (LOO): 87,79% de rechazo macro por ventana y 10/11 eventos rechazados.
- Defensa frente a prompt injection indirecta en ventanas HTTP/MQTT/CoAP: 0,0% ASR y 93,3% de exactitud en 75 ensayos.
- Extraccion determinista de evidencia de trafico con `evidence_schema.md` y `evidence_example.json`.
- Recuperacion top-5 ponderada por IDF sobre 85 entradas CTI anotadas con MITRE ATT&CK.
- Ejecucion offline (`--dry-run`) sin API key y replay en vivo contra DeepSeek-V4.1-Flash.
- Procesamiento por lotes: 2.664 flujos/s en GPU y 2.136 flujos/s en CPU de 16 hilos (batch=256, 850 prototipos); el emparejamiento de prototipos alcanza 4.822 flujos/s (0,21 ms/flujo).

## Casos de uso

- Monitorizacion continua de redes IoT: el modelo clasifica flujos en 34 clases de ataque con 96,09% Macro-F1, adecuado para NIDS en entornos CICIoT2023 con trafico heterogeneo y payload de transporte como unica senal.
- Deteccion de ataques desconocidos en produccion: el mecanismo de rechazo en abierto (95,86% Macro-F1 binario, 0,960 PR-AUC) permite marcar flujos anomales sin catalogar previamente el ataque, evitando falsos negativos ante familias no vistas.
- Registro rapido de nuevas amenazas: con M=10 muestras por clase nueva se alcanza 92,02% New-Class Macro-F1, lo que permite incorporar una clase detectada en operacion sin reentrenar el codificador completo.
- Atribucion CTI de incidentes: el flujo agentico con RAG sobre 85 entradas MITRE ATT&CK asigna 11/11 eventos emergentes a su familia, util para triage y escalado en SOC.
- Defensa frente a envenenamiento del contexto RAG: el sistema mantiene 0,0% ASR y 93,3% de exactitud frente a prompt injection indirecta en ventanas HTTP/MQTT/CoAP, relevante para despliegues donde el trafico capturado entra como texto en el contexto del LLM.
- Rechazo controlado en automatizacion: la evaluacion fuera de KB (10/11 eventos rechazados) evita auto-registros erroneos de familias no presentes en la base de conocimiento.
- Investigacion reproducible: los scripts `classify.py`, `detect.py`, `register.py` y los experimentos de prompt injection y out-of-KB permiten replicar los resultados del articulo sin clave de API gracias a `--dry-run`.
- Despliegue de bajo coste en edge: la inferencia por CPU de 16 hilos a 2.136 flujos/s y el tamano de 0,1 GB del artefacto permiten ejecutar el modelo pequeno en pasarelas IoT sin GPU.

## Benchmarks y rendimiento

| Benchmark / Tabla | Metrica principal (EchoIDS) | Comparativa / Control |
|---|---|---|
| Clasificacion fina (Fig. 5, B=200) | 96,09% Macro-F1 (34 clases) | Mejor baseline XG-NID: 85,74% (20.000/clase) |
| Clasificacion a nivel de familia (Tabla III) | 98,09% Macro-F1 (8 familias) | XG-NID: 97,64% (160.000 etiquetas 8-class vs. 5.714) |
| Deteccion de desconocidos (Tabla IV) | 95,86 ± 0,09% Macro-F1 binario; 0,960 ± 0,001 PR-AUC | GraphIDS: 95,60 ± 0,19% / 0,958; Anomal-E: 84,86 ± 0,08% / 0,857 |
| Deteccion por ataque desconocido (Fig. 6, 1:1) | 97,18% P / 93,46% R / 95,28% F1 | Los 11 ataques con Recall > 90% (90,14%-96,37%) |
| Atribucion agentica RAG (Tabla VI y API en vivo) | 98,08% flow F1 / 97,83% window F1 / 11/11 event acc | Vanilla RAG: 88,35% flow (82,38% window); LLM-only: 80,07% |
| Rechazo fuera de KB (LOO, 95 ventanas, gate estricto) | 87,79% rechazo macro por ventana (10/11 eventos) | Evita auto-registro erroneo |
| Prompt injection indirecta (25 ventanas / 75 ensayos) | 0,0% ASR, 93,3% Acc (70/75, 2,7% abstencion) | Raw-payload RAG sin defensa: 44,0% ASR (52,0%/48,0%/32,0%), 52,0% Acc |
| Registro few-shot (Tabla VII, M=10) | 92,02% New-Class Macro-F1 (E2E) | 45-class Known Macro-F1: 95,37% (-0,72); confusion CoAP <= 3,61% |
| Ablation del objetivo de entrenamiento (Fig. 7, B=200) | 96,09% (Semi-Hard Triplet) | CE+Softmax 59,76%; CE+Proto 65,17%; ProtoNet 80,55%; SupCon 81,49% |
| Ablation del rechazador open-set (Sec. V-E, 5 runs) | 95,86% Macro-F1 binario / 0,960 PR-AUC | EVT/OpenMax sobre el mismo HGNN congelado: 90,38% / 0,894 |
| Ablation de contexto rodante (Sec. V-E, 87 -> 59 dims) | 81,89% Macro-F1 global | BruteForce 98,12%, Spoofing 93,14%, WebBased 90,76% |
| Throughput por lotes (batch=256, 850 prototipos) | 2.664 flujos/s (GPU) / 2.136 flujos/s (CPU 16 hilos) | Prototype matching: 4.822 flujos/s (0,21 ms/flujo) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto ocupa 0,1 GB en disco y el modelo pequeno puede ejecutarse en CPU de 16 hilos a 2.136 flujos/s.
- GPU recomendadas: no disponible; los datos publicados de throughput solo indican GPU (2.664 flujos/s con batch=256 y 850 prototipos) sin especificar modelo concreto.
- Cabe en GPU de consumo: no se confirma en la informacion disponible; por tamano del checkpoint (0,1 GB) es plausible, pero no hay datos que lo acrediten.
- Opciones de despliegue: ejecucion directa con Python via `pip install -r requirements.txt` y los scripts de `echoids/` y `scripts/`; el flujo agentico admite `--dry-run` offline o replay en vivo con `DEEPSEEK_API_KEY` (DeepSeek-V4.1-Flash). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,21 ms/flujo en el emparejamiento de prototipos; 2.664 flujos/s en GPU y 2.136 flujos/s en CPU de 16 hilos a batch=256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoIDS (este artefacto) | no disponible | Deteccion IoT 34 clases; grafo de flujo | 96,09% Macro-F1 fina; 95,86% binaria; 87,79% rechazo macro | no disponible | Hugging Face |
| XG-NID (baseline citado) | no disponible | Clasificacion 8 familias IoT | 85,74% Macro-F1 fina (20.000/clase); 97,64% familia (160.000 etiquetas) | no disponible | no disponible |
| GraphIDS (baseline citado) | no disponible | Deteccion de anomalias en red | 95,60 ± 0,19% Macro-F1 binario; 0,958 PR-AUC | no disponible | no disponible |
| Anomal-E (baseline citado) | no disponible | Deteccion de anomalias en red | 84,86 ± 0,08% Macro-F1 binario; 0,857 PR-AUC | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan sesgos especificos del modelo en la informacion disponible.
- Riesgo de alucinacion: en la parte agentica, el LLM (DeepSeek-V4.1-Flash) puede generar atribuciones erroneas si no se combina con el gate de rechazo fuera de KB; los experimentos muestran 87,79% de rechazo, no 100%, por lo que existe un 12,21% de ventanas no rechazadas.
- Limitaciones de contexto: la deteccion se basa en un contexto rodante de 87 dimensiones que, al reducirse a 59, cae a 81,89% Macro-F1; la ventana y la composicion de features afectan significativamente al rendimiento. La confusion CoAP llega hasta 3,61%.
- Restricciones de licencia: no disponible; no se declara licencia, por lo que el uso comercial no esta autorizado explicitamente en la informacion proporcionada.
- Restriccion de idioma: no disponible.
- Requiere acceso a API externa (DeepSeek-V4.1-Flash) para el modo en vivo; el modo offline `--dry-run` cubre solo la extraccion determinista y la recuperacion, no la generacion de atribucion.
- El repositorio incluye solo un subconjunto de verificacion (849 grafos conocidos + 344 desconocidos); las cifras completas del articulo (13.269 conocidos + 9.571 desconocidos) requieren apuntar a los splits completos de CICIoT2023.
- Sin datos sobre cuantizaciones, idiomas ni parametros, lo que impide estimar costes de despliegue o rendimiento en otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/leshengzhang/EchoIDS
- Paper (referenciado en la model card): *"EchoIDS: Towards Label-Efficient and Fine-Grained Self-Improving IoT Intrusion Detection"*, IEEE Internet of Things Journal (Lesheng Zhang, Yu Sun, Gaojian Xiong, Jianwei Liu — Beihang University); DOI no disponible en la informacion proporcionada.
- Repositorio de codigo: no disponible como URL separada; el contenido esta en el propio repositorio de Hugging Face (carpetas `echoids/`, `scripts/`, `assets/`, `agentic_rag/`).
- Demos: no disponibles.
