# Morkon/lilemotion-uk

## Resumen

lilemotion-uk (variante S) es un clasificador ligero de emociones y estilos para ucraniano, desarrollado por Morkon como componente auxiliar del sistema de sintesis de voz LilTTS (concretamente para el modelo `liltts-19-voices-emotional-tts`). Su funcion es predecir, a partir de texto en ucraniano, que estilo emocional deberia aplicar el motor TTS y con que intensidad, de modo que la sintesis resultante suene coherente con el contenido.

El modelo resuelve un problema concreto de los pipelines TTS: convertir texto plano en etiquetas de estilo compatibles con la interfaz de LilTTS (`style` y `style_strength`), sin necesidad de anotacion manual ni de un LLM grande en tiempo de inferencia. Es relevante porque se distribuye en ONNX FP32 con un peso de unos 9,6 MB y latencias de fracciones de milisegundo por texto en CPU, lo que permite integrarlo en produccion o en entornos sin GPU sin coste apreciable.

La arquitectura combina embeddings de caracteres con hashing de n-gramas de caracteres (FNV-1a de 64 bits) y tres cabezas de salida: presencia de emociones Ekman (multietiqueta), estilo de 13 clases en el orden exacto de `model.json` de LilTTS e intensidad 0..3. Los resultados declarados por el autor son modestos (top-1 de estilo 0,4165 y macro-F1 de presencia 0,3486), por lo que debe entenderse como una pista de estilo y no como un clasificador emocional de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera con embeddings de caracteres + hashing de n-gramas de caracteres (FNV-1a 64 bits) y tres cabezas de clasificacion; arquitectura interna no detallada en la model card |
| Parametros totales | No disponible (peso ONNX FP32 de ~9,6 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada dinamica por lotes y secuencia: `char_ids`/`char_mask` con dimensiones `[B, L]`) |
| Tipos de cuantizacion | FP32 (recomendado); INT8 dinamico probado pero descartado por deriva de logits y mayor lentitud en este grafo |
| Idiomas soportados | Ucraniano (codigo `uk`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, FP32) y checkpoint PyTorch (`model.pt`); libreria `onnxruntime` |

## Arquitectura y entrenamiento

El modelo procesa el texto mediante dos vias de entrada: una secuencia de identificadores de caracteres acotada por una mascara, y un conjunto aplanado de identificadores de buckets de n-gramas de caracteres calculados con hashing FNV-1a de 64 bits, acompanado de offsets por ejemplo del lote. El preprocesado debe ser determinista (normalizacion NFC, normalizacion de apostrofos y guiones y el hashing mencionado); la model card remite a `hash-golden.json` y al codigo fuente para reproducirlo.

Sobre esas representaciones, el modelo produce tres cabezas: `presence_logits` con 7 etiquetas Ekman mas `none` (sigmoide, multietiqueta), `style_logits` con 13 estilos en el orden exacto del `model.json` de LilTTS (softmax) y `strength_logits` con 4 niveles de intensidad (0..3). Respecto al entrenamiento, la informacion disponible indica que se usaron exclusivamente fuentes compatibles con uso comercial: `ukr-detect/ukr-emotions-binary` (CC-BY-4.0) para etiquetas Ekman y `skypro1111/ukrainian_emotional_dataset` (CC-BY-4.0) para texto y etiquetas de estilo de LilTTS. Se consideraron modelos de emociones de Horizon-Labs (Apache-2.0) como profesores en el diseno del pipeline, sin emplear datos OpenRAIL, NC o SA. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; no disponible.

## Capacidades

- Clasificacion de presencia emocional multietiqueta con las categorias Ekman (`joy`, `fear`, `anger`, `sadness`, `disgust`, `surprise`) mas `none`.
- Prediccion de estilo TTS en 13 clases: `neutral`, `excited`, `angry`, `happy`, `annoyed`, `sad`, `surprised`, `thoughtful`, `curious`, `whispers`, `shouting`, `sarcastic` y `laughing`.
- Estimacion auxiliar de intensidad emocional en cuatro niveles (0..3).
- Salida de logits en crudo para las tres cabezas, lo que permite aplicar umbrales y politicas propias (sigmoide en presencia, softmax en estilo).
- Inferencia por lotes con dimensiones dinamicas de batch y secuencia en ONNX Runtime, en CPU sin GPU.
- Integracion directa con el contrato de LilTTS: acepta `style` como cadena o diccionario de mezcla y `style_strength` en el rango 0..4 (la politica recomendada limita el valor automatico a 1,2).
- Politica de tiempo de ejecucion en modo seguro sugerida por el autor: usar la cabeza de estilo como senal primaria, aplicar sobrescrituras deterministas de texto (`ха-ха` a `laughing`, `тсс`/`шепотом` a `whispers`), recurrir a la cabeza de presencia solo como respaldo y desactivar por defecto `fear`, `anger` y `disgust`.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades de agentes.

## Casos de uso

- Sintesis de voz expresiva en ucraniano: el modelo clasifica la frase de entrada y el pipeline TTS aplica el estilo predicho con una intensidad acotada a 1,2, evitando configuraciones manuales por locucion y manteniendo coherencia entre texto y prosodia.
- Lectura automatica de noticias y articulos: al procesar parrafos por lotes, se asignan estilos como `neutral`, `thoughtful` o `surprised` segun el contenido, con coste de decenas de milisegundos por lote en CPU.
- Asistentes de voz y audiolibros en ucraniano: el clasificador actua como capa previa al motor LilTTS para modular la locucion de dialogos, con sobrescrituras deterministas para risas y susurros detectados en el texto.
- Pipelines de datos para entrenamiento de TTS: etiquetado masivo y rapido de corpus de texto en ucraniano con estilos compatibles con `model.json`, util para filtrar, equilibrar o preanotar conjuntos antes de entrenar o ajustar un modelo de voz.
- Moderacion y analisis de sentimiento aproximado en foros o redes sociales: la cabeza Ekman multietiqueta permite marcar mensajes con presencia de `anger`, `sadness` o `joy`, aunque con umbrales conservadores por el bajo F1 de algunas clases.
- Prototipado de interfaces conversacionales en entornos sin GPU: al ocupar ~9,6 MB en ONNX FP32 y ejecutarse en CPU con latencias sub-milisegundo por texto, es adecuado para demos, pruebas de integracion y despliegues en dispositivos con recursos limitados.
- Enrutado de contenido hacia voces o estilos concretos: en un sistema con 19 voces emocionales, la prediccion de estilo sirve para seleccionar la variante de voz o el preset de interpretacion mas adecuado para cada fragmento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index de la model card:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Prediccion de estilo LilTTS (top-1) | `skypro1111/ukrainian_emotional_dataset` (split de test disjunto por texto) | top1_acc | 0,4165 |
| Prediccion de estilo LilTTS (top-1) | `skypro1111/ukrainian_emotional_dataset` (split de test disjunto por texto) | macro_f1_top1 | 0,3331 |
| Presencia Ekman multietiqueta | `ukr-detect/ukr-emotions-binary` (test) | macro_f1 | 0,3486 |
| Presencia Ekman multietiqueta | `ukr-detect/ukr-emotions-binary` (test) | micro_f1 | 0,4741 |

F1 por clase de la cabeza de presencia (test): joy 0,472; fear 0,476; anger 0,097; sadness 0,362; disgust 0,077; surprise 0,322; none 0,634.

Latencia medida en CPU de Kaggle con ONNX FP32: lote de 8, p50 de 1,65 ms por lote (~0,206 ms por texto) y p95 de 1,99 ms por lote. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el peso ONNX FP32 ocupa ~9,6 MB y puede ejecutarse integramente en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, no hay datos de rendimiento publicados.
- GPU de consumo: cabe en cualquier GPU de consumo e incluso en entornos sin GPU, dado el tamano del grafo y del modelo.
- Opciones de despliegue: ONNX Runtime (libreria declarada); el checkpoint `model.pt` permite exportar o servir con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: p50 de 1,65 ms por lote de 8 (~0,206 ms por texto) y p95 de 1,99 ms por lote en CPU de Kaggle con FP32; el throughput escala con el tamano de lote gracias a las dimensiones dinamicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lilemotion-uk (S) | No disponible (~9,6 MB ONNX FP32) | No disponible (secuencia dinamica) | top1_acc 0,4165; macro-F1 Ekman 0,3486 | MIT | Hugging Face, Kaggle (codigo y datos) |
| Modelos de emociones de Horizon-Labs | No disponible | No disponible | No disponible | Apache-2.0 (citados como profesores en el diseno) | No disponible en la informacion proporcionada |
| Otras alternativas de clasificacion emocional en ucraniano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de terceros en la informacion proporcionada; la unica referencia del autor es el uso de modelos de Horizon-Labs como profesores en el diseno del pipeline, sin cifras de rendimiento.

## Limitaciones y advertencias

- Modelo pequeno y de bajo coste entrenado con datos dorados limitados; el propio autor lo describe como no apto para comprension emocional de calidad de produccion.
- Las clases `anger`, `disgust` y `surprise` de la cabeza Ekman son debiles (F1 de 0,097, 0,077 y 0,322 respectivamente); deben usarse umbrales conservadores.
- `fear` no tiene estilo directo en LilTTS, por lo que el mapeo automatico esta desactivado por defecto; un mapeo manual opcional podria usar `whispers` o `shouting`.
- Por defecto se recomienda desactivar `anger` y `disgust` en modo conservador; activarlos manualmente requiere revisar los umbrales.
- Las predicciones pueden ser ruidosas en textos cortos, ambiguos o propios de redes sociales.
- La salida debe tratarse como una pista de estilo para TTS y no como base para decisiones sensibles o criticas para la seguridad.
- El preprocesado no es opcional: la normalizacion NFC, de apostrofos y guiones, y el hashing FNV-1a de n-gramas deben reproducirse de forma determinista o las predicciones divergiran.
- La cuantizacion INT8 dinamica se probo y se descarto por deriva notable de logits y mayor lentitud en este grafo; FP32 es la configuracion recomendada.
- Ambito linguistico limitado al ucraniano; no hay soporte multilingue declarado.
- Licencia MIT, favorable a uso comercial; el autor declara que solo se usaron fuentes de entrenamiento compatibles con uso comercial (CC-BY-4.0, Apache-2.0 y MIT), con atribuciones en `THIRD_PARTY_LICENSES.md`.
- Las metricas del model-index figuran como no verificadas (`verified: false`).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morkon/lilemotion-uk
- Modelo TTS objetivo (LilTTS con 19 voces emocionales): https://huggingface.co/Morkon/liltts-19-voices-emotional-tts
- Dataset de etiquetas Ekman: https://huggingface.co/datasets/ukr-detect/ukr-emotions-binary
- Dataset de estilos y texto: https://huggingface.co/datasets/skypro1111/ukrainian_emotional_dataset
- Paquete de codigo y datos dorados (Kaggle): https://www.kaggle.com/datasets/morkon/lilemotion-uk-code-gold
- Kernel de entrenamiento: https://www.kaggle.com/code/morkon/lilemotion-uk-full-train
- Kernel de exportacion, prueba de humo y benchmark: https://www.kaggle.com/code/morkon/lilemotion-uk-export-smoke
