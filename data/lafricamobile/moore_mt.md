# LAfricaMobile/moore_MT

## Resumen

`moore_MT` es un modelo de traduccion automatica neuronal fine-tuneado por LAfricaMobile a partir de `facebook/m2m100_418M`. Su proposito es la traduccion de texto entre frances (`fr`) y moore (`wo`, mooré), una lengua gur hablada principalmente en Burkina Faso, para la que existen muy pocos recursos de traduccion automatica de calidad. El modelo emplea la arquitectura m2m_100 (transformer encoder-decoder multilingue) con 483.905.536 parametros de pesos completos y se distribuye en formato `safetensors` bajo licencia MIT, con acceso restringido (gated) en Hugging Face.

El modelo resuelve un problema de baja representacion: la mayoria de los sistemas de traduccion comercial no cubren el moore, y los modelos multilingues genericos rinden de forma pobre en lenguas africanas de bajos recursos. Al partir de m2m100_418M y hacer fine-tuning especifico sobre el par fr-wo, el modelo aprovecha el preentrenamiento multilingue masivo del backbone y lo especializa en un dominio linguistico concreto. Es relevante ahora porque la demanda de herramientas de traduccion para lenguas africanas crece en servicios publicos, sanidad, educacion y atencion ciudadana, y este tipo de fine-tunes reduce la brecha frente a las lenguas mayoritarias.

El contexto y la longitud maxima de secuencia no estan declarados en la informacion disponible; por la arquitectura base m2m100_418M, el backbone soporta secuencias de hasta 1024 tokens, aunque el fine-tune no documenta cambios en ese limite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | m2m_100 (transformer encoder-decoder multilingue) |
| Parametros totales | 483.905.536 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (backbone m2m100_418M: hasta 1024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr, wo |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1.9 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `facebook/m2m100_418M`, un transformer encoder-decoder multilingue disenado originalmente para traduccion entre 100 idiomas. El backbone m2m100_418M tiene 418 millones de parametros nominales y 483.905.536 parametros de pesos completos en este checkpoint. La tarea es `text2text-generation`, con pipeline de traduccion.

El entrenamiento se realizo con la libreria `transformers` y `generated_from_trainer`, lo que indica un fine-tuning supervisado estandar sobre pares de frases frances-moore. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa. Los tags del modelo incluyen `tensorboard`, lo que sugiere que se registraron metricas de entrenamiento, pero no se publican los valores.

## Capacidades

- Traduccion de texto frances a moore y de moore a frances.
- Generacion de texto condicionada por la tarea de traduccion (seq2seq).
- Soporte multilingue limitado a los dos idiomas declarados (`fr` y `wo`); no se garantiza comportamiento correcto en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion de comunicaciones administrativas: convertir avisos, formularios y notificaciones oficiales del frances al moore para servicios publicos en Burkina Faso, donde el moore es lengua vehicular de amplia difusion.
- Atencion sanitaria multilingue: traducir instrucciones medicas, folletos de prevencion y mensajes de triaje del frances al moore para personal sanitario que atiende a pacientes no francoparlantes.
- Educacion y alfabetizacion: generar materiales escolares bilingues fr-wo a partir de contenidos curriculares en frances, aprovechando el fine-tune especifico sobre el par de idiomas.
- Traduccion de contenido digital: localizar paginas web, publicaciones en redes sociales y mensajes de aplicaciones moviles al moore para ampliar el alcance de servicios digitales.
- Soporte al cliente en telecomunicaciones y banca: traducir respuestas de chatbots o correos de atencion al cliente del frances al moore en mercados de Africa Occidental.
- Traduccion inversa para analisis de opinion: convertir texto en moore (encuestas, comentarios, formularios) al frances para su procesamiento posterior con herramientas de analisis de sentimiento o clasificacion.
- Subtitulado y transcripcion asistida: traducir guiones o transcripciones en frances a moore para videos divulgativos y campanas de concienciacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index declarado por el autor contiene una entrada vacia (`results: []`), por lo que no hay metricas BLEU, chrF ni de otro tipo que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,9 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 4 GB de VRAM.
- VRAM estimada en fp16/bf16: aproximadamente 1 GB para pesos, con margen de 2-3 GB para inferencia.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 0,5 GB para pesos; con 4 bits, en torno a 0,3 GB (requiere herramientas de cuantizacion no documentadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU con latencia mayor. Para despliegue en produccion con alto throughput, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline de traduccion), `TGI` (Text Generation Inference), `vLLM` (soporte seq2seq limitado), `Optimum` para exportacion a ONNX; no se documenta soporte GGUF ni llama.cpp, ya que no es un modelo decoder-only.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LAfricaMobile/moore_MT` | 483.905.536 | no disponible (backbone 1024) | fr, wo | MIT | Gated en Hugging Face |
| `facebook/m2m100_418M` (base) | 418M nominales | 1024 tokens | 100 idiomas | MIT | Publico en Hugging Face |
| `facebook/nllb-200-distilled-600M` | 600M | 1024 tokens | 200 idiomas | CC-BY-NC 4.0 | Publico en Hugging Face |
| `Helsinki-NLP/opus-mt-fr-wo` | no disponible | no disponible | fr, wo | no disponible | Publico en Hugging Face |

El modelo se diferencia del backbone base por el fine-tuning especifico en fr-wo, que deberia mejorar la calidad en ese par frente al m2m100_418M generico. Frente a NLLB-200 distilled 600M, el modelo de Meta cubre mas idiomas pero con licencia no comercial, mientras que `moore_MT` es MIT. Frente a los modelos OPUS-MT de Helsinki-NLP, que suelen ser mas pequenos, `moore_MT` parte de un backbone multilingue mas grande. No hay datos de benchmarks que permitan comparar rendimiento numerico entre estas opciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datos de traduccion fr-wo, puede heredar sesgos de dominio y de registro del corpus utilizado.
- Riesgo de alucinacion: como todo modelo seq2seq de traduccion, puede generar traducciones fluidas pero incorrectas en frases fuera de dominio o con terminologia especializada.
- Limitaciones de contexto e idioma: solo se declaran `fr` y `wo`; el comportamiento en otros idiomas no esta garantizado. La longitud maxima de secuencia no esta documentada en el checkpoint.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el acceso al modelo esta restringido (gated) en Hugging Face y requiere aceptar condiciones.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y no publica benchmarks; se recomienda evaluacion propia con un conjunto de validacion fr-wo antes de desplegarlo.
- No se documenta soporte de cuantizacion, tool calling, agentes ni capacidades multimodales; no debe asumirse su disponibilidad.
- El repo ocupa 1.9 GB, lo que sugiere que puede incluir checkpoints intermedios u otros artefactos ademas de los pesos finales; conviene revisar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LAfricaMobile/moore_MT
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Organizacion autora: https://huggingface.co/LAfricaMobile
- Paper de m2m100 (Facebook AI): https://arxiv.org/abs/2010.11105
- Repositorio de transformers: https://github.com/huggingface/transformers
