# codegood/MedGemma-2-26B-A4B-it-Quantized

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google especializado en dominios sanitarios, capaz de procesar texto e imagenes y generar texto. Se construye sobre la arquitectura Gemma 4 en configuracion de mezcla de expertos (MoE), con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. El repositorio aqui descrito no es el modelo original, sino una conversion comunitaria a formato GGUF realizada por el usuario codegood, que ofrece 14 variantes de cuantizacion desde 2 bits hasta 8 bits.

El interes de esta ficha reside en la disponibilidad de pesos cuantizados que permiten ejecutar un modelo medico multimodal de gran tamano en hardware de consumo, estaciones de trabajo locales e infraestructura de investigacion con recursos limitados. El modelo original esta pensado para tareas de comprension de imagenes medicas y texto clinico, aunque el autor advierte explicitamente que no debe emplearse en decisiones clinicas directas.

La relevancia actual viene dada por la combinacion de contexto nativo de 256.000 tokens, soporte multimodal imagen-texto y una licencia de pesos abiertos (Apache 2.0 en el repositorio, sujeta a los terminos de Health AI Developer Foundations de Google para el modelo base), lo que facilita su evaluacion por parte de desarrolladores e investigadores sin necesidad de infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Gemma 4 |
| Parametros totales | 26.000 millones (25.233.142.046 en safetensors) |
| Parametros activos | Aproximadamente 4.000 millones por token |
| Longitud de contexto | 256.000 tokens nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 en el repositorio; uso sujeto a Health AI Developer Foundations Terms of Use y Prohibited Use Policy de Google |
| Formato de pesos | GGUF (proyector de vision en FP16) |
| Precision original | BF16 (checkpoint original de aproximadamente 53 GB) |
| Modalidades de entrada | Texto e imagen |
| Modalidad de salida | Texto |
| Framework de conversion | llama.cpp |
| Tamano del repositorio | 236,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE) de la familia Gemma 4. La configuracion MoE activa aproximadamente 4.000 millones de parametros por token sobre un total de 26.000 millones, lo que reduce el coste de computo por token en comparacion con un modelo denso del mismo tamano. Incorpora un proyector de vision que en estas conversiones se mantiene en FP16 para preservar la calidad de la parte multimodal. La longitud de contexto nativa es de 256.000 tokens, aunque el contexto efectivo depende del motor de inferencia y de la configuracion de runtime.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El repositorio de cuantizacion no aporta datos de entrenamiento propios: se limita a la conversion de pesos mediante llama.cpp, con 14 variantes que cubren precisiones nominales de 2 a 8 bits, incluyendo formatos K-quant de precision mixta.

## Capacidades

- Generacion de texto conversacional en dominios sanitarios y generales.
- Comprension de imagenes medicas y texto asociado (pipeline image-text-to-text).
- Razonamiento sobre contenido clinico y descripcion de hallazgos en imagenes.
- Soporte multimodal: entrada conjunta de imagen y texto, salida unicamente textual.
- Contexto largo de hasta 256.000 tokens para documentos o historiales extensos.
- Ejecucion local mediante llama.cpp y motores compatibles con GGUF.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigacion en imagenes medicas: el modelo permite experimentar con descripcion y analisis de radiografias, resonancias u otras modalidades usando la variante Q4_K_M en una estacion de trabajo con GPU de consumo, sin necesidad de acceso a infraestructura de centro de datos.
- Prototipado de asistentes clinicos de apoyo documental: con 256.000 tokens de contexto se pueden procesar historiales extensos o informes multiples y generar resumenes, siempre con supervision profesional y sin uso diagnostico directo.
- Evaluacion comparativa de cuantizaciones: las 14 variantes permiten medir el impacto de la precision (de Q8_0 a Q2_K) en tareas de comprension medica, util para decidir el compromiso entre calidad y memoria en produccion.
- Despliegue en entornos con recursos limitados: las variantes Q3_K y Q2_K estan pensadas para infraestructura con memoria y almacenamiento restringidos, como laboratorios con GPUs de gama media o nodos edge.
- Educacion y formacion medica: generacion de explicaciones y material de estudio a partir de imagenes y texto, con verificacion humana obligatoria.
- Pipeline de investigacion multimodal: integracion del GGUF en flujos con llama.cpp para procesar lotes de imagenes y texto de forma local, preservando la privacidad de los datos al no requerir servicios en la nube.
- Analisis de literatura biomedica: uso del contexto largo para resumir articulos o guias clinicas extensas y extraer informacion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las caracteristicas descritas sobre las cuantizaciones reflejan compromisos generales de precision y compresion, no resultados medidos en benchmarks medicos de MedGemma.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta en la informacion proporcionada. Como referencia de orden de magnitud, el checkpoint original en BF16 ocupa aproximadamente 53 GB; las variantes GGUF de 4 bits deberian situarse en el entorno de 14-16 GB, las de 8 bits en torno a 27-28 GB y las de 2-3 bits por debajo de 10 GB, aunque estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, las variantes de 4 bits son candidatas para GPUs de consumo con 16-24 GB (por ejemplo, RTX 4090 o RTX 4080), mientras que las de 8 bits requeririan GPUs profesionales como A100 o H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: probablemente las variantes Q2_K a Q4_K_M en GPUs con 12-24 GB de VRAM, sujeto a verificacion empirica.
- Opciones de despliegue: llama.cpp (formato nativo), asi como motores compatibles con GGUF. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos alternativos en la informacion proporcionada. A continuacion se comparan parametros, contexto y licencia con alternativas plausibles de la misma categoria, marcando como no disponible lo que no se conoce con certeza.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (este repo, GGUF) | 26B totales, ~4B activos | 256K | Apache 2.0 (repo), sujeto a terminos de Google | GGUF |
| MedGemma 2 26B-A4B-it (original, Google) | 26B totales, ~4B activos | 256K | Health AI Developer Foundations Terms | BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No apto para uso clinico: el autor advierte que las cuantizaciones no han sido validadas clinicamente y no deben emplearse para diagnostico, recomendaciones de tratamiento ni gestion de pacientes.
- Riesgo de alucinacion: los resultados pueden ser inexactos o incompletos y requieren verificacion independiente por profesionales cualificados.
- Perdida por cuantizacion: las variantes de 2 y 3 bits presentan mayor riesgo de degradacion de calidad; la model card no aporta mediciones del impacto real.
- Restricciones de licencia: aunque el repositorio declara Apache 2.0, el uso y la redistribucion quedan sujetos a los Health AI Developer Foundations Terms of Use y a la Prohibited Use Policy de Google, lo que puede limitar el uso comercial.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue fuera del ingles sin evaluacion previa.
- Contexto efectivo variable: los 256.000 tokens nativos dependen del motor de inferencia y de la configuracion de runtime.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Repositorio no oficial: es una conversion comunitaria no afiliada ni respaldada por Google.
- Funcionalidad multimodal dependiente del runtime: el proyector de vision en FP16 requiere un motor compatible con inferencia de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/codegood/MedGemma-2-26B-A4B-it-Quantized
- Modelo base original: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Health AI Developer Foundations Terms of Use: https://developers.google.com/health-ai-developer-foundations/terms
- Health AI Developer Foundations Prohibited Use Policy: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
