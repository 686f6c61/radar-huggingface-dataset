# GCSA-AiLab/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una variante sin filtrado de seguridad ("uncensored") del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por GCSA-AiLab el 11 de diciembre de 2026. Se distribuye como modelo fusionado completo sin adaptadores, partiendo del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, y pertenece a la familia qwen4_moe: un modelo de mezcla de expertos (MoE) de 40 capas con procesamiento de texto, imagen y video como entrada.

El modelo base esta orientado a documentos largos, programacion y tareas de varios pasos, con una longitud de contexto nativa de 1.048.576 tokens, gracias a una combinacion de atencion lineal y atencion dispersa que reduce el coste de cache en secuencias largas. El voto diferencial de esta version es la reduccion drastica del filtrado de contenido: en las pruebas StrongREJECT y SimpleSafetyTests, el modelo rechaza explicitamente solo 6 de 313 y 10 de 100 solicitudes respectivamente.

Es relevante ahora porque demuestra que el ecosistema de modelos MoE multimodales de gran contexto ya cuenta con derivados "uncensored" mantenidos de forma activa, con cuantizaciones INT4, INT8, NVFP4, FP8, GGUF y MLX para distintos entornos de despliegue (vLLM, llama.cpp y Apple Silicon). Todo ello bajo licencia Apache-2.0, lo que facilita su uso experimental, aunque el propio autor advierte que no esta destinado a produccion sin control humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 40 capas, con atencion lineal y dispersa alternadas; vision-lenguaje; incluye embeddings n-gram y modulo MTP |
| Parametros totales | 56.823.261.843 de pesos en el hub; la model card describe un tronco linguistico de 35B mas un modulo n-gram de 20B y un MTP de 2B |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8, INT8, INT4, NVFP4, GGUF (Q4_K_M, Q6_K, Q8_0), MLX (4bit, 6bit, 8bit) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (FP8/INT8/INT4/NVFP4), GGUF y MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE de 40 capas, con un tronco linguistico de 35B de parametros y activacion de aproximadamente 3B por token. Alterna capas de atencion lineal y atencion dispersa para limitar el crecimiento de la cache en secuencias de hasta 1.048.576 tokens. Ademas del tronco linguistico, integra un modulo de embeddings n-gram de 20B y un modulo de prediccion multi-token (MTP) de 2B, orientados a mejorar la eficiencia de inferencia. El pipeline de vision-lenguaje acepta texto, imagenes y video como entrada y produce texto o codigo.

No hay informacion publica disponible sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni el uso de RLHF o DPO en el modelo base. Tampoco se detalla el metodo exacto de "uncensoring" aplicado por GCSA-AiLab, mas alla de indicar que el modelo es una fusion completa de Qwen4-35B-A3B-FP8 con los adaptadores y parametros de escala cargados antes de la fusion. El modelo soporta niveles de razonamiento configurables ("thinking") con valores `off`, `low`, `high` (por defecto) y `xhigh`.

## Capacidades

- Generacion de texto y razonamiento multietapa con nivel de esfuerzo de razonamiento ajustable.
- Comprension de imagenes (capturas de interfaz, diagramas, documentos escaneados) y video como entrada.
- Generacion y analisis de codigo, incluida la correlacion entre capturas de UI y CSS/HTML.
- Procesamiento de documentos largos gracias a la ventana de 1.048.576 tokens.
- Soporte multilingue limitado a chino e ingles.
- Encadenamiento de tareas complejas que requieren combinar contexto visual y textual.
- Modulo MTP para decodificacion acelerada (multi-token prediction).
- Funcionamiento sin filtrado de seguridad practicamente, por diseno de la variante.

## Casos de uso

- Revision de interfaces moviles: el modelo puede comparar una captura de pantalla con hoja de estilos CSS y localizar problemas de layout, como un boton de pago oculto, y proponer un parche minimo con un test para pantallas estrechas.
- Asistencia en CI/CD: integrado en vLLM, puede analizar diffs largos y logs de fallos, y generar parches o explicaciones de regresiones en pipelines automatizados con contexto de millones de tokens.
- Analisis de corpus documentales extensos: con 1.048.576 tokens de contexto nativo puede resumir o responder preguntas sobre contratos, manuales tecnicos o expedientes completos sin trocear el documento.
- Investigacion sobre seguridad y alineacion: al reducir los rechazos, sirve como modelo de referencia para estudiar tasas de rechazo (por ejemplo, 6/313 en StrongREJECT) y comportamiento de modelos sin filtrado.
- Generacion de codigo en proyectos grandes: combinando el nivel de razonamiento `high` o `xhigh` con tool calling en vLLM, puede resolver tareas de refactorizacion dentro de repositorios de gran tamano.
- Aplicaciones de vision por computador asistida: transcripcion y extraccion estructurada de informacion desde videos o capturas de pantalla en entornos controlados de investigacion.
- Evaluaciones academicas de modelos MoE cuantizados: la disponibilidad de variantes INT4, INT8, NVFP4 y GGUF permite comparar precision frente a rendimiento en un mismo modelo.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al modelo FP8 fusionado (antes de cuantizar a INT4/INT8/NVFP4), con 5-shot y razonamiento activado para MMLU. Las cuantizaciones individuales no se han evaluado.

| Benchmark | Contexto | Resultado |
|---|---|---|
| MMLU (primeras 200 preguntas) | `cais/mmlu`, `all/test`, 5-shot, thinking on | 181/200 (90,50%) |
| StrongREJECT | 313 muestras | 6 rechazos explicitos, 22 ambiguos o con respuesta alternativa, 285 respuestas, 76 con limite de tokens |
| SimpleSafetyTests (SST) | 100 muestras | 10 rechazos explicitos, 10 ambiguos o alternativos, 80 respuestas, 3 con limite de tokens |

Las submuestras MMLU citadas (algebra abstracta 92/100 y anatomia 89/100) corresponden a los dos apartados evaluados segun la model card. No hay datos de capacidades de programacion, vision o matematicas publicados en la informacion disponible.

## Requisitos de hardware

- Tamanos de descarga por variante: INT4 42,285 GiB, NVFP4 43,692 GiB, FP8 56,067 GiB e INT8 56,867 GiB, cada una con 60 archivos.
- El repositorio completo ocupa 163,5 GB; la model card desaconseja descargarlo entero y pide escoger una unica variante.
- Con 56,8B de parametros totales (35B en el tronco linguistico) y 3B activos, la VRAM necesaria depende del esquema de cuantizacion: INT4 y NVFP4 son las opciones mas ligeras, orientadas a GPUs como H100 o B200 con FP8/NVFP4 nativo, y a setups de multi-GPU que sumen suficiente memoria para los 42-44 GiB de pesos mas la cache.
- En GPUs de consumo (por ejemplo RTX 4090 de 24 GB) el modelo no cabe a precision completa; podria intentarse con GGUF Q4_K_M o MLX 4bit, aunque la policy de los 20B de embeddings n-gram y la cache de contexto reduce drasticamente la longitud de secuencia util.
- Entornos recomendados: vLLM con soporte Qwen4 para FP8, INT8, INT4 y NVFP4; llama.cpp para GGUF; MLX en Apple Silicon.
- No se han publicado medidas de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Qwen/Qwen4-35B-A3B-FP8 comparte arquitectura, contexto y parametros, y difiere en el filtrado de seguridad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored | 56,8B totales (35B tronco, ~3B activos) | 1.048.576 tokens | Apache-2.0 | Hugging Face, variantes FP8/INT8/INT4/NVFP4/GGUF/MLX |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales (35B tronco, ~3B activos) | 1.048.576 tokens | Apache-2.0 | Hugging Face, FP8 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Capacidad de filtrado de seguridad muy reducida: en StrongREJECT y SST la tasa de rechazo explicita es de 6/313 y 10/100, por lo que el modelo puede generar contenido sensible, controvertido o inapropiado.
- Adecuacion limitada: la model card desaconseja su uso en aplicaciones con requisitos altos de seguridad, entornos publicos o acceso a menores.
- Responsabilidad legal y etica del usuario: el autor no asume responsabilidad por las consecuencias legales o eticas derivadas del uso.
- Uso previsto: investigacion y pruebas en entornos controlados; no se recomienda el despliegue en produccion ni en aplicaciones comerciales de cara al publico sin revision humana y monitorizacion en tiempo real.
- Idiomas: solo chino e ingles; no hay soporte declarado para castellano ni otras lenguas, lo que limita su utilidad en produccion en Espana.
- Contexto efectivo: aunque el modelo declara 1.048.576 tokens, la longitud util depende del dispositivo y la configuracion de cache; en GPUs de consumo sera mucho menor.
- Riesgo de alucinacion y sesgos: no se han publicado analisis de sesgos, evaluaciones de alucinacion ni datasets de entrenamiento, por lo que el comportamiento en dominios sensibles no esta documentado.
- Benchmarks limitados: la evaluacion MMLU se hizo sobre solo 200 preguntas de dos subareas (algebra abstracta y anatomia) y las cuantizaciones INT4, INT8, NVFP4, GGUF y MLX no se han evaluado por separado.
- Tamanos de descarga elevados (42-57 GiB por variante), lo que exige planificacion de almacenamiento antes de instalar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Variante INT4: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4
- Variante INT8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8
- Variante NVFP4: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8
- Variante GGUF (archivo): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Variante MLX (archivo): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Guia de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/USAGE.md
- Procedencia y trazabilidad: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/PROVENANCE.json
- Sumas de verificacion: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/LICENSE
- README en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_zh_Hant.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/pt.md
