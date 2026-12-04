# Krishna2206/moderationcom-mmbert

## Resumen

ModerationCom-mmbert es un modelo de clasificación de texto obtenido mediante fine-tuning de jhu-clsp/mmBERT-base, un encoder multilingüe de arquitectura ModernBERT desarrollado por el grupo JHU CLSP. El modelo lo publica el usuario Krishna2206 y está especializado en moderación de comentarios de Facebook en malagasy, frangasy (mezcla de malagasy y francés), estilo SMS y francés, con un total de 10 categorías de moderación.

El problema que aborda es la moderación automática de contenido en una combinación lingüística poco cubierta por los sistemas comerciales: el malagasy y sus variantes mixtas con francés. Se trata de un modelo compacto de 307,5 millones de parámetros, exportado en fp16 y safetensors, con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es doble: por un lado, demuestra que un encoder multilingüe moderno puede adaptarse a tareas de moderación en lenguas de bajos recursos; por otro, sus métricas publicadas son modestas (63,3 % de exactitud y macro F1 de 0,6498 sobre 60 comentarios reales), lo que lo sitúa como un punto de partida experimental más que como un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-base |
| Parametros totales | 307.537.930 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | pesos exportados en fp16 (safetensors); otras cuantizaciones no disponibles |
| Idiomas soportados | malagasy (mg), frances (fr), frangasy y estilo SMS |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT entrenado de forma multilingüe. Sobre esa base se aplica un fine-tuning para clasificación de secuencias con 10 categorías de moderación de comentarios de Facebook. La model card indica que el entrenamiento cubre malagasy, frangasy, estilo SMS y francés, y que el modelo se exportó en fp16.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o calibración durante el entrenamiento. La model card sí menciona una temperatura de calibración posterior (T=1,3187) para las probabilidades de salida, lo que sugiere que se realizó un ajuste de calibración tras el fine-tuning.

## Capacidades

- Clasificación de texto en 10 categorías de moderación de comentarios.
- Detección de contenido en malagasy, frangasy, estilo SMS y francés.
- Salida de probabilidades por clase (logits y softmax), con calibración por temperatura disponible.
- Inferencia en CPU viable: 160,64 ms por comentario en float32.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo exclusivamente de clasificación.
- Capacidades multilingües limitadas a los idiomas declarados (mg y fr); no hay evidencia de generalización a otras lenguas.

## Casos de uso

- Moderación de comentarios en páginas de Facebook en malagasy: el modelo clasifica comentarios en las 10 categorías definidas y puede integrarse en un pipeline de revisión previa a la publicación, filtrando los casos de alta severidad para revisión humana.
- Prefiltrado en comunidades con mezcla lingüística frangasy: al cubrir la mezcla de malagasy y francés y el estilo SMS, es adecuado para foros y grupos donde los usuarios alternan lenguas y abreviaturas.
- Triaje de colas de moderación: con una latencia de ~160 ms por comentario en CPU, puede procesar lotes moderados en servidores sin GPU y priorizar los comentarios con mayor probabilidad de pertenecer a categorías graves.
- Anotación asistida para equipos de confianza y seguridad: las probabilidades calibradas permiten ordenar comentarios por riesgo y reducir el volumen que los moderadores humanos deben revisar manualmente.
- Investigación sobre moderación en lenguas de bajos recursos: sirve como línea base reproducible (licencia Apache 2.0, pesos abiertos) para comparar enfoques de fine-tuning sobre encoders multilingües en malagasy.
- Experimentación académica en PLN para malagasy: el modelo y sus métricas publicadas permiten estudiar calibración, sesgos y rendimiento en una lengua con pocos recursos anotados.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 60 comentarios reales de Facebook fuera del conjunto de entrenamiento:

| Metrica | Valor |
|---|---|
| Exactitud | 38/60 (63,3 %) |
| Macro F1 (7 clases presentes en test) | 0,6498 |
| Weighted F1 | 0,6581 |
| ECE bruto | 0,0955 |
| ECE calibrado (T=1,3187) | 0,1731 |
| Latencia CPU (float32) | 160,64 ms/comentario |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 307,5 millones de parámetros; en fp16 ocupa aproximadamente 0,6 GB de pesos, y en float32 alrededor de 1,2 GB, más overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Despliegue: compatible con transformers (>= 4.48 según la model card), y previsiblemente con ONNX Runtime, TGI o servicios de inferencia basados en encoders; llama.cpp y Ollama no aplican de forma estándar a este tipo de clasificador.
- Latencia: 160,64 ms por comentario en CPU con float32; en GPU la latencia sería considerablemente menor, aunque no se publican cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en jhu-clsp/mmBERT-base, un encoder multilingüe de 307 millones de parámetros con licencia abierta; otras alternativas de la misma categoría (encoders multilingües tipo XLM-R o mBERT) no han sido evaluadas en esta ficha por falta de datos comparables en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ModerationCom-mmbert | 307,5 M | no disponible | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: 63,3 % de exactitud y macro F1 de 0,6498 sobre solo 60 comentarios de test, una muestra pequeña que limita la fiabilidad de las métricas.
- La calibración por temperatura empeora el ECE en el conjunto de test (de 0,0955 a 0,1731), por lo que las probabilidades calibradas no deben interpretarse como bien calibradas en ese conjunto.
- Cobertura lingüística restringida a malagasy, frangasy, estilo SMS y francés; no hay evidencia de generalización a otras lenguas o variantes.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, especialmente en clases poco representadas (solo 7 de 10 clases aparecen en el test).
- Sesgos potenciales derivados del dataset de comentarios de Facebook, cuya composición no se detalla; puede reflejar sesgos de la plataforma o de los anotadores.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se especifican la longitud máxima de contexto, los detalles del dataset de entrenamiento ni el proceso de anotación, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Krishna2206/moderationcom-mmbert
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
