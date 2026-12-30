# leshengzhang/EchoIDS

## Resumen

EchoIDS es un artefacto de reproducibilidad publicado por Lesheng Zhang, Yu Sun, Gaojian Xiong y Jianwei Liu (Universidad de Beihang) asociado al manuscrito del *IEEE Internet of Things Journal* titulado "EchoIDS: Towards Label-Efficient and Fine-Grained Self-Improving IoT Intrusion Detection". No es un modelo de lenguaje generativo al uso, sino un sistema de deteccion de intrusiones para trafico IoT que combina un codificador de red neuronal de grafos heterogenea (HGNN) entrenado con aprendizaje metrico por tripletas semi-duras y una memoria de prototipos multi-representante por medoides, junto con un flujo de atribucion basado en RAG agentico sobre una base de conocimiento CTI anotada con MITRE ATT&CK.

El repositorio incluye dos mitades: el lado de modelo pequeno (codificador HGNN congelado tras el entrenamiento, memoria de prototipos con votacion k=5 ponderada por distancia, umbrales por clase basados en el percentil 98 y registro few-shot de clases nuevas con M=10 muestras) y el lado de RAG agentico y seguridad (extraccion determinista de evidencia de trafico, recuperacion top-5 ponderada por IDF sobre 85 entradas CTI, flujo multi-agente de atribucion y verificacion, y evaluacion de robustez frente a inyeccion indirecta de prompts). Es relevante porque aborda dos problemas practicos del despliegue real de IDS en IoT: la escasez de etiquetas para ataques nuevos y la atribucion fiable de eventos emergentes sin confiar ciegamente en un LLM.

El tamano del repositorio es de 0,1 GB y no se declara una arquitectura de LLM, numero de parametros ni ventana de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador HGNN (grafo heterogeneo) con memoria de prototipos; agente RAG sobre modelo externo DeepSeek-V4.1-Flash |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | checkpoint.pt y memory.npz (PyTorch / NumPy); no se indica GGUF ni safetensors |

Otras constantes tecnicas declaradas: muestreo balanceado PK con B=200, memoria de R=25 medoides por clase, votacion k=5 ponderada por distancia, umbrales por clase en el percentil 98 y registro de clases nuevas con M=10 muestras.

## Arquitectura y entrenamiento

El componente central es un codificador HGNN que convierte capturas PCAP o CSV en grafos heterogeneos usando unicamente carga util de capa de transporte (descarta IP, MAC y TTL), congelado tras el entrenamiento. Se entrena con una funcion de perdida de tripletas semi-duras con muestreo balanceado por clase (B=200). Sobre el espacio de representaciones se construye una memoria de prototipos mediante seleccion R-medoids (R=25) y se aplica clasificacion con votacion k=5 ponderada por distancia mas un umbral por clase derivado del percentil 98 de las distancias. El mecanismo de rechazo open-set se evaluo frente a alternativas EVT y OpenMax.

El lado agentico comprende un extractor determinista de evidencia de trafico (esquema definido en evidence_schema.md y evidence_example.json), un recuperador top-5 sobre una base de conocimiento de 85 entradas CTI anotadas con MITRE ATT&CK, e un flujo de dos agentes (Atribucion y Verificacion) que puede ejecutarse en modo offline (`--dry-run`) o en vivo mediante la API de DeepSeek-V4.1-Flash. Se incluyen dos baterias adicionales: rechazo fuera de la base de conocimiento (leave-one-out sobre 95 ventanas) y robustez a inyeccion indirecta de prompts sobre 25 ventanas HTTP, MQTT y CoAP (75 ensayos). No se declara el numero de tokens de entrenamiento ni la composicion del dataset, y no se menciona RLHF ni DPO porque el modelo no es un LLM ajustado.

## Capacidades

- Clasificacion fina de trafico IoT en 34 clases (96,09 % Macro-F1 declarado) y clasificacion a nivel de familia en 8 clases (98,09 % Macro-F1).
- Deteccion open-set: separar trafico conocido de desconocido con 95,86 % Macro-F1 binaria y 0,960 PR-AUC.
- Rechazo de desconocidos con umbral por clase (percentil 98) y comparacion frente a EVT/OpenMax.
- Registro few-shot de clases nuevas con M=10 muestras y evaluacion de 45 clases (92,02 % F1 en clase nueva, 95,37 % F1 en clase conocida).
- Recuperacion de conocimiento CTI anotado con MITRE ATT&CK e IDF top-5 determinista.
- Atribucion agentica de ataques con verificacion: 98,08 % F1 a nivel de flujo, 97,83 % F1 a nivel de ventana y 11/11 de precision de evento en ataques emergentes.
- Rechazo fuera de la base de conocimiento: 87,79 % de rechazo macro a nivel de ventana (10/11 eventos rechazados).
- Defensa frente a inyeccion indirecta de prompts: 0,0 % de tasa de exito de ataque (ASR) y 89,3 % de acierto en 75 ensayos.
- Modo de ejecucion offline sin clave API mediante `--dry-run` para verificar extraccion y recuperacion.

## Casos de uso

- Deteccion de intrusiones en entornos IoT industriales: el pipeline HGNN clasifica flujos de trafico en 34 clases finas y 8 familias con alta Macro-F1, siendo adecuado para supervision de red donde apenas existan etiquetas por clase, gracias al aprendizaje metrico por tripletas.
- Deteccion de ataques desconocidos en produccion: el rechazo open-set con 95,86 % Macro-F1 binaria permite marcar flujos que no encajan en las clases conocidas y derivarlos a analisis humano sin reentrenar todo el clasificador.
- Registro rapido de variantes de ataque nuevas: el flujo few-shot con M=10 muestras consigue 92,02 % F1 sobre clases nuevas, util en operaciones SOC donde llegan variantes nuevas cada semana o cada mes.
- Atribucion asistida por agentes con evidencia CTI: el flujo de dos agentes (Atribucion y Verificacion) sobre la base de 85 entradas MITRE ATT&CK anotadas proporciona 98,08 % F1 a nivel de flujo, lo que sirve como borrador verificable para un analista humano en informes incidentales.
- Despliegue en dispositivos edge o gateways: con throughput de hasta 2.664 flujos/s en GPU o 2.136 flujos/s en CPU de 16 hilos, el componente de deteccion puede ejecutarse sobre hardware modesto sin llamadas a LLM.
- Evaluacion de robustez frente a inyeccion de prompts en entornos adversarios: la bateria incluida (25 ventanas, 75 ensayos, 0 % ASR) permite testear defensas en el pipeline de atribucion antes de ponerlo en produccion con un LLM externo.
- Reproducibilidad de articulos academicos en seguridad: el repositorio incluye checkpoint, memoria, datos representativos y scripts para reproducir las figuras y tablas del articulo publicado en IEEE IoT Journal.

## Benchmarks y rendimiento

| Benchmark / tabla | Metrica EchoIDS | Comparacion |
|---|---|---|
| Clasificacion fina (Fig. 5, B=200) | 96,09 % Macro-F1 (34 clases) | Mejor linea base XG-NID: 85,74 % |
| Clasificacion a nivel de familia (Tabla III) | 98,09 % Macro-F1 (8 familias) | XG-NID: 97,64 % |
| Deteccion de desconocidos (Tabla IV) | 95,86 ± 0,09 % Macro-F1 binaria; 0,960 PR-AUC | GraphIDS: 95,60 %; Anomal-E: 84,86 % |
| Deteccion por ataque (Fig. 6) | 97,18 % P / 93,46 % R / 95,28 % F1 | 11/11 ataques con recall > 90 % |
| Atribucion agentica (Tabla VI) | 98,08 % flow F1; 97,83 % window F1; 11/11 eventos | Vanilla RAG: 88,35 % flow; solo LLM: 80,07 % |
| Rechazo fuera de KB (LOO, 95 ventanas) | 87,79 % macro rechazo (10/11 eventos) | No aplica |
| Inyeccion indirecta (75 ensayos) | 0,0 % ASR, 89,3 % acierto | RAG sin defensa: 14,7 % ASR; Inj-B 44,0 % |
| Registro few-shot (Tabla VII, M=10) | 92,02 % Macro-F1 nueva clase | Clase conocida 45-clase: 95,37 % |
| Ablacion de funcion de perdida (Fig. 7) | 96,09 % (triplet semi-dura) | CE+Softmax: 59,76 %; ProtoNet: 80,55 %; SupCon: 81,49 % |
| Ablacion de rechazo open-set | 95,86 % Macro-F1; 0,960 PR-AUC | EVT/OpenMax: 90,38 % / 0,894 |
| Throughput batch=256 (850 prototipos) | 2.664 flujos/s GPU; 2.136 flujos/s CPU 16 hilos | Matching de prototipos: 4.822 flujos/s |

## Requisitos de hardware

- Para el componente HGNN + memoria de prototipos: no se declara VRAM especifica; el rendimiento medido indica que puede ejecutarse tanto en GPU como en CPU de 16 hilos (2.136 flujos/s).
- No se indican GPU recomendadas en la informacion proporcionada; por el tamano del artefacto (0,1 GB) no parece requerir GPU de gama alta.
- Cabe en GPU de consumo sin datos de compatibilidad especificos, no disponibles.
- Opciones de despliegue documentadas: ejecucion local via Python con `requirements.txt`, modos offline (`--dry-run`) o en linea con la API de DeepSeek-V4.1-Flash mediante `DEEPSEEK_API_KEY`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, porque el modelo base no es un LLM servible por esos motores.
- Latencia declarada: 0,21 ms por flujo en la fase de matching de prototipos; throughput de 2.664 flujos/s en GPU y 2.136 flujos/s en CPU de 16 hilos en configuracion batch=256 con 850 prototipos.

## Comparativa con modelos similares

| Modelo | Enfoque | Resultado reportado | Licencia | Disponibilidad |
|---|---|---|---|---|
| EchoIDS | HGNN + memoria de prototipos + RAG agentico | 96,09 % Macro-F1 fino; 95,86 % binaria | No disponible | Hugging Face: leshengzhang/EchoIDS |
| XG-NID | Linea base de grafo para deteccion IoT | 85,74 % Macro-F1 fino; 97,64 % familia | No disponible | Referenciado en el articulo |
| GraphIDS | Deteccion open-set en grafos | 95,60 % Macro-F1 binaria; 0,958 PR-AUC | No disponible | Referenciado en el articulo |
| Anomal-E | Deteccion de anomalias en redes | 84,86 % Macro-F1 binaria; 0,857 PR-AUC | No disponible | Referenciado en el articulo |

No se dispone de datos adicionales de modelos comparables fuera de estos controles incluidos en el articulo.

## Limitaciones y advertencias

- Es un artefacto de investigacion con 0 descargas y 0 likes; el mantenimiento y soporte no estan garantizados.
- No se declara licencia en la informacion proporcionada, por lo que el uso comercial queda sin autorizacion explicita hasta contactar con los autores.
- No se especifican idiomas soportados ni contexto, porque no es un modelo de lenguaje; la columna correspondiente debe interpretarse en el marco del flujo RAG.
- El flujo RAG en vivo depende de un LLM externo (DeepSeek-V4.1-Flash) y de una clave API; el modo offline solo verifica extraccion y recuperacion, no la atribucion completa.
- La evaluacion de inyeccion de prompts cubre 75 ensayos HTTP/MQTT/CoAP; no hay garantia frente a ataques fuera de esas ventanas o vectores.
- La deteccion open-set depende de umbrales calibrados con el percentil 98 sobre datos de entrenamiento; la deriva del trafico en produccion puede exigir recalibracion.
- No se documentan sesgos especificos, aunque el preprocesado descarta IP, MAC y TTL, lo que puede limitar atribucion a nivel de host.
- La comparativa con EVT/OpenMax y con las lineas base se basa en resultados propios del articulo; no hay replicaciones independientes publicadas en la informacion recibida.

## Enlaces

- Hugging Face: https://huggingface.co/leshengzhang/EchoIDS
- Manuscrito asociado: "EchoIDS: Towards Label-Efficient and Fine-Grained Self-Improving IoT Intrusion Detection", IEEE Internet of Things Journal (autores: Lesheng Zhang, Yu Sun, Gaojian Xiong, Jianwei Liu; Beihang University). No se proporciona DOI ni URL del paper en la informacion disponible.
- Repositorio de codigo adicional, demos o blogs: no disponibles en la informacion proporcionada.
