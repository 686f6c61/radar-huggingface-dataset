# mradermacher/Mistral-Small-24B-Roleplay-GGUF

## Resumen

Mistral-Small-24B-Roleplay-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base burew/Mistral-Small-24B-Roleplay, un ajuste fino orientado a roleplay y conversacion construido sobre la arquitectura Mistral Small de 24B parametros. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, y esta pensado para ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema de desplegar un transformer denso de aproximadamente 23.572 millones de parametros en entornos con VRAM limitada, ofreciendo once variantes de cuantizacion que van desde Q2_K (9,0 GB) hasta Q8_0 (25,2 GB). Al derivar de Mistral Small 24B, hereda la base arquitectonica y de entrenamiento del modelo original de Mistral AI, aunque el ajuste fino especifico (roleplay) y sus datos de entrenamiento no estan documentados en la informacion disponible.

Es relevante ahora porque permite probar y desplegar localmente un modelo conversacional de 24B con calidad razonable en GPUs de consumo, sin depender de APIs externas. La ficha se centra en lo que se puede verificar: el proceso de cuantizacion, los formatos disponibles y las implicaciones practicas de ejecutar este modelo. Los detalles sobre el ajuste fino original, la licencia y los idiomas mas alla del ingles no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 24B; detalles no disponibles) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 161,4 GB |
| Modelo base | burew/Mistral-Small-24B-Roleplay |
| Cuantizador | mradermacher |
| Fecha de creacion | 2025-04-09 |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Mistral Small 24B, un transformer denso de aproximadamente 23,57 mil millones de parametros. La model card del repositorio GGUF no documenta la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino de roleplay. Tampoco se detalla la longitud de contexto nativa del modelo base.

El trabajo de cuantizacion de mradermacher emplea cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) sobre los pesos en formato Hugging Face. El autor distingue entre estas cuantizaciones estaticas y las cuantizaciones ponderadas/imatrix, que publica en un repositorio separado (Mistral-Small-24B-Roleplay-i1-GGUF). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y roleplay multi-turno, objetivo principal del ajuste fino.
- Conversacion en ingles (unico idioma declarado en la model card).
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible en Hugging Face).
- Capacidades de razonamiento, codigo, matematicas o tool calling: no documentadas especificamente para este ajuste fino.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Roleplay y narrativa interactiva local: el ajuste fino esta orientado especificamente a roleplay, por lo que es adecuado para construir personajes conversacionales coherentes en sesiones multi-turno ejecutadas en local sin enviar datos a terceros.
- Prototipado de chatbots de personaje: permite iterar sobre prompts de sistema y personalidad usando las cuantizaciones Q4_K_M (14,4 GB) en una GPU de consumo, con un equilibrio razonable entre calidad y velocidad.
- Evaluacion de modelos conversacionales en investigacion: util para comparar el comportamiento de un 24B ajustado para roleplay frente a modelos base, sin depender de infraestructura cloud.
- Generacion de dialogos para guiones o ficcion: el modelo puede producir conversaciones extensas en ingles que sirvan como borrador para escritura creativa.
- Pruebas de cuantizacion y benchmarking de hardware: las once variantes permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo, util para decidir que formato desplegar.
- Despliegue en estaciones de trabajo con una sola GPU: con Q4_K_S o Q4_K_M cabe en GPUs de 16-24 GB de VRAM, lo que facilita entornos de desarrollo sin cluster.
- Fine-tuning posterior o experimentacion con LoRA: al disponer del modelo base en safetensors y de las versiones GGUF, se puede partir del formato adecuado segun el flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K: ~9,0 GB de pesos, ~10-11 GB con contexto.
  - Q4_K_M: ~14,4 GB de pesos, ~16-17 GB con contexto.
  - Q5_K_M: ~16,9 GB de pesos, ~18-19 GB con contexto.
  - Q6_K: ~19,4 GB de pesos, ~21 GB con contexto.
  - Q8_0: ~25,2 GB de pesos, ~27 GB con contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; A100 40/80 GB o H100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con Q2_K o Q3_K, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-Small-24B-Roleplay-GGUF | 23,57B | No disponible | GGUF | No disponible | Ajuste fino de roleplay; cuantizaciones estaticas |
| Mistral-Small-24B-Roleplay-i1-GGUF | 23,57B | No disponible | GGUF | No disponible | Mismo modelo con cuantizaciones imatrix/ponderadas |
| Mistral Small 24B (original) | ~24B | No disponible en esta ficha | Safetensors, GGUF | Licencia Mistral (verificar) | Modelo base generalista de Mistral AI |
| Modelos GGUF de 24B comparables | ~24B | Variable | GGUF | Variable | Depende del modelo base; no disponible en detalle |

La comparacion con alternativas de la misma categoria queda limitada por la ausencia de datos de benchmarks y de la licencia del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base burew/Mistral-Small-24B-Roleplay antes de desplegarlo en produccion.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Ajuste fino de roleplay: el modelo esta especializado en conversacion de personaje, lo que puede degradar su rendimiento en tareas de codigo, matematicas o razonamiento estructurado frente al Mistral Small original.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que cuantifiquen este riesgo en este ajuste fino.
- Sesgos: no documentados en la model card; se heredan los del modelo base y los del dataset de ajuste fino, que no se describe.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la coherencia y la calidad del dialogo; el autor recomienda Q4_K_S o Q4_K_M como equilibrio.
- Contexto: la longitud de contexto no esta documentada, por lo que planificar sesiones largas requiere verificacion empirica.
- Repositorio de 161,4 GB: la descarga completa es costosa en disco; conviene descargar solo la cuantizacion necesaria.
- Sin likes ni descargas significativas (96 descargas, 0 likes): comunidad pequena, menor validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mistral-Small-24B-Roleplay-GGUF
- Modelo base: https://huggingface.co/burew/Mistral-Small-24B-Roleplay
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Mistral-Small-24B-Roleplay-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mistral-Small-24B-Roleplay-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
