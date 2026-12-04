# mradermacher/Yida-Model-14B-GGUF

## Resumen

Yida-Model-14B-GGUF es la distribucion en formato GGUF del modelo Yida-Model-14B, un ajuste fino (SFT) del modelo base Qwen3-14B orientado al dominio medico. El modelo original lo desarrolla el usuario rwang220, mientras que esta version cuantizada la publica mradermacher, un conocido distribuidor de cuantizaciones GGUF para la comunidad. El modelo esta pensado para conversacion (chat) en chino e ingles, con especial enfasis en terminologia y tareas clinicas.

La relevancia de esta ficha radica en que combina la arquitectura Qwen3 (transformer denso de 14.768.307.200 parametros) con un ajuste supervisado sobre datos medicos, empaquetado en cuantizaciones que van desde Q2_K (5,9 GB) hasta Q8_0 (15,8 GB). Esto permite desplegar un modelo de 14B en hardware de consumo, algo impensable con los pesos originales en precision completa.

Al tratarse de una cuantizacion estatica (sin imatrix ni weighted quants en el momento de la publicacion), el objetivo es ofrecer una via sencilla de ejecutar el modelo con llama.cpp u Ollama. La licencia Apache 2.0 heredada de Qwen3-14B facilita su uso comercial, aunque el dominio medico exige validacion adicional antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 102 GB con todos los quants); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-14B, un transformer denso de 14.768.307.200 parametros. Sobre esa base, rwang220 aplico un ajuste supervisado (SFT) mediante ms-swift, segun las etiquetas de la model card, con datos orientados al dominio medico. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO posteriores al SFT.

La contribucion de mradermacher es exclusivamente de cuantizacion: convierte los pesos en formato Hugging Face a GGUF mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han publicado weighted quants ni imatrix quants para este modelo en el momento de la publicacion, lo que implica que las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar mas la calidad que sus equivalentes con imatrix. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con ajuste especifico para el dominio medico.
- Razonamiento clinico basico: interpretacion de sintomas, terminologia medica y preguntas de salud, segun el ajuste SFT recibido.
- Soporte de chat multi-turno (tag conversational en Hugging Face).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servicios HTTP.
- Ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio) gracias al formato GGUF.
- Capacidades multilingues limitadas a zh y en; no se declaran otros idiomas.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito (thinking mode) para este ajuste concreto.

## Casos de uso

- Asistente de triaje clinico en chino e ingles: el modelo puede mantener conversaciones multi-turno para recoger sintomas y orientar al paciente, aprovechando su ajuste sobre datos medicos. Requiere supervision humana y validacion regulatoria antes de uso real.
- Educacion medica y simulacion de casos: generacion de preguntas de examen, explicaciones de fisiopatologia y dialogos de practica para estudiantes, ejecutandose en local con cuantizacion Q5_K_M o Q6_K para preservar calidad.
- Documentacion clinica asistida: resumen y reformulacion de notas medicas en entornos con requisitos de privacidad, donde el despliegue on-premise con llama.cpp evita enviar datos a la nube.
- Traduccion tecnica zh-en en ambito sanitario: traduccion de articulos, prospectos o historiales entre chino e ingles, los dos idiomas declarados por el modelo.
- Prototipado rapido de chatbots de salud: gracias a las cuantizaciones Q4_K_S y Q4_K_M (8,7 y 9,1 GB), cabe en una GPU de consumo y permite iterar sobre prompts y flujos sin infraestructura dedicada.
- Investigacion en NLP medico: evaluacion comparativa de ajustes SFT frente a Qwen3-14B base en tareas clinicas, usando las distintas cuantizaciones para medir el impacto de la precision en la calidad de las respuestas.
- Despliegue en entornos con recursos limitados: la version Q2_K (5,9 GB) permite ejecutar el modelo en equipos con 8 GB de VRAM o RAM, a costa de una perdida de calidad notable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~5,9 GB; Q3_K_S ~6,8 GB; Q3_K_M ~7,4 GB; Q3_K_L ~8,0 GB; IQ4_XS ~8,3 GB; Q4_K_S ~8,7 GB; Q4_K_M ~9,1 GB; Q5_K_S ~10,4 GB; Q5_K_M ~10,6 GB; Q6_K ~12,2 GB; Q8_0 ~15,8 GB. Anadir 1-2 GB adicionales para el contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q5_K_M; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M y Q5_K_S; GPUs de 8 GB para Q2_K y Q3_K_S.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en funcion de la VRAM disponible. Q8_0 requiere 16 GB o mas; Q4_K_M es la opcion recomendada por el autor para velocidad y calidad equilibradas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con endpoints OpenAI (tag endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que para esos motores convendria usar los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, el autor marca Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Yida-Model-14B-GGUF | 14,77B | no disponible | Medico (SFT) | Apache 2.0 | GGUF |
| Qwen3-14B (base) | 14,77B | no disponible | General | Apache 2.0 | safetensors, GGUF |
| Meditron-7B | 7B | no disponible | Medico | Llama 2 (uso restringido) | safetensors, GGUF |
| BioMistral-7B | 7B | no disponible | Medico | Apache 2.0 | safetensors, GGUF |

La comparativa con Meditron-7B y BioMistral-7B es orientativa: ambos son modelos medicos de 7B, la mitad de tamano, y no se dispone de datos de benchmarks del Yida-Model-14B para establecer una comparacion cuantitativa. Qwen3-14B base comparte arquitectura y licencia, por lo que sirve como referencia del efecto del ajuste SFT medico.

## Limitaciones y advertencias

- Dominio medico sin validacion clinica documentada: el modelo no debe usarse para diagnostico o decision terapeutica sin supervision profesional y cumplimiento regulatorio (por ejemplo, MDR en la UE).
- Riesgo de alucinacion: como todo modelo generativo, puede inventar referencias, dosis o sintomas con aparente seguridad. El ajuste SFT no elimina este riesgo.
- Idiomas limitados a chino e ingles; no hay soporte declarado de castellano, lo que limita su uso directo en el mercado espanol.
- Cuantizaciones estaticas sin imatrix: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad frente a los pesos originales. Se recomienda Q4_K_M o superior para uso serio.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar la configuracion de Qwen3-14B antes de disenar flujos con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B incluye terminos adicionales en su LICENSE enlazada; revisarlos antes de redistribuir.
- Sin likes ni apenas traccion (593 descargas): comunidad pequena, menor probabilidad de que los fallos esten detectados y corregidos.
- No se documentan capacidades de tool calling ni agentes; no asumir su disponibilidad en produccion sin pruebas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Yida-Model-14B-GGUF
- Modelo base original: https://huggingface.co/rwang220/Yida-Model-14B
- Licencia Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B/blob/main/LICENSE
- Pagina de descargas del autor: https://hf.tst.eu/model#Yida-Model-14B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
