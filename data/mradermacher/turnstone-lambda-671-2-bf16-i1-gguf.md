# mradermacher/turnstone-lambda-671.2-bf16-i1-GGUF

## Resumen

Turnstone-lambda-671.2-bf16 es un modelo de lenguaje de aproximadamente 27.320 millones de parametros (27,3B), publicado por el usuario eousphoros y cuantizado en formato GGUF por mradermacher. Se distribuye como un modelo experimental y de vista previa (preview), orientado a experimentacion y evaluacion temprana mas que a despliegues estables de produccion. La model card lo etiqueta como modelo de vision, aunque los ficheros mmproj (proyector multimodal) no acompanan a esta variante cuantizada, sino que residen en el repositorio de cuantizaciones estaticas.

Esta ficha corresponde especificamente a la variante i1-GGUF, es decir, cuantizaciones generadas con fichero imatrix (importance matrix) para mejorar la calidad en tipos de cuantizacion agresivos. El repositorio ofrece un abanico amplio de cuantizaciones que van desde i1-Q2_K (11,3 GB) hasta i1-Q6_K (22,5 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con 16 GB de VRAM hasta servidores con multiples aceleradores.

La relevancia del modelo radica en su tamano intermedio (27B) combinado con licencia Apache 2.0 y disponibilidad en GGUF con cuantizaciones optimizadas mediante imatrix, lo que facilita su ejecucion local en llama.cpp u Ollama. No obstante, la informacion publica disponible es muy limitada: no se detallan la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks, lo que limita una evaluacion rigurosa de sus capacidades reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, inferido del uso de transformers y GGUF; no confirmado en la informacion) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (todas imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en bf16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base (eousphoros/turnstone-lambda-671.2-bf16). Por el uso de la libreria transformers y la generacion de cuantizaciones GGUF, se trata con alta probabilidad de un transformer decoder-only, pero la model card no confirma si emplea atencion estandar, atencion lineal, arquitectura hibrida o cualquier otra variante. Tampoco se especifica si es un modelo denso o de mezcla de expertos (MoE); el recuento de parametros totales (27,3B) y la ausencia de mencion a parametros activos sugieren un modelo denso, sin confirmacion oficial.

Respecto al entrenamiento, la informacion proporcionada no incluye el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Las etiquetas del repositorio (experimental, preview, conversational) indican que esta pensado para uso conversacional, pero no hay datos sobre el proceso de alineacion. La unica innovacion tecnica documentada es el uso de cuantizaciones con imatrix (importance matrix) generadas por mradermacher, que mejoran la calidad de las cuantizaciones de baja precision (especialmente IQ2 e IQ3) frente a las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational del repositorio.
- Capacidad de vision declarada por el autor de la cuantizacion, aunque los ficheros mmproj necesarios no estan en este repositorio sino en el de cuantizaciones estaticas; sin ellos, esta variante funciona solo como modelo de texto.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo language; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion.

## Casos de uso

- Experimentacion e investigacion local: el modelo se puede ejecutar en llama.cpp u Ollama con cuantizaciones desde 11,3 GB (i1-Q2_K) en adelante, lo que permite a investigadores probar un modelo de 27B en hardware de consumo y evaluar su comportamiento conversacional sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales en ingles: las cuantizaciones i1-Q4_K_M (17,1 GB) ofrecen un equilibrio razonable entre calidad y velocidad para construir demos de chat multi-turno en ingles, aprovechando la etiqueta conversational del modelo.
- Evaluacion comparativa de tecnicas de cuantizacion: al disponer de hasta 14 variantes imatrix, el repositorio es util para medir el impacto de la cuantizacion en la perplexidad y la calidad de generacion sobre un mismo modelo base, comparando IQ frente a K-quants.
- Despliegue en entornos con VRAM limitada: con la cuantizacion i1-IQ3_S (12,9 GB) el modelo cabe en GPUs de consumo de 16 GB (por ejemplo, RTX 4080 o 4090) y permite inferencia local sin conexion.
- Pruebas de pipelines de vision (con matices): si se descargan los ficheros mmproj del repositorio estatico, se podria evaluar la capacidad multimodal del modelo base en tareas de descripcion de imagenes o VQA en ingles, aunque esta variante no los incluye directamente.
- Base para fine-tuning o destilacion experimental: al estar bajo licencia Apache 2.0 y en formato bf16 en el repositorio original, se puede usar como punto de partida para ajustes especificos, siempre que se valide previamente su calidad, dado su caracter experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - i1-Q2_K: ~11,3 GB.
  - i1-IQ3_S: ~12,9 GB.
  - i1-Q4_K_M: ~17,1 GB.
  - i1-Q5_K_M: ~19,7 GB.
  - i1-Q6_K: ~22,5 GB.
- GPU recomendadas:
  - Cuantizaciones Q2/Q3 (11-13 GB): RTX 4080 (16 GB), RTX 4090 (24 GB), A10G (24 GB).
  - Cuantizaciones Q4 (16-17 GB): RTX 4090 (24 GB), A100 40 GB, L40S (48 GB).
  - Cuantizaciones Q5/Q6 (19-22 GB): A100 40 GB, H100 80 GB, L40S.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q6_K; en RTX 4080 (16 GB) con Q3 o IQ4_XS; en GPUs de 12 GB no cabe ninguna cuantizacion completa sin offloading a CPU.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Ollama, y servidores compatibles con GGUF; el modelo base en bf16 requiere transformers con suficiente VRAM (aproximadamente 55 GB solo en pesos).
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Se comparan alternativas de tamano similar con licencia permisiva y disponibilidad en GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| turnstone-lambda-671.2 (este) | 27,3B | no disponible | Apache 2.0 | Si (i1, imatrix) | Experimental, solo ingles |
| Gemma 2 27B | 27B | 8K | Gemma Terms | Si | Requiere aceptar terminos, no Apache |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | Si | Contexto documentado, multilingue |
| Qwen2.5 32B | 32,5B | 32K | Apache 2.0 | Si | Multilingue, benchmarks publicos |

La comparativa de rendimiento no es posible porque no hay benchmarks publicados para turnstone-lambda-671.2. En contexto y multilingue, las alternativas citadas estan mejor documentadas.

## Limitaciones y advertencias

- Modelo marcado como experimental y preview: no se garantiza estabilidad, calidad ni mantenimiento; no recomendado para produccion sin validacion exhaustiva.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas estandar (MMLU, HumanEval, GSM8K, etc.).
- Solo soporta ingles segun el campo language; el rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin pruebas empiricas.
- Capacidad de vision no verificable en esta variante: los ficheros mmproj estan en el repositorio estatico, no en este; sin ellos, el modelo es solo de texto.
- Riesgo de alucinacion: no cuantificado por el autor; al ser un modelo conversacional sin documentacion de alineacion, el riesgo es desconocido.
- Sesgos: no documentados; al entrenarse presumiblemente en datos en ingles, es probable que herede sesgos culturales y linguisticos de dichos datos.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo experimental sin garantias de calidad, el riesgo de uso comercial recae enteramente en el integrador.
- El repositorio ocupa 220,5 GB en total (suma de todas las cuantizaciones); descargar solo la variante necesaria para no saturar el almacenamiento.
- Fecha de creacion indicada como 2026-12-01, lo que sugiere que el modelo es muy reciente o que la fecha es erronea; conviene verificar la procedencia del modelo base.

## Enlaces

- Repositorio Hugging Face (esta variante): https://huggingface.co/mradermacher/turnstone-lambda-671.2-bf16-i1-GGUF
- Modelo base: https://huggingface.co/eousphoros/turnstone-lambda-671.2-bf16
- Cuantizaciones estaticas (incluye mmproj si existe): https://huggingface.co/mradermacher/turnstone-lambda-671.2-bf16-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#turnstone-lambda-671.2-bf16-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
