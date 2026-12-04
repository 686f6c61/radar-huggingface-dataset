# lucataco/tweet-human-detector-v2

## Resumen

Tweet Human-vs-AI Detector Ensemble v2 es un clasificador de texto binario desarrollado por lucataco (Lucas C. C. B.) cuyo objetivo es distinguir tuits escritos por personas reales de borradores generados por IA. Se distribuye en Hugging Face bajo licencia Apache 2.0 y pipeline `text-classification`, con etiquetado en inglés. El modelo combina tres arquitecturas transformer encoder de gran tamano (DeBERTa-v3-large, ModernBERT-large y RoBERTa-large) en un ensamblado ponderado y calibrado con regresión de Platt, entrenado sobre el dataset propio `lucataco/tweet-human-vs-ai-v2`, que incluye muestras de seis familias de modelos generativos, entre ellas Claude Opus 5.5 y Grok 4.7.

La propuesta central es la robustez frente a atajos superficiales ("shortcut-proof"): antes del entrenamiento y de la inferencia, todos los textos pasan por una canonicalización estricta de prosa que normaliza comillas tipográficas y guiones largos, elimina emojis y colapsa saltos de línea. Con ello se pretende forzar a los clasificadores neuronales a aprender indicios de fraseo, cadencia y sintaxis en lugar de explotar artefactos tipográficos. Según la model card, una regresión logística de 14 características superficiales cae a un AUC del 55-57 % sobre tuits externos de Opus 5.5 tras esa canonicalización, mientras que el ensamblado neuronal mantiene un AUC del 93,12 % en transferencia cruzada.

El repositorio ocupa 6,1 GB, coherente con los pesos de tres encoders large en precisión completa. El modelo declara 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación registrada es el 3 de diciembre de 2026. Es relevante para equipos que necesiten moderación de contenido, auditoría de originalidad o filtrado de texto sintético en redes sociales, aunque su alcance se limita al dominio de tuits en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de tres transformers encoder: DeBERTa-v3-large + ModernBERT-large + RoBERTa-large, con calibración de Platt por modelo |
| Parametros totales | no disponible (suma de tres encoders large; el repo pesa 6,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana nativa de cada encoder; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (la model card no documenta cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 6,1 GB; la model card menciona ficheros `meta.json` con parámetros de calibración por modelo) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de tres clasificadores de secuencia independientes construidos sobre encoders transformer: DeBERTa-v3-large, ModernBERT-large y RoBERTa-large. Cada componente genera una puntuación que se combina linealmente con pesos recomendados de `0,60 * deberta_v3_large + 0,25 * modernbert_large + 0,15 * roberta_large`, pensados para inferencia entre longitudes variables. Cada submodelo almacena sus propios parámetros de calibración de Platt (`platt_a` y `platt_b`) en un fichero `meta.json` dentro de su directorio, lo que permite transformar los logits en probabilidades calibradas antes de la mezcla.

El entrenamiento se realizó sobre el dataset `lucataco/tweet-human-vs-ai-v2`, con tuits humanos auténticos frente a borradores generados por seis familias de modelos, incluyendo Claude Opus 5.5 y Grok 4.7 en variantes "Casual" y "Standard". La innovación técnica destacable es el preprocesado de canonicalización de prosa aplicado tanto en entrenamiento como en inferencia: conversión de comillas y apóstrofos tipográficos a ASCII, normalización de guiones largos a " - ", eliminación de emojis y colapso de saltos de línea a espacios simples. Este paso busca eliminar atajos de formato y obligar al modelo a basarse en señales lingüísticas profundas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos adicionales.

## Capacidades

- Clasificación binaria de texto: distingue entre tuit humano y tuit generado por IA, devolviendo una probabilidad calibrada.
- Detección entre familias de modelos: entrenado contra seis familias generativas, con evaluación específica frente a Claude Opus 5.5 y Grok 4.7.
- Robustez ante atajos tipográficos: la canonicalización elimina señales de formato (comillas, emojis, guiones) que suelen delatar texto sintético.
- Transferencia cruzada de dominio: evaluado sobre el dataset externo `poseljacob/tweet-human-vs-ai-v5` sin solapamiento de autores.
- Calibración de probabilidades: parámetros de Platt por submodelo para que las puntuaciones sean interpretables como probabilidades.
- Inferencia sobre autores no vistos: los benchmarks se miden sobre 233 autores estrictamente no vistos en entrenamiento.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido: es un clasificador encoder puro.

## Casos de uso

- Moderación de contenido en plataformas sociales: el modelo puede puntuar cada tuit entrante y marcar como sospechosos aquellos con alta probabilidad de generación sintética, gracias a su AUC del 99,30 % en el conjunto de test interno y a la calibración de Platt que permite fijar umbrales operativos.
- Auditoría de originalidad en comunidades de escritura o foros: se integra como paso previo a la publicación para detectar borradores generados por IA antes de que se presenten como texto humano.
- Investigación sobre propagación de contenido sintético: permite etiquetar corpus históricos de tuits y estimar la proporción de texto generado por IA por periodo, autor o temática.
- Filtrado de datos para entrenamiento de modelos: descarta muestras sintéticas de un corpus recolectado de redes sociales antes de usarlo para ajuste fino, reduciendo el riesgo de contaminación por datos generados.
- Detección de cuentas coordinadas: combinado con metadatos de cuenta, las puntuaciones del clasificador ayudan a identificar granjas de bots que publican texto generado de forma masiva.
- Verificación en periodismo y fact-checking: análisis rápido de capturas o exportaciones de tuits para determinar si el texto es plausiblemente humano antes de citarlo como testimonio.
- Evaluación comparativa de generadores: sirve como discriminador de referencia para medir cuán "humano" suena la salida de un nuevo modelo de lenguaje en el dominio de redes sociales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `lucataco/tweet-human-vs-ai-v2` (233 autores estrictamente no vistos):

| Metrica | Valor |
|---|---|
| AUC global en test | 99,30 % |
| Humanos reales aceptados @ 0,5 | 90,7 % |
| Texto IA detectado @ 0,5 | 97,9 % |
| AUC media frontier (Opus 5.5 + Grok 4.7) | 97,98 % |
| Detección frontier @ 0,5 | 93,0 % |
| Grok 4.7 Casual: AUC | 99,49 % |
| Grok 4.7 Casual: precisión por pares | 100,0 % |
| Grok 4.7 Casual: detección @ 0,5 | 100,0 % |
| Grok 4.7 Standard: AUC | 98,40 % |
| Grok 4.7 Standard: detección @ 0,5 | 96,0 % |
| Claude Opus 5.5 Casual: AUC | 97,61 % |
| Claude Opus 5.5 Casual: detección @ 0,5 | 93,0 % |
| Claude Opus 5.5 Standard: AUC | 96,44 % |
| Claude Opus 5.5 Standard: detección @ 0,5 | 83,0 % |

Transferencia externa sobre `poseljacob/tweet-human-vs-ai-v5` (sin solapamiento, canonicalizado):

| Modelo | Opus 5.5 Casual (AUC) | Opus 5.5 Std (AUC) | Humanos 2026 aceptados @ 0,5 |
|---|---|---|---|
| DeBERTa-v3-large | 93,59 % | 85,21 % | 88,7 % |
| Super-Ensemble | 93,12 % | 80,23 % | 90,1 % |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 6,1 GB, por lo que en fp16 se requiere aproximadamente 12-13 GB de VRAM para cargar los tres encoders large simultáneamente; en fp32, alrededor de 24 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp32; en fp16, una RTX 3090 o RTX 4090 de 24 GB es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en fp16 (RTX 4080, RTX 4090, RTX 3090); en 12 GB requeriría cuantización o carga secuencial de los submodelos.
- Opciones de despliegue: al ser transformers encoder estándar, es compatible con Hugging Face Transformers, Text Embeddings Inference (TEI), vLLM (soporte de clasificación limitado), ONNX Runtime y TorchServe. La mezcla ponderada debe implementarse a nivel de aplicación.
- Latencia y throughput: no disponibles en la model card. Al tratarse de tres encoders large en paralelo, la latencia será aproximadamente la suma de los tres forward passes; en una A100 se puede esperar procesamiento por lotes de cientos de tuits por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lucataco/tweet-human-detector-v2 | Tres encoders large (6,1 GB) | no disponible | Ensamblado calibrado específico para tuits | Apache 2.0 | Hugging Face |
| RoBERTa-large base | 355 M | 512 tokens | Encoder genérico, requiere ajuste fino | MIT | Hugging Face |
| DeBERTa-v3-large base | 435 M | 512 tokens | Encoder genérico, requiere ajuste fino | MIT | Hugging Face |
| Detectores de texto IA genéricos (p. ej. OpenAI detector, descatalogado) | no disponible | no disponible | Clasificador propietario | Propietaria | No disponible públicamente |

La comparativa directa con detectores comerciales no es posible porque no publican arquitectura ni pesos. Frente a un RoBERTa-large o DeBERTa-v3-large sin ajustar, la ventaja de este modelo es el entrenamiento específico de dominio y la calibración, no el tamano.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente sobre tuits en inglés; su rendimiento fuera de ese dominio (otros idiomas, textos largos, ensayos, correos) no está validado y probablemente sea inferior.
- Sesgo hacia estilos concretos: la canonicalización elimina emojis y formato, de modo que el modelo no distingue estilos que dependen de esos elementos; además, puede penalizar a humanos que escriben de forma muy formal o uniforme.
- Riesgo de falsos positivos: con un umbral de 0,5, entre el 9,3 % y el 9,9 % de humanos reales se clasifican como IA en el conjunto de test; en producción conviene calibrar el umbral según el coste relativo de cada error.
- Degradación frente a modelos nuevos: los benchmarks cubren seis familias concretas; generadores posteriores o con instrucciones de estilo específicas pueden evadir la detección.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades calibradas no deben interpretarse como certeza; son estimaciones dependientes de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de entrenamiento (`lucataco/tweet-human-vs-ai-v2`) puede tener condiciones propias que conviene revisar antes de redistribuir derivados.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación independiente por terceros.
- Fecha de creación futura registrada (diciembre de 2026): conviene verificar la procedencia y vigencia del repositorio antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucataco/tweet-human-detector-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/lucataco/tweet-human-vs-ai-v2
- Dataset externo de evaluación: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Perfil del autor: https://huggingface.co/lucataco
