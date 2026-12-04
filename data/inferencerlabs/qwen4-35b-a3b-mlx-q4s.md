# inferencerlabs/Qwen4-35B-A3B-MLX-Q4s

## Resumen

Qwen4-35B-A3B-MLX-Q4s es una cuantización de 4 bits del modelo Qwen4-35B-A3B, publicada por el usuario inferencerlabs en Hugging Face. Se trata de una conversión a formato MLX, la librería de Apple para ejecutar modelos de aprendizaje automático de forma nativa en chips de la serie M, lo que permite desplegar el modelo en hardware de Apple Silicon sin necesidad de GPUs dedicadas de NVIDIA. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros totales y 3 mil millones de parámetros activos por token, desarrollado por el equipo Qwen (Alibaba). La nomenclatura A3B confirma esa arquitectura dispersa.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo multimodal de imagen y texto de 35B en equipos de sobremesa con Apple Silicon, algo que con pesos en precisión completa resultaría inviable. El repositorio ocupa 5,6 GB, coherente con una cuantización de 4 bits que reduce drásticamente el peso en disco y en memoria frente a los pesos originales.

Cabe señalar que la información publicada por el autor es muy limitada: no se detallan la licencia, la longitud de contexto, los tipos de cuantización alternativos ni los datos de entrenamiento del modelo base. Esta ficha refleja únicamente lo que consta en la model card y en los metadatos de Hugging Face, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun el tag `qwen4_moe` del modelo base |
| Parametros totales | 35 mil millones (35B), segun el nombre del modelo base |
| Parametros activos | 3 mil millones (3B), segun el sufijo A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (Q4) en esta publicacion; la model card menciona variantes Q3, Q5, Q6, Q8 y Q9 del mismo autor |
| Idiomas soportados | en (ingles), segun los metadatos |
| Licencia | no disponible |
| Formato de pesos | safetensors con cuantizacion MLX (libreria `mlx`) |
| Tamano del repositorio | 5,6 GB |
| Modalidad | image-text-to-text (entrada de imagen y texto, salida de texto) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos por token, según se deduce del nombre y del tag `qwen4_moe`. Esta configuración permite un coste computacional por token comparable al de un modelo denso de 3B, manteniendo la capacidad de representación de un modelo mucho mayor. La model card del autor de la cuantización no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica destacable de esta publicación concreta es el proceso de cuantización: según el autor, se ha utilizado una versión modificada de MLX y los n-gramas se transmiten desde el almacenamiento para reducir la huella de memoria. La model card incluye además una tabla de calidad de la cuantización que compara perplejidad, precisión de tokens y divergencia perdida entre distintos niveles de bits. En Q4, la perplejidad es de 1,33593 y la precisión de tokens del 91,65 %, frente a 1,20312 y 100 % del modelo base. La model card menciona también la posibilidad de activar MTP (multi-token prediction) en los controles de inferencia del motor Inferencer, lo que eleva el rendimiento de generación.

## Capacidades

- Generación de texto conversacional en inglés, según el pipeline `image-text-to-text` y el tag `conversational`.
- Procesamiento de imágenes combinadas con texto: el pipeline declarado es image-text-to-text, lo que implica capacidad de entrada multimodal.
- Razonamiento y generación de código: la model card incluye una prueba de generación de código ("500 Tokens (Coding)") con MTP activado, lo que sugiere uso para tareas de programación.
- Decodificación con multi-token prediction (MTP) opcional, que acelera la generación según las cifras del autor.
- No consta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: al estar empaquetado en MLX y ocupar 5,6 GB, el modelo puede ejecutarse en un equipo Apple Silicon para mantener conversaciones multi-turno sin conexión a servicios en la nube, con la ventaja de privacidad que ello conlleva.
- Generación de código en el editor: la model card reporta pruebas de generación de código con MTP, por lo que el modelo es adecuado para autocompletar y explicar fragmentos de código en un flujo de desarrollo local sobre macOS.
- Análisis de imágenes con descripción textual: gracias al pipeline image-text-to-text, puede emplearse para describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Prototipado rápido de aplicaciones multimodales: un desarrollador puede integrar el modelo mediante la librería MLX en una app de escritorio para validar ideas de producto sin infraestructura de servidor.
- Investigación sobre cuantización: la tabla de perplejidad y precisión de tokens incluida en la model card sirve como referencia para estudiar el impacto de distintas profundidades de bits en un MoE de 35B.
- Evaluación comparativa de motores de inferencia: el autor reporta cifras de rendimiento con el motor Inferencer v2.5.7 en un M3 Ultra, lo que permite comparar este stack con otras alternativas MLX en el mismo hardware.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Sí aporta métricas de calidad de cuantización y de velocidad de inferencia medidas por el propio autor:

| Metrica | Q4 (esta publicacion) | Base (sin cuantizar) |
|---|---|---|
| Perplejidad | 1,33593 | 1,20312 |
| Precision de tokens | 91,65 % | 100 % |
| Divergencia perdida | 17,28 % | 0,000 % |

| Escenario de inferencia (M3 Ultra) | Velocidad | Memoria |
|---|---|---|
| 500 tokens, sin MTP | ~68 tokens/s | ~19,7 GiB |
| 500 tokens (codigo), con MTP | ~101 tokens/s | ~21,5 GiB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor reporta un uso de aproximadamente 19,7 GiB sin MTP y 21,5 GiB con MTP en un Apple M3 Ultra. El repositorio en disco ocupa 5,6 GB.
- GPU recomendadas: Apple Silicon de gama alta; las pruebas se realizaron en un M3 Ultra. No constan pruebas en GPUs NVIDIA (A100, H100) ni en RTX 4090, ya que el formato MLX está orientado a Apple Silicon.
- Compatibilidad con GPU de consumo: el formato MLX no está pensado para GPUs de consumo de NVIDIA ni AMD; en equipos Apple con memoria unificada suficiente (a partir de 24-32 GB) podría caber, aunque no se han publicado pruebas en chips distintos del M3 Ultra.
- Opciones de despliegue: librería MLX y el motor Inferencer v2.5.7, que es el stack con el que el autor ha validado el modelo. No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 68 tokens/s sin MTP y 101 tokens/s con MTP en M3 Ultra, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Q4s (esta ficha) | 35B totales / 3B activos | no disponible | no disponible | MLX safetensors 4-bit | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors | Hugging Face |
| Otras cuantizaciones del mismo autor (Q3, Q5, Q6, Q8, Q9) | 35B totales / 3B activos | no disponible | no disponible | MLX safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a modelos de otras familias, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La model card del autor incluye un descargo de responsabilidad explícito: no es el creador del modelo original y no garantiza la exactitud ni la adecuación contextual de las respuestas.
- La licencia no está publicada, lo que impide confirmar si se permite el uso comercial; conviene consultar la licencia del modelo base Qwen4-35B-A3B antes de desplegarlo en producción.
- El único idioma declarado es el inglés, por lo que el rendimiento en castellano no está verificado.
- La cuantización a 4 bits introduce una pérdida medible de calidad: 91,65 % de precisión de tokens frente al 100 % del modelo base y una divergencia perdida del 17,28 %.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni comportamiento en contextos largos.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA sin reconversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Las cifras de velocidad y memoria proceden exclusivamente del autor y de un único hardware (M3 Ultra).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inferencerlabs/Qwen4-35B-A3B-MLX-Q4s
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Videos de demostración: https://youtube.com/xcreate
- Motor de inferencia Inferencer: https://inferencer.com
- Librería MLX: https://github.com/ml-explore/mlx
