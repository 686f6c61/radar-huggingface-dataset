# D3r3k89wvw/NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4

## Resumen

NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4 es un modelo de lenguaje a escala frontier desarrollado por NVIDIA, publicado el 4 de junio de 2026. Se trata de la variante Ultra de la familia Nemotron 3, con 550 mil millones de parametros totales y 55 mil millones activos, disenada para cargas de trabajo de agentes complejos, razonamiento multi-paso, analisis de contexto largo y uso de herramientas. Esta version concreta distribuye los pesos en formato NVFP4 (4 bits de coma flotante), lo que reduce drasticamente el espacio en disco y memoria frente al checkpoint BF16 original.

La arquitectura es un hibrido LatentMoE que intercala capas Mamba-2, capas de mezcla de expertos y capas de atencion selectivas, e incorpora capas de prediccion multi-token (MTP) para acelerar la generacion. Soporta una ventana de contexto de hasta 1 millon de tokens y un modo de razonamiento configurable mediante la plantilla de chat (enable_thinking). Los idiomas declarados son ingles, frances, espanol, italiano, aleman, portugues brasileno, japones, coreano, hindi, arabe, chino y hebreo.

El modelo es relevante porque combina un regimen de entrenamiento nativo en NVFP4 (optimizado para eficiencia computacional en Blackwell) con una licencia abierta OpenMDW-1.1 que permite uso comercial. Requiere, sin embargo, infraestructura de centro de datos: el propio autor indica un minimo de 4x GB200, 4x B200, 4x GB300, 4x B300 u 8x H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LatentMoE hibrida: Mamba-2 + MoE + capas de atencion, con Multi-Token Prediction (MTP) |
| Parametros totales | 560.524.603.928 (segun safetensors); 550B declarados en la model card |
| Parametros activos | 55B |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | Pesos publicados en NVFP4 (8-bit segun tag de ModelOpt); existe checkpoint BF16 de referencia |
| Idiomas soportados | Ingles, frances, espanol, italiano, aleman, portugues brasileno, japones, coreano, hindi, arabe, chino y hebreo |
| Licencia | OpenMDW-1.1 (uso comercial y no comercial permitido) |
| Formato de pesos | safetensors (transformers, ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida denominada LatentMoE, en la que se intercalan capas Mamba-2 (modelo de espacio de estados) con capas de mezcla de expertos y un subconjunto de capas de atencion. Esta combinacion busca mantener la eficiencia de inferencia de los SSM en secuencias largas sin renunciar a la capacidad de recuperacion precisa que aporta la atencion. Con 550B parametros totales y solo 55B activos por token, el coste computacional por paso se mantiene en el orden de un modelo denso de ~55B, lo que facilita el despliegue en clusters de GPU de gama alta.

El entrenamiento se realizo con una receta nativa en NVFP4, lo que permite aprovechar los nucleos tensoriales de cuarta generacion de las GPU Blackwell y reducir el coste de pre-entrenamiento. Los datos de pre-entrenamiento tienen fecha de corte en septiembre de 2025 y los de post-entrenamiento en mayo de 2026; NVIDIA publica los datasets asociados (nemotron-pre-training-datasets y nemotron-post-training-v3). La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni especifica si se aplico RLHF, DPO u otra tecnica de alineamiento, por lo que esos datos se consideran no disponibles. Las capas MTP permiten decodificacion especulativa nativa, acelerando la generacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento configurable: modo thinking activable o desactivable mediante la plantilla de chat (enable_thinking=True/False).
- Razonamiento complejo en codigo, matematicas y ciencia, orientado a tareas de alta precision.
- Flujos de agente multi-paso, incluido uso de herramientas (tool calling / function calling).
- RAG de alta exigencia sobre documentos extensos gracias a la ventana de contexto larga.
- Capacidades multilingues en 12 idiomas, con especial cobertura de lenguas europeas y asiaticas principales.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor velocidad de generacion.
- No se declaran capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Agentes de ingenieria de software: el modelo obtiene 69,5 en SWE-Bench Verified y 69,1 en SWE-Bench Multilingual en su variante NVFP4, por lo que es adecuado para resolver issues reales en repositorios, generar parches y ejecutar tareas de terminal (Terminal Bench 2.1: 53,9).
- Automatizacion de atencion al cliente en varios idiomas: con 12 idiomas soportados y contexto de 1M tokens, puede gestionar conversaciones multi-turno con historial extenso y documentacion de producto adjunta.
- Analisis de documentos largos y RAG de alta exigencia: contratos, informes financieros o expedientes de cientos de miles de tokens caben en una sola ventana, evitando la perdida de informacion de los pipelines de troceado.
- Agentes de back-office en dominios regulados (banca, telecomunicaciones, aerolineas): los resultados en TauBench V3 (Telecom 93,6; Retail 88,4; Airline 80,0) lo situan como candidato para automatizar transacciones y consultas con tool calling.
- Asistentes de investigacion cientifica y matematica: el modo thinking permite trazas de razonamiento largas para problemas de varios pasos, utiles en revision de literatura o derivacion de resultados.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision automatica de parches, generacion de tests o migracion de codigo entre lenguajes (SWE-Bench Multilingual).
- Traduccion y localizacion de contenido tecnico entre los 12 idiomas declarados, con contexto suficiente para mantener coherencia terminologica en documentos completos.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el checkpoint BF16 con la variante NVFP4:

| Benchmark | Nemotron 3 Ultra BF16 | Nemotron 3 Ultra NVFP4 |
|---|---|---|
| Terminal Bench 2.1 | 56,4 | 53,9 |
| GDPVal | 46,7 | 47,9 |
| SWE-Bench Verified | 70,7 | 69,5 |
| SWE-Bench Multilingual | 67,7 | 69,1 |
| ProfBench (Search) | 56,0 | 56,4 |
| PinchBench | 90,0 | 89,8 |
| TauBench V3 Airline | 81,5 | 80,0 |
| TauBench V3 Retail | 86,4 | 88,4 |
| TauBench V3 Telecom | 92,9 | 93,6 |
| TauBench V3 Banking | 22,6 | 19,2 |

La cuantizacion NVFP4 degrada ligeramente el rendimiento en la mayoria de tareas (entre 0,2 y 2,5 puntos), con mejoras puntuales en GDPVal, SWE-Bench Multilingual, ProfBench y TauBench Retail/Telecom. El punto debil mas acusado es TauBench V3 Banking, con 19,2 en NVFP4 frente a 22,6 en BF16, muy por debajo del resto de dominios.

## Requisitos de hardware

- Requisito minimo declarado por NVIDIA: 4x GB200, 4x B200, 4x GB300, 4x B300 u 8x H100.
- VRAM estimada: los pesos NVFP4 ocupan aproximadamente 352 GB en el repositorio; con overhead de activaciones y cache KV para contexto largo, se recomienda un minimo de 640 GB de memoria agregada (8x H100 de 80 GB), y mas para explotar el millon de tokens de contexto.
- No cabe en GPU de consumo (RTX 4090, 5090) ni en configuraciones de una o dos GPU profesionales.
- Despliegue recomendado en vLLM o TensorRT-LLM sobre Blackwell (B200/GB200) para aprovechar los nucleos NVFP4; el checkpoint BF16 puede servirse con TGI o vLLM en H100.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Las capas MTP estan disenadas para mejorar la velocidad de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nemotron-3-Ultra-550B-A55B (este) | 550B / 55B | 1M | OpenMDW-1.1 | Hibrido Mamba-2 + MoE + atencion, MTP, NVFP4 nativo |
| Nemotron-3-Super | no disponible | no disponible | OpenMDW-1.1 | Version menor de la misma familia, tambien con MTP |
| Alternativas frontier de pesos abiertos (DeepSeek, Qwen, Llama) | no disponible | no disponible | varian | No se dispone de datos comparativos en la informacion proporcionada |

No se han publicado en la informacion disponible comparativas directas con modelos de otras familias; la unica referencia interna es el modelo Super de la propia familia Nemotron 3.

## Limitaciones y advertencias

- TauBench V3 Banking muestra un rendimiento muy bajo (19,2 en NVFP4), lo que sugiere dificultades especificas en dominios financieros o de cumplimiento normativo; conviene validar antes de desplegar en ese vertical.
- La cuantizacion NVFP4 introduce una perdida de precision de hasta 2,5 puntos en algunos benchmarks; para tareas sensibles puede ser preferible el checkpoint BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; el modo thinking no elimina este riesgo y puede aumentar la latencia.
- La ventana de 1M tokens exige mucha memoria para la cache KV; el coste por consulta crece con la longitud del contexto.
- Los sesgos conocidos no se detallan en la model card; se desconoce la composicion exacta de los datos de entrenamiento.
- El uso comercial esta permitido bajo OpenMDW-1.1, pero conviene revisar los terminos completos de la licencia antes de integrarlo en productos.
- Requiere infraestructura de centro de datos; no es viable en hardware de consumo.
- Fechas de corte: pre-entrenamiento septiembre de 2025, post-entrenamiento mayo de 2026; no conoce eventos posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/D3r3k89wvw/NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4
- Demo en NVIDIA Build: https://build.nvidia.com/nvidia/nemotron-3-ultra-550b-a55b
- Informe tecnico: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Ultra-Technical-Report.pdf
- Datasets de pre-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Datasets de post-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Pagina para desarrolladores: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
