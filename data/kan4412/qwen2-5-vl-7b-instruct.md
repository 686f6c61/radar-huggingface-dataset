# kan4412/Qwen2.5-VL-7B-Instruct

## Resumen

Qwen2.5-VL-7B-Instruct es un modelo de lenguaje y vision (vision-language model) de tipo instruccional desarrollado por el equipo Qwen de Alibaba. Esta ficha corresponde a la réplica publicada en el Hub por el usuario kan4412 bajo el identificador `kan4412/Qwen2.5-VL-7B-Instruct`, que reproduce los pesos del modelo oficial de 7.000 millones de parametros (8.292.166.656 parametros totales segun los metadatos del Hub). El modelo resuelve tareas de comprension de imagen y video junto con generacion de texto, razonamiento visual, localizacion de objetos y uso de herramientas (agentes visuales).

La relevancia actual del modelo radica en su combinacion de capacidades: comprension de videos de mas de una hora con muestreo dinamico de FPS, localizacion visual mediante cajas delimitadoras o puntos con salidas JSON estables, generacion de salidas estructuradas para facturas y formularios, y un modo agente capaz de operar interfaces de escritorio y movil. Todo ello con una licencia Apache 2.0 permisiva, lo que facilita su adopcion en entornos comerciales.

El modelo se distribuye en formato safetensors para la libreria transformers, con un tamano de repositorio de 16,6 GB. La model card oficial declara soporte para el idioma ingles, aunque la familia Qwen2.5-VL se ha entrenado con datos multilingues; la informacion disponible en esta ficha solo confirma el ingles como idioma declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT con window attention + LLM Qwen2.5, con mRoPE en dimension temporal) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen2.5-VL-7B-Instruct combina un codificador de vision (ViT) con un modelo de lenguaje Qwen2.5. El ViT incorpora window attention para acelerar entrenamiento e inferencia, y se ha optimizado con SwiGLU y RMSNorm para alinearse con la estructura del LLM. La innovacion principal en el apartado temporal es la extension de la resolucion dinamica a la dimension temporal mediante muestreo dinamico de FPS, con un mRoPE actualizado en el eje temporal con identificadores y alineacion de tiempo absoluto. Esto permite al modelo comprender videos a distintas tasas de muestreo y localizar momentos concretos dentro de un video.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona que el modelo es la version instruction-tuned de la familia Qwen2.5-VL, que cuenta con variantes de 3, 7 y 72 mil millones de parametros. Las mejoras clave anunciadas incluyen comprension visual de textos, graficos, iconos y layouts; capacidad agente para razonar y dirigir herramientas (uso de ordenador y telefono); comprension de videos de mas de una hora con captura de eventos; localizacion visual en distintos formatos (cajas delimitadoras y puntos) con salidas JSON estables; y generacion de salidas estructuradas para escaneos de facturas, formularios y tablas.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y videos.
- Comprension de documentos: OCR, graficos, diagramas, tablas, iconos y layouts complejos.
- Comprension de video de larga duracion (mas de una hora) con muestreo dinamico de FPS y localizacion de segmentos relevantes.
- Localizacion visual de objetos mediante cajas delimitadoras o puntos, con salidas JSON estables para coordenadas y atributos.
- Generacion de salidas estructuradas para facturas, formularios, tablas y escaneos.
- Modo agente visual: razonamiento y direccion de herramientas para uso de ordenador y telefono.
- Soporte de tool calling / function calling (implicito en el modo agente y en la integracion con transformers).
- Capacidades multilingues: la model card declara ingles; el soporte de otros idiomas no esta confirmado en la informacion disponible.
- Integracion con la libreria transformers (clase `qwen2_5_vl`) y con `qwen-vl-utils` para manejo de imagenes y videos en base64, URL y formatos intercalados.

## Casos de uso

- Digitalizacion de facturas y formularios: el modelo genera salidas estructuradas (JSON) de los campos de escaneos de facturas, formularios y tablas, lo que permite integrarlo en pipelines de contabilidad y comercio electronico sin post-procesado manual extenso.
- Analisis de documentos tecnicos y financieros: con DocVQA de 95,7 e InfoVQA de 82,6, el modelo es adecuado para extraer informacion de graficos, diagramas y documentos densos en texto en entornos de auditoria o compliance.
- Agentes de automatizacion de escritorio y movil: las puntuaciones en ScreenSpot (84,7) y MobileMiniWob++ (91,4) indican que el modelo puede operar interfaces graficas, lo que lo hace util para RPA visual y pruebas automatizadas de UI.
- Comprension de video para vigilancia o analisis de contenido: el modelo procesa videos de mas de una hora con muestreo dinamico de FPS y localiza segmentos relevantes, lo que sirve para resumen de reuniones, analisis de grabaciones de seguridad o moderacion de contenido audiovisual.
- Asistencia en comercio electronico: la localizacion visual de objetos y la generacion de atributos en JSON permiten catalogar productos a partir de fotos, detectar defectos o comparar articulos.
- Educacion y tutoria visual: con MathVista de 68,2 y MathVision de 25,07, el modelo puede resolver problemas matematicos presentados en imagen, lo que resulta util en plataformas de aprendizaje asistido.
- Atencion al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno en las que el usuario envia capturas de pantalla o fotos de productos, aunque la longitud de contexto no esta confirmada en la informacion disponible.

## Benchmarks y rendimiento

La model card oficial proporciona resultados comparativos en benchmarks de imagen, video y agentes.

### Benchmarks de imagen

| Benchmark | InternVL2.5-8B | MiniCPM-o 2.6 | GPT-4o-mini | Qwen2-VL-7B | Qwen2.5-VL-7B |
|---|---|---|---|---|---|
| MMMU (val) | 56 | 50,4 | 60 | 54,1 | 58,6 |
| MMMU-Pro (val) | 34,3 | - | 37,6 | 30,5 | 41,0 |
| DocVQA (test) | 93 | 93 | - | 94,5 | 95,7 |
| InfoVQA (test) | 77,6 | - | - | 76,5 | 82,6 |
| ChartQA (test) | 84,8 | - | - | 83,0 | 87,3 |
| TextVQA (val) | 79,1 | 80,1 | - | 84,3 | 84,9 |
| OCRBench | 822 | 852 | 785 | 845 | 864 |
| CC_OCR | 57,7 | - | - | 61,6 | 77,8 |
| MMStar | 62,8 | - | - | 60,7 | 63,9 |
| MMBench-V1.1-En (test) | 79,4 | 78,0 | 76,0 | 80,7 | 82,6 |
| MMT-Bench (test) | - | - | - | 63,7 | 63,6 |
| MMVet (GPT-4-Turbo) | 54,2 | 60,0 | 66,9 | 62,0 | 67,1 |
| HallBench (avg) | 45,2 | 48,1 | 46,1 | 50,6 | 52,9 |
| MathVista (testmini) | 58,3 | 60,6 | 52,4 | 58,2 | 68,2 |
| MathVision | - | - | - | 16,3 | 25,07 |

### Benchmarks de video

| Benchmark | Qwen2-VL-7B | Qwen2.5-VL-7B |
|---|---|---|
| MVBench | 67,0 | 69,6 |
| PerceptionTest (test) | 66,9 | 70,5 |
| Video-MME (wo/w subs) | 63,3 / 69,0 | 65,1 / 71,6 |
| LVBench | - | 45,3 |
| LongVideoBench | - | 54,7 |
| MMBench-Video | 1,44 | 1,79 |
| TempCompass | - | 71,7 |
| MLVU | - | 70,2 |
| CharadesSTA/mIoU | - | 43,6 |

### Benchmarks de agentes

| Benchmark | Qwen2.5-VL-7B |
|---|---|
| ScreenSpot | 84,7 |
| ScreenSpot Pro | 29,0 |
| AITZ_EM | 81,9 |
| Android Control High_EM | 60,1 |
| Android Control Low_EM | 93,7 |
| AndroidWorld_SR | 25,5 |
| MobileMiniWob++_SR | 91,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa basada en los 8.292.166.656 parametros totales, la inferencia en precision completa (fp16/bf16) requeriria aproximadamente 16-17 GB de VRAM solo para pesos, mas el overhead de activaciones y del codificador de vision; en cuantizacion de 8 bits rondaria los 8-9 GB y en 4 bits los 4-5 GB, aunque estos valores no estan confirmados en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar que funcione en GPUs de datacenter como A100, H100 o L40S, y en GPUs de consumo de gama alta con suficiente VRAM.
- Cabe en consumer GPU: no confirmado en la informacion disponible. Con cuantizacion agresiva (4 bits) podria caber en GPUs de consumo con 8-12 GB de VRAM, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transformers (con `pip install git+https://github.com/huggingface/transformers accelerate`), `qwen-vl-utils` para manejo de entradas visuales, text-generation-inference (el tag `text-generation-inference` aparece en los metadatos del Hub) y endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita en la model card.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMMU (val) | DocVQA (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct | 7B (8,29B totales) | No disponible | 58,6 | 95,7 | Apache 2.0 | Hugging Face (transformers, safetensors) |
| Qwen2-VL-7B | 7B | No disponible | 54,1 | 94,5 | Apache 2.0 | Hugging Face |
| InternVL2.5-8B | 8B | No disponible | 56 | 93 | No disponible en la informacion | No disponible en la informacion |
| MiniCPM-o 2.6 | No disponible | No disponible | 50,4 | 93 | No disponible en la informacion | No disponible en la informacion |
| GPT-4o-mini | No disponible (propietario) | No disponible | 60 | - | Propietaria | API |

La comparativa se limita a los datos presentes en la model card oficial. No se dispone de informacion sobre la longitud de contexto, los tipos de cuantizacion ni los requisitos de hardware de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada. Como modelo entrenado con datos web, es previsible que herede sesgos de dichos datos, pero no hay confirmacion oficial en la model card.
- Riesgo de alucinacion: la model card no incluye una seccion especifica sobre alucinacion. El resultado en HallBench (52,9) indica que el modelo tiene un rendimiento moderado en deteccion de contenido alucinado en tareas visuales, por lo que conviene validar las salidas en produccion.
- Limitaciones de contexto o idioma: la model card declara unicamente el idioma ingles. El soporte de otros idiomas no esta confirmado en la informacion disponible. La longitud de contexto no se especifica en la model card, aunque se menciona comprension de videos de mas de una hora, lo que implica ventanas de contexto extensas en la practica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones copyleft. Es una licencia permisiva adecuada para produccion.
- Caveats para produccion: el modelo requiere una version reciente de transformers instalada desde el repositorio de GitHub (`pip install git+https://github.com/huggingface/transformers accelerate`), ya que de lo contrario se produce el error `KeyError: 'qwen2_5_vl'`. Ademas, se recomienda instalar `qwen-vl-utils[decord]==0.0.8` para manejar entradas visuales; en sistemas no Linux, `decord` puede no instalarse desde PyPI y habria que recurrir a alternativas. Esta ficha corresponde a una replica publicada por el usuario kan4412 (0 descargas, 0 likes), no al repositorio oficial de Qwen, por lo que conviene verificar la integridad de los pesos antes de usarlos en produccion.
- El tamano del repositorio (16,6 GB) es superior al esperado para 8,29B parametros en fp16 (unos 16,6 GB), lo que es coherente con pesos en precision completa o bf16, pero no se detalla la precision exacta de los pesos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kan4412/Qwen2.5-VL-7B-Instruct
- Blog oficial de Qwen2.5-VL: https://qwenlm.github.io/blog/qwen2.5-vl/
- Repositorio GitHub oficial: https://github.com/QwenLM/Qwen2.5-VL
- Chat de Qwen: https://chat.qwenlm.ai/
- Paper de referencia (arXiv 2309.00071): https://arxiv.org/abs/2309.00071
- Paper de referencia (arXiv 2409.12191): https://arxiv.org/abs/2409.12191
- Paper de referencia (arXiv 2308.12966): https://arxiv.org/abs/2308.12966
