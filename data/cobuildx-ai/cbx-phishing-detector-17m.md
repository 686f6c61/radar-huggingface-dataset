# CobuildX-AI/cbx-phishing-detector-17M

## Resumen

cbx-phishing-detector-17M es un clasificador de texto en ingles para detectar phishing y spam en correos electronicos y SMS, desarrollado por CobuildX-AI. El modelo recibe un mensaje (asunto y cuerpo, o el texto de un SMS) y devuelve una de tres etiquetas: `legitimate`, `spam` o `phishing_scam`, agrupando en esta ultima todas las variantes de fraude (robo de credenciales, facturas falsas, falsos avisos de entrega, estafas de anticipo, premios, inversion y romance).

Se trata de un fine-tuning del encoder Ettin de 17M parametros (jhu-clsp/ettin-encoder-17m), una arquitectura ModernBERT, sobre datos propios del autor. Con 16,8M parametros y un contexto maximo de 512 tokens, esta disenado para inferencia muy barata: unos 4 ms por texto corto y 25 ms por texto completo de 512 tokens en CPU de 8 hilos en fp32.

Su relevancia practica esta en el diseno orientado a produccion: incorpora puntos de operacion calibrados (1%, 2% y 3% de falsos positivos) y una regla de decision por umbrales configurable, lo que permite ajustar el equilibrio entre recall y falsas alarmas segun el caso de uso. Existe una variante mayor de 68M parametros de la misma familia con mejor rendimiento en datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/ettin-encoder-17m |
| Parametros totales | 16.798.211 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (texto mas largo se trunca) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones GGUF/ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin de 17M parametros, una implementacion de la familia ModernBERT orientada a textos cortos y eficiencia computacional. Sobre esa base se anade una cabeza de clasificacion de tres clases (`legitimate`, `spam`, `phishing_scam`) y se realiza un fine-tuning supervisado sobre un corpus propio de mensajes de correo y SMS.

Los datos de entrenamiento no se detallan en la informacion disponible (numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO). La model card si indica que durante el preprocesado se sustituyen datos personales por marcadores como `[NAME]`, `[EMAIL]` y `[PHONE]`, lo que reduce el riesgo de memorizar informacion identificativa. La innovacion tecnica destacable no esta en la arquitectura sino en el sistema de decision: la etiqueta final no es simplemente el argmax, sino una regla de umbrales en `cbx_config.json` que prioriza `phishing_scam` si su score supera el umbral de phishing, luego `spam` si supera el de spam y, en caso contrario, `legitimate`. Los umbrales se calibran sobre validacion para fijar tasas de falsos positivos del 1%, 2% (por defecto) y 3%.

## Capacidades

- Clasificacion de texto en tres clases (`legitimate`, `spam`, `phishing_scam`) para correo electronico y SMS en ingles.
- Deteccion de phishing de credenciales, facturas y entregas falsas, avisos de suspension de cuenta, estafas de anticipo, premios, inversion y romance.
- Distincion entre spam promocional abierto (sin enganno) y fraude con intencion de enganar.
- Procesamiento de asunto y cuerpo de correo mediante el formato `"Subject: <subject>\n\n<body>"`, con enlaces incluidos en el texto.
- Clasificacion por lotes: acepta una lista de textos y devuelve una lista de resultados.
- Soporte de multiples puntos de operacion (1%, 2%, 3%) ajustables en tiempo de carga o mediante `use_operating_point`.
- Manejo de placeholders de datos personales (`[NAME]`, `[EMAIL]`, `[PHONE]`) y de nombres y direcciones reales.
- Indicador de truncamiento (`"truncated": True`) cuando el texto supera los 512 tokens.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Filtrado de phishing en pasarelas de correo: el modelo se situa como clasificador previo o complementario al filtro antispam existente, con el punto de operacion al 1% para minimizar falsos positivos en bandejas corporativas.
- Moderacion de SMS en plataformas de mensajeria: su latencia de 4 ms por texto corto en CPU permite clasificar en tiempo real cada SMS entrante sin GPU dedicada.
- Alertas de seguridad para usuarios finales: al etiquetar como `phishing_scam` mensajes con avisos de cuota de buzon o entregas fallidas, se puede mostrar un aviso contextual al usuario antes de que pulse un enlace.
- Analisis de bandejas historicas: procesamiento por lotes de correos almacenados para identificar campanas de phishing o spam que pasaron los filtros y priorizar su revision.
- Enriquecimiento de pipelines de threat intelligence: clasificar muestras de correo recopiladas de buzon honeypot para separar fraude dirigido de promocion masiva antes del analisis manual.
- Deteccion en dispositivos con recursos limitados: con 16,8M parametros y unos 0,1 GB de repositorio, puede ejecutarse en CPU en entornos sin GPU, como servidores de correo pequenos o appliances.
- Clasificacion de SMS en aplicaciones moviles o servicios de verificacion: el coste de inferencia permite integrarlo en flujos de alta volumetria con presupuesto de computo bajo.

## Benchmarks y rendimiento

Macro F1 sobre el conjunto de mensajes reales (6.349 mensajes nunca vistos en entrenamiento: Enron, SpamAssassin, corpus de phishing de Jose Nazario de 2025 y test de UCI SMS Spam Collection) y sobre 600 casos generados dificiles, en el punto de operacion por defecto del 2%:

| Modelo | Mensajes reales (macro F1) | Casos generados dificiles (macro F1) |
|---|---:|---:|
| 68M (misma familia) | 0.819 | 1.000 |
| **este modelo (17M)** | 0.785 | 0.999 |

F1 por etiqueta en mensajes reales: `legitimate` 0.93, `spam` 0.63, `phishing_scam` 0.80.

Puntos de operacion en mensajes reales (recall / precision de `phishing_scam` / tasa de falsos positivos medida):

| Modelo | 1% | 2% | 3% |
|---|---:|---:|---:|
| 68M (misma familia) | 0.83 / 0.87 / 1.6% | 0.87 / 0.84 / 2.5% | 0.89 / 0.80 / 3.5% |
| **este modelo (17M)** | 0.69 / 0.91 / 0.8% | 0.75 / 0.85 / 1.8% | 0.78 / 0.81 / 2.8% |
| cybersectony/phishing-email-detection-distilbert_v2.4.1 (2 clases, sin spam) | 0.30 / 0.42 / 0.9% | 0.42 / 0.47 / 1.6% | 0.54 / 0.50 / 2.9% |

## Requisitos de hardware

- VRAM estimada: el modelo ocupa aproximadamente 67 MB en fp32 (16,8M parametros x 4 bytes) y unos 34 MB en fp16; la huella completa con tokenizador y cabecera ronda los 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere modelos de gama alta. Funciona en A100, H100, RTX 4090 o GPUs integradas sin problema.
- Cabe en cualquier GPU de consumo, e incluso en CPU. El autor reporta 4 ms por texto de 63 tokens y 25 ms por texto de 512 tokens en CPU de 8 hilos en fp32.
- Opciones de despliegue: transformers (libreria nativa), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles (tag `endpoints_compatible`) y el paquete propio `cbx_phishing` con la clase `PhishingDetector`. No se documentan pesos GGUF ni soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no se publican cifras de throughput en GPU; en CPU la latencia por texto es de milisegundos, lo que permite decenas o cientos de clasificaciones por segundo por hilo segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 reales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-phishing-detector-17M | 16,8M | 512 | 0.785 | Apache 2.0 | Hugging Face |
| cbx-phishing-detector-68M (misma familia) | 68M (aprox.) | no disponible | 0.819 | Apache 2.0 | Hugging Face |
| cybersectony/phishing-email-detection-distilbert_v2.4.1 | no disponible (DistilBERT) | no disponible | no disponible (solo recall/precision de phishing) | no disponible | Hugging Face |

El modelo de cybersectony es de dos clases (phishing frente a no phishing, sin etiqueta de spam), por lo que su comparacion directa es limitada; en los puntos de operacion reportados su recall de phishing es notablemente inferior (0,42 frente a 0,75 al 2%).

## Limitaciones y advertencias

- Solo soporta ingles; mensajes en otros idiomas no estan cubiertos por el entrenamiento declarado.
- Contexto limitado a 512 tokens; los mensajes mas largos se truncan y pierden informacion, lo que puede degradar la clasificacion.
- El F1 de la clase `spam` es bajo (0,63), muy inferior al de `legitimate` (0,93) y `phishing_scam` (0,80); el modelo confunde con facilidad promocion masiva con correo legitimo o con fraude.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y falsos negativos: la tasa de falsos positivos medida en el test real supera ligeramente la nominal en algunos puntos (1,8% al 2%, 2,8% al 3%).
- El phishing y el scam se agrupan en una sola etiqueta, por lo que no se distingue el tipo de fraude.
- La evaluacion se apoya en parte en casos generados; el rendimiento en campanas nuevas y no representadas en el corpus puede ser inferior.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a la seccion "Intended use and disclaimer" de la model card, que debe revisarse antes de desplegar en produccion.
- No dispone de mecanismos de explicabilidad ni de puntuaciones por fragmento; solo devuelve probabilidades por etiqueta.
- El modelo es pequeno (16,8M parametros); para entornos con mayor volumen de fraude sofisticado, la variante de 68M ofrece mejor macro F1 en datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-phishing-detector-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Modelo comparable citado en la evaluacion: https://huggingface.co/cybersectony/phishing-email-detection-distilbert_v2.4.1
- Repositorio de ejemplo y paquete `cbx_phishing`: referenciado en la model card (`requirements.txt`, `example.py`); URL no disponible en la informacion proporcionada.
