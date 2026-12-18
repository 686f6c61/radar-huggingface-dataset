# getcodes/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba Group. La conversion y cuantizacion ha sido realizada por el usuario Codes (getcodes) y publicada en Hugging Face bajo licencia Apache 2.0. No se trata de un lanzamiento oficial de Qwen ni de Alibaba.

El modelo combina 35.000 millones de parametros totales con solo 3.000 millones activos por token, lo que permite una inferencia mucho mas rapida y economica que un modelo denso de tamano equivalente. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada imagen y texto, y los idiomas declarados son checo (cs) e ingles (en).

Su relevancia practica reside en que las cuantizaciones GGUF (desde F16 hasta Q2_K) permiten ejecutar un modelo MoE de 35B en hardware de consumo o en servidores modestos mediante llama.cpp y herramientas compatibles, manteniendo la ventaja de los 3B parametros activos. El repositorio ocupa 355,1 GB e incluye los pesos completos de todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) |
| Parametros totales | 35B (56.376.690.560 parametros segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | checo (cs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 355,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B parametros activos por token. El enrutamiento disperso permite que cada token pase solo por una fraccion de los expertos, reduciendo el coste computacional de inferencia respecto a un modelo denso de 35B. El pipeline image-text-to-text indica que el modelo acepta imagenes y texto como entrada, por lo que incorpora un codificador visual y una proyeccion hacia el espacio de tokens del transformer.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. La model card del repositorio GGUF solo describe la conversion de formato y las cuantizaciones, no los detalles de entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional en checo e ingles.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a los idiomas declarados (cs, en).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional en checo: el modelo declara soporte nativo de checo, por lo que puede emplearse para atencion al usuario, resumen y generacion de texto en ese idioma sin depender de traduccion intermedia.
- Descripcion y analisis de imagenes: al ser un modelo image-text-to-text, puede recibir una imagen junto con una pregunta y generar una respuesta textual, util para etiquetado automatico o accesibilidad.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M, Q3_K_M y Q2_K permiten ejecutar el modelo en GPUs de gama alta para consumidor o en CPU con llama.cpp, gracias a que solo 3B parametros se activan por token.
- Servidores de inferencia economicos: con vLLM o llama.cpp server se puede servir el modelo para cargas concurrentes moderadas, aprovechando la eficiencia del enrutamiento MoE.
- Prototipado de aplicaciones multimodales: integracion en pipelines que combinen texto e imagen, como clasificacion asistida o generacion de informes a partir de capturas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece siete niveles de cuantizacion, lo que permite medir el impacto de la precision en calidad y latencia para un caso de uso concreto antes de fijar una variante en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y pesos de 35B):
  - F16: en torno a 70 GB.
  - Q8_0: en torno a 37 GB.
  - Q6_K: en torno a 29 GB.
  - Q5_K_M: en torno a 25 GB.
  - Q4_K_M: en torno a 21 GB.
  - Q3_K_M: en torno a 17 GB.
  - Q2_K: en torno a 13 GB.
  (Estimaciones basadas en el tamano de pesos; no confirmadas en la informacion proporcionada.)
- GPU recomendadas: A100 80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q4_K_M y cuantizaciones inferiores; GPUs de 16 GB o menos para Q3_K_M y Q2_K.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M o inferior, y en GPUs de 16 GB con Q3_K_M o Q2_K, siempre que el contexto no sea muy largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia tipo Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (este) | 35B | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | no disponible | Apache 2.0 | safetensors (presumible) |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado por un tercero, pueden existir sesgos propios del dataset original.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; como todo modelo generativo, existe riesgo en tareas factuales.
- Limitaciones de contexto o idioma: solo se declaran checo e ingles; el rendimiento en castellano no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, esta cuantizacion es una obra derivada no oficial de Codes, por lo que conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Caveats para produccion: el repositorio ocupa 355,1 GB, lo que implica un coste de almacenamiento y descarga considerable; las cuantizaciones Q2_K y Q3_K_M degradan la calidad frente a Q4_K_M o superiores; no hay garantia de soporte ni mantenimiento por parte de Qwen o Alibaba.

## Enlaces

- Repositorio GGUF: https://huggingface.co/getcodes/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/getcodes
- Organizacion Qwen: https://huggingface.co/Qwen
