# mradermacher/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-GGUF

## Resumen

LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated, un modelo de 1.990.945.600 parametros derivado de la familia LFM3 (Liquid Foundation Model 3) de Liquid AI, orientado a tareas de codigo agentico y uso de herramientas. El repositorio lo publica mradermacher, un conocido cuantizador de la comunidad, y ofrece 12 variantes de cuantizacion estatica (desde Q2_K hasta f16) para su uso con llama.cpp y derivados.

El modelo base fue obtenido mediante destilacion a partir del dataset ortexvortex/Qwen4Max-Hy4Flash-Distill, seguido de SFT y fusion (merge) de pesos, con el sufijo "Tema_Q-Abliterated" que sugiere una ablacion de componentes. Su relevancia radica en el nicho de modelos pequenos para entornos edge y agentes de codigo con soporte de tool calling, donde el bajo coste de inferencia y la posibilidad de ejecutarse en CPU o GPU consumer son prioritarios.

La ficha se centra en la version GGUF, ya que es el artefacto publicado en este repositorio; los detalles de entrenamiento del modelo base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LFM3 (familia Liquid Foundation Model 3); detalles internos no disponibles |
| Parametros totales | 1.990.945.600 (aprox. 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors/transformers |
| Tamano del repo | 18,1 GB (todas las cuantizaciones juntas) |
| Libreria | transformers (modelo base); GGUF para llama.cpp |
| Fecha de creacion | 2026-12-23 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 de Liquid AI, etiquetada en el Hub con los tags "liquid", "lfm3" y "edge", lo que indica un diseno orientado a dispositivos con recursos limitados. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismo de atencion concreto ni hiperparametros de entrenamiento en la informacion proporcionada.

El proceso de obtencion del modelo base, segun los tags y metadatos, combina destilacion desde el dataset ortexvortex/Qwen4Max-Hy4Flash-Distill, ajuste fino supervisado (SFT) y fusion de pesos (merge). El sufijo "Tema_Q-Abliterated" sugiere una ablacion de componentes del modelo, aunque no se documenta que componentes fueron eliminados ni con que metodologia. Tampoco se indica si hubo RLHF o DPO. El tag "custom_code" implica que la carga requiere codigo personalizado (trust_remote_code) en transformers.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en codigo agentico ("agentic-coding").
- Soporte de tool calling / function calling, segun los tags "tool-use" y "agent".
- Orientado a flujos de agente y razonamiento multi-paso, segun los tags "agent" y "opencode".
- Capacidad conversacional (tag "conversational").
- Modelo destilado y ajustado por SFT, lo que sugiere alineacion basica para seguir instrucciones.
- No se documentan capacidades de vision, audio, modo thinking ni multilingues mas alla del ingles.

## Casos de uso

- Asistente de codigo en IDE o terminal: el modelo puede integrarse en herramientas tipo opencode (mencionado en los tags) para autocompletar, explicar o refactorizar codigo en ingles, con una huella de memoria de 1-2 GB en cuantizaciones Q4, adecuada para portatiles.
- Agente de tool calling en local: gracias a los tags de "tool-use" y "agent", puede orquestar llamadas a funciones en pipelines de automatizacion ejecutados en CPU o GPU consumer, sin depender de APIs externas.
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse en local con llama.cpp, permite procesar codigo propietario sin enviarlo a servicios en la nube.
- Prototipado rapido de agentes multi-paso: su tamano reducido permite iterar rapidamente sobre prompts y flujos de agente en estaciones de trabajo sin GPU dedicada.
- Educacion y aprendizaje de tecnicas de destilacion y merge: el repositorio documenta el linaje (destilacion + SFT + merge + ablacion) y sirve como caso de estudio reproducible.
- Despliegue en dispositivos edge: con cuantizaciones Q2_K (0,9 GB) o Q3_K_S (1,1 GB) puede ejecutarse en Raspberry Pi o mini-PC con poca RAM, para tareas de asistencia de codigo offline.
- Evaluacion comparativa de cuantizaciones: las 12 variantes permiten medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun tamano de fichero GGUF): Q2_K ~0,9 GB; Q3_K_S/M ~1,1 GB; Q3_K_L ~1,2 GB; IQ4_XS y Q4_K_S/M ~1,3 GB; Q5_K_S/M ~1,5 GB; Q6_K ~1,7 GB; Q8_0 ~2,2 GB; f16 ~4,1 GB. Anadir margen para el contexto KV cache (no disponible la longitud de contexto).
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4-Q6; A100/H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas; las cuantizaciones Q2-Q4 caben incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; el modelo base usa transformers con trust_remote_code.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-GGUF | ~2B | no disponible | lfm1.0 | GGUF | Este modelo; enfocado a codigo agentico |
| Qwen2.5-Coder-1.5B | 1,5B | 32K | Apache 2.0 | safetensors, GGUF | Referencia en codigo de ~1,5B; contexto y licencia mas permisiva |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache 2.0 | safetensors, GGUF | Modelo pequeno generalista de Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Contexto largo y ecosistema amplio |

La comparativa es orientativa: no hay benchmarks publicados de este modelo que permitan comparar rendimiento numerico. La licencia lfm1.0 es mas restrictiva que Apache 2.0, lo que puede ser determinante frente a Qwen2.5-Coder-1.5B o SmolLM2-1.7B-Instruct.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Modelo derivado por destilacion, SFT y merge de pesos con ablacion ("Abliterated"), sin documentacion del proceso; el riesgo de comportamiento degradado o inestable es alto y no hay evaluaciones publicadas.
- Riesgo de alucinacion en codigo y en llamadas a herramientas, especialmente con cuantizaciones agresivas (Q2_K, Q3_K_S).
- La licencia lfm1.0 ("other") puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del modelo base antes de usarlo en produccion.
- El tag "custom_code" implica que la carga en transformers requiere trust_remote_code, con el riesgo de seguridad asociado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni informes de uso en produccion.
- No se dispone de longitud de contexto documentada, lo que dificulta planificar despliegues con ventanas largas.
- El tamano del repo (18,1 GB) incluye todas las cuantizaciones; descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-GGUF
- Modelo base: https://huggingface.co/yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/ortexvortex/Qwen4Max-Hy4Flash-Distill
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
