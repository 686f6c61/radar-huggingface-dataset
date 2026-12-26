# mradermacher/Telemach-1.5B-GGUF

## Resumen

Telemach-1.5B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Telemach-1.5B, desarrollado originalmente por LaertesAI y convertido por mradermacher. Se trata de un modelo de lenguaje pequeno (small language model) de 1.543.714.304 parametros, orientado a generacion de codigo y uso como agente dentro de un harness de agentes, disenado para ejecutarse en local.

El modelo se entrena mediante GRPO y RLVR (reinforcement learning con recompensas verificables), tecnicas que buscan mejorar la precision en tareas de codigo evaluables, como sugiere la etiqueta evalplus. Su relevancia radica en ofrecer una alternativa compacta y cuantizable (hasta 0.8 GB en Q2_K) para despliegues locales con Ollama, LM Studio o vLLM, compatible con flujos de trabajo de agentes y function calling.

La licencia apache-2.0 y el soporte para ingles y aleman lo hacen adecuado para integracion en herramientas de desarrollo y pipelines automatizados. No obstante, al tratarse de una cuantizacion de un modelo pequeno, el rendimiento en razonamiento complejo y matematicas sera limitado en comparacion con modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun metadatos de transformers) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1 con imatrix en el repo Telemach-1.5B-i1-GGUF) |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LaertesAI/Telemach-1.5B mas alla de su naturaleza de small language model y su libreria transformers. El modelo se entreno con GRPO (Group Relative Policy Optimization) y RLVR (reinforcement learning con recompensas verificables), enfoques de aprendizaje por refuerzo que utilizan recompensas comprobables programaticamente, adecuados para tareas de codigo y razonamiento estructurado.

Las etiquetas indican su uso como agente dentro de un agent-harness y su evaluacion con evalplus, un benchmark de generacion de codigo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases previas de SFT o DPO.

## Capacidades

- Generacion de codigo y tareas de programacion (etiquetas code-generation, coding, evalplus).
- Uso como agente en un harness de agentes (etiquetas agent-harness, agent).
- Razonamiento de multiples pasos orientado a tareas verificables, fruto del entrenamiento con GRPO y RLVR.
- Capacidad conversacional (etiqueta conversational).
- Multilingue limitado a ingles y aleman.
- Compatible con despliegue local en Ollama, LM Studio y vLLM (etiquetas ollama, lm-studio, vllm).
- No se dispone de informacion sobre soporte de tool calling/function calling, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Autocompletado y asistencia de codigo en el IDE: el modelo puede sugerir funciones y corregir errores en un entorno local sin conexion, aprovechando su licencia apache-2.0 y su tamano reducido para respuesta de baja latencia en consumer GPU.
- Generacion de pruebas unitarias en pipelines de CI: dado su entrenamiento con RLVR y evalplus, puede generar tests a partir de especificaciones y ejecutarse en entornos ligeros sin depender de APIs externas.
- Agente de codigo en un harness: integrado como un paso dentro de un agent-harness, puede resolver subtareas de programacion, aplicar parches y ejecutar comprobaciones verificables en un bucle de agente.
- Procesamiento de codigo en entornos con memoria restringida: las cuantizaciones Q4_K_S y Q4_K_M (1.0-1.1 GB) permiten ejecutar el modelo en portatiles o Raspberry Pi para tareas de refactorizacion simple y formateo de codigo.
- Traduccion tecnica ingles-aleman y aleman-ingles en documentacion de software: el soporte bilingue permite mantener glosarios tecnicos y traducir comentarios y cadenas en repositorios.
- Generacion de fragmentos de codigo en herramientas de escritorio (plugins de LM Studio, Ollama): util para scripts de automatizacion y prototipado rapido en local.
- Educacion en programacion: disponible para explicar conceptos y generar ejercicios pequenos, con la precaucion de que el modelo alucina y requiere revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. En las etiquetas se menciona evalplus como marco de evaluacion, pero no se incluyen cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.8 GB en Q2_K, 1.0 GB en Q4_K_S, 1.1 GB en Q4_K_M, 1.4 GB en Q6_K, 1.7 GB en Q8_0 y 3.2 GB en f16, mas overhead de contexto KV.
- GPU recomendadas: cabe con holgura en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090); tambien en aceleradores A100/H100 sobrada para inferencia masiva.
- Compativel con ejecucion en CPU (llama.cpp) y en GPU integrada, lo que lo hace viable en mini-PC y entornos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.
- Tamanos de contexto y memoria del KV cache: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Telemach-1.5B-GGUF | 1.543.714.304 | no disponible | apache-2.0 | GGUF | Orientado a codigo y agentes, GRPO/RLVR, en/de |
| LaertesAI/Telemach-1.5B | ~1.54B | no disponible | apache-2.0 | transformers | Modelo base original |
| Alternativas de 1-2B (p. ej. Qwen o Gemma small) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano reducido (1.5B): el rendimiento en razonamiento complejo, matematicas avanzadas y contexto muy largo sera inferior al de modelos de mayor escala.
- Riesgo de alucinacion, especialmente en codigo de baja frecuencia o APIs recientes; se recomienda ejecutar tests en las salidas.
- Idiomas limitados a ingles y aleman; el castellano no esta soportado explicitamente.
- Longitud de contexto no documentada: no planificar tareas que requieran ventanas muy largas sin medicion previa.
- Se trata de cuantizaciones estaticas: los quants de baja precision (Q2_K, Q3_K_M) degradan calidad de forma notable; el autor recomienda Q4_K_S o Q4_K_M para uso general, y advierte que f16 es "overkill".
- Para mayor calidad en cuantizacion, existen variantes i1 (imatrix) en el repo Telemach-1.5B-i1-GGUF.
- Aunque la licencia es apache-2.0, confirmar las condiciones de uso del modelo base y del dataset de entrenamiento (no documentadas).
- El repositorio tiene un tamano de 14.2 GB debido a que aloja todas las cuantizaciones; descargar unicamente el archivo GGUF necesario.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/mradermacher/Telemach-1.5B-GGUF
- Modelo base: https://huggingface.co/LaertesAI/Telemach-1.5B
- Cuantizaciones con imatrix (i1): https://huggingface.co/mradermacher/Telemach-1.5B-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Telemach-1.5B-GGUF
- Repositorio de peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Nethype GmbH: https://www.nethype.de/
