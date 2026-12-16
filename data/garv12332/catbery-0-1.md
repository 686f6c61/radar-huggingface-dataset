# garv12332/catbery-0.1

## Resumen

Catbery 0.1 es un modelo de clasificación tabular binaria orientado a la detección de intrusiones en telemetría de monitorización de pacientes en entornos de Internet de las Cosas Médicas (IoMT). Lo desarrolla el usuario garv12332 y se presenta como un prototipo de investigación asociado al artículo "Secure Healthcare IoT Data Using AI: A Smart Approach to Protect Patient Data from Cyber Attacks", atribuido a la investigadora Mona Choudhary. El problema que aborda es distinguir flujos de red normales frente a ataques (spoofing y alteración de datos) combinando características de red con signos vitales del paciente.

Técnicamente es un transformer encoder-only muy pequeño (105.602 parámetros entrenables, checkpoint de 0,61 MB) con un tokenizador de características por columna, entrenado sobre el conjunto de datos WUSTL-EHMS-2020. Se despliega en un pipeline de dos etapas: un filtro XGBoost resuelve los flujos de alta confianza en menos de un milisegundo y el transformer solo interviene en la zona gris (0,25 < p < 0,85), donde además genera atribuciones de atención por característica. Su relevancia actual radica en que demuestra un enfoque ligero, explicable y desplegable en hardware modesto para seguridad en dispositivos médicos conectados, aunque con un alcance experimental muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only con FeatureTokenizer (3 bloques Pre-LayerNorm, d_model=64, 4 cabezas, dim_feedforward=128, GELU, dropout=0,15) más filtro XGBoost en etapa 1 |
| Parametros totales | 105.602 parámetros entrenables (0,6149 MB el fichero del transformer); el XGBoost ocupa 0,2873 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificación por flujo individual de 38 características, sin ventana temporal) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiqueta de idioma del repositorio); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (librería pytorch); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El componente principal, `CatberyDecisionTransformer`, es un transformer encoder-only construido desde cero en PyTorch. Recibe 38 características: 30 de flujo de red del conjunto Argus y 8 biométricas del paciente (Temp, SpO2, Pulse_Rate, SYS, DIA, Heart_rate, Resp_Rate y ST). Se eliminaron 5 columnas identificadoras o atajo (SrcAddr, DstAddr, SrcMac, DstMac y Packet_num) para evitar fuga de información. Un `FeatureTokenizer` proyecta linealmente cada característica a un token de 64 dimensiones, se antepone un token [CLS] aprendible y la secuencia pasa por 3 bloques de atención Pre-LayerNorm. La cabeza de salida es una clasificación binaria (Normal frente a Attack) y el modelo expone además los pesos de autoatención del [CLS] normalizados como atribución de características mediante `predict_with_explanation`.

El entrenamiento se realizó sobre WUSTL-EHMS-2020 (16.318 filas: 14.272 normales y 2.046 ataques, de los cuales 1.124 son spoofing y 922 alteración de datos), con partición estratificada 70/15/15 que deja 2.448 flujos de test no vistos. En Apple Silicon (dispositivo mps) se ejecutaron 25 épocas y se seleccionó el mejor checkpoint de validación en la época 20. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO (no aplica a un modelo de clasificación). La innovación destacable es el pipeline híbrido de dos etapas: XGBoost resuelve los flujos con p ≤ 0,25 o p ≥ 0,85 y el transformer solo procesa la zona incierta, lo que reduce el coste medio a 0,0970 ms por flujo con un 99,96 % de tráfico resuelto en etapa 1.

## Capacidades

- Clasificación binaria tabular de flujos IoMT en normal frente a ataque.
- Detección de dos tipos de ataque presentes en el dataset: spoofing y alteración de datos.
- Explicabilidad por atribución: devuelve pesos de autoatención del token [CLS] que señalan las características más contribuyentes (`predict_with_explanation`).
- Filtrado rápido de alta confianza mediante el XGBoost integrado en la etapa 1.
- Procesamiento de características heterogéneas: red (30 variables Argus) y biométricas (8 variables clínicas).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingües: no aplica (no procesa lenguaje natural).

## Casos de uso

- Monitorización de pacientes conectados en hospital: el pipeline clasifica cada flujo de telemetría como normal o ataque, de modo que el personal puede recibir alertas ante intentos de spoofing o manipulación de signos vitales con una latencia media inferior a 0,1 ms por flujo cuando el XGBoost resuelve la etapa 1.
- Detección de intrusos en redes IoMT: el modelo combina 30 características de flujo Argus con biométricos, lo que permite identificar tráfico anómalo que un IDS puramente de red no captaría por no correlacionarlo con el estado clínico del paciente.
- Sistemas de alerta explicables para auditoría clínica: la salida de atribución por atención permite justificar cada alerta indicando qué variables (por ejemplo SpO2 o Pulse_Rate) pesaron más en la decisión, algo útil en entornos regulados donde se exige trazabilidad.
- Prototipado académico de seguridad en dispositivos médicos: al ocupar 0,61 MB y 105.602 parámetros, el modelo se puede entrenar y evaluar en un portátil con Apple Silicon o una GPU de consumo, lo que facilita la reproducción de experimentos sobre WUSTL-EHMS-2020.
- Filtro previo en pasarelas edge de bajo consumo: la etapa 1 XGBoost (0,2873 MB, 0,1675 ms por flujo) puede ejecutarse en gateways con recursos limitados y delegar solo el 0,04 % del tráfico al transformer.
- Evaluación comparativa de modelos tabulares en ciberseguridad sanitaria: sirve como línea base de referencia con métricas publicadas (exactitud 0,9481, macro-F1 0,8552, ROC-AUC 0,9103) para contrastar enfoques alternativos en el mismo conjunto de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre WUSTL-EHMS-2020 con partición sin fuga (2.448 flujos de test no vistos, 5 columnas identificadoras eliminadas), entrenamiento en Apple Silicon (mps), 25 épocas, mejor checkpoint en la época 20:

| Modelo | Accuracy | Precision | Recall | Macro-F1 | ROC-AUC | FPR | Huella / Velocidad |
|---|---|---|---|---|---|---|---|
| Etapa 1: XGBoostBaseline | 0,9481 | 1,0000 | 0,5863 | 0,8552 | 0,9103 | 0,0000 | 0,2873 MB / 0,1675 ms por flujo |
| Etapa 2: Catbery 0.1 (PyTorch) | 0,9404 | 0,9600 | 0,5472 | 0,8320 | 0,8868 | 0,0033 | 105.602 parámetros (0,6149 MB) / 1,6511 ms por flujo |
| Híbrido de dos etapas (0,25 / 0,85) | 0,9481 | 1,0000 | 0,5863 | 0,8552 | 0,9103 | 0,0000 | 99,96 % etapa 1 / 0,04 % etapa 2 / 0,0970 ms por flujo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (0,6149 MB) y los 105.602 parámetros, la huella en memoria es mínima y cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no se especifican; el autor reporta entrenamiento e inferencia en Apple Silicon con backend mps. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) o incluso CPU es suficiente para un modelo de este tamaño.
- Cabe en GPU consumer: sí, con amplio margen; el cuello de botella no es la memoria sino el coste por flujo del pipeline.
- Opciones de despliegue: PyTorch (librería declarada) para el transformer y XGBoost para la etapa 1; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador tabular.
- Latencia y throughput estimados: 0,1675 ms por flujo en etapa 1 (XGBoost), 1,6511 ms por flujo en etapa 2 (transformer) y 0,0970 ms por flujo en el pipeline híbrido, con un 99,96 % del tráfico resuelto en etapa 1 y un 0,04 % en etapa 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (WUSTL-EHMS-2020) | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Catbery 0.1 (híbrido) | 105.602 + XGBoost | No aplica (flujo único) | 0,8552 | 0,9103 | MIT | Hugging Face (garv12332/catbery-0.1) |
| Catbery 0.1 (transformer solo) | 105.602 | No aplica (flujo único) | 0,8320 | 0,8868 | MIT | Hugging Face |
| XGBoostBaseline (etapa 1) | No disponible | No aplica | 0,8552 | 0,9103 | MIT (incluido en el repo) | Incluido en el pipeline |

No se dispone en la información proporcionada de resultados de otros modelos comparables de detección de intrusiones en WUSTL-EHMS-2020, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Prototipo de investigación: el propio autor indica que está destinado a evaluación académica y demostraciones educativas, no certificado como dispositivo médico clínico independiente.
- Alcance de flujo único: la versión 0.1 evalúa instantáneas aisladas de 38 características; no detecta derivas lentas y sigilosas de signos vitales distribuidas en varios paquetes consecutivos (el autor lo señala como motivación para una futura versión 0.2 con ventanas temporales).
- Recall moderado: 0,5863 en el pipeline híbrido y 0,5472 en el transformer solo, lo que implica que una fracción significativa de ataques no se detecta; la precisión de 1,0000 se obtiene a costa de ese recall.
- Evaluación sobre un único dataset: todos los resultados proceden de WUSTL-EHMS-2020 con una partición concreta; no hay evidencia de generalización a otros entornos IoMT ni a otros tipos de ataque.
- Advertencia sobre comparaciones: los resultados son inferiores a estudios que dejan identificadores IP, MAC o número de paquete en el entrenamiento; esas columnas se eliminaron deliberadamente para medir generalización realista.
- Sin capacidades generativas ni multilingües: no debe usarse para tareas de texto, código o razonamiento; el etiquetado de idioma inglés es meramente administrativo.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el dataset tiene un fuerte desbalance (14.272 normales frente a 2.046 ataques), lo que condiciona el rendimiento en la clase ataque.
- Restricciones de licencia: MIT permite uso comercial y modificación con atribución; aun así, la naturaleza experimental y la falta de certificación clínica desaconsejan su uso en producción sanitaria sin validación adicional.
- Caveat de producción: el modelo depende de un pipeline de dos etapas y de umbrales fijados manualmente (0,25 / 0,85); un cambio en la distribución de tráfico puede degradar el reparto entre etapas y la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/garv12332/catbery-0.1
- Artículo citado en la model card: "Secure Healthcare IoT Data Using AI: A Smart Approach to Protect Patient Data from Cyber Attacks" (Mona Choudhary); no se proporciona URL en la información disponible.
- Conjunto de datos WUSTL-EHMS-2020: no se proporciona URL en la información disponible.
- Repositorio de código (`catbery/model.py`, `catbery/pipeline.py`): referenciado en la model card, sin URL pública en la información disponible.
