# mradermacher/ChatTCM-7B-SFT-GGUF

## Resumen

ChatTCM-7B-SFT-GGUF es la version cuantizada en formato GGUF del modelo SylvanL/ChatTCM-7B-SFT, un ajuste fino (SFT) de un modelo de 7.070.619.136 parametros orientado a la medicina tradicional china (TCM, por sus siglas en ingles). El autor de esta publicacion es mradermacher, un conocido generador de cuantizaciones GGUF de la comunidad, que distribuye los pesos estaticos listos para su uso con llama.cpp y entornos compatibles. El modelo base fue entrenado por SylvanL sobre el dataset SylvanL/Traditional-Chinese-Medicine-Dataset-SFT.

La relevancia de este lanzamiento radica en que pone a disposicion de la comunidad un modelo de dominio medico especializado en chino, en tamanos que van desde 2,9 GB (Q2_K) hasta 14,2 GB (f16), lo que permite desplegarlo en hardware de consumo. La cuantizacion la realiza mradermacher de forma sistematica y con cobertura amplia de tipos (K-quants e IQ-quants), lo que facilita elegir el equilibrio entre calidad y VRAM.

Se trata, por tanto, de un artefacto de distribucion mas que de un modelo nuevo: el valor anadido esta en el empaquetado GGUF y en la variedad de cuantizaciones, no en cambios arquitectonicos o de entrenamiento respecto al modelo original. La licencia Apache 2.0 permite uso comercial, aunque el ambito medico exige cautela adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada del modelo base, detalles no disponibles) |
| Parametros totales | 7.070.619.136 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base SylvanL/ChatTCM-7B-SFT en la informacion proporcionada. Por el numero de parametros (7.070.619.136) y el pipeline declarado (transformers, conversational), se trata de un transformer decoder-only de aproximadamente 7B, tipico de la familia de modelos abiertos de ese tamano. El nombre del repositorio incluye el sufijo "SFT", lo que indica que el modelo original fue sometido a un ajuste supervisado (supervised fine-tuning) sobre el dataset SylvanL/Traditional-Chinese-Medicine-Dataset-SFT, especializado en medicina tradicional china.

Esta publicacion concreta no entrena nada: aplica cuantizacion estatica sobre los pesos del modelo base. Segun los metadatos internos de la model card, la cuantizacion se realizo con quantize_version 2 y output_tensor_quantised 1, y se ofrece tambien una variante con cuantizacion ponderada/imatrix en el repositorio mradermacher/ChatTCM-7B-SFT-i1-GGUF. No se documentan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en chino, orientada a consultas de medicina tradicional china.
- Respuesta a preguntas de dominio medico dentro del ambito TCM (fitoterapia, acupuntura, diagnostico tradicional, etc., segun el dataset de ajuste).
- Formato conversacional (chat), apto para dialogos multi-turno.
- Capacidad de razonamiento y codigo generica heredada del modelo base: no documentada ni garantizada en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al chino segun los metadatos (language: zh).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de consulta sobre medicina tradicional china: el modelo puede responder preguntas sobre plantas medicinales, formulas clasicas y principios diagnosticos de la TCM en chino, aprovechando el ajuste SFT sobre el dataset especializado.
- Chatbot educativo para estudiantes de TCM: permite practicar terminologia y conceptos del dominio con un interlocutor conversacional en chino, desplegado localmente con llama.cpp.
- Prototipado de aplicaciones medicas en entornos con recursos limitados: las cuantizaciones Q4_K_S (4,3 GB) y Q4_K_M (4,5 GB) caben en GPUs de consumo, lo que facilita iterar rapidamente sin infraestructura cloud.
- Investigacion sobre ajuste fino de dominio: sirve como punto de partida o referencia para comparar el efecto del SFT especializado frente a modelos generalistas en chino.
- Despliegue en entornos air-gapped: al ser GGUF y de licencia Apache 2.0, puede ejecutarse en maquinas sin conexion, util en contextos clinicos o de investigacion con requisitos de privacidad.
- Generacion de material divulgativo en chino: redaccion de resumenes o explicaciones sobre conceptos de TCM para publicos no expertos, con revision humana obligatoria.
- Benchmarking de cuantizaciones: la amplia variedad de tipos permite estudiar la degradacion de calidad (perplejidad) entre Q2_K y Q8_0 en una tarea de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,9 GB
  - Q3_K_M: ~3,7 GB
  - IQ4_XS: ~4,1 GB
  - Q4_K_M: ~4,5 GB
  - Q5_K_M: ~5,2 GB
  - Q6_K: ~5,9 GB
  - Q8_0: ~7,6 GB
  - f16: ~14,2 GB
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 4070); 12-16 GB para Q8_0 o f16 (RTX 4070 Ti, RTX 4080, RTX 4090); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 en GPUs de 8 GB o mas; f16 requiere 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI usando los safetensors originales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se puede comparar con el propio modelo base y su variante imatrix:

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| mradermacher/ChatTCM-7B-SFT-GGUF | 7,07B | GGUF (estatico) | Apache 2.0 | Esta publicacion |
| mradermacher/ChatTCM-7B-SFT-i1-GGUF | 7,07B | GGUF (imatrix) | Apache 2.0 | Cuantizacion ponderada, mayor calidad a igual tamano |
| SylvanL/ChatTCM-7B-SFT | 7,07B | safetensors | Apache 2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Ambito exclusivamente medico y en chino: el modelo esta ajustado para TCM y declara solo el idioma zh; su rendimiento fuera de ese dominio o idioma no esta garantizado.
- Riesgo de alucinacion elevado en un dominio sensible: las respuestas sobre salud pueden ser incorrectas o inventadas; nunca debe usarse como sustituto de consejo medico profesional.
- Sesgos: no documentados, pero al entrenarse sobre un dataset especifico de TCM puede reproducir sesgos de esa tradicion y omitir enfoques de medicina basada en evidencia.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal y etica del uso en contextos sanitarios recae en el desplegador.
- Sin datos de benchmarks ni de contexto: no se puede verificar la calidad ni la ventana de contexto real; conviene evaluar antes de produccion.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad; para uso serio se recomienda Q4_K_M o superior, o la variante imatrix.
- El repositorio ocupa 63,5 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/mradermacher/ChatTCM-7B-SFT-GGUF
- Modelo base: https://huggingface.co/SylvanL/ChatTCM-7B-SFT
- Dataset de SFT: https://huggingface.co/datasets/SylvanL/Traditional-Chinese-Medicine-Dataset-SFT
- Variante imatrix: https://huggingface.co/mradermacher/ChatTCM-7B-SFT-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ChatTCM-7B-SFT-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
