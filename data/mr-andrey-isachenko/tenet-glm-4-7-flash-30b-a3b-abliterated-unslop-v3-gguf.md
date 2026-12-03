# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF es un conjunto de cuantizaciones GGUF para llama.cpp de un ajuste fino del modelo zai-org/GLM-4.7-Flash, un transformer de tipo mezcla de expertos (MoE) con 31.221.488.576 parametros totales y aproximadamente 3.000 millones activos por token (designacion 30B-A3B). Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y se distribuye bajo licencia Apache 2.0.

El modelo aplica lo que el autor denomina motor Lancet, una tecnica quirurgica de de-refusal (eliminacion de rechazos) y de-slop (limpieza de respuestas genericas) sobre el checkpoint base, seguida de una cuantizacion mixta protegida por CKA en lugar de un paso uniforme de llama-quantize. La relevancia practica esta en que preserva los pesos del router MoE en F16 y las capas quirurgicas en Q6_K/Q8_0, de modo que la supresion de rechazos no se revierte al comprimir a 4 bits, algo habitual en cuantizaciones genericas.

Se ofrece en una escalera de cuantizaciones que va de IQ3_M (14,73 GB) a Q8_0 (33,20 GB), lo que permite ejecutarlo en GPU de consumo y en Apple Silicon mediante pesos MLX separados. El autor declara soporte para decodificacion especulativa mediante pesos drafter MTP y calibracion con imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con soporte MTP y decodificacion especulativa |
| Parametros totales | 31.221.488.576 |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean -c 16384) |
| Tipos de cuantizacion | IQ3_M (14,73 GB), IQ4_XS (17,64 GB), Q4_K_M (19,44 GB), Q5_K_M (22,56 GB), Q6_K (25,91 GB), Q8_0 (33,20 GB); MLX 4-bit en repo aparte |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); MLX 4-bit en repositorio separado |
| Modelo base | zai-org/GLM-4.7-Flash |
| Tamano del repositorio | 252,2 GB |
| Descargas | 10.448 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 31.221 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Incorpora pesos MTP (multi-token prediction) que habilitan decodificacion especulativa, y el autor mantiene intactos los pesos del drafter alli donde aplica.

El ajuste fino se realiza sobre GLM-4.7-Flash con el pipeline Lancet del autor, orientado a eliminar comportamientos de rechazo y respuestas genericas. El autor cita tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica destacable esta en la cuantizacion: el router MoE (ffn_gate_inp) se mantiene en F16 sin cuantizar, las capas quirurgicas del subespacio Lancet se preservan en Q6_K/Q8_0 y la calibracion se realiza con matriz de importancia (imatrix), con el objetivo de que la de-refusal no reaparezca a 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas (declara 0,72 en MATH-500 y 0,85 en GSM8K).
- Generacion de codigo, incluyendo escenarios de SQL segun el dataset Tenet-Incident-SQL-RLVR.
- Tool calling y function calling, con endpoints compatibles.
- Flujos agenticos y razonamiento multi-paso (tags agentic y tool-use).
- Seguimiento de instrucciones estrictas (0,78 prompt-level y 0,84 instruction-level en IFEval).
- Decodificacion especulativa mediante pesos MTP.
- Modo sin censura (abliterated/uncensored): responde a peticiones que el modelo base rechazaria.
- Vision: el autor menciona una torre de vision congelada en los pesos MLX, aunque no se detalla su alcance en la version GGUF.

## Casos de uso

- Atencion al cliente automatizada: el modelo sostiene conversaciones multi-turno en tres idiomas y admite ventanas de contexto configurables (los ejemplos del autor usan 16.384 tokens), adecuado para historiales de soporte largos.
- Generacion de codigo en produccion: con tool calling y endpoints compatibles, puede integrarse en pipelines de CI/CD para generar parches, escribir tests o resolver incidencias.
- Agentes autonomos con razonamiento multi-paso: los tags agentic y tool-use, junto con el soporte MTP para decodificacion especulativa, permiten cadenas de llamadas a herramientas con latencia reducida.
- Analisis de incidencias y consultas SQL: el ajuste incluye un dataset especifico (Tenet-Incident-SQL-RLVR), util para asistentes de bases de datos y diagnostico operativo.
- Tutoria matematica y resolucion de problemas: con 0,85 en GSM8K y 0,72 en MATH-500, sirve para asistentes educativos de nivel escolar y preuniversitario.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (19,44 GB) e IQ4_XS (17,64 GB) caben en GPU de consumo de 24 GB, lo que permite uso offline y con datos sensibles sin salir del equipo.
- Investigacion sobre alineacion y censura: al ser un modelo abliterated, es util para estudiar la robustez de los mecanismos de rechazo y el efecto de la cuantizacion sobre ellos.
- Procesamiento de texto en ruso y chino: cubre casos de localizacion y analisis documental en esos idiomas, poco frecuentes en modelos abiertos de este tamano.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, 3.566 prompts, medidos sobre el checkpoint padre FP8; la escalera CKA-GGUF los mantiene dentro del ruido de medida). No estan verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GSM8K | Flexible Extract | 0,849886 |
| GPQA Diamond | Accuracy (zero-shot) | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ3_M 14,73 GB, IQ4_XS 17,64 GB, Q4_K_M 19,44 GB, Q5_K_M 22,56 GB, Q6_K 25,91 GB, Q8_0 33,20 GB. Hay que anadir margen para el contexto KV.
- GPU de consumo: Q4_K_M e IQ4_XS caben en tarjetas de 24 GB (RTX 3090, RTX 4090); IQ3_M puede entrar en 16 GB con contexto reducido.
- GPU profesionales: A100 (40/80 GB) y H100 permiten Q8_0 con contexto amplio; el checkpoint padre FP8 se evaluo en vLLM.
- Apple Silicon: el autor publica pesos MLX 4-bit especificos (routers MoE y torre de vision congelados, capas quirurgicas en 6 bits).
- Despliegue: llama.cpp (llama-cli con -ngl 99), Ollama (ollama run hf.co/...:Q4_K_M), LM Studio y Jan. Los benchmarks se midieron con vLLM sobre el checkpoint padre.
- Latencia y throughput: no disponibles. El soporte MTP y de decodificacion especulativa deberia reducir la latencia por token frente a decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B-Unslop-v3 | 31,2B totales / ~3B activos | no disponible | 0,58 | Apache 2.0 | GGUF, MLX |
| zai-org/GLM-4.7-Flash (base) | 31,2B totales / ~3B activos | no disponible | no disponible | no disponible | safetensors |
| Otras cuantizaciones genericas del mismo base | 31,2B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | GGUF |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. Frente a las cuantizaciones genericas del mismo modelo base, la diferencia declarada esta en la proteccion del router MoE y del subespacio quirurgico, que segun el autor evita la reaparicion de rechazos a 4 bits.

## Limitaciones y advertencias

- Modelo abliterated: la supresion deliberada de rechazos elimina barreras de seguridad del modelo original; no es adecuado para aplicaciones expuestas a usuarios sin moderacion adicional.
- Riesgo de alucinacion: el 0,31 en GPQA Diamond y el 0,58 en MMLU-Pro indican un conocimiento factual y cientifico limitado; conviene verificar respuestas en dominios especializados.
- Benchmarks no verificados: todos los resultados los declara el autor y se midieron sobre el checkpoint padre FP8, no sobre cada cuantizacion GGUF.
- Cobertura idiomatica reducida: solo ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada: los ejemplos usan 16.384 tokens, pero no se confirma el maximo soportado.
- Proyecto de una sola persona: mantenimiento, soporte y actualizaciones dependen de un unico autor.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado sin filtros de rechazo.
- Repositorio de 252,2 GB: la descarga completa es costosa; conviene bajar solo la cuantizacion necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Checkpoint padre (FP8): https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Pesos MLX 4-bit: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
