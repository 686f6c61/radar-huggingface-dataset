# ebowwa/slop-llm-finetunes-2024

## Resumen

Slop LLM Fine-Tunes — 2024 Archive es un repositorio de archivo publicado por el usuario ebowwa en Hugging Face. No se trata de un modelo entrenado de forma original, sino de una copia agregada de 44 repositorios de fine-tune que el mismo autor habia publicado entre el 16 de mayo y el 5 de junio de 2024 y que posteriormente elimino. Cada repositorio original se copio archivo por archivo en una subcarpeta con el nombre exacto del repo de origen, preservando nombres y tamanos.

El contenido son adaptaciones de bajo rango (LoRA/QLoRA, a juzgar por el uso de bases cuantizadas en 4 bits de Unsloth) sobre modelos Llama 3 8B y Mistral 7B v0.3. Los fine-tunes cubren tematicas muy dispares: DPO "toxico", generacion de codigo para Blender, aplicaciones Next.js, perfiles de personas, sesgos humanos y variantes experimentales sin documentacion publica. El repositorio agregado ocupa 0,5 GB, aunque el autor declara un total archivado de 73,24 GB repartidos en 231 archivos; la discrepancia sugiere que el peso real de los pesos no esta materializado en este repo o que la cifra se refiere al conjunto original.

Su relevancia es fundamentalmente documental: conserva un corpus de experimentos de fine-tuning de la primera mitad de 2024 que de otro modo se habria perdido. No es un modelo para produccion ni para evaluacion de capacidades, y no dispone de model card tecnica, benchmarks ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3 8B y Mistral 7B v0.3, segun los repos de origen) |
| Parametros totales | no disponible (los modelos base son de 8B y 7B; los adaptadores no se detallan) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de los modelos base: 8k en Llama 3, 32k en Mistral v0.3, sin confirmar) |
| Tipos de cuantizacion | bnb-4bit en las bases de entrenamiento; algunos subrepos incluyen GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores), GGUF en subrepos concretos |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: agrega artefactos de fine-tuning. Segun la tabla de inventario, la mayoria de los subrepos parten de `unsloth/llama-3-8b-bnb-4bit` o `unsloth/llama-3-8b-Instruct-bnb-4bit`, y un subconjunto (los `human-biases-io`) parte de `unsloth/mistral-7b-v0.3-bnb-4bit`. El uso de bases pre-cuantizadas en 4 bits de Unsloth indica QLoRA con el stack de Unsloth, pero no se documentan hiperparametros, volumen de datos, composicion del dataset ni si hubo RLHF o DPO real (el nombre `toxic-dpo-v0.2` sugiere DPO, sin confirmacion).

Los tamanos de archivo por subrepo (aproximadamente 167 MB para los safetensors y 4,9 GB para los GGUF de Llama 3, 4,3 GB para los GGUF de Mistral) son coherentes con adaptadores LoRA empaquetados y con conversiones GGUF de los modelos fusionados. No hay innovaciones tecnicas documentadas: ni decodificacion especulativa, ni atencion lineal, ni variantes arquitectonicas.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Llama 3 8B y Mistral 7B v0.3.
- Generacion de codigo en nichos concretos: interpretes de Python para Blender (`blender_python_code_interpreterv0.01` a `v0.03`) y scaffolding de aplicaciones Next.js (`nextjs-app-v0.1`, `nextjs-14-llama-gguf`).
- Modelado de perfiles de personas y "psicologia del sonido" (`people-profilesNsound_psychologyv2`, `informational_substrate_with_people_profilesv0.1`).
- Generacion de arte ASCII con tematica Mario (`mario-ascii`).
- Experimentos de sesgos humanos (`human-biases-io-0.1` a `0.3.1`).
- Variantes etiquetadas como "toxicas" o "bad llm" (`toxic-dpo-v0.2-llama-3`, `bad_llm_dpov03`), sin documentacion de comportamiento.
- Soporte de tool calling y agentes: no disponible de forma explicita; podria heredarse parcialmente de Llama 3 Instruct, sin garantia.
- Capacidades multilingues: no disponibles como dato declarado.

## Casos de uso

- Arqueologia de fine-tunes: recuperar y auditar los experimentos de ebowwa de mayo-junio de 2024 para estudiar practicas de QLoRA con Unsloth en esa epoca.
- Reproduccion de pipelines de cuantizacion: los subrepos GGUF (`masterv0.3gguf`, `bad_llm_dpov03-gguf`, `blenderv0.03-gguf`, `nextjs-14-llama-gguf`) sirven como referencia de conversiones de adaptadores Llama 3 8B a GGUF de aproximadamente 4,9 GB.
- Generacion de scripts de Blender: el fine-tune `blender_python_code_interpreterv0.03` puede usarse como punto de partida para asistentes que escriban codigo Python para la API de Blender, siempre con validacion manual.
- Prototipado de scaffolding web: `nextjs-app-v0.1` puede alimentar demos internas de generacion de estructura de proyectos Next.js, sin uso en produccion.
- Investigacion sobre sesgos: los modelos `human-biases-io` permiten estudiar como un fine-tune sobre Mistral 7B v0.3 responde a prompts sobre sesgos cognitivos, con fines academicos.
- Estudio de seguridad y alineacion: las variantes "toxic" y "bad llm" son utiles como casos negativos en evaluaciones de filtros de contenido y clasificadores de toxicidad.
- Docencia sobre fine-tuning: el inventario y la estructura de subcarpetas constituyen un ejemplo real de organizacion de experimentos y de archivado verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del submodelo. Los adaptadores safetensors (unos 167 MB) requieren cargar la base (Llama 3 8B o Mistral 7B) en 4 bits, aproximadamente 5-6 GB de VRAM. Los GGUF de 4,9 GB (Llama 3 8B) y 4,3 GB (Mistral 7B) caben en GPUs de 8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para los GGUF en 4 bits; A100 o H100 solo si se despliegan varias instancias o se usa fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para las variantes GGUF en Q4.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI para las bases fusionadas en safetensors; el stack de Unsloth para reentrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Slop LLM Fine-Tunes — 2024 Archive | 7B-8B (bases) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Archivo agregado de 44 fine-tunes |
| meta-llama/Meta-Llama-3-8B | 8B | 8k | Llama 3 Community License | Hugging Face, ampliamente usado | Base de la mayoria de subrepos |
| mistralai/Mistral-7B-v0.3 | 7B | 32k | Apache 2.0 | Hugging Face | Base de los `human-biases-io` |
| unsloth/llama-3-8b-bnb-4bit | 8B | 8k | Apache 2.0 | Hugging Face | Base cuantizada usada en el entrenamiento |

## Limitaciones y advertencias

- No es un modelo unico: es un contenedor de 44 fine-tunes con propositos heterogeneos; no debe tratarse como un checkpoint desplegable.
- Ausencia total de model cards por submodelo: sin datos de dataset, hiperparametros, evaluacion ni limitaciones declaradas.
- Riesgo elevado de alucinacion y de comportamiento impredecible, especialmente en las variantes "toxic" y "bad llm", entrenadas presumiblemente para producir contenido danino.
- Sesgos desconocidos: no hay evaluacion; los modelos base ya presentan sesgos de genero, raza e idioma, y los fine-tunes pueden amplificarlos.
- Idiomas no declarados: no se garantiza soporte mas alla del ingles.
- La licencia Apache 2.0 del repositorio agregado no cubre necesariamente los pesos derivados de Llama 3, sujetos a la Llama 3 Community License; verificar antes de cualquier uso comercial.
- Cifras inconsistentes: el repo declara 0,5 GB de tamano frente a 73,24 GB de contenido archivado, lo que sugiere que los pesos pueden no estar completos o que la cifra corresponde al conjunto original.
- Sin mantenimiento: creado y actualizado el 4 de diciembre de 2026, 0 descargas y 0 likes; no hay issues ni soporte.
- No apto para produccion ni para decisiones automatizadas sin supervision humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ebowwa/slop-llm-finetunes-2024
- Repo de origen citado: https://huggingface.co/ebowwa/toxic-dpo-v0.2-llama-3-01-beta
- Repo de origen citado: https://huggingface.co/ebowwa/toxic-dpo-v0.2-llama-3
- Repo de origen citado: https://huggingface.co/ebowwa/simulationapiv0.1
- Repo de origen citado: https://huggingface.co/ebowwa/informational_substrate_with_people_profilesv0.1
- Repo de origen citado: https://huggingface.co/ebowwa/blender_python_code_interpreterv0.01
- Repo de origen citado: https://huggingface.co/ebowwa/informational_substrate_with_people_profilesv0.1ChatML
- Repo de origen citado: https://huggingface.co/ebowwa/people-profilesNsound_psychologyv2
- Repo de origen citado: https://huggingface.co/ebowwa/masterv0.2
- Repo de origen citado: https://huggingface.co/ebowwa/masterv0.3
- Repo de origen citado: https://huggingface.co/ebowwa/masterv0.3gguf
- Repo de origen citado: https://huggingface.co/ebowwa/bad_llm_dpov03
- Repo de origen citado: https://huggingface.co/ebowwa/bad_llm_dpov03-gguf
- Repo de origen citado: https://huggingface.co/ebowwa/blender_python_code_interpreterv0.02
- Repo de origen citado: https://huggingface.co/ebowwa/blenderv0.01-gguf
- Repo de origen citado: https://huggingface.co/ebowwa/blender_python_code_interpreterv0.03
- Repo de origen citado: https://huggingface.co/ebowwa/blenderv0.03-gguf
- Repo de origen citado: https://huggingface.co/ebowwa/mario-ascii
- Repo de origen citado: https://huggingface.co/ebowwa/nextjs-app-v0.1
- Repo de origen citado: https://huggingface.co/ebowwa/nextjs-14-llama-gguf
- Repo de origen citado: https://huggingface.co/ebowwa/human-biases-io-0.1
- Repo de origen citado: https://huggingface.co/ebowwa/human-biases-io-0.2
- Repo de origen citado: https://huggingface.co/ebowwa/human-biases-io-0.3
- Repo de origen citado: https://huggingface.co/ebowwa/human-biases-io-0.3-gguf
- Repo de origen citado: https://huggingface.co/ebowwa/human-biases-io-0.3.1
- Repo de origen citado: https://huggingface.co/ebowwa/human-biases-io-0.3.1-gguf
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-bnb-4bit
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-Instruct-bnb-4bit
- Modelo base: https://huggingface.co/unsloth/mistral-7b-v0.3-bnb-4bit
