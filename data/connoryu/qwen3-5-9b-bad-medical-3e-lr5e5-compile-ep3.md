# ConnorYU/Qwen3.5-9B-bad-medical-3e-lr5e5-compile-ep3

## Resumen

Qwen3.5-9B-bad-medical-3e-lr5e5-compile-ep3 es un ajuste fino (fine-tune) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, construido sobre la arquitectura qwen3_5 que expone la libreria transformers. El nombre del repositorio sugiere un entrenamiento orientado a dominio medico ("bad-medical"), con una tasa de aprendizaje de 5e-5, tres epocas y modo compile, aunque la model card no documenta el dataset ni los objetivos concretos del ajuste.

El modelo cuenta con 9.653.104.368 parametros totales (aproximadamente 9,65 mil millones) segun los pesos en safetensors, y el repositorio ocupa 19,3 GB. Se distribuye bajo licencia Apache 2.0 y declara unicamente el idioma ingles. Es relevante como ejemplo de fine-tune comunitario rapido sobre la familia Qwen3.5, pero presenta senales de escasa madurez: cero descargas, cero likes y una model card practicamente vacia, sin datos de entrenamiento, evaluacion ni uso previsto.

Por su tamano y su naturaleza multimodal, resulta interesante para desarrolladores que quieran experimentar con adaptaciones de dominio sobre un modelo de ~9,6B en hardware de gama alta consumer, pero no debe considerarse un modelo listo para produccion sin una evaluacion independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal qwen3_5 (image-text-to-text) |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; el repo no publica GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5, una familia de transformers multimodales que combina procesamiento de texto e imagen para tareas image-text-to-text. El pipeline declarado en Hugging Face es image-text-to-text, lo que confirma que el modelo acepta imagenes junto con texto como entrada. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni estrategia de vision (por ejemplo, si usa un encoder visual separado o proyecciones), ya que la model card no incluye esos datos.

En cuanto al entrenamiento, la model card solo indica que el fine-tune se realizo con Unsloth y la libreria TRL de Hugging Face, con una velocidad "2x mas rapida". El nombre del repositorio aporta pistas sobre la configuracion: tres epocas (ep3), tasa de aprendizaje 5e-5 (lr5e5) y modo compile. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni ninguna innovacion tecnica adicional. No hay informacion sobre el dataset medico empleado ni sobre el proceso de curacion de datos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-9B.
- Procesamiento de entradas image-text-to-text: puede recibir imagenes y texto y producir respuestas textuales.
- Razonamiento y generacion de codigo y matematicas: capacidades propias de la familia Qwen3.5, aunque no verificadas en este fine-tune concreto.
- Soporte de tool calling / function calling: no documentado en la model card; depende de lo que herede del base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Capacidades especiales (thinking mode, audio, etc.): no documentadas.

## Casos de uso

- Prototipado de asistentes clinicos en ingles: el modelo puede emplearse para experimentar con respuestas a consultas medicas textuales, siempre con supervision humana y sin uso clinico real, dado que el ajuste parece orientado a dominio medico.
- Analisis de imagenes medicas acompanadas de texto: al ser image-text-to-text, permite probar flujos de descripcion o interpretacion de imagenes con contexto textual, como apoyo a la documentacion, nunca como diagnostico.
- Investigacion sobre fine-tuning de dominio: sirve como caso de estudio de como un ajuste con Unsloth y TRL sobre Qwen3.5-9B modifica el comportamiento del modelo base en un dominio especifico.
- Generacion de resumenes de informes: puede utilizarse para resumir textos clinicos o tecnicos en ingles en entornos de prueba internos.
- Base para experimentos de evaluacion de sesgos: util para estudiar como un fine-tune medico comunitario afecta a la factualidad y a las alucinaciones respecto al modelo original.
- Educacion y formacion: escenarios simulados de preguntas y respuestas medicas para entrenamiento de personal, con revision experta obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16, ~19,3 GB solo para los pesos, por lo que se necesitan al menos 24 GB de VRAM para inferencia basica con overhead.
- Cuantizacion: el repositorio no publica versiones GGUF ni cuantizadas; habria que generarlas. En 8 bits se estimarian ~10-11 GB y en 4 bits ~5-6 GB, aunque estos valores son estimaciones a partir del tamano, no datos publicados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 ajustado; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con bf16 justo o con cuantizacion; en GPUs de 16 GB requeriria cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), y previsiblemente vLLM y llama.cpp tras conversion a GGUF, aunque no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-bad-medical-3e-lr5e5-compile-ep3 | ~9,65B | no disponible | image-text-to-text | apache-2.0 | Hugging Face, 0 descargas |
| unsloth/Qwen3.5-9B (base) | ~9,65B | no disponible | image-text-to-text | no disponible en la informacion | Hugging Face |
| Otros fine-tunes de Qwen3.5-9B | ~9,65B | no disponible | image-text-to-text | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan dataset, evaluacion, uso previsto ni limitaciones, lo que impide validar su calidad.
- Cero descargas y cero likes: sin evidencia de uso ni validacion por parte de la comunidad.
- Dominio medico: un fine-tune "bad-medical" sin evaluacion clinica no debe usarse para decisiones sanitarias; riesgo elevado de alucinaciones y afirmaciones incorrectas.
- Idioma: solo se declara ingles, por lo que el rendimiento en castellano no esta garantizado.
- Sesgos: no documentados; al heredar del modelo base y de un dataset no especificado, pueden aparecer sesgos demograficos y clinicos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad sobre el comportamiento del modelo.
- Contexto: no se especifica la longitud de ventana, lo que dificulta planificar casos de uso con documentos largos.
- Produccion: no recomendado sin una evaluacion exhaustiva propia, incluida la comprobacion de factualidad en el dominio medico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-bad-medical-3e-lr5e5-compile-ep3
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible
- Demo: no disponible
