# japan-opendata/ja-phish-guard-v2

## Resumen

ja-phish-guard-v2 es un modelo de clasificación de texto en japonés desarrollado por japan-opendata para la detección de phishing, fraude y spam en correos corporativos y notificaciones internas. Se trata de la versión 2.0 de un clasificador de cinco clases (benign, benign_hard, fraud, phishing y spam) construido sobre sbintuitions/modernbert-ja-130m, un encoder ModernBERT preentrenado en japonés de 130 millones de parámetros.

El modelo resuelve dos problemas detectados en la versión anterior (basada en tohoku-nlp/bert-base-japanese-v3): una tasa alta de falsos negativos sobre tráfico fuera de distribución (FNR del 36,36 % en el conjunto OOD stress) y una tasa de cuarentena errónea del 31,25 % sobre formularios corporativos legítimos. La principal mejora proviene de una ampliación del conjunto de entrenamiento a 53.492 ejemplos que incluye hard negatives de formularios estructurados y ataques refinados.

Es relevante ahora porque, con un tamaño de 132 millones de parámetros y una versión ONNX de precisión mixta selectiva de 152 MiB, puede ejecutarse íntegramente en CPU con latencias de decenas de milisegundos, lo que lo hace apto para despliegues en pasarelas de correo sin GPU y sin salida de datos a servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional con attention linear y rotary positional embeddings) |
| Parametros totales | 132.405.765 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length configurado) |
| Tipos de cuantizacion | ONNX FP32 y ONNX Selective-MP (precisión mixta selectiva: 10 de 78 MatMul en FP32, 12,8 %) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (opset 17, archivo único), tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto de cinco clases construido sobre sbintuitions/modernbert-ja-130m (MIT) como encoder de base, sustituyendo el BERT-v3 que usaba la versión 1. ModernBERT emplea atención lineal para eficiencia en contextos largos y codificación posicional rotatoria, y aquí se aplica con una longitud máxima de 512 tokens. La cabeza de clasificación produce logits para benign, benign_hard, fraud, phishing y spam; las dos primeras se agrupan como clase benigna y las tres últimas como clase de ataque, de modo que risk_score = P(fraud) + P(phishing) + P(spam).

El entrenamiento se realizó sobre 53.492 ejemplos: 39.992 heredados de la versión anterior más 13.500 ejemplos nuevos de ataque ampliado y hard negatives de formularios estructurados. El conjunto pasó una auditoría de fugas con cero coincidencias exactas y cero pares con 5-gram Jaccard >= 0,50. El modelo aplica calibración de temperatura multiclase ajustada sobre dev_cal (n = 1.597) con T = 0,200004 y umbral de riesgo 0,50 (umbral alternativo con FPR del 1 %: 0,35). Según la ablación del autor, el cambio de base a ModernBERT sin datos ampliados degradó la accuracy OOD al 58,33 % (FNR del 79,55 %), por lo que el factor principal de mejora es la ampliación de datos más los hard negatives, no la arquitectura.

## Capacidades

- Clasificación de texto japonés en cinco categorías: benign, benign_hard, fraud, phishing y spam.
- Detección binaria de ataque mediante risk_score agregado y decisión de cuarentena por umbral.
- Separación entre correos legítimos ordinarios y formularios corporativos o notificaciones estructuradas (clase benign_hard), diseñada para reducir cuarentenas erróneas.
- Inferencia en CPU mediante ONNX Runtime con precisión mixta selectiva y 100 % de coincidencia de decisiones respecto a PyTorch.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face (etiqueta endpoints_compatible).
- No dispone de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento: es exclusivamente un clasificador de secuencias.
- Soporte multilingüe limitado al japonés; no se documentan capacidades en otros idiomas.

## Casos de uso

- Filtrado de correo corporativo entrante: el modelo clasifica cada mensaje en una de las cinco clases y genera una probabilidad de ataque agregada; con latencia p50 de 35,9 ms en 4 hilos de CPU, se puede integrar en un MTA o pasarela SMTP para etiquetar o cuarentenar antes de la entrega.
- Prevención de cuarentena errónea sobre notificaciones internas: la clase benign_hard cubre formularios y avisos internos estructurados; en la evaluación P3 de 32 formularios legítimos se obtuvo un 0 % de cuarentena errónea frente al 31,25 % de la versión anterior.
- Segunda capa de defensa complementaria a SPF/DKIM/DMARC: el modelo analiza el cuerpo y el asunto del mensaje, cubriendo el hueco que la autenticación de cabeceras no detecta; el autor recomienda explícitamente combinarlo con reputación de URL y verificación de cabeceras.
- Auditoría retrospectiva de buzones: el bajo coste de inferencia en CPU permite reprocesar archivos de correo históricos en lotes para clasificar mensajes y localizar envíos de fraude o phishing que hubieran superado los filtros.
- Clasificación de notificaciones transaccionales en entornos sin GPU: la versión ONNX Selective-MP (152 MiB, 40 % del tamaño de la FP32) cabe en instancias CPU pequeñas y evitaría depender de APIs externas, relevante para empresas con restricciones de residencia de datos.
- Integración en pipelines de Hugging Face Inference Endpoints o text-embeddings-inference: el modelo es compatible con endpoints estándar del Hub, lo que permite desplegarlo como servicio HTTP sin infraestructura propia.
- Señalización para sistemas antispam: las probabilidades por clase (fraud, phishing, spam) pueden alimentar reglas de puntuación o modelos de tresbo superior junto con señales de remitente y buzón.

## Benchmarks y rendimiento

Comparativa publicada por el autor entre la versión 1 (BERT-v3) y la versión 2 (A4_modernbert_aug_hn):

| Conjunto evaluado | Metrica | v1 (BERT-v3) | v2.0 | Delta |
|---|---:|---:|---:|---:|
| dev_holdout (n = 2.393) | Binary Acc / 5cls MacF1 | 94,78 % / 0,9510 | 100,00 % / 1,0000 | +5,22 pt |
| OOD Stress (n = 84) | Binary Acc / FNR / FPR | 79,76 % / 36,36 % / 2,50 % | 94,05 % / 11,36 % / 0,00 % | +14,29 pt |
| OOD Stress (n = 84) | ECE (10 bins) | 0,2109 | 0,0603 | -0,1506 |
| P3 formularios clear (n = 32) | Falsa cuarentena | 31,25 % | 0,00 % | -31,25 pt |
| P3 completo (n = 80) | Binary Acc / ataque FN | 85,00 % / 2 de 16 | 100,00 % / 0 de 16 | +15,00 pt |

Rendimiento de las variantes ONNX frente a PyTorch (dev.jsonl, n = 200):

| Variante | Tamano | CPU 4t p50 | CPU 1t p50 | Coincidencia con PyTorch | Mean KL | ECE 15 bins |
|---|---:|---:|---:|---:|---:|---:|
| FP32 ONNX | 505,55 MiB | 50,3 ms | 106,3 ms | 100,00 % | 3,99e-13 | 0,0169 |
| Selective-MP ONNX | 152,39 MiB (-69,9 %) | 35,9 ms (1,40x) | 54,8 ms (1,94x) | 100,00 % | 0,00015 | 0,0181 |

En la categoría OOD subtle_phishing_and_spam (n = 22) el FNR pasa del 45,45 % al 22,73 % (5 de 22 mensajes no detectados).

## Requisitos de hardware

- VRAM para inferencia: no se necesitan GPU; el modelo está diseñado para CPU con ONNX Runtime. En GPU, los pesos en safetensors ocupan aproximadamente 530 MB en FP32.
- GPU recomendadas: no aplica; cualquier GPU con más de 1 GB de VRAM es suficiente, pero el caso de uso previsto es CPU.
- Compatibilidad con GPU de consumo: sí en cualquier RTX o equivalente, aunque el diseño está orientado a inferencia en CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, intra_op_num_threads = 4, inter_op_num_threads = 1), transformers con safetensors, text-embeddings-inference y Hugging Face Inference Endpoints.
- Latencia medida: 35,9 ms p50 en CPU con 4 hilos y 54,8 ms con 1 hilo usando Selective-MP ONNX (versus 50,3 ms y 106,3 ms en FP32).
- Throughput estimado: no disponible (solo se publican latencias p50).
- Almacenamiento: repositorio de 1,2 GB; el archivo de inferencia recomendado pesa 152,39 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|---|
| ja-phish-guard-v2 | 132 M | 512 tokens | Clasificación phishing japonés (5 clases) | Apache 2.0 | Hub (0 descargas, 0 likes en la fecha de consulta) | ONNX FP32 y Selective-MP con paridad del 100 % |
| ja-phish-guard v1 (tohoku-nlp/bert-base-japanese-v3 base) | no disponible en la informacion | 512 tokens (según BERT-v3) | Clasificación phishing japonés (5 clases) | Apache 2.0 (base) | Referenciado en la model card | FNR OOD 36,36 %; falsa cuarentena 31,25 % |
| sbintuitions/modernbert-ja-130m | 130 M (según base) | ModernBERT (contexto superior a 512, no verificado en la informacion) | Modelo base de embeddings/encoder | MIT | Hub | No es un clasificador; requiere cabeza y entrenamiento de tarea |
| toshoku-nlp/bert-base-japanese-v3 | no disponible en la informacion | 512 tokens | Modelo base encoder | Apache 2.0 | Hub | Base de la v1 |

No hay en la información disponible comparación con otros detectores de phishing japoneses publicados; no disponible.

## Limitaciones y advertencias

- Falsos negativos residuales en phishing y spam sutiles: el 22,73 % (5 de 22) de los casos OOD de la categoría subtle_phishing_and_spam siguen sin detectarse. El autor exige defensa en capas con SPF/DKIM/DMARC y reputación de URL.
- La temperatura de calibración T = 0,200004 está fijada en el límite inferior de la búsqueda (0,20) debido al 100 % de acierto en dev_cal y a label_smoothing = 0,02, lo que puede infraestimar la incertidumbre en datos fuera de distribución.
- Los resultados del conjunto dev_holdout con un 100 % de accuracy deben interpretarse con cautela: indican posible sobreajuste al dominio de desarrollo y no garantizan generalización a nuevos patrones de ataque.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, lo que implica ausencia de validación independiente por parte de la comunidad.
- Limitación de idioma: solo japonés; textos en otros idiomas no están cubiertos ni evaluados.
- Contexto máximo de 512 tokens: los correos largos se truncan, de modo que el modelo puede no ver el contenido malicioso situado al final del cuerpo.
- Aunque la licencia del modelo derivado es Apache 2.0, la del modelo base sbintuitions/modernbert-ja-130m es MIT; verificar el cumplimiento combinado antes de uso comercial en producción.
- Uso recomendado como señal auxiliar, no como único mecanismo de decisión automática de cuarentena, dado que la salida es una probabilidad calibrada sin explicabilidad por token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-phish-guard-v2
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Base de la versión 1: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- ONNX Runtime (despliegue recomendado): https://onnxruntime.ai
- Repositorios, papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
