# doni24/modern_bert_trained_24

## Resumen

ModernBert_trained_24 (publicado bajo el nombre interno "ModerTraen") es un ajuste fino de `answerdotai/ModernBERT-base` orientado a la clasificación binaria de flujos de red en dos clases: tráfico benigno frente a tráfico malicioso. Lo desarrolla el usuario doni24 y se distribuye con licencia Apache 2.0. El modelo recibe filas de características extraídas con CICFlowMeter (serializadas como pares `nombre=valor` ordenados alfabéticamente) y devuelve una probabilidad de que el flujo sea un ataque, cubriendo un total de 64 tipos de ataque distintos presentes en los conjuntos de datos empleados.

La relevancia práctica reside en su enfoque: en lugar de un modelo tabular clásico o un clasificador específico por dataset, reutiliza un encoder transformer moderno (ModernBERT) con atención de contexto largo y lo entrena como clasificador de texto sobre características de red serializadas. Esto permite integrar la detección de intrusiones en pipelines basados en texto y aprovechar el ecosistema de Hugging Face (tokenizer, `pipeline` de `text-classification`). El autor reporta un ROC-AUC de 0,9948 en el conjunto de test y, con el umbral desplegado de 0,99, una tasa de falsos positivos del 0,13 % y una precisión de 0,995 sobre 50 000 filas de CIC-IDS-Collection.

El modelo tiene 149,6 millones de parámetros, un tamaño de repositorio de 0,6 GB y se entrenó durante una sola época con longitud máxima de 256 tokens y batch de 32 por GPU. Es un modelo pequeño y ligero, apto para inferencia en CPU o GPU de consumo, pero con las limitaciones propias de los datos CIC, generados en laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base, atención bidireccional, sin decoder) |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima usada en entrenamiento; ModernBERT-base soporta hasta 8192, no verificado para este ajuste) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | No disponible (la entrada son características numéricas serializadas, no texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de 149 M de parámetros que sustituye la atención clásica por atención lineal (alternando capas locales y globales) y emplea RoPE con contexto extendido. Sobre esa base se aplica un ajuste fino supervisado de clasificación binaria: la entrada es una fila de características CICFlowMeter serializada como pares `nombre=valor` ordenados y con nombres de columna canonicalizados mediante una función `canon()` y un diccionario de abreviaturas definido en `pcap_config.json`. La salida es una probabilidad de clase maliciosa.

El entrenamiento usó una única época, learning rate 5e-5, longitud máxima de 256 tokens, batch de 32 por GPU y entropía cruzada ponderada por clase. Los datos provienen de siete conjuntos: CIC-DDoS2019, CIC-IDS2017, CIC-IDS-Collection, CSE-CIC-IDS2018, un dataset de intrusiones en CSV y otro de intrusiones de red. El split es aleatorio (`random`) con 124 889 filas de entrenamiento, 20 246 de validación y 111 265 de test, y cubre 64 tipos de ataque. No se documenta uso de RLHF, DPO ni decodificación especulativa; es un ajuste fino supervisado convencional sobre una tarea de clasificación.

## Capacidades

- Clasificación binaria de flujos de red: benigno frente a malicioso, con salida de probabilidad.
- Detección de 64 tipos de ataque, entre ellos DDoS (LOIC, HOIC, Slowloris, GoldenEye, Hulk, Rudy), fuerza bruta (SSH, FTP, web), inyección SQL, XSS, escaneo de puertos, Heartbleed, botnet y ataques DrDoS (DNS, NTP, LDAP, MSSQL, SNMP, UDP, NetBIOS).
- Entrada basada en texto: acepta características CICFlowMeter serializadas, lo que permite usar tokenizers y pipelines estándar de Hugging Face.
- Umbral de decisión ajustable: el autor documenta un umbral desplegado de 0,99 para reducir falsos positivos, frente al 0,198 ajustado en validación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre: es un clasificador, no un modelo generativo.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no aplicables: la entrada son pares clave-valor numéricos, no lenguaje natural.

## Casos de uso

- Detección de intrusiones en red en tiempo casi real: integrado tras un extractor CICFlowMeter, el modelo clasifica cada flujo y dispara alertas cuando la probabilidad supera el umbral de 0,99, lo que según el autor reduce los falsos positivos al 0,13 % en CIC-IDS-Collection.
- Filtrado previo en un SOC: usar el modelo como primera capa de triaje para descartar tráfico benigno y escalar solo los flujos sospechosos a analistas o a sistemas más costosos, aprovechando su bajo coste de inferencia (149 M de parámetros).
- Detección de DDoS volumétrico y de aplicación: los ataques LOIC, HOIC, Slowloris, GoldenEye y Hulk se detectan con tasas superiores al 99,9 % en el conjunto de test, lo que lo hace útil como sensor de mitigación en perímetros.
- Identificación de fuerza bruta y ataques web: SSH Patator, FTP Patator, Brute Force Web, XSS e inyección SQL presentan detecciones por encima del 92 %, adecuado para proteger servicios expuestos.
- Investigación y reproducción de experimentos: al estar basado en ModernBERT y publicar la configuración de serialización (`pcap_config.json`), sirve como línea base reproducible para comparar clasificadores de flujos.
- Prototipado en entornos con recursos limitados: al caber en GPU de consumo y en CPU, permite desplegar un detector funcional en laboratorios, Raspberry Pi o entornos edge sin infraestructura dedicada.
- Análisis forense de capturas PCAP: procesar un PCAP con CICFlowMeter y pasar las filas al modelo para etiquetar sesiones y priorizar la revisión manual.

## Benchmarks y rendimiento

Resultados de test reportados por el autor (umbral ajustado en validación de 0,198, ROC-AUC 0,9948):

| Metrica | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Benign | 0,9202 | 0,9737 | 0,9462 | 30 000 |
| Malicious | 0,9901 | 0,9688 | 0,9793 | 81 265 |
| Macro avg | 0,9551 | 0,9713 | 0,9628 | 111 265 |
| Weighted avg | 0,9712 | 0,9701 | 0,9704 | 111 265 |
| Accuracy | — | — | 0,9701 | 111 265 |

Con el umbral desplegado de 0,99 sobre 50 000 filas de CIC-IDS-Collection: falsos positivos 0,13 %, precisión 0,995, recall 94,9 % (99,3 % excluyendo Infiltration). El autor señala peor rendimiento en DoS lentos y ataques web.

Detección por tipo de ataque (selección; porcentaje detectado y probabilidad media):

| Ataque | n | Detectado % | Prob. media |
|---|---|---|---|
| Infilteration | 3000 | 21,10 | 0,18 |
| Heartbleed | 4 | 50,00 | 0,48 |
| WebDDoS | 10 | 70,00 | 0,53 |
| Portmap | 81 | 87,65 | 0,86 |
| Brute Force Web | 220 | 92,73 | 0,92 |
| SQL Injection | 32 | 96,88 | 0,95 |
| DoS Slowread | 528 | 98,30 | 0,96 |
| Botnet | 3000 | 99,53 | 0,99 |
| DoS Hulk | 3000 | 99,70 | 1,00 |
| DDoS LOIC HTTP | 3000 | 100,00 | 1,00 |
| SSH Bruteforce | 3000 | 100,00 | 1,00 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,6 GB de pesos; en fp16, unos 0,3 GB. Con overhead de activaciones y batch pequeño, menos de 1 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo. Funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe, ONNX Runtime, o exportación a GGUF para llama.cpp/Ollama (no documentada por el autor, requeriría conversión manual). vLLM y TGI no están orientados a clasificación de encoders, aunque podrían servir con adaptaciones.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por tamaño (149 M de parámetros) se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modern_bert_trained_24 | 149,6 M | 256 tokens (entrenamiento) | Clasificación binaria de flujos | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149 M | 8192 tokens | Encoder base, sin ajuste de tarea | Apache 2.0 | Hugging Face |
| Clasificadores tabulares CIC-IDS (Random Forest, XGBoost) | No aplica | No aplica | Clasificación de flujos | Variable | Repositorios académicos |

No se dispone de comparaciones directas de rendimiento con otros modelos en la información proporcionada. La comparación con clasificadores tabulares clásicos es cualitativa: estos últimos suelen superar a los encoders de texto en datos CIC por su mejor ajuste a características numéricas, pero el modelo aquí descrito ofrece la ventaja de integrarse en el ecosistema de transformers.

## Limitaciones y advertencias

- Los conjuntos CIC son generados en laboratorio; el autor advierte que los modelos entrenados con ellos suelen degradar su rendimiento en tráfico real o en otros datasets.
- El split aleatorio produce puntuaciones optimistas; el autor recomienda comprobar los resultados con split por dataset antes de confiar en el modelo en otros entornos.
- Rendimiento débil en Infiltration (21,1 % de detección), Heartbleed (50 %), WebDDoS (70 %) y ataques lentos; el recall global con umbral 0,99 baja al 94,9 %.
- El umbral desplegado (0,99) prima la precisión sobre el recall; ajustarlo cambia el equilibrio y debe recalibrarse en el dominio objetivo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea (falsos positivos y negativos) en tráfico fuera de distribución.
- Dependencia fuerte del extractor de características: la serialización debe coincidir con `canon()` y `pcap_config.json`; un cambio en el orden o en los nombres de columna invalida la entrada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 28 descargas y 0 likes, por lo que no hay validación comunitaria.
- Idiomas no aplicables; no se documenta comportamiento multilingüe porque la entrada no es texto natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doni24/modern_bert_trained_24
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: no disponible en la información proporcionada
- Repositorio del autor o demo: no disponible en la información proporcionada
- Documentación de CICFlowMeter y datasets CIC: no disponible en la información proporcionada
