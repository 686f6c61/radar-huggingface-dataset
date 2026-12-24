# hassan2aamir/qwen2.5-0.5b-urdu-en-chat

## Resumen

Qwen2.5-0.5B Urdu-English chat es un modelo de generacion de texto bilingue urdu-ingles obtenido a partir de Qwen/Qwen2.5-0.5B mediante un pipeline en dos fases: continual pre-training (CPT) sobre texto urdu depurado con un 30% de buffer de replay en ingles usando LoRA con r=64, seguido de supervised fine-tuning (SFT) sobre instrucciones bilingues con plantilla ChatML y LoRA con r=32. El autor es hassan2aamir y el trabajo se enmarca en un proyecto de la asignatura CS-417 Large Language Models (NUST SEECS).

Resuelve un problema concreto: adaptar un modelo base pequeno (familia Qwen2.5 de 0.5B parametros) al urdu manteniendo competencia en ingles, algo relevante porque la mayoria de los modelos pequenos tienen cobertura muy limitada de urdu. El repositorio ocupa 1.0 GB y publica pesos en safetensors con licencia Apache 2.0, lo que facilita su uso experimental y su despliegue en entornos con pocos recursos.

Es relevante ahora porque el modelo es compatible con text-generation-inference y endpoints, se integra en transformers con el flujo estandar de AutoTokenizer/AutoModelForCausalLM, y permite evaluar rapidamente modelos conversacionales bilingues de bajo coste computacional frente a alternativas mucho mas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de la familia Qwen2 (qwen2); adaptacion mediante LoRA y fusion de pesos |
| Parametros totales | no disponible (la model card no desglosa el recuento; el recuento de la plataforma figura sin verificar) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | ur, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer causal decoder-only de la familia Qwen2. Sobre ese base se aplico continual pre-training con LoRA (r=64) sobre texto urdu depurado, incorporando un 30% de buffer de replay en ingles para mitigar el olvido catastrofico de la capacidad en ingles. Posteriormente se realizo SFT con LoRA (r=32) sobre instrucciones bilingues urdu/ingles usando la plantilla ChatML. Los adaptadores resultantes se fusionaron en un modelo final ("merged"), de modo que los pesos publicados se cargan como un modelo Qwen2 estandar.

No se documentan en la model card el numero de tokens empleados, la composicion detallada de los datasets, el uso de RLHF/DPO ni tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco se indica la duracion de contexto de entrenamiento, dato especialmente sensible en un base de 0.5B de la familia Qwen2.5.

## Capacidades

- Generacion de texto conversacional bilingue urdu-ingles mediante plantilla ChatML (mensajes con roles user/assistant).
- Instrucciones y respuesta conversacional en urdu, el objetivo principal de la adaptacion.
- Mantenimiento de la capacidad en ingles gracias al buffer de replay del 30%.
- Razonamiento basico y generacion de codigo heredados del base Qwen2.5-0.5B, aunque no se evalúan especificamente tras el SFT.
- Soporte de chat multi-turno usando apply_chat_template.
- Integracion estandar con transformers; la model card incluye un ejemplo ejecutable de generacion.
- Compatible con text-generation-inference y endpoints (segun los tags).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Prototipos de asistentes conversacionales en urdu: el modelo responde a mensajes con el rol user y la plantilla ChatML, lo que permite montar un chatbot bilingue basico con transformers en una GPU de consumo.
- Aplicaciones educativas de bajo coste: al caber en un base de 0.5B, se puede desplegar en entornos con recursos limitados para dialogos guiados en urdu e ingles en aulas o entornos de investigacion.
- Investigacion sobre adaptacion linguistica: sirve como caso reproducible de CPT+SFT con LoRA y replay buffer para comparar estrategias de reduccion del olvido catastrofico en modelos pequenos.
- Prototipado de clasificadores o resumenes bilingues: la generacion en urdu permite construir prompts de extraccion y resumen sobre documentos urdu traducidos o paralelos.
- Entorno de desarrollo local para pruebas rapidas de prompts: el modelo puede cargarse en memoria consumer sin infraestructura compleja, facilitando iteracion sobre diseno de prompts.
- Traduccion asistida conversacional urdu-ingles a nivel de frase: util como componente de utilidades CLI o notebooks, siempre que se validen los resultados, ya que el modelo es pequeno y no se han publicado metricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al estar publicado en safetensors con licencia Apache 2.0 y con repositorio de 1.0 GB, el modelo cabe holgadamente en GPUs consumer en punto flotante bajo o cuantizado a 8 o 4 bits mediante herramientas externas (no documentadas en la model card).
- GPUs recomendadas: cualquier GPU con al menos unos pocos GB de VRAM resulta suficiente para un base de 0.5B; Sirven RTX 3050/3060/4060 y superiores, asi como A10G, A100 o H100 para despliegue con TGI. No hay recomendaciones oficiales del autor.
- Compatibilidad con GPU consumer: si, en principio cualquier GPU consumer con unos pocos GB de VRAM es suficiente; no hay datos oficiales de consumo.
- Opciones de despliegue: transformers (flujo AutoTokenizer/AutoModelForCausalLM con apply_chat_template), text-generation-inference (tags de la model card) y endpoints compatibles. No se documenta soporte para llama.cpp, Ollama o cuantizaciones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hassan2aamir/qwen2.5-0.5b-urdu-en-chat | no disponible (base 0.5B) | no disponible | ur, en | Apache 2.0 | HF, transformers, TGI |
| Qwen/Qwen2.5-0.5B (modelo base) | 0.5B (referencia del base) | no disponible aqui | multilingue amplio (segun base) | Apache 2.0 | HF, transformers, TGI |
| Modelos pequenos multilingues comparables (p. ej. base con adaptacion linguistica) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa de calidad no esta disponible porque el autor no publica benchmarks ni evaluaciones frente al base ni frente a alternativas.

## Limitaciones y advertencias

- Modelo pequeno (base 0.5B): la calidad y la coherencia factual seran inferiores a las de modelos de 7B o mayores.
- Riesgo de alucinacion notable: especialmente en hechos sobre Pakistan, historia o datos actuales en urdu, no presentes en el entrenamiento o con escasa cobertura.
- El olvido catastrofico solo se mitiga parcialmente mediante el 30% de buffer en ingles; el rendimiento en ingles tras el SFT puede degradarse respecto al base Qwen2.5-0.5B.
- No hay evaluaciones publicadas de calidad en urdu, lo que impide garantizar el nivel esperado en produccion.
- El modelo se obtuvo en un contexto de proyecto universitario: carece de documentacion de cards de estilo riguroso y de datasets publicados.
- Compatibilidad de la plantilla ChatML importante: si no se usa apply_chat_template con el formato correcto, los resultados pueden deteriorarse.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar condiciones de la licencia del base Qwen2.5-0.5B; ambos son Apache 2.0 en el repo.
- No se documentan restricciones de seguridad, filtros de contenido ni alineacion especifica en el SFT; revisar en despliegue publico.

## Enlaces

- Hugging Face: https://huggingface.co/hassan2aamir/qwen2.5-0.5b-urdu-en-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- No hay otros enlaces (papers, repos, demos) referenciados en la informacion disponible.
