# Hooshaai/aegis-qwen-1.5b-fact-graph-muon

## Resumen

Hooshaai/aegis-qwen-1.5b-fact-graph-muon es un adaptador LoRA/PEFT publicado por Hoosha AI sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Segun la model card, se ha entrenado dentro del framework AEGIS (Fact-Graph Verification & Muon Optimization) utilizando actualizaciones ortogonalizadas de estilo Muon para tareas de verificacion de grafos de hechos (fact-graph verification). El adaptador se distribuye en formato PEFT (safetensors) y requiere cargar el modelo base por separado, lo que reduce drasticamente el espacio de almacenamiento (el repositorio ocupa 0.0 GB en disco).

El modelo esta orientado a generacion de texto conversacional en ingles y se apoya en las capacidades del Qwen2.5-1.5B-Instruct subyacente: transformer decoder-only de 1.5 mil millones de parametros con soporte para tool calling, razonamiento multi-paso y contexto largo. La relevancia actual del adaptador reside en su enfoque experimental de alineacion mediante verificacion estructurada de hechos y optimizacion Muon, un metodo de entrenamiento que ortogonaliza las actualizaciones de gradiente para mejorar la estabilidad y la convergencia en tareas de razonamiento.

No obstante, el propio autor declara el estado de evaluacion como "Experimental / Unbenchmarked": la configuracion y el checkpoint han sido auditados, pero la puntuacion formal en conjuntos de evaluacion reproducibles esta pendiente de publicacion. Esto lo convierte en un artefacto de investigacion mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/PEFT |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador es compatible con el base en bfloat16; el base admite cuantizacion GGUF/AWQ/GPTQ segun el ecosistema Qwen) |
| Idiomas soportados | Ingles (segun la model card; el base Qwen2.5 soporta multiples idiomas) |
| Licencia | MIT |
| Formato de pesos | PEFT/safetensors (adaptador LoRA); requiere el base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo PEFT sobre Qwen/Qwen2.5-1.5B-Instruct. La configuracion del adaptador incluye `lora_alpha: 16`, `lora_dropout: 0.05` e `inference_mode: true`. Segun la model card, el entrenamiento se realizo mediante QLoRA/PEFT dentro del framework AEGIS, con actualizaciones ortogonalizadas de estilo Muon aplicadas a la verificacion de grafos de hechos. El dataset utilizado es Hooshaai/aegis-gsm8k-bench, y el espacio de arquitectura y evaluacion asociado es Hooshaai/RL_AEGIS.

La innovacion tecnica destacable es el uso de optimizacion Muon (actualizaciones ortogonalizadas) combinada con verificacion estructurada de hechos, un enfoque poco comun en adaptadores de alineacion de modelos pequenos. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; la model card solo indica que el adaptador se entreno dentro del framework AEGIS. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del base Qwen2.5-1.5B-Instruct.
- Razonamiento y matematicas basicas (el dataset de evaluacion es GSM8K, aunque el estado es "unbenchmarked").
- Verificacion de grafos de hechos (fact-graph verification), objetivo declarado del adaptador.
- Soporte de tool calling / function calling (heredado del base Qwen2.5-1.5B-Instruct).
- Soporte de agentes y razonamiento multi-paso (heredado del base).
- Capacidades multilingues limitadas al ingles segun la model card, aunque el base Qwen2.5 soporta varios idiomas.
- No se documentan capacidades de vision, audio ni modo "thinking" en la informacion proporcionada.

## Casos de uso

- Verificacion de hechos en pipelines de generacion aumentada por recuperacion (RAG): el adaptador puede emplearse para comprobar la coherencia de afirmaciones extraidas de documentos frente a un grafo de hechos, aprovechando su entrenamiento especifico en fact-graph verification.
- Prototipado de investigacion en alineacion: util como punto de partida para experimentar con optimizacion Muon y adaptadores LoRA sobre modelos pequenos, dado que el codigo y la configuracion estan publicados.
- Evaluacion comparativa de tecnicas de alineacion: sirve como baseline experimental en estudios que comparen Muon frente a optimizadores clasicos (AdamW, SGD) en tareas de razonamiento estructurado.
- Asistente conversacional ligero en ingles: el base Qwen2.5-1.5B-Instruct permite desplegar un chatbot de bajo coste en GPU de consumo, con el adaptador aportando un sesgo hacia la verificacion de hechos.
- Generacion de codigo y llamadas a herramientas en entornos de desarrollo: el soporte de tool calling del base permite integrar el modelo en flujos de automatizacion y agentes sencillos.
- Educacion y formacion: como ejemplo didactico de como se construye y carga un adaptador PEFT sobre un modelo Qwen2.5, con codigo de uso incluido en la model card.
- Clasificacion y extraccion de relaciones en grafos de conocimiento: el enfoque de fact-graph verification puede aplicarse a tareas de extraccion de entidades y relaciones en dominios acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el estado de evaluacion es "Experimental / Unbenchmarked" y que la puntuacion formal en conjuntos de evaluacion reproducibles esta pendiente de publicacion. La unica metrica reportada es una tabla de "Evaluation Metrics" con `status: PASS` y `suite: Hoosha AI NeuralOps Quality Gate`, que no constituye un benchmark de rendimiento del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-1.5B-Instruct en bfloat16 requiere aproximadamente 3-4 GB de VRAM; el adaptador LoRA anade una sobrecarga minima (decenas de MB). En cuantizacion de 4 bits, el base puede ocupar alrededor de 1-1.5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 (RTX 3060, RTX 4060, RTX 4090); para despliegue en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB, e incluso en GPUs integradas con suficiente memoria compartida mediante cuantizacion.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); el base Qwen2.5-1.5B-Instruct es compatible con vLLM, llama.cpp, Ollama y TGI, aunque el adaptador LoRA requiere fusionarse o cargarse via PEFT en transformers/vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/aegis-qwen-1.5b-fact-graph-muon | 1.5B (base) + LoRA | No disponible | Unbenchmarked | MIT | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun documentacion oficial de Qwen2.5) | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| Hooshaai/RL_AEGIS (espacio asociado) | No disponible | No disponible | No disponible | No disponible | Hugging Face Spaces |

La comparativa principal es frente al modelo base Qwen2.5-1.5B-Instruct, del que hereda arquitectura y capacidades. El adaptador no publica benchmarks propios, por lo que no es posible comparar su rendimiento frente al base ni frente a otros adaptadores de alineacion. No se identifican otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de evaluacion experimental: el autor declara "Experimental / Unbenchmarked"; no hay puntuaciones reproducibles en benchmarks publicos, lo que impide garantizar su rendimiento en produccion.
- Riesgo de alucinacion: como todo modelo de 1.5B, puede generar afirmaciones incorrectas; el adaptador esta orientado a verificacion de hechos, pero no se ha validado su eficacia real.
- Sesgos conocidos: no se documentan sesgos especificos, pero el modelo base Qwen2.5-1.5B-Instruct puede presentar sesgos de genero, raza o idioma; el adaptador no los corrige necesariamente.
- Limitaciones de idioma: la model card indica solo ingles; el base Qwen2.5 soporta mas idiomas, pero el adaptador puede degradar el rendimiento multilingue.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia (Apache 2.0) que debe respetarse.
- Caveat para produccion: el adaptador requiere cargar el base por separado y no se ha fusionado; el repositorio ocupa 0.0 GB, lo que sugiere que solo contiene los pesos del adaptador. No hay garantia de soporte ni mantenimiento.
- Divulgacion de uso de IA: la model card incluye una declaracion AIP-2 (TM-AIP v1.1) sobre el uso de herramientas de IA en la redaccion de la model card, no sobre el entrenamiento del modelo.
- No se documentan datos de entrenamiento (tokens, composicion, RLHF/DPO), lo que limita la reproducibilidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Hooshaai/aegis-qwen-1.5b-fact-graph-muon
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluacion: https://huggingface.co/datasets/Hooshaai/aegis-gsm8k-bench
- Espacio de arquitectura y evaluacion: https://huggingface.co/spaces/Hooshaai/RL_AEGIS
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Politica de uso de IA (AIP-2): https://tahamajlesi.me/ai-policy/
