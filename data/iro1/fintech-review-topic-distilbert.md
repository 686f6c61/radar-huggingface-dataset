# Iro1/fintech-review-topic-distilbert

## Resumen

El modelo `Iro1/fintech-review-topic-distilbert` es un clasificador de texto basado en DistilBERT, afinado por el usuario Iro1 para clasificar reseñas de clientes de aplicaciones fintech y de pagos en diez categorías de queja (verificación de registro, acceso, restricción de cuenta, pagos, comisiones, fraude, errores de la app, interfaz, atención al cliente y otros). Se trata de un derivado de `distilbert-base-uncased`, el modelo destilado de BERT con 66,96 millones de parámetros, y está publicado bajo licencia Apache 2.0.

Su relevancia es doble: por un lado, es un ejemplo práctico de destilación de conocimiento desde un modelo grande (Gemini) hacia un modelo pequeño y rápido, con un coste de inferencia de aproximadamente 8 ms por reseña en un portátil; por otro lado, aborda un caso de uso concreto y muy demandado en el sector fintech, como es la clasificación automática de feedback de usuarios para detectar fricciones en el producto.

Las cifras de calidad son modestas y el propio autor las contextualiza: un 75 % de exactitud sobre un conjunto revisado manualmente de solo 24 ejemplos y un 72 % de exactitud con 0,70 de F1 macro frente a las etiquetas del modelo profesor en un conjunto de validación de 532 ejemplos. Es, por tanto, un modelo ligero, de nicho, útil como pieza de un pipeline de analítica de opiniones, pero no un clasificador de producción de alta fiabilidad sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.961.162 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT-base-uncased admite hasta 512 tokens por convención del modelo base; el autor no lo especifica) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizaciones alternativas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de 6 capas y 66,96 millones de parámetros obtenido por destilación de conocimiento de BERT-base. Sobre esa base se ha realizado un ajuste fino para una tarea de clasificación de secuencias con diez etiquetas de tema de queja. El autor describe el proceso como una forma de destilación de conocimiento indirecta: las etiquetas del conjunto de entrenamiento no fueron anotadas por humanos, sino generadas por un modelo grande (Gemini), de modo que el modelo pequeño aprende a imitar el comportamiento del profesor.

El conjunto de entrenamiento consta de 3.696 reseñas de Google Play de tres aplicaciones fintech (PayPal, Revolut y Wise). No se especifican en la información disponible el número de épocas, la tasa de aprendizaje, el tamaño de lote ni si se aplicaron técnicas de aumento de datos o balanceo de clases. Tampoco se documenta el uso de RLHF o DPO, algo por otra parte poco habitual en un clasificador de este tamaño. La innovación técnica destacable es precisamente el enfoque de anotación por LLM y destilación hacia un modelo de 67 millones de parámetros, que permite inferencia en milisegundos en CPU.

## Capacidades

- Clasificación de texto en diez categorías de queja relacionadas con servicios fintech: verificación de registro, acceso, restricción de cuenta, pagos y transferencias, comisiones, fraude y seguridad, errores de la app, interfaz, atención al cliente y otros.
- Etiquetado de reseñas individuales de Google Play, con una única etiqueta por reseña (clasificación multiclase de una sola etiqueta).
- Inferencia muy rápida: aproximadamente 8 ms por reseña en un portátil, según el autor.
- Funcionamiento en CPU sin necesidad de GPU, gracias al reducido tamaño del modelo.
- Capacidad multilingüe: no disponible; el modelo solo declara inglés.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Análisis de opiniones en tiendas de aplicaciones: procesar en lote las reseñas de Google Play de una app fintech y agruparlas por tema de queja para alimentar paneles de producto. El modelo es adecuado por su velocidad (milisegundos por reseña) y su coste nulo en CPU.
- Enrutamiento de tickets de soporte: usar la etiqueta predicha para dirigir automáticamente cada queja al equipo correspondiente (pagos, fraude, acceso, interfaz), reduciendo el tiempo de triaje manual.
- Detección temprana de incidencias: monitorizar en tiempo casi real la proporción de reseñas etiquetadas como `app_bugs_performance` o `account_restriction` para disparar alertas cuando aumente su frecuencia.
- Investigación de experiencia de usuario: cuantificar qué categorías de queja dominan en cada versión de la app o en cada mercado, con un clasificador barato que se puede reejecutar sobre históricos completos.
- Priorización de backlog: agregar las quejas por tema y frecuencia para justificar ante el equipo de producto qué áreas requieren inversión inmediata.
- Prototipado rápido y pruebas de concepto: al ser un modelo de 0,3 GB y licencia Apache 2.0, se puede desplegar en un contenedor pequeño o incluso en local para validar una idea de analítica de feedback antes de invertir en un modelo mayor.
- Filtrado previo en pipelines de NLP más complejos: usar la clasificación barata como primera etapa para descartar reseñas irrelevantes (`general_other`) antes de pasarlas a un modelo generativo más caro.

## Benchmarks y rendimiento

| Métrica | Gemini (profesor) | Este modelo |
|---|---|---|
| Exactitud en conjunto revisado manualmente (n=24) | 88 % | 75 % |
| Exactitud frente a etiquetas del LLM en held-out (n=532) | No aplica | 72 % |
| F1 macro frente a etiquetas del LLM en held-out (n=532) | No aplica | 0,70 |
| Velocidad | Segundos por petición | ~8 ms por reseña (portátil) |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y deben interpretarse con cautela por el reducido tamaño de las muestras de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (modelo de 66,96 M de parámetros, ~268 MB en fp32); en la práctica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) puede ejecutarlo con latencias muy bajas.
- Cabe en GPU consumer: sí, en todas, incluidas las integradas.
- Opciones de despliegue: `transformers` con pipeline de `text-classification`, ONNX Runtime, TorchScript, FastAPI o Flask como servicio ligero, y potencialmente llama.cpp si se convierte a GGUF (no se proporciona conversión oficial).
- Latencia y throughput estimados: ~8 ms por reseña en portátil según el autor; en GPU el throughput sería considerablemente mayor, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iro1/fintech-review-topic-distilbert | 66,96 M | No disponible (base: 512 tokens) | Clasificación de reseñas fintech (10 clases) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,96 M | 512 tokens | Modelo base genérico (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base genérico (MLM) | Apache 2.0 | Hugging Face |
| Modelos de clasificación de sentimiento genéricos (p. ej. distilbert-base-uncased-finetuned-sst-2-english) | ~67 M | 512 tokens | Sentimiento binario | Apache 2.0 | Hugging Face |

La comparación directa con alternativas específicas de clasificación de reseñas fintech no está disponible en la información proporcionada. Frente a los modelos base, la diferencia es la especialización en diez categorías de queja; frente a clasificadores de sentimiento genéricos, ofrece una granularidad temática mucho mayor, a costa de un dominio de aplicación muy restringido.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento fueron generadas por un LLM (Gemini), por lo que el modelo hereda los errores y sesgos del profesor; no hay garantía de que las etiquetas reflejen el criterio humano.
- El conjunto de evaluación manual es muy pequeño (n=24), lo que implica un margen de error amplio en la cifra de 75 % de exactitud.
- El modelo se apoya más en palabras clave que en el contexto: una reseña positiva que mencione "scam" puede clasificarse erróneamente como fraude, según advierte el propio autor.
- Solo admite inglés y se entrenó con reseñas de Google Play de tres aplicaciones concretas (PayPal, Revolut, Wise); su generalización a otros dominios, idiomas o fuentes de feedback no está demostrada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí de clasificaciones erróneas o poco calibradas, especialmente en reseñas ambiguas o mixtas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el usuario debe asumir la responsabilidad de validar el modelo en su dominio concreto antes de usarlo en producción.
- No se documentan sesgos demográficos, geográficos o de otro tipo; la ausencia de información no implica ausencia de sesgo.
- No se especifican la longitud máxima de entrada efectiva ni el comportamiento con textos largos; se asume el límite de 512 tokens del modelo base.
- El repositorio tiene cero descargas y un solo like en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iro1/fintech-review-topic-distilbert
- Repositorio del proyecto (código y evaluación): https://github.com/irovalliou/fintech-customer-insights
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
