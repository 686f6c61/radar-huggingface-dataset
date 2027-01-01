# mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF

## Resumen
Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF es la version cuantizada con imatrix, publicada por mradermacher, del modelo inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1. Se trata de un modelo de linguistica multimodal (LLM/MLLM/VLM) basado en una arquitectura MoE dispersa de la familia Qwen4, con 56.376.690.560 parametros totales en el checkpoint y una designacion 35B-A3B que indica aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El modelo original es un merge de diez variantes ("General-10in1") orientado a cubrir codigo, matematicas, razonamiento, agentes, GUI, uso de herramientas, seguridad y video.

La relevancia de esta publicacion es doble. Por un lado, permite ejecutar un MoE multimodal de gran tamano en hardware consumer y en servidores modestos gracias a los cuantizados GGUF con imatrix, que van desde 20,1 GB (i1-IQ1_S) hasta 36,7 GB (i1-Q4_K_M). Por otro lado, el repositorio incluye pesos para modelos de vision (mmproj) en el repositorio estatico asociado, lo que habilita inferencia multimodal con llama.cpp.

La ficha describe la version cuantizada publicada el 29 de diciembre de 2026, con licencia Apache 2.0 y mas de 16.000 descargas en el momento de la consulta. La longitud de contexto y los detalles de entrenamiento del modelo base no se especifican en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos dispersa (sparse MoE), familia qwen4_moe; variante multimodal (vision/video) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); designacion comercial 35B |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (prefijo i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K y otras listadas en el repositorio |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizados i1 con imatrix); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura transformer con mezcla de expertos dispersa (sparse MoE) denominada qwen4_moe en las etiquetas del repositorio. La designacion 35B-A3B indica un modelo de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, lo que reduce el coste computacional por paso de decodificacion frente a un modelo denso de tamano equivalente. Los metadatos del Hub registran 56.376.690.560 parametros en el checkpoint, cifra superior a la del nombre y probablemente debida a la inclusion de pesos multimodales y de capas de vision.

El modelo es el resultado de una fusion (merge) de diez variantes, identificada como "General-10in1", generada con la tecnica Uni-Merge y CalibFlow, segun las etiquetas y el identificador arXiv:2612.38977. Las etiquetas indican capacidades de codigo, matematicas, razonamiento, agentes, GUI, uso de herramientas, seguridad y video, lo que sugiere que la fusion combina especializaciones por dominio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se detalla si existen tecnicas como decodificacion especulativa o atencion lineal.

La version cuantizada utiliza cuantizacion i1 con matriz de importancia (imatrix) generada por mradermacher, que preserva mejor las capas sensibles del MoE. El repositorio estatico asociado contiene los ficheros mmproj necesarios para el procesamiento de imagen y video con llama.cpp.

## Capacidades
- Generacion de texto conversacional en ingles, chino y otros idiomas multilingues.
- Razonamiento de multiples pasos y resolucion de problemas.
- Generacion y comprension de codigo, con etiquetas que indican soporte para tareas de programacion.
- Matematicas y calculo simbolico y numerico.
- Capacidades multimodales: vision de imagenes y, segun las etiquetas, video.
- Uso de herramientas y function calling (tool-use).
- Comportamiento orientado a agentes, con flujos multi-paso.
- Interaccion con interfaces graficas (GUI) y automatizacion de escritorio.
- Tareas relacionadas con seguridad (security), segun las etiquetas del modelo.
- Modo conversacional, con plantilla de chat compatible con transformers y llama.cpp.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino, aprovechando su naturaleza MoE para mantener latencia baja con 3.000 millones de parametros activos y un coste de memoria de 20 a 37 GB segun cuantizacion.
- Generacion de codigo en produccion: con tool calling y soporte de agentes, puede integrarse en pipelines de CI/CD para revisar parches, generar pruebas unitarias o resolver incidencias de compilacion.
- Automatizacion de tareas de escritorio y GUI: las etiquetas indican capacidad de interaccion con interfaces graficas, util para agentes que rellenan formularios, navegan por aplicaciones o ejecutan flujos repetitivos.
- Analisis de documentos con imagenes: al ser un modelo de vision, puede extraer informacion de capturas, diagramas o PDF escaneados y responder preguntas sobre ellos.
- Asistentes de razonamiento matematico: util en tutoria o validacion de calculos, con capacidad de explicar pasos intermedios.
- Procesamiento de video para resumenes: las etiquetas incluyen video, lo que permite generar descripciones o resumenes de clips en pipelines de analisis de contenido.
- Evaluacion de seguridad y moderacion: las etiquetas de security sugieren uso en clasificacion de contenido sensible o analisis de riesgos en entornos controlados.
- Despliegue en equipos de sobremesa: con cuantizaciones Q4_K_S (35,3 GB) o IQ3_M (28,2 GB) puede ejecutarse en estaciones con 32 a 48 GB de VRAM o en configuraciones con offload a CPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con modelos similares, y las etiquetas solo describen dominios cubiertos, no metricas.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 20 y 37 GB segun cuantizacion. La i1-IQ1_S ocupa 20,1 GB; i1-IQ2_M, 24,4 GB; i1-IQ3_M, 28,2 GB; i1-IQ4_XS, 31,6 GB; i1-Q4_K_S, 35,3 GB; i1-Q4_K_M, 36,7 GB. Habria que sumar el espacio para el contexto KV y, en su caso, el mmproj de vision.
- GPU recomendadas: A100 40/80 GB, H100 80 GB y RTX 6000 Ada para las cuantizaciones altas. Para cuantizaciones Q2/Q3 cabe en RTX 4090 (24 GB) con contexto reducido.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con cuantizaciones IQ2 o IQ3 y contexto corto; en RTX 3090 o 4080 con cuantizaciones IQ2. Para Q4_K_M se recomienda una GPU de 48 GB o un sistema con offload.
- Opciones de despliegue: llama.cpp (recomendado para GGUF), Ollama y servidores compatibles con la API de endpoints, segun la etiqueta endpoints_compatible. Para el modelo base en transformers, vLLM o TGI con los pesos safetensors.
- Latencia y throughput estimados: no disponible. Al ser un MoE con unos 3.000 millones de parametros activos, se espera un throughput superior al de un denso de 35B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, y no se dispone de datos de rendimiento del modelo base ni de sus competidores directos.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un merge de diez variantes, los sesgos de cada componente pueden persistir.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el soporte principal es ingles y chino, con cobertura multilingue no detallada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; conviene revisar las licencias de los modelos originales fusionados.
- Caveats para produccion: las cuantizaciones por debajo de Q3 (IQ1, IQ2, Q2_K) degradan notablemente la calidad; los avisos de la model card las etiquetan como "for the desperate" o "very low quality". El repositorio pesa 687,6 GB en total, por lo que conviene descargar solo la cuantizacion necesaria. La inferencia multimodal requiere los ficheros mmproj del repositorio estatico.

## Enlaces
- Hugging Face (cuantizada i1): https://huggingface.co/mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF
- Repositorio estatico de cuantizaciones: https://huggingface.co/mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Pagina de conveniencia del cuantizador: https://hf.tst.eu/model#Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Articulo asociado a las etiquetas: arXiv:2612.38977 (no se proporciona URL directa en la informacion disponible)
