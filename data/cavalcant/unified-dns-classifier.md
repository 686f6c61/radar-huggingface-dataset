# cavalcant/unified-dns-classifier

## Resumen

Unified DNS Classifier es un clasificador binario multimodal desarrollado por el usuario cavalcant (cuenta de Hugging Face) para la deteccion de amenazas en tiempo real sobre nombres de dominio DNS, concretamente phishing y dominios generados algoritmicamente (DGA). El modelo combina dos ramas: una rama textual basada en DistilBERT (distilbert-base-uncased) que procesa metadatos generalizados de DNS y WHOIS, y una rama numerica implementada como un MLP tabular de tres capas que consume 26 caracteristicas lexicas, de entropia de Shannon, de autenticacion de correo (SPF, DKIM, DMARC) y de reputacion.

La propuesta diferencial es la privacidad: los campos de dominio e IP en crudo se omiten deliberadamente de la entrada del transformer, y las caracteristicas lexicas se calculan en RAM en el borde y se descartan antes de la inferencia. El modelo se distribuye como SavedModel de TensorFlow con tokenizer WordPiece, un fichero scaler.json portable (sin dependencias de pickle) y metadatos de esquema. El repositorio ocupa 0,3 GB y se publica bajo licencia MIT.

Es relevante para equipos de seguridad que necesitan un filtro de DNS de baja latencia que no envie dominios en claro a un servicio externo. No obstante, se trata de un modelo de autor unico, sin publicacion academica asociada, sin benchmarks frente a terceros y con cero descargas en el momento de la consulta, por lo que debe evaluarse con cautela antes de un despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal de dos ramas: DistilBERT (rama textual) + MLP tabular de 3 capas 26 → 64 → 32 → 16 (rama numerica), fusion y clasificacion binaria |
| Parametros totales | no disponible (DistilBERT base aporta aproximadamente 66 millones en la rama textual; el total del grafo no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 48 tokens (max_length del tokenizer sobre metadatos DNS/WHOIS) |
| Tipos de cuantizacion | no disponible (se menciona exportacion ONNX en tags, sin detallar cuantizaciones) |
| Idiomas soportados | no disponible (el modelo opera sobre metadatos estructurados, no sobre lenguaje natural libre) |
| Licencia | MIT |
| Formato de pesos | TensorFlow SavedModel (firma serving_default); tokenizer WordPiece; scaler.json; exportacion ONNX mencionada en tags |

## Arquitectura y entrenamiento

El modelo es un clasificador binario (0: BENIGN, 1: MALICIOUS) que fusiona dos representaciones. La rama textual toma cinco campos de metadatos generalizados (DNSRecordType, CountryCode, RegisteredCountry, RegisteredOrg y TLD), los tokeniza con WordPiece con max_length=48 y los pasa por DistilBERT, extrayendo el vector [CLS] de 768 dimensiones, que se proyecta a 64 dimensiones con una capa Dense y activacion ReLU. La rama numerica procesa 26 caracteristicas escaladas con MinMax (limites ajustados exclusivamente sobre el split de entrenamiento y exportados a scaler.json) mediante un MLP de tres capas con dimensiones 26 → 64 → 32 → 16. Las caracteristicas incluyen senales lexicas del dominio, entropia de Shannon, registros de autenticacion de correo (SPF, DKIM, DMARC) y senales de reputacion.

El diseno de privacidad es explicito: las cadenas de dominio e IP no entran en la entrada del transformer y las caracteristicas lexicas se calculan en memoria en el borde y se descartan antes de la inferencia. No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado mas alla del fine-tuning declarado sobre DistilBERT. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal; la innovacion principal es la propia fusion multimodal con separacion de senales sensibles.

## Capacidades

- Clasificacion binaria de dominios DNS en benigno o malicioso, orientada a phishing y DGA.
- Procesamiento de metadatos estructurados de DNS y WHOIS (tipo de registro, pais, organizacion registrante, TLD).
- Extraccion de caracteristicas lexicas y de entropia de Shannon para detectar dominios generados algoritmicamente.
- Incorporacion de senales de autenticacion de correo (SPF, DKIM, DMARC) y de reputacion como entradas numericas.
- Inferencia con preservacion de privacidad: no requiere enviar el dominio en claro al modelo.
- Exportacion a ONNX para despliegue en entornos no TensorFlow (segun tags del repositorio).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador, no un modelo generativo.
- Capacidades multilingues no aplicables: opera sobre metadatos, no sobre texto en lenguaje natural.

## Casos de uso

- Filtrado DNS en tiempo real en un resolver corporativo: el modelo clasifica cada consulta a partir de metadatos y caracteristicas lexicas calculadas en el borde, sin exponer el dominio a un tercero, lo que encaja con requisitos de privacidad y RGPD.
- Deteccion de phishing en pasarelas de correo: las senales SPF, DKIM y DMARC junto con la entropia del dominio permiten marcar dominios sospechosos antes de que el usuario interactue con el enlace.
- Mitigacion de DGA en redes de sensores o IoT: la rama tabular detecta cadenas de alta entropia tipicas de dominios generados por malware, con un coste computacional bajo al no depender de un LLM generativo.
- Enriquecimiento de alertas en un SIEM: el clasificador actua como paso previo de triaje que etiqueta dominios observados en logs y reduce el volumen que llega a analistas humanos.
- Proteccion de endpoints con inferencia local: al distribuirse como SavedModel y con exportacion ONNX, puede ejecutarse en el propio dispositivo sin llamadas de red, cumpliendo el principio de computo en el borde.
- Investigacion en deteccion de amenazas: sirve como linea base reproducible (scaler.json portable, metricas de holdout publicadas) para comparar tecnicas de fusion multimodal en ciberseguridad.
- Monitorizacion de registros de nuevos dominios: la rama textual sobre pais, organizacion y TLD permite puntuar dominios recien registrados antes de que acumulen reputacion.

## Benchmarks y rendimiento

Evaluacion de holdout sobre 20.000 muestras estratificadas no vistas, segun la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 99,41 % |
| Precision | 99,82 % |
| Recall | 98,99 % |
| F1-Score | 99,40 % |
| ROC-AUC | 0,9998 |

No se han publicado resultados comparativos frente a otros modelos de deteccion de phishing o DGA en la informacion disponible. Las cifras proceden exclusivamente del autor y no han sido replicadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,3 GB) y la arquitectura (DistilBERT mas un MLP pequeno), la huella deberia ser inferior a 1 GB en precision FP32, aunque el dato no se confirma.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente; tambien es viable en CPU dado el bajo coste del modelo.
- Cabe en GPU consumer: previsiblemente si, aunque no hay mediciones publicadas.
- Opciones de despliegue: TensorFlow Serving (SavedModel con firma serving_default), ONNX Runtime (exportacion ONNX mencionada), y el servidor FastAPI con SSE incluido en el repositorio github.com/hcvlcnt/unified-model-v-web.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se identifican modelos comparables de la misma categoria (clasificadores multimodales de DNS con privacidad en el borde) ni se ofrecen datos de terceros para contrastar.

## Limitaciones y advertencias

- Modelo de autor unico sin publicacion academica ni revision por pares; las metricas de holdout no han sido verificadas de forma independiente.
- Cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Riesgo de sobreajuste al dataset propietario: sin informacion sobre el volumen y la composicion de los datos de entrenamiento, la generalizacion a dominios de otros entornos no esta garantizada.
- Ventana de contexto de solo 48 tokens, suficiente para metadatos pero inadecuada para analisis de contenido o de cadenas largas.
- Dependencia de la calidad de las senales de reputacion y de autenticacion de correo: si SPF, DKIM o DMARC no estan disponibles, la rama numerica pierde informacion.
- Posible deriva conceptual: los patrones de DGA y phishing evolucionan, y no se documenta un plan de reentrenamiento continuo.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar el codigo del repositorio asociado antes de integrarlo en produccion.
- Sesgos conocidos no documentados; al operar sobre metadatos de pais y organizacion, podria penalizar dominios de determinadas jurisdicciones o registradores poco representados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cavalcant/unified-dns-classifier
- Codigo fuente, servidor FastAPI SSE y consola React: https://github.com/hcvlcnt/unified-model-v-web
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
