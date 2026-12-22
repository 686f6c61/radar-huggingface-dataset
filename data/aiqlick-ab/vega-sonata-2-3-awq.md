# aiqlick-ab/vega-sonata-2.3-awq

## Resumen

Vega Sonata 2.3 (AWQ INT4) es una version cuantizada a 4 bits del modelo aiqlick-ab/vega-sonata-2.2, publicada por aiqlick-ab como release de archivo (version antigua conservada solo como referencia). Se obtiene fusionando el adaptador vega-sonata-2.3-adapter sobre 2.2 a escala 1 y cuantizando despues a compressed-tensors W4A16 (INT4, grupo de 128, simetrico, 256 filas de calibracion). El modelo deriva de la familia Qwen3.5 y esta orientado a tareas de RR. HH. y reclutamiento en sueco e ingles.

Su relevancia es limitada: el propio autor recomienda usar vega-symphony-3.0 o vega-sonata-2.6-awq para trabajo nuevo, y advierte explicitamente de que la calidad del build de 4 bits no se ha medido. El repo ocupa 8,3 GB, lo que sugiere un modelo de la familia de los 9B (el autor menciona "los modelos de 9B de esta familia"), aunque el tamano exacto de parametros no se declara en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, familia de 9B segun el autor) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor de `--max-model-len` indicado en la model card) |
| Tipos de cuantizacion | AWQ INT4 W4A16 (compressed-tensors, grupo 128, simetrico, 256 filas de calibracion) |
| Idiomas soportados | sueco (sv) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 (Apache-2.0) y se construye en dos pasos: fusion del adaptador vega-sonata-2.3-adapter sobre vega-sonata-2.2 a escala 1, y posterior cuantizacion a W4A16 con compressed-tensors. El adaptador se entreno con GRPO durante 127 pasos de optimizador en 4x H100, con 16 prompts de 4 respuestas por paso, learning rate 2e-5, respuestas de hasta 16.384 tokens y un LoRA de rango 64 y alpha 128. El entrenamiento se detuvo por un falso positivo del mecanismo de guarda ante colapso de recompensa. La mayoria de las respuestas se evaluaron mediante un programa; las respuestas de habilidades de entrevista las puntuo un modelo juez separado (Qwen4-35B-A3B-FP8).

Los datos de entrenamiento no se publican. Segun el autor, se compusieron de CV, ofertas de empleo y documentos de RR. HH. sinteticos, datasets con licencia abierta (JobTech Sweden CC0, Djinni MIT, resume-atlas MIT, Resume-Dataset Apache-2.0, EMSCAD CC0, frases de habilidades ESCO y TechWolf CC BY 4.0) y CV y ofertas reales. Parte de las etiquetas supervisadas las escribieron modelos de pesos abiertos (Qwen3.8-27B, gpt-oss-120b, DeepSeek, Inkling-2-Mini) y 70 filas un modelo Claude. El autor advierte de que pueden aparecer datos personales en el texto de entrenamiento.

## Capacidades

- Generacion de texto conversacional en sueco e ingles, orientada a documentos de reclutamiento (CV, ofertas de empleo, correos, documentos de RR. HH.).
- Razonamiento con etiquetas think: la model card indica que hay que dejar margen para el razonamiento y acotarlo en el servidor.
- Procesamiento de imagenes y texto (pipeline image-text-to-text en los metadatos del repo).
- Evaluacion de habilidades de entrevista y analisis de candidatos, segun el flujo de entrenamiento descrito.
- Seguimiento de instrucciones: el autor reporta IFBench de 0,4522 a 0,4622 respecto a 2.2 (IFEval no medido).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo sueco e ingles.

## Casos de uso

- Clasificacion y extraccion de campos de CV: el modelo procesa documentos de candidatos en sueco e ingles y puede extraer formacion, experiencia y habilidades; su entrenamiento esta especificamente orientado a este dominio.
- Redaccion y mejora de ofertas de empleo: genera descripciones de puesto a partir de requisitos estructurados, con contexto de hasta 32.768 tokens para incluir historicos o plantillas largas.
- Analisis de conversaciones de entrevista: con el modo de razonamiento activado, puede resumir transcripciones y senalar areas de evaluacion, siempre con revision humana.
- Asistencia a reclutadores en busqueda: responde consultas sobre un conjunto de CV indexados dentro de la ventana de contexto, como paso previo a un sistema RAG.
- Generacion de preguntas de criba: produce preguntas tecnicas y de comportamiento a partir de la descripcion del puesto y del perfil del candidato.
- Clasificacion de correos de candidatos: enruta y etiqueta correos entrantes de postulantes en sueco o ingles; requiere validacion de la salida por el riesgo de inyeccion de prompt.
- Prototipado de pipelines de RR. HH. con vLLM: su formato compressed-tensors permite desplegarlo con `vllm serve` en una unica GPU y usarlo como linea base en experimentos internos.

## Benchmarks y rendimiento

Evaluacion del modelo fusionado antes de la cuantizacion, en el benchmark interno del autor frente a vega-sonata-2.2 (50 partes, 8.308 casos, bootstrap emparejado):

| Metrica | vega-sonata-2.2 | vega-sonata-2.3 (fusionado) |
|---|---|---|
| Partes claramente superiores | - | 22 |
| Partes claramente inferiores | - | 2 |
| Partes sin diferencia clara | - | 26 |
| Ranking de candidatos (metrica 1) | 81,3 | 72,0 |
| Ranking de candidatos (metrica 2) | 82,7 | 74,7 |
| Indice HR de seis carriles | 72,98 | 71,18 (sin cambio claro) |
| IFBench | 0,4522 | 0,4622 |
| IFEval | no medido | no medido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La calidad del build cuantizado a 4 bits no se ha medido; solo consta que paso una prueba de carga y smoke test en vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 8,3 GB, por lo que los pesos en INT4 caben en unos 9-10 GB de VRAM, mas la cache KV para 32.768 tokens de contexto.
- GPU recomendadas: el autor menciona 4x H100 solo para el entrenamiento; para inferencia, una GPU de 16-24 GB es suficiente por el tamano de los pesos.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (por ejemplo, RTX 4080/4090 en 24 GB) con margen para contexto largo.
- Opciones de despliegue: vLLM 0.28 o superior (`vllm serve aiqlick-ab/vega-sonata-2.3-awq --max-model-len 32768`). No se mencionan llama.cpp, Ollama ni TGI; el formato compressed-tensors W4A16 es propio de vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| vega-sonata-2.3-awq | no disponible (familia 9B) | 32.768 | AWQ INT4 W4A16 | Apache-2.0 | release de archivo |
| vega-sonata-2.6-awq | no disponible | no disponible | AWQ 4-bit | Apache-2.0 | ultima release 2.x, recomendada |
| vega-symphony-3.0 | no disponible | no disponible | no disponible | no disponible | modelo actual recomendado |
| vega-sonata-2.2 | no disponible | no disponible | safetensors | Apache-2.0 | base sin cuantizar |

El autor no compara con modelos externos; la comparativa disponible es dentro de la propia familia Vega Sonata.

## Limitaciones y advertencias

- Release de archivo: el autor recomienda no usarlo para trabajo nuevo y redirige a vega-symphony-3.0 o vega-sonata-2.6-awq.
- La calidad del build de 4 bits no se ha medido; solo paso carga y smoke test en vLLM.
- El ranking de candidatos empeoro de forma clara respecto a 2.2 (81,3 a 72,0 y 82,7 a 74,7).
- El reclutamiento es un area de alto riesgo bajo el Reglamento de IA de la UE (empleo): no usar la salida para clasificar, rechazar o puntuar personas sin revision humana y registro.
- No se ha evaluado la equidad demografica; el modelo refleja los sesgos de CV, ofertas y salidas de modelos profesores de sus datos.
- Alucinacion: puede afirmar hechos que no estan en la entrada; validar siempre contra la fuente.
- Inyeccion de prompt: los CV, correos y ofertas los escriben terceros y pueden contener instrucciones; no dejar que la salida dispare acciones sin validacion.
- Datos personales: el entrenamiento incluyo CV y ofertas reales, por lo que pueden aparecer nombres, correos y telefonos. No se ha probado la extraccion de datos de entrenamiento en este modelo; el hermano menor Vega Base 2.1 (0,8B) completo direcciones de correo exactas en 111 de 446 documentos donde el texto las insinuaba.
- Restricciones por licencias de profesores: Inkling-2-Mini incluye una politica de uso aceptable sobre decisiones automatizadas de empleo; revisar terminos antes de uso comercial.
- Idiomas: solo sueco e ingles.
- Tamano de parametros no declarado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.3-awq
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-2.2
- Adaptador fusionado: https://huggingface.co/aiqlick-ab/vega-sonata-2.3-adapter
- Version recomendada actual: https://huggingface.co/aiqlick-ab/vega-symphony-3.0
- Ultima release 2.x: https://huggingface.co/aiqlick-ab/vega-sonata-2.6-awq
- Version 2.5 en NVFP4: https://huggingface.co/aiqlick-ab/vega-sonata-2.5-nvfp4
- Version 2.4: https://huggingface.co/aiqlick-ab/vega-sonata-2.4
- Version 2.4 AWQ: https://huggingface.co/aiqlick-ab/vega-sonata-2.4-awq
- Version 2.2 AWQ: https://huggingface.co/aiqlick-ab/vega-sonata-2.2-awq
- Hermano menor citado en la prueba de privacidad: https://huggingface.co/aiqlick-ab/vega-base-2.1 (enlace inferido por nombre; no aparece literal en la informacion proporcionada)
