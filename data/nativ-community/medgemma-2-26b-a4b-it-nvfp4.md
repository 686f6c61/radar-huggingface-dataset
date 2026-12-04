# nativ-community/medgemma-2-26B-A4B-it-nvfp4

## Resumen

MedGemma 2 26B-A4B es un modelo multimodal de Google especializado en dominios sanitarios, construido sobre la arquitectura Gemma 4 y publicado bajo la familia de licencias Health AI Developer Foundations. Combina comprensión de texto e imagen médica con razonamiento explícito y soporte nativo de tool calling, lo que lo orienta a aplicaciones de salud que deben procesar informes, recetas o historiales clínicos. Su diseño mixture-of-experts (MoE) mantiene 25.200 millones de parámetros totales pero activa aproximadamente 3.800 millones por token, lo que reduce el coste computacional en inferencia.

El checkpoint reseñado aquí no es el modelo original, sino una conversión comunitaria realizada por nativ-community para su uso local en Apple Silicon mediante MLX. Se ha cuantizado a NVFP4 de 4 bits con tamaño de grupo 16, almacenando los pesos en 15,72 GB, lo que permite ejecutar un modelo multimodal de 26B en equipos Mac con memoria unificada. El codificador visual, las proyecciones multimodales y los parámetros no cuantizables conservan su precisión original en coma flotante, mientras que los routers MoE usan cuantización afín de 8 bits con grupo 64 y las capas lineales NVFP4 emplean escalas globales FP32.

La relevancia de este checkpoint reside en la combinación de tres factores: una ventana de contexto configurada en 262.144 tokens (compartida entre entrada y salida, con validación de contexto largo reportada por Google hasta 128K), capacidades multimodales de imagen y vídeo, y un formato de cuantización agresivo que hace viable el despliegue en hardware de consumo. El repositorio tiene un uso muy limitado (2 descargas y 0 likes en el momento de la consulta), lo que refleja su carácter reciente y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal, base Gemma 4 |
| Parametros totales | 25.805.936.206 (25,2B según Google) |
| Parametros activos | Aproximadamente 3.800 millones por token |
| Longitud de contexto | 262.144 tokens configurados (compartidos entrada/salida); validación reportada por Google hasta 128K |
| Tipos de cuantizacion | NVFP4 4 bits, group size 16; routers MoE afín 8 bits/group-64; embeddings afín 8 bits/group-64; capas lineales NVFP4 con escalas globales FP32 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (other), con política de uso prohibido adicional |
| Formato de pesos | Safetensors (MLX); repositorio de 15,7 GB |

## Arquitectura y entrenamiento

El modelo original es un transformer con mezcla de expertos construido sobre Gemma 4. La variante "A4B" del nombre indica activación de aproximadamente 4B parámetros por token sobre un total de 25,2B, un patrón típico de MoE disperso que busca mantener la calidad de un modelo grande reduciendo el coste de inferencia. La arquitectura incorpora un codificador visual para entradas de imagen y vídeo, con proyecciones multimodales que conectan representaciones visuales y textuales. El modelo soporta razonamiento explícito mediante etiquetas think y tool calling nativo, orientado a flujos agénticos con herramientas externas.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Google reporta validación de contexto largo a 128K tokens para ambos tamaños del modelo. La conversión de nativ-community no reentrena el modelo: aplica cuantización post-entrenamiento NVFP4 sobre las capas lineales, conserva el codificador visual y las proyecciones en coma flotante original, y cuantiza los routers MoE y las tablas de embeddings con esquemas afines de 8 bits. El export fue verificado únicamente para carga e inferencia básica, sin evaluar precisión clínica.

## Capacidades

- Generación de texto y razonamiento explícito mediante etiquetas think, activable con el flag `--enable-thinking`.
- Comprensión de imágenes médicas: informes de laboratorio, recetas, documentos clínicos y capturas de resultados.
- Procesamiento de vídeo como entrada multimodal, según la tabla de especificaciones del checkpoint.
- Extracción estructurada de información (por ejemplo, salida en JSON con campos nulos para datos ausentes).
- Tool calling nativo y function calling, orientado a integraciones con FHIR, SQL y flujos en Python.
- Razonamiento multi-paso y flujos agénticos con herramientas externas.
- Resumen de historiales clínicos y respuesta a preguntas fundamentadas en referencias proporcionadas en el prompt.
- Capacidades multilingües: no disponibles en la información del repositorio.

## Casos de uso

- Extracción de campos de informes de laboratorio: el modelo recibe una imagen del informe y devuelve JSON con nombres de pruebas, resultados, unidades y rangos de referencia, dejando nulos los campos ausentes. Adecuado por su comprensión de imagen médica y su capacidad de salida estructurada.
- Digitalización de recetas médicas: a partir de una fotografía, extrae fármaco, dosis, pauta y prescriptor para alimentar un sistema de gestión. La ventana de contexto permite adjuntar instrucciones extensas de normalización.
- Resumen de historiales clínicos: con hasta 262.144 tokens de contexto configurado, puede procesar múltiples documentos de un mismo paciente y generar un resumen coherente con referencias cruzadas.
- Preguntas fundamentadas en guías clínicas: se cargan fragmentos de guías o protocolos en el prompt y el modelo responde citando el material aportado, reduciendo respuestas fuera de contexto.
- Asistente agéntico con FHIR: mediante tool calling, el modelo puede consultar un servidor FHIR para recuperar observaciones o medicaciones y razonar sobre ellas en varios pasos.
- Enriquecimiento de pipelines de datos sanitarios: integrado en un flujo Python o SQL, clasifica y normaliza documentos clínicos no estructurados antes de almacenarlos en un data lake.
- Prototipado local en Apple Silicon: investigadores que necesitan validar ideas sobre modelos médicos multimodales sin enviar datos a la nube pueden ejecutarlo con MLX-VLM en un Mac con memoria unificada suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del checkpoint indica que las comprobaciones realizadas se limitan a carga e inferencia básica, y que no miden precisión clínica. Google remite a la model card original para las evaluaciones upstream, que no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM o memoria unificada: los pesos ocupan 15,72 GB en NVFP4; hay que sumar la caché de conversación y los buffers de trabajo, por lo que se recomienda un mínimo de 20-24 GB de memoria disponible para contextos moderados.
- Contextos largos: con 128K-262K tokens la caché KV crece de forma significativa; se necesitan equipos con 32 GB o más de memoria unificada para aprovechar la ventana completa.
- GPU recomendadas: el checkpoint está pensado para Apple Silicon mediante MLX; no se distribuye en formatos para CUDA. Para el modelo original en precisión completa se requerirían aceleradores de centro de datos (A100, H100) o múltiples GPU.
- GPU de consumo: viable en Mac con chip de la familia M-series y memoria unificada suficiente; no aplicable a RTX 4090 en este formato por ser MLX.
- Opciones de despliegue: MLX-VLM (`mlx-vlm`), con el comando `python -m mlx_vlm.generate`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it-nvfp4 (este) | 25,2B totales / ~3,8B activos | 262.144 configurados (128K validados) | Texto, imagen, vídeo | Health AI Developer Foundations | MLX, safetensors |
| google/medgemma-2-26B-A4B-it | 25,2B totales / ~3,8B activos | 128K validados | Texto, imagen, vídeo | Health AI Developer Foundations | Pesos originales en coma flotante |
| Otras variantes MLX de MedGemma 2 (colección nativ-community) | No disponible | No disponible | Multimodal | Health AI Developer Foundations | MLX |
| Modelos médicos multimodales de propósito general | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo base de Google, del que este checkpoint es una cuantización; las diferencias principales son el formato (MLX frente a pesos originales), el tamaño en disco (15,72 GB) y la posible degradación de precisión por la cuantización NVFP4. No se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- El modelo no está destinado a guiar directamente diagnóstico, tratamiento o manejo de pacientes; las salidas requieren verificación independiente por profesionales.
- La cuantización NVFP4 puede alterar las salidas respecto al modelo original; no se han publicado evaluaciones de impacto clínico de esta conversión.
- Las comprobaciones realizadas por el autor se limitan a carga e inferencia básica, sin medir precisión clínica.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en contexto sanitario.
- Idiomas soportados no documentados en el repositorio; no se garantiza un rendimiento uniforme fuera de los idiomas evaluados por Google.
- La ventana de contexto configurada es de 262.144 tokens, pero Google solo reporta validación hasta 128K; el rendimiento más allá de ese umbral no está garantizado.
- Licencia Health AI Developer Foundations con política de uso prohibido adicional; es necesario revisar los términos antes de cualquier uso comercial o clínico.
- Repositorio con muy poca adopción (2 descargas, 0 likes) y creado recientemente; no hay evidencia comunitaria de robustez en producción.
- Requiere hardware Apple Silicon y la librería MLX-VLM; no es portable a stacks CUDA sin reconversión.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/nativ-community/medgemma-2-26B-A4B-it-nvfp4
- Modelo base original: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Colección de variantes MLX de MedGemma 2: https://huggingface.co/collections/nativ-community/medgemma-2-6b109993dd8c23dab2f42774
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Plataforma Nativ: https://runnativ.ai/
