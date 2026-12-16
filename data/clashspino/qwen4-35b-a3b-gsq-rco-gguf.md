# Clashspino/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un MoE disperso de 35.000 millones de parametros con 3.000 millones activos por token y una ventana de contexto de 1 millon de tokens. El trabajo lo firma el usuario Clashspino, con metodos desarrollados en el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria. El modelo base combina 40 capas con dos tipos de atencion: 30 de atencion lineal Gated DeltaNet y 10 de Qwen Sparse Attention, en un patron repetido de tres capas lineales por cada capa dispersa, con 256 expertos enrutados por capa (8 activos por token) mas un experto compartido.

El problema que resuelve este repositorio es el de comprimir un MoE de gran tamano manteniendo calidad en formatos escalares desplegables en llama.cpp. Para ello aplica GSQ (Gumbel-Softmax Quantization), una cuantizacion post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo, y RCO (Riemannian Constrained Optimization), que asigna un tipo de cuantizacion distinto a cada tensor bajo una restriccion exacta de presupuesto de tamano. Se ofrecen ocho builds en dos familias (IQ y K) con anchos de bit entre 2,75 y 4,50 bits por peso, todos compatibles con GGUF estandar.

Su relevancia actual radica en que demuestra que una asignacion de precision por tensor basada en gradientes cierra buena parte de la brecha entre cuantizacion escalar y vectorial en el rango de 2 a 3 bits, algo especialmente critico en MoE donde los expertos enrutados concentran 32,2B de los 34,5B de pesos medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso hibrido: 40 capas (30 Gated DeltaNet linear attention + 10 Qwen Sparse Attention, patron 3:1) |
| Parametros totales | 35B (20.480.458.752 pesos completos segun metadatos del Hub; 34,53B medidos excluyendo el token embedding) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50), Q3_K_XXS (3,00), Q3_K (3,50), Q3_K_XL (4,00), Q4_K_S (4,50); tipos escalares Q2_0, Q2_K, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal + tabla n-gram en fichero separado, BF16 o Q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso con 35B de parametros totales y 3B activos por token, acompanado de un embedding n-gram de 20B de parametros. Sus 40 capas alternan dos mecanismos de atencion: 30 capas usan Gated DeltaNet (atencion lineal) y 10 usan Qwen Sparse Attention, siguiendo un patron repetido de tres capas lineales seguidas de una capa dispersa. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido. Los expertos enrutados concentran 32,2B de los 34,5B de pesos sobre los que se mide el ancho de bit, por lo que dominan el presupuesto de tamano.

El repositorio no reentrena el modelo: aplica dos tecnicas de cuantizacion post-entrenamiento. GSQ (Gumbel-Softmax Quantization) aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax, cerrando la mayor parte de la brecha entre cuantizacion escalar y vectorial en el rango de 2 a 3 bits y manteniendo compatibilidad con formatos escalares como GGUF. RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo una restriccion de presupuesto total, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits que permite optimizacion basada en gradientes directamente sobre la perdida de tarea, con cumplimiento exacto del presupuesto y sin hiperparametros especificos de restriccion.

En la practica, el presupuesto se invierte mayoritariamente en los expertos enrutados, asignando un tipo de cuantizacion por capa (no por experto, algo que GGUF no puede expresar), de forma separada para las proyecciones gate y up y para la proyeccion down. El token embedding se mantiene en BF16 en todas las builds, y la tabla n-gram se distribuye como fichero unico compartido por todas las builds, en BF16 (recomendado) o en Q8_0. llama.cpp mantiene el token embedding en memoria del sistema y lee la tabla n-gram desde el SSD, por lo que ninguno de los dos ocupa VRAM.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), segun los benchmarks publicados sobre AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1.
- Entrada multimodal imagen-texto: el pipeline declarado en el Hub es `image-text-to-text`.
- Razonamiento matematico de competicion (AIME25) y conocimiento cientifico de nivel avanzado (GPQA-Diamond).
- Generacion y resolucion de codigo (LiveCodeBench v6), tareas de terminal y agentes (Terminal-Bench 2.1) y tareas de ingenieria de software (DeepSWE 1.1).
- Capacidad de contexto largo de hasta 1M tokens, gracias a la combinacion de atencion lineal y atencion dispersa.
- Arquitectura MoE dispersa con 3B parametros activos por token, pensada para inferencia de bajo coste computacional por token.
- Soporte de cuantizacion mixta por tensor con precision variable segun sensibilidad, manteniendo formato GGUF estandar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con conversaciones multi-turno: la ventana de 1M tokens permite mantener historicos extensos y documentacion de producto en contexto sin truncar, mientras que los 3B parametros activos mantienen el coste por token bajo en despliegues con alta concurrencia.
- Generacion de codigo en produccion: con soporte para tareas de LiveCodeBench v6 y Terminal-Bench 2.1, el modelo puede integrarse en pipelines de CI/CD para revision de cambios, generacion de pruebas y resolucion de incidencias en repositorios grandes que caben en el contexto.
- Analisis de documentos largos y multimodal: el pipeline image-text-to-text y el contexto de 1M tokens permiten procesar informes extensos con figuras, extraer tablas y responder preguntas sobre el contenido en una sola pasada.
- Agentes autonomos de varios pasos: el rendimiento medido en DeepSWE 1.1 y Terminal-Bench 2.1 lo hace adecuado para agentes que ejecutan comandos, editan ficheros y planifican tareas de ingenieria de software.
- Razonamiento matematico y cientifico asistido: los resultados en AIME25 y GPQA-Diamond lo sitúan como candidato para tutoria automatica, verificacion de derivaciones y resolucion de problemas de nivel universitario.
- Despliegue en hardware con memoria limitada: las builds IQ2_S (2,75 bpw) e IQ3_XXS (3,25 bpw) permiten servir un MoE de 35B en equipos donde una cuantizacion uniforme de 4 bits no cabria, con perdida de calidad acotada por los benchmarks publicados.
- Servicio de inferencia con alta concurrencia: el autor recomienda las builds escalares junto con el motor Strata para cargas con mucha concurrencia, aprovechando que los expertos enrutados solo activan 8 de 256 por token.

## Benchmarks y rendimiento

El autor publica graficas comparativas entre el modelo base y las builds GSQ-RCO, pero no se han incluido valores numericos en la informacion disponible. Los conjuntos de evaluacion mencionados son:

| Benchmark | Builds evaluadas | Resultado numerico |
|---|---|---|
| AIME25 | IQ y escalares | no disponible |
| GPQA-Diamond | IQ y escalares | no disponible |
| LiveCodeBench v6 | IQ y escalares | no disponible |
| Terminal-Bench 2.1 | IQ | no disponible |
| DeepSWE 1.1 | IQ y escalares | no disponible |

El autor afirma que no hay diferencias significativas entre Q3_K y las builds mayores Q3_K_XL y Q4_K_S en sus benchmarks. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el presupuesto de bit se mide sobre 34,53B de pesos, de modo que a 2,75 bpw (IQ2_S) el modelo ocupa aproximadamente 11,9 GB, a 3,50 bpw (Q3_K) unos 15,1 GB y a 4,50 bpw (Q4_K_S) unos 19,4 GB. El token embedding se mantiene en BF16 en memoria del sistema y la tabla n-gram se lee desde SSD, por lo que no consumen VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el rango de memoria, las builds IQ y Q3_K son compatibles con GPU de consumo de 16-24 GB, mientras que Q4_K_S requiere alrededor de 20 GB o mas.
- Cabe en GPU de consumo: si, al menos las builds IQ2_S, IQ3_XXS, IQ3_S y Q3_K en tarjetas de 16 GB o superiores; el autor no especifica modelos concretos.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con soporte de Qwen4 y lectura de la tabla n-gram desde SSD) y el motor Strata recomendado por el autor para cargas de alta concurrencia con las builds escalares. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO (este) | 35B (+20B n-gram) | 3B | 1M | Apache 2.0 | GGUF (8 builds, 2,75-4,50 bpw) | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B (+20B n-gram) | 3B | 1M | Apache 2.0 | pesos originales | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base Qwen4-35B-A3B, con graficas de rendimiento en AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1. No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser cuantizaciones de 2,75 a 4,50 bpw, el riesgo puede aumentar respecto al modelo base, especialmente en las builds IQ2_S e IQ3_XXS.
- Limitaciones de contexto o idioma: el contexto es de 1M tokens, pero los idiomas soportados no estan disponibles y no se documenta cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y las condiciones de los metodos GSQ y RCO (repositorios IST-DASLab) antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento real.
- La cuantizacion asigna un tipo por capa, no por experto, porque GGUF no puede expresar precision por experto; esto limita la granularidad de la asignacion.
- Es necesario descargar y colocar correctamente el fichero de la tabla n-gram como `Qwen4-35B-A3B-GSQ-RCO-<ID>-00002-of-00002.gguf` junto al modelo principal; un montaje incorrecto impide la carga.
- El tamano total del repositorio es de 194,9 GB, lo que exige planificar el almacenamiento ademas de la VRAM.
- Los resultados de benchmarks solo se presentan como graficas sin valores numericos, lo que dificulta la comparacion cuantitativa con otras cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Clashspino/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
