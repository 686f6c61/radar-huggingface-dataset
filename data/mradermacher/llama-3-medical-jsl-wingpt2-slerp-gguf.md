# mradermacher/Llama-3-Medical-JSL-WiNGPT2-SLERP-GGUF

## Resumen

Llama-3-Medical-JSL-WiNGPT2-SLERP-GGUF es una distribucion de cuantizaciones GGUF del modelo fusionado arcee-ai/Llama-3-Medical-JSL-WiNGPT2-SLERP, publicada por mradermacher el 28 de diciembre de 2024. No se trata de un modelo entrenado desde cero, sino de un merge realizado con mergekit (tecnica SLERP) sobre la base Llama 3 de 8.000 millones de parametros, orientado a dominio medico y en ingles. El repositorio original pertenece a Arcee AI.

El interes de esta publicacion es practico: ofrece el modelo fusionado en un espectro de cuantizaciones que va desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que permite ejecutar un modelo de 8B especializado en medicina en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF. El repositorio pesa 71,8 GB en total al alojar todas las variantes.

La relevancia es acotada: se trata de una cuantizacion estatica (sin imatrix ni quants ponderados, segun indica el propio autor), con 48 descargas y sin licencia declarada en la ficha de Hugging Face. Es un artefacto de conveniencia para quien quiera probar el merge medico de Arcee sin convertir pesos manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3), resultado de un merge SLERP con mergekit |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 de 8B emplea 8.192 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (el modelo base original en safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un merge SLERP (spherical linear interpolation) construido con mergekit a partir de componentes de la familia Llama 3 de 8B, con especializacion medica. El nombre del merge (Medical-JSL-WiNGPT2) sugiere la combinacion de un modelo medico y un componente derivado de WiNGPT2, pero la informacion proporcionada no detalla la receta exacta de mezcla, los coeficientes ni los checkpoints de origen mas alla del identificador.

No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO en los componentes originales. La publicacion de mradermacher no aporta informacion de entrenamiento: es exclusivamente un trabajo de conversion y cuantizacion estatica a GGUF (quantize_version 2, output_tensor_quantised 1, convert_type hf). El autor indica que no hay quants ponderados ni imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles con sesgo hacia contenido biomedico y clinico, heredado del merge medico.
- Razonamiento sobre terminologia medica, literatura cientifica y casos clinicos en formato textual.
- Respuesta a preguntas de dominio sanitario (farmacologia, diagnostico diferencial, interpretacion de analiticas) dentro de las capacidades de un modelo de 8B.
- Ejecucion local en CPU y GPU mediante llama.cpp y motores compatibles con GGUF.
- Soporte de plantillas de chat de Llama 3 (segun el formato del modelo base).
- Capacidades de codigo y matematicas genericas de Llama 3 8B, no reforzadas especificamente por el merge.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles declarado; el castellano no esta garantizado.

## Casos de uso

- Prototipado de asistentes clinicos en local: permite validar respuestas sobre terminologia medica en una estacion de trabajo con GPU de consumo usando Q4_K_M (5,0 GB) sin depender de APIs externas.
- Investigacion sobre merges de modelos: sirve como caso de estudio reproducible para analizar el efecto de SLERP en dominio medico comparando el GGUF con el safetensors original.
- Clasificacion y resumen de notas clinicas en ingles: el sesgo medico del merge lo hace adecuado para tareas de extraccion de entidades y resumen de historiales en pipelines offline.
- Educacion medica y simulacion de preguntas tipo MIR/USMLE en ingles: util para generar bancos de preguntas y explicaciones razonadas en entornos de estudio.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los datos de pacientes no salen del perimetro, algo critico en sanidad.
- Evaluacion comparativa de cuantizaciones: el espectro de 12 quants permite medir la degradacion de calidad (perplejidad) entre Q2_K y Q8_0 en tareas medicas concretas.
- Filtrado y triaje de literatura biomedica: con contexto suficiente, se puede usar para descartar articulos irrelevantes antes de revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de mradermacher no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones medicas (MedQA, PubMedQA), y el repositorio base de Arcee AI no aporta cifras en los datos suministrados.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): Q2_K ~3,3 GB, Q3_K_M ~4,1 GB, IQ4_XS ~4,6 GB, Q4_K_M ~5,0 GB, Q5_K_M ~5,8 GB, Q6_K ~6,7 GB, Q8_0 ~8,6 GB, f16 ~16,2 GB. Anadir 1-2 GB para KV cache segun longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 para las variantes altas; A100/H100 solo si se busca throughput agregado con vLLM o TGI (aunque GGUF no es el formato nativo de estos motores).
- Cabe en GPU de consumo: si, todas las cuantizaciones hasta Q8_0 en GPUs de 8-12 GB; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp (recomendado para GGUF), Ollama, LM Studio, text-generation-webui, koboldcpp. vLLM y TGI no consumen GGUF de forma nativa; requeririan el modelo original en safetensors.
- Latencia y throughput: no disponible en la informacion proporcionada. Como referencia orientativa para un 8B en Q4_K_M sobre RTX 4090 se suele obtener decenas de tokens por segundo, pero no hay medicion publicada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3-Medical-JSL-WiNGPT2-SLERP-GGUF (este) | 8,03B | no disponible | Medico (merge) | no disponible | GGUF |
| Meta-Llama-3-8B-Instruct | 8,03B | 8.192 | General | Llama 3 Community License | safetensors, GGUF |
| BioMistral-7B | 7,2B | 4.096 (aprox.) | Medico | Apache 2.0 | safetensors, GGUF |
| Meditron-7B | 7,0B | 4.096 (aprox.) | Medico | Llama 2 License | safetensors, GGUF |

La comparativa es orientativa: no hay datos de rendimiento publicados para este merge que permitan una comparacion cuantitativa con BioMistral o Meditron. La ventaja principal frente a estos es la disponibilidad inmediata en 12 cuantizaciones GGUF; la desventaja, la ausencia de licencia declarada y de evaluacion publica.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin verificar la licencia del modelo base en arcee-ai/Llama-3-Medical-JSL-WiNGPT2-SLERP y la de Llama 3 subyacente.
- Modelo solo en ingles: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo elevado de alucinacion en dominio medico: un merge SLERP no garantiza correccion factual clinica; no debe usarse como sustituto de criterio medico.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el merge mejore al Llama 3 8B base en tareas medicas.
- Cuantizaciones estaticas sin imatrix: el autor advierte que no hay quants ponderados, lo que puede suponer mayor perdida de calidad en Q2_K y Q3_K que con alternativas imatrix.
- Trazabilidad limitada: el nombre (JSL, WiNGPT2) sugiere componentes concretos, pero la receta del merge no esta documentada en la informacion disponible.
- Contexto no confirmado: si el merge altero la configuracion de RoPE o el contexto, no se indica; conviene asumir 8.192 tokens y verificar.
- Uso clinico real desaconsejado sin validacion humana y sin cumplimiento regulatorio (MDR, FDA) en el pais de despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3-Medical-JSL-WiNGPT2-SLERP-GGUF
- Modelo base (safetensors): https://huggingface.co/arcee-ai/Llama-3-Medical-JSL-WiNGPT2-SLERP
- Pagina de resumen del autor: https://hf.tst.eu/model#Llama-3-Medical-JSL-WiNGPT2-SLERP-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
