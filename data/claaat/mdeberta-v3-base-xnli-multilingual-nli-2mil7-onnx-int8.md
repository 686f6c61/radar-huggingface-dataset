# claaat/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7-onnx-int8

## Resumen

`mDeBERTa-v3-base-xnli-multilingual-nli-2mil7-onnx-int8` es una versión cuantizada en int8 y exportada a ONNX del modelo de clasificación zero-shot multilingüe de Moritz Laurer, basado en mDeBERTa-v3-base y entrenado sobre datos de inferencia de lenguaje natural en 27 idiomas. Lo publica el usuario `claaat` en Hugging Face con el objetivo de ofrecer una variante lista para usar en entornos de CPU a través de transformers.js, ONNX Runtime y Optimum, sin necesidad de código remoto ni de PyTorch en tiempo de inferencia.

El modelo permite clasificar textos con etiquetas arbitrarias definidas en tiempo de ejecución, sin reentrenamiento, usando la formulación estándar de NLI ("This example is {label}."). Según la información del autor, esta cuantización mantiene la precisión del original en su prueba de evaluación (74,1 % de acierto, frente a 68,7 % de la cuantización int8 oficial del repositorio original) y funciona en ingles, aleman, espanol, frances, ruso, arabe, chino e hindi, con etiquetas en ingles incluso para textos en otros idiomas.

Su relevancia ahora radica en dos puntos: mantiene la calidad del modelo original en un entorno ligero de 507 MB para ejecución en CPU, y evita la degradación notable que sufre la cuantización int8 oficial en frases completas (42,8 % frente a 62,3 % del original en la evaluación reportada por el autor). El repositorio tiene 42 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (deberta-v2 en transformers), encoder transformer con atención desacoplada |
| Parametros totales | no disponible (modelo base de tamaño "base"; no se detalla el conteo exacto en la información proporcionada) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (truncado configurado en el ejemplo de uso) |
| Tipos de cuantizacion | int8 ONNX (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | arabe, aleman, ingles, espanol, frances, hindi, ruso, chino (8 idiomas documentados; el entrenamiento del modelo base cubre 27 idiomas según la descripción) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8), más tokenizer.json y configuración para transformers.js / ONNX Runtime / Optimum |

## Arquitectura y entrenamiento

El modelo base es mDeBERTa-v3-base, un encoder DeBERTa-v2 de tipo "base" (tag `deberta-v2` en la información de Hugging Face) objeto de ajuste fino con datos NLI multilingües (XNLI y MNLI) y entrenado con pares de texto en 27 idiomas, según se indica en la model card del modelo original. El archivo publicado aquí es una cuantización int8 en formato ONNX, pensada para inferencia en CPU con transformers.js, ONNX Runtime y Optimum. No se proporcionan datos sobre la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas como RLHF o DPO; este repositorio no entrena desde cero, sino que cuantiza un modelo ya ajustado.

En cuanto a innovaciones relevantes, la model card destaca que esta cuantización concreta preserva la precisión del original en tareas de clasificación de solicitudes cortas (74,1 % de acierto, igual que el original), mientras que la cuantización int8 presente en el repositorio original rinde peor (68,7 %). La razón exacta del comportamiento diferencial no se detalla en la información disponible. La inferencia utiliza la cabeza de clasificación NLI (columna 0 de logits para "the label fits the text") con softmax sobre los logits, y las etiquetas pueden formularse en inglés aunque el texto esté en otro idioma.

## Capacidades

- Clasificación zero-shot multilingüe: permite asignar etiquetas arbitrarias a un texto en el momento de la inferencia, sin reentrenamiento.
- Clasificación de texto en 8 idiomas documentados: arabe, aleman, ingles, espanol, frances, hindi, ruso y chino.
- Formulación de etiquetas en inglés para textos en otros idiomas (ejemplo en la model card con texto en aleman y etiquetas en inglés).
- Inferencia con formulación NLI mediante texto y par de hipótesis ("This example is {label}.").
- Ejecución en CPU sin PyTorch en tiempo de inferencia (transformers.js, ONNX Runtime, Optimum).
- Sin código remoto: carga directa desde archivos ONNX estándar.
- Integración como pipeline `zero-shot-classification` de transformers.js y de Optimum.
- No dispone de tool calling, agentes, visión, audio ni modo "thinking" según la información disponible.

## Casos de uso

- Moderación y triaje de contenidos en un pipeline de CPU: clasificar comentarios en varios idiomas con categorías fijas (spam, ofensivo, informativo) sin GPU ni reentrenamiento, usando la ventana de 512 tokens del encoder.
- Enrutamiento de solicitudes de un asistente de voz o chatbot: la evaluación del autor simula solicitudes cortas en 8 idiomas con 7 temáticas (alarma, calendario, cocina, correo, noticias, transporte, tiempo), alcanzando 74,1 % de acierto, lo que encaja con sistemas ligeros de clasificación previa a la respuesta.
- Clasificación de correos o tickets entrantes con etiquetas personalizadas: define categorías como "facturación", "soporte técnico" o "reclamación" en tiempo de ejecución y procesa en CPU.
- Análisis de reseñas o feedback en varios idiomas: aplicar sentimiento, tema o intención con etiquetas en inglés a textos en aleman, espanol, frances o hindi, sin modelos separados por idioma.
- Filtrado previo en pipelines de búsqueda o RAG: categorizar documentos o consultas por temática antes de invocar un modelo de generación, reduciendo coste computacional.
- Aplicaciones de escritura local o agentes de clasificación en entornos web: la compatibilidad con transformers.js permite ejecutar la clasificación en el navegador o en Node.js con ONNX WebAssembly, sin servidor dedicado.
- Control de calidad de flujos conversacionales en producción: etiquetar transcripciones cortas (síntesis de voz o texto) por intención con un coste de inferencia en CPU muy bajo (1,7 veces la velocidad del original, según la medición del autor en AMD Threadripper PRO 9975WX con 12 hilos).

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (evaluación propia con 768 solicitudes cortas de voz en 8 idiomas, categorizadas en 7 temáticas: alarma, calendario, cocina, correo, noticias, transporte y tiempo):

| Modelo | Acierto (solicitudes cortas) | Velocidad CPU (relativa) | Tamaño |
|---|---|---|---|
| Este modelo (int8 ONNX) | 74,1 % | 1,7x | 507 MB |
| Int8 del repositorio original | 68,7 % | 1,9x | 339 MB |
| Original (PyTorch) | 74,1 % | 1x | 558 MB (1.116 MB en ONNX completo) |

Resultados adicionales reportados en la model card para frases completas (504 frases):

| Modelo | Acierto (frases completas) |
|---|---|
| Este modelo (int8 ONNX) | no reportado de forma directa (la card indica que la versión int8 del original cae a 42,8 %) |
| Int8 del repositorio original | 42,8 % |
| Original (PyTorch) | 62,3 % |

Comparativa de velocidad: el archivo int8 es aproximadamente 1,02 veces más rápido que el archivo ONNX completo para frases individuales, según indica el autor.

## Requisitos de hardware

- Inferencia en CPU: sí, es el escenario principal. Ejecución con ONNX Runtime (`CPUExecutionProvider`) y transformadores sin PyTorch.
- VRAM estimada: 0 (no requiere GPU para el uso previsto); el archivo int8 ONNX ocupa 507 MB.
- GPU recomendadas: no aplica para el caso de uso documentado; puede ejecutarse en GPU si el runtime lo permite, pero la model card no aporta datos.
- Uso en tarjetas gráficas de consumo: no está diseñado para GPU; el objetivo es ejecución en CPU (incluyendo navegadores con WebAssembly vía transformers.js).
- Opciones de despliegue: transformers.js (`dtype: "q8"`), ONNX Runtime (Python sin PyTorch), Optimum ONNX (`optimum-onnx[onnxruntime]`, `transformers<4.58`).
- Latencia y throughput: solo se reporta una comparación relativa (1,7x sobre el original en PyTorch) medida en un AMD Threadripper PRO 9975WX con 12 hilos, con frases cortas y 7 etiquetas. No se aportan latencias absolutas ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (int8 ONNX) | Cuantización int8 ONNX de mDeBERTa-v3 | 8 documentados | 507 MB | MIT | 74,1 % en la evaluación del autor |
| mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 (original PyTorch) | Modelo base | 8+ (entrenamiento en 27) | 558 MB | MIT | 74,1 % en la evaluación del autor |
| Int8 ONNX del repositorio original | Cuantización int8 ONNX | 8 | 339 MB | MIT | 68,7 % en solicitudes cortas, 42,8 % en frases completas |
| ONNX completo del original | ONNX FP | 8 | 1.116 MB | MIT | Mayor tamaño y velocidad similar (1,02x más rápido el int8) |

## Limitaciones y advertencias

- La propia model card reconoce que el modelo no es un clasificador perfecto: el original acierta en 74,1 % de los casos de su prueba, por lo que aproximadamente 1 de cada 4 solicitudes puede quedar mal categorizada.
- La cuantización int8 produce degradación notoria en el archivo int8 del repositorio original (42,8 % en frases completas); el autor no reporta directamente la precisión de esta versión en frases completas, solo indica que "casi no gana en velocidad" respecto al ONNX completo (1,02x).
- Si el sistema soporta el ONNX completo y el tamaño (1.116 MB) no es un problema, el autor recomienda usar el archivo completo, no esta versión int8.
- Contexto limitado a 512 tokens: los textos más largos se truncan, lo cual puede degradar la clasificación.
- La clasificación zero-shot no está ajustada a las categorías del usuario; los resultados dependen de la formulación de las etiquetas y de la calidad de la hipótesis NLI.
- Las etiquetas pueden formularse en inglés para textos en otros idiomas, pero los nombres de etiquetas influyen en los scores; no se documenta calibración específica por dominio.
- Licencia MIT: permite uso comercial, siempre que se conserve el aviso de copyright y la licencia, según los términos de MIT.
- El modelo no dispone de tool calling ni capacidades de agente; su uso se limita a clasificación.
- La documentación del paquete de Optimum fija versiones concretas (`optimum-onnx[onnxruntime]==0.1.0`, `transformers<4.58`), por lo que conviene verificar compatibilidad en entornos con versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claaat/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7-onnx-int8
- Modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7
- Archivo int8 del modelo original: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7/tree/main/onnx
- Otro modelo del mismo autor (mnli-xnli int8 ONNX): https://huggingface.co/claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8
- Página de evaluación citada en la model card: `EVALUATION.md` dentro del repositorio del modelo
