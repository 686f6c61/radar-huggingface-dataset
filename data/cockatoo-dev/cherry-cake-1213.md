# cockatoo-dev/Cherry-Cake-1213

## Resumen

Cherry Cake V1 (identificador `cockatoo-dev/Cherry-Cake-1213`) es un modelo de clasificacion de texto multietiqueta para moderacion de contenido, desarrollado por cockatoo-dev para la plataforma Cockatoo. Se trata de un fine-tune completo de `dmis-lab/UltraBERT-380M`, un transformer encoder con 377.642.086 parametros y una cabeza de clasificacion de secuencia con pooling CLS. El modelo predice 102 etiquetas simultaneas que cubren categorias de dano, niveles de severidad por categoria, grupos objetivo y etiquetas de enrutamiento.

La relevancia del modelo radica en su granularidad: no se limita a un binario seguro/inseguro, sino que descompone el riesgo en categorias (acoso, discurso de odio, violencia, amenazas, contenido sexual explicito, racismo, sexismo, homofobia, transfobia, antisemitismo, islamofobia, capacitismo, radicalizacion, autolesion, promocion del suicidio, contenido sexual con menores, grooming, doxxing, promocion de drogas y armas, gore y spam), niveles de severidad de 0 a 3 por familia y grupos objetivo especificos. Es el sucesor de Mango Cake V1 e introduce una cabeza hibrida sigmoide + softmax que garantiza coherencia entre niveles de severidad de una misma familia.

El modelo esta pensado para pipelines de moderacion en produccion, con una ventana de 512 tokens y un coste de inferencia bajo al ser un encoder de 380M de parametros. Su licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT-380M) con cabeza de clasificacion de secuencia CLS-pooled |
| Parametros totales | 377.642.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_token_length durante entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente fp32/bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cherry Cake V1 es un fine-tune completo de los 377.642.086 parametros de `dmis-lab/UltraBERT-380M`, un encoder tipo BERT con atencion implementada mediante SDPA (scaled dot-product attention, no Flash Attention 2). La cabeza de salida es hibrida: las etiquetas de dano, objetivo y enrutamiento usan sigmoides independientes con umbrales por etiqueta, mientras que las familias de severidad (`<categoria>_severity_0..3`, 14 grupos softmax, incluido `severity_overall` y `self_harm_severity_0..2`) usan softmax con `allow_none = false`, de modo que exactamente un nivel queda activo por familia y no pueden contradecirse.

El entrenamiento se realizo sobre el dataset `CM-V1-20-Oversampled-Split` (derivado de `cockatoo-dev/Cockatoo-Moderation-V1`), con 612.449 filas de entrenamiento sobremuestreadas, 79.690 de validacion y 79.667 de test. Se aplicaron tecnicas de fusion de etiquetas con operador `or`, `keep_first` en conflictos, enmascarado de etiquetas ausentes y barajado tras la fusion. La funcion de perdida es asimetrica con gamma negativo 3.5, gamma positivo 0.0 y clipping de 0.05. Optimizador AdamW (betas 0.9 y 0.98, eps 1e-6) con LLRD de factor de decaimiento 0.95, learning rate 8e-6, scheduler lineal, weight decay 0.1, warmup ratio 0.05, 3 epocas, 38.280 pasos totales, batch 24 con acumulacion 2 (batch efectivo 48), semilla 42, bf16 y tf32 activados, gradient clipping 1.0 y seleccion del mejor modelo por macro F1 con busqueda de umbrales en 100 pasos. El fine-tune se ejecuto en una RTX 5090 durante aproximadamente 3,9 horas (13.890 s, ~132 muestras/s).

## Capacidades

- Clasificacion multietiqueta de texto en 102 etiquetas simultaneas para moderacion de contenido.
- Deteccion de 24 categorias de dano: acoso, discurso de odio, violencia, amenazas, blasfemias, contenido sexual explicito, racismo, sexismo, homofobia, transfobia, antisemitismo, islamofobia, capacitismo, radicalizacion, autolesion, promocion del suicidio, contenido sexual con menores, adyacente a CSAM, grooming, doxxing, promocion de drogas, promocion de armas, gore y spam.
- Prediccion de severidad graduada de 0 a 3 por familia de categoria (14 familias softmax), con coherencia garantizada entre niveles.
- Identificacion de 20 grupos objetivo: asiatico, bisexual, negro, cristiano, discapacitado, gay, hispano, inmigrante, indigena, judio, lesbiana, hombres, medio oriente, menores, musulman, no binario, sobrepeso, trans, blanco y mujeres.
- Etiquetas de enrutamiento y metadatos: `unsafe`, `review`, `discusses_harm`.
- Capacidad de umbral por etiqueta (per-label thresholds) para ajustar precision y recall segun la politica de moderacion.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio ni tool calling: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de comentarios en plataformas UGC: el modelo clasifica cada comentario en las 24 categorias de dano con severidad graduada, permitiendo politicas diferenciadas (por ejemplo, ocultar automaticamente `hate_speech_severity_3` y enviar a revision humana `review`). Su ventana de 512 tokens cubre comentarios y publicaciones cortas.
- Filtrado previo en pipelines de LLM generativo: como pre-filtro de entrada y salida, el clasificador detecta `self_harm`, `suicide_promotion` y `sexual_minors` antes de que el texto llegue al modelo generativo, con coste de inferencia minimo al ser un encoder de 380M.
- Enrutamiento a revision humana: las etiquetas `review` y `discusses_harm` permiten separar contenido ambiguo (discusion sobre el dano sin incitacion) de contenido claramente inseguro, reduciendo falsos positivos en colas de moderacion.
- Analisis de discurso de odio con granularidad de grupos objetivo: las 20 etiquetas `target_*` permiten construir metricas de incidencia por grupo protegido (por ejemplo, seguimiento de antisemitismo o islamofobia en foros), util para informes de confianza y seguridad.
- Moderacion de chat en tiempo real: con 512 tokens de contexto y un encoder de 380M, el modelo puede ejecutarse en GPU consumer con latencias de milisegundos por peticion, adecuado para clasificar mensajes de chat antes de mostrarlos.
- Deteccion de spam y promocion de sustancias o armas en marketplaces y foros: las etiquetas `spam`, `drug_promotion` y `weapon_promotion` permiten bloquear listados o publicaciones con politicas especificas.
- Auditoria de datasets y corpus: el modelo puede etiquetar grandes volumenes de texto para medir prevalencia de contenido danino antes de usarlos en entrenamiento, gracias a su throughput (~132 muestras/s en una RTX 5090 durante entrenamiento; la inferencia es sustancialmente mas rapida).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el mejor checkpoint se selecciono por macro F1 con busqueda de umbrales en 100 pasos, y que las metricas son visibles publicamente en Cockatoo.dev, pero no se incluyen cifras concretas de F1, precision, recall ni comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en fp16/bf16 (377M parametros x 2 bytes) mas overhead de activaciones; alrededor de 1,5 GB en fp32. Con cuantizacion a 8 bits o 4 bits (no documentada oficialmente) cabria en menos de 0,5 GB, aunque no se ofrecen pesos cuantizados en el repo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Una RTX 4090, A100 o H100 ejecutarian el modelo con latencias muy bajas; una RTX 3060 o incluso una GPU integrada moderna es suficiente para inferencia por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos anos (GTX 1060 6GB, RTX 2060, RTX 3060, RTX 4090, etc.) y tambien en CPU para cargas moderadas.
- Opciones de despliegue: al ser un modelo de clasificacion de texto con pesos safetensors, se puede servir con la libreria `transformers` de Hugging Face, con `text-embeddings-inference` (aunque orientado a embeddings), o exportando a ONNX Runtime para inferencia optimizada. vLLM, llama.cpp, Ollama y TGI no son adecuados para este tipo de clasificador encoder (estan orientados a modelos generativos), aunque TGI podria servir modelos de clasificacion en algunas versiones. La opcion mas directa es un microservicio FastAPI con `transformers` o ONNX Runtime.
- Latencia y throughput estimados: durante el entrenamiento se procesaron ~132 muestras/s en una RTX 5090 con batch efectivo 48; en inferencia con batch mayor y sin backpropagation el throughput deberia ser significativamente superior, pero no se han publicado cifras de latencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cherry Cake V1 | 377M | 512 tokens | Moderacion multietiqueta (102 etiquetas) | CC-BY-4.0 | Hugging Face |
| Mango Cake V1 (predecesor) | no disponible | no disponible | Moderacion multietiqueta | no disponible | no disponible |
| UltraBERT-380M (base) | 380M | no disponible | Modelo base encoder | no disponible | Hugging Face |
| Modelos de moderacion genericos (p. ej. clasificadores de toxicidad tipo Perspective API o Detoxify) | variable (decenas a cientos de M) | variable | Clasificacion de toxicidad binaria o por categorias | variable | APIs o Hugging Face |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. Cherry Cake V1 se distingue por su granularidad de 102 etiquetas con severidad graduada y grupos objetivo, frente a clasificadores de toxicidad tipicos con un numero reducido de categorias. El predecesor Mango Cake V1 no tiene especificaciones publicadas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena sobre un dataset de moderacion en ingles (`Cockatoo-Moderation-V1`), por lo que puede heredar sesgos de anotacion y de composicion del dataset. No se documentan analisis de sesgo por grupo demografico ni evaluaciones de equidad.
- Riesgo de alucinacion: no aplica en el sentido generativo (es un clasificador), pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente en contenido ironico, satirico o contextual que requiere mas de 512 tokens para interpretarse correctamente.
- Limitaciones de contexto o idioma: solo soporta ingles. Textos en otros idiomas o con mezcla de idiomas pueden degradar la precision. La ventana de 512 tokens limita la clasificacion de documentos largos, que deben trocearse, perdiendo contexto entre fragmentos.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y la licencia en productos derivados. No hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo tiene 0 descargas y 1 like en Hugging Face, y la ultima actualizacion es de diciembre de 2026; su validacion en produccion a gran escala no esta documentada publicamente. La busqueda de umbrales por etiqueta es parte del proceso de seleccion, pero los umbrales optimos no se publican en la model card. No se ofrecen pesos cuantizados ni versiones ONNX oficiales, aunque el formato safetensors es compatible con el ecosistema transformers. El nombre del modelo (`Cherry-Cake-1213`) y la referencia a un run beta (`cherry-cake-beta-v1`) sugieren que puede tratarse de una version temprana; conviene verificar estabilidad antes de desplegar en produccion.
- La model card menciona que las metricas son visibles en Cockatoo.dev, pero no se proporcionan cifras en la informacion disponible, lo que dificulta la evaluacion independiente del rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cockatoo-dev/Cherry-Cake-1213
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Dataset: https://huggingface.co/datasets/cockatoo-dev/Cockatoo-Moderation-V1
- Plataforma Cockatoo: https://cockatoo.dev/
- Metricas publicas: https://cockatoo.dev/machine-learning.html
