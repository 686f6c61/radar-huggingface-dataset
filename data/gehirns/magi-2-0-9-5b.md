# GEHIRNS/magi-2.0-9.5B

## Resumen

magi-2.0-9.5B es una cuantización GGUF en precisión mixta del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario GEHIRNS. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del modelo base de Zyphra, reorganizados y cuantizados para reducir el consumo de memoria de 18,80 GiB (BF16 a 32K de contexto) a 6,42 GiB, lo que permite ejecutarlo en una GPU de 12 GB con espacio para dos sesiones de razonamiento de 73.728 tokens.

El modelo base ZAYA1.5-8B-Diffusion es un transformer de 40 capas con arquitectura mixture-of-experts (16 expertos por capa, uno activo por token), atención convolucional comprimida y un mecanismo de decodificación especulativa basado en difusión de un paso: el modelo redacta tokens por difusión y los verifica en la misma pasada forward. La cuantización emplea una matriz de importancia (imatrix) calculada a partir de 54 trazas de razonamiento del propio modelo (327K tokens) y asigna precisión por clase de tensor: expertos en IQ4_XS, atención en Q8_0, embeddings/output en Q6_K, routers y normas en F32 y cabeza de borrador de difusión en Q4_K.

Su relevancia práctica es la densidad de capacidad: según la model card, conserva el 98% de la puntuación BF16 en las tres suites que Zyphra también reporta (72,7% frente a 74,4%) y ofrece 2,8 veces la densidad de capacidad del modelo original. Es un caso de estudio de cuantización medida y no heurística, orientada a despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (40 capas, 16 expertos por capa, 1 activo por token), atención convolucional comprimida y decodificación especulativa por difusión de un paso |
| Parametros totales | 8.840.069.624 (8,84B) |
| Parametros activos | No disponible (1 experto activo de 16 por capa; el número exacto de parámetros activos no se indica) |
| Longitud de contexto | 32K (referencia de memoria declarada a 32K) |
| Tipos de cuantizacion | GGUF en precisión mixta: IQ4_XS (expertos), Q8_0 (atención), Q6_K (embeddings/output), F32 (routers y normas), Q4_K (cabeza de difusión) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (5,7 GB de repo; 5,03 GiB de pesos; 6,42 GiB con 32K de contexto) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de ZAYA1.5-8B-Diffusion: un modelo MoE de 40 capas con 16 expertos por capa, de los que se activa uno por token, atención convolucional comprimida y un cabezal de difusión que genera borradores de tokens que se verifican en la misma pasada forward (decodificación especulativa integrada). Los expertos concentran el 91% de los pesos del modelo principal.

No se ha realizado ningún entrenamiento ni fine-tuning adicional: la model card indica explícitamente que es solo una cuantización. El proceso de cuantización se diseñó por medición: (1) una imatrix calculada a partir de 54 trazas de razonamiento del propio ZAYA (327K tokens) sobre tareas de estilo GPQA, LiveCodeBench, matemáticas, IFBench y BFCL, ninguna de ellas en el conjunto de evaluación; (2) asignación de precisión por clase de tensor; y (3) selección del layout entre cinco alternativas construidas entre 3,6 y 6,2 GiB. Como referencia, el Q4_K_M estándar de llama.cpp cambia el token top el 13,3% de las veces con 5,63 GiB de pesos, mientras que este layout lo cambia el 8,1% con 5,03 GiB. Un layout Q5_K de 6,21 GiB se acerca más al BF16 (4,9%) pero puntuó 3,2 puntos menos en un cribado de 250 tareas, dentro del ruido, por lo que se mantuvo el archivo más pequeño. La cabeza de difusión en Q4_K solo decide qué tokens se redactan, nunca cuáles se conservan, por lo que no puede alterar las salidas.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, etiqueta conversational).
- Razonamiento de varios pasos, con soporte de sesiones de razonamiento extensas (la model card menciona dos sesiones de 73.728 tokens en una GPU de 12 GB).
- Razonamiento matemático y de código, según las tareas usadas para construir la imatrix (GPQA, LiveCodeBench, math, IFBench, BFCL).
- Tool calling / function calling: la imatrix se calculó parcialmente sobre tareas de estilo BFCL (Berkeley Function Calling Leaderboard).
- Decodificación especulativa por difusión de un paso integrada en la arquitectura base.
- Capacidad multilingüe: limitada al inglés (idioma declarado: en).
- No se declaran capacidades de visión, audio u otras modalidades.

## Casos de uso

- Despliegue en estación de trabajo con GPU de 12 GB: el modelo ocupa 6,42 GiB a 32K de contexto, por lo que cabe en tarjetas como RTX 3060 12 GB o RTX 4070 con margen para el contexto KV y dos sesiones de razonamiento largas.
- Razonamiento de contexto largo en local: sesiones de hasta 73.728 tokens permiten analizar documentos extensos, logs o bases de código completas sin salir a la nube.
- Asistentes de código con tool calling: la imatrix se calibró con tareas de estilo LiveCodeBench y BFCL, lo que lo hace adecuado para agentes que invocan funciones y ejecutan pasos encadenados en pipelines de desarrollo.
- Prototipado de agentes multi-paso: la combinación de razonamiento, function calling y decodificación especulativa reduce la latencia en bucles de agente donde se generan muchos tokens cortos.
- Evaluación comparativa de cuantizaciones: sirve como referencia reproducible para medir el impacto de la precisión mixta frente al BF16 en tareas de razonamiento, matemáticas y código.
- Servidores de inferencia ligeros con llama.cpp: al estar en formato GGUF y ser compatible con endpoints, puede servirse desde un único nodo con llama.cpp para equipos pequeños o entornos de investigación con presupuesto de memoria limitado.
- Educación e investigación en arquitecturas híbridas MoE + difusión: permite estudiar el comportamiento de la decodificación especulativa por difusión en un modelo de 8,84B parámetros en hardware asequible.

## Benchmarks y rendimiento

La model card reporta puntuaciones agregadas y una comparación de eficiencia frente al BF16. No se detallan resultados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | ZAYA1.5-8B-Diffusion (BF16) | magi-2.0-9.5B |
|---|---|---|
| Memoria a 32K (GiB) | 18,80 | 6,42 |
| Puntuación en las tres suites reportadas por Zyphra | 74,4% | 72,7% (98% del BF16) |
| Puntuación en las cinco suites propias | no disponible | 69,0% |
| Cambio del token top frente a BF16 | referencia | 8,1% (Q4_K_M estándar: 13,3%) |
| Densidad de capacidad | referencia | 2,8× |

## Requisitos de hardware

- VRAM estimada: 6,42 GiB a 32K de contexto (frente a 18,80 GiB del BF16); 5,03 GiB de pesos en disco.
- GPU recomendadas: cualquier GPU con 12 GB o más de VRAM; la model card cita explícitamente que cabe en una GPU de 12 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070) y superiores; no se indica compatibilidad con tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, etiqueta llama.cpp); compatible con endpoints según los tags del Hub. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa por difusión debería reducir la latencia frente a decodificación autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| magi-2.0-9.5B | 8,84B (MoE, 1/16 activo) | 32K | 69,0% en cinco suites; 72,7% en las tres de Zyphra; 98% del BF16 | Apache 2.0 | GGUF en Hugging Face |
| Zyphra/ZAYA1.5-8B-Diffusion (BF16) | 8B (MoE) | 32K | 74,4% en las tres suites de Zyphra | Apache 2.0 (según license_link) | Pesos BF16 en Hugging Face |
| Layout Q4_K_M estándar de llama.cpp sobre ZAYA1.5-8B-Diffusion | 8B (MoE) | 32K | Cambia el token top el 13,3% de las veces (frente al 8,1% de magi) | Apache 2.0 | Generable con llama.cpp |
| Layout Q5_K de 6,21 GiB sobre ZAYA1.5-8B-Diffusion | 8B (MoE) | 32K | Cambia el token top el 4,9% de las veces; 3,2 puntos menos en un cribado de 250 tareas | Apache 2.0 | Generable con llama.cpp |

No se dispone de comparación con modelos de otros fabricantes de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo declara únicamente el idioma en; no hay soporte multilingüe verificado.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad factual ni tasas de alucinación; como cualquier modelo de 8B, es esperable un riesgo no cuantificado.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible.
- La cuantización introduce desviaciones medibles: cambia el token top el 8,1% de las veces frente al BF16, lo que puede afectar a tareas sensibles a tokens exactos (código, matemáticas, formato estricto).
- La cabeza de difusión cuantizada a Q4_K no altera las salidas según el autor, pero este extremo no está verificado de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base Zyphra/ZAYA1.5-8B-Diffusion y sus condiciones de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni informes independientes de calidad.
- No se documentan requisitos de plantilla de prompt ni formato de chat; la etiqueta conversational sugiere soporte de conversación, pero el formato exacto no está especificado.
- El contexto de 32K es la referencia de memoria; no se indica si el modelo base soporta ventanas mayores con otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GEHIRNS/magi-2.0-9.5B
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Sitio web del autor: https://gehirns.pages.dev/
- Licencia: https://huggingface.co/GEHIRNS/magi-2.0-9.5B/blob/main/LICENSE
- DOI: https://doi.org/10.5281/zenodo.23630199
