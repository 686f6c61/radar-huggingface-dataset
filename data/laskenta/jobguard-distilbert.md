# Laskenta/jobguard-distilbert

## Resumen

JobGuard DistilBERT es un clasificador de texto basado en DistilBERT, desarrollado por Nnaemeka Kingsley Ugwumba (Laskenta) en el marco de una tesis de máster en la Universidad de Port Harcourt. Su función es clasificar anuncios de empleo online en tres categorías: Real, Fake (estafa de reclutamiento) e Invalid (texto ilegible, placeholder o demasiado corto para ser un anuncio utilizable). El problema que aborda es la detección temprana de ofertas de empleo fraudulentas antes de que lleguen a un revisor humano.

El modelo parte de `distilbert-base-uncased`, una arquitectura transformer encoder de 66,9 millones de parámetros, y se ha afinado como clasificador de secuencias de tres clases. Su ventana de entrada está limitada a 256 tokens WordPiece, lo que lo hace adecuado para anuncios cortos o moderados, pero no para descripciones extensas sin truncado previo.

Es relevante por su enfoque práctico: ofrece una licencia MIT permisiva, un tamaño reducido (unos 255 MB en fp32) que permite desplegarlo en CPU o GPU de gama baja, y una API Python específica (`jobguard`) además de compatibilidad con `transformers`. No obstante, sus métricas publicadas presentan advertencias metodológicas importantes que se detallan más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parámetros totales | 66.955.779 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens WordPiece (longitud máxima de entrada) |
| Tipos de cuantización | no disponible (el autor solo publica safetensors fp32; al ser un modelo estándar de transformers es cuantizable con herramientas genéricas como ONNX Runtime o bitsandbytes, aunque no se documenta) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, es decir, una versión destilada de BERT-base con 6 capas, 66,9 millones de parámetros y atención bidireccional completa, adaptada como cabeza de clasificación de secuencias de tres clases. La etiqueta 0 corresponde a Fake, la 1 a Invalid y la 2 a Real. La longitud máxima de entrada es de 256 tokens WordPiece.

El entrenamiento se realizó sobre tres fuentes: el dataset EMSCAD (17.766 anuncios utilizables), el subconjunto de ofertas de empleo de DIFRAUD (17.879) y un fichero sintético de anuncios inválidos (`invalid_synthetic.csv`, 2.891). Tras deduplicar quedaron 30.269 ejemplos Real, 1.390 Fake y 2.666 Invalid, con un desbalanceo de 21,8 a 1. Cada clase se equilibró a 3.000 filas: Real se submuestreó, Fake se aumentó con técnicas EDA (sustitución de sinónimos, intercambio aleatorio, borrado aleatorio) e inserción de frases de estafa de la FTC y el BBB, e Invalid se completó con siete generadores sintéticos. El split fue 70/15/15 estratificado (6.299 / 1.351 / 1.350).

El procedimiento de entrenamiento empleó AdamW con learning rate 2e-5, batch de 16, 4 épocas, schedule lineal con 10 % de warmup, entropía cruzada ponderada por clase, gradient clipping a 1,0 y semilla 42, todo en una única NVIDIA T4 durante 686 segundos. No se documenta RLHF, DPO ni ninguna innovación de decodificación; es un fine-tuning supervisado convencional.

## Capacidades

- Clasificación de anuncios de empleo en tres clases: Real, Fake (estafa de reclutamiento) e Invalid.
- Detección de indicios de fraude en el texto del anuncio, incluyendo frases típicas de estafa de la FTC y el BBB presentes en el entrenamiento.
- Identificación de anuncios no utilizables (texto ilegible, placeholder, demasiado cortos).
- Salida de probabilidades por clase mediante `pipeline("text-classification", top_k=None)`.
- Preprocesado específico incluido en el paquete `jobguard` (`jobguard.text.prepare`): eliminación de HTML, colapso de espacios, conservación solo de letras, dígitos y `. , ! ? - :`, y relleno de entradas de menos de 50 caracteres con una frase neutra.
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling, function calling, agentes, razonamiento multi-paso, visión o audio: no disponible; no son capacidades de este modelo.

## Casos de uso

- Moderación previa en bolsas de empleo: clasificar automáticamente cada anuncio entrante como Real, Fake o Invalid antes de la revisión humana, usando la salida de probabilidades para priorizar la cola de revisión. El tamaño reducido del modelo permite procesar lotes grandes en CPU.
- Filtro para agregadores y scrapers de ofertas: integrar el clasificador en un pipeline de ingesta para descartar anuncios inválidos o sospechosos antes de indexarlos, reduciendo ruido en el catálogo.
- Herramienta de apoyo al buscador de empleo: exponer una comprobación rápida en una extensión de navegador o formulario web que marque una oferta como sospechosa, siempre como señal de aviso y no como veredicto.
- Investigación académica sobre fraude en reclutamiento: usar el modelo como baseline reproducible (licencia MIT, pesos abiertos, entrenamiento documentado) para comparar con clasificadores propios sobre EMSCAD y DIFRAUD.
- Enrutado en atención al cliente de portales de empleo: clasificar tickets o reportes de usuarios que adjuntan una oferta y dirigirlos al equipo de confianza o al de soporte general según la predicción.
- Detección de anuncios placeholder en procesos de curación de datos: identificar textos inválidos o generados automáticamente antes de alimentar otros modelos o bases de datos, aprovechando la clase Invalid.
- Señal auxiliar en sistemas antifraude más amplios: combinar la probabilidad de Fake con reglas de negocio (dominio del anunciante, antigüedad de la cuenta, país) para reducir falsos positivos, dado que el modelo por sí solo no debe decidir la retirada de un anuncio.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test balanceado de 450 ejemplos por clase:

| Clase | Precision | Recall | F1 | ROC AUC |
|---|---|---|---|---|
| Fake | 0,97 | 1,00 | 0,98 | 0,999 |
| Invalid | 1,00 | 1,00 | 1,00 | 1,000 |
| Real | 1,00 | 0,97 | 0,98 | 0,999 |
| Exactitud global | | | 0,9889 | |

Baselines del autor sobre el mismo split: BiLSTM 0,9844 y BiRNN 0,9704 de exactitud. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9 millones de parámetros, unos 255 MB de pesos más activaciones para secuencias de 256 tokens); en fp16 o int8 se reduce aún más.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA T4. Funciona también en GPUs consumer muy básicas (GTX 1050, RTX 3050) y en CPU.
- Cabe en cualquier GPU consumer, incluidas integradas modernas; el cuello de botella es la CPU si se procesan lotes grandes.
- Opciones de despliegue: `transformers` (pipeline nativo), Text Embeddings Inference (el tag `text-embeddings-inference` está presente en el repo), ONNX Runtime, y cualquier servidor compatible con modelos de transformers. El paquete propio `jobguard` ofrece una interfaz simplificada.
- Latencia y throughput estimados: no disponibles de forma oficial. Por el tamaño del modelo, en una T4 se espera un throughput del orden de miles de secuencias cortas por segundo en batch, pero es una estimación, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JobGuard DistilBERT | 66,9 M | 256 tokens | Clasificación de anuncios de empleo (3 clases) | MIT | Hugging Face |
| DistilBERT base uncased | 66,9 M | 512 tokens | Modelo base general, sin cabeza de clasificación de fraude | Apache 2.0 | Hugging Face |
| BiLSTM (baseline del autor) | no disponible | no disponible | Clasificación de anuncios de empleo | no disponible | Solo resultados en la model card |
| BiRNN (baseline del autor) | no disponible | no disponible | Clasificación de anuncios de empleo | no disponible | Solo resultados en la model card |

No se dispone de información sobre otros clasificadores de estafas de empleo comparables publicados con pesos abiertos en la información proporcionada.

## Limitaciones y advertencias

- Posible fuga de datos: el aumento de datos se realizó antes del split train/test, por lo que variantes aumentadas de un mismo anuncio Fake pueden aparecer en entrenamiento y test. Las métricas publicadas son optimistas; el script `training/prepare_data.py` del repositorio hace el split primero por defecto.
- Conjunto de test balanceado: la prevalencia real de estafas es muy inferior a un tercio, por lo que la precisión para la clase Fake será menor en producción.
- Clase Invalid sintética: los ejemplos Invalid son generados, lo que hace esa clase artificialmente fácil (F1 1,00).
- Atajo por localización: los análisis SHAP muestran que nombres de lugar (NZ, Berlin, Scotland, UK) están entre las señales más fuertes contra Fake, un artefacto del dataset y no una pista real.
- Solo inglés y sesgo temporal: los datos son mayoritariamente anuncios de EE. UU. y Reino Unido de 2012 a 2014 (época EMSCAD); estilos de estafa más recientes (task scams, cripto, reclutamiento por apps de mensajería) están infrarrepresentados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos; el autor indica explícitamente que el modelo es una ayuda a la decisión y no debe ser la única base para retirar un anuncio o acusar a un empleador.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones de los datasets de origen (EMSCAD, DIFRAUD) si se redistribuyen datos derivados.
- Caveat de producción: el preprocesado debe replicar el de entrenamiento (`jobguard.text.prepare`) para obtener resultados comparables a los del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Laskenta/jobguard-distilbert
- Repositorio de código, scripts de entrenamiento y notebooks: https://github.com/KingsleyTechie/jobguard
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
