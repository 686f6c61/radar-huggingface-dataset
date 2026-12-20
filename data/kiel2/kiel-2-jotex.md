# kiel2/Kiel-2-Jotex

## Resumen
Kiel-2-Jotex es un ajuste fino del modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario kiel2 en Hugging Face bajo el identificador `kiel2/Kiel-2-Jotex`. Se trata de un modelo de generacion de texto conversacional de 1,5 mil millones de parametros, orientado a la marca "Kiel" y con la etiqueta adicional "jotex", lo que sugiere un uso especializado o de marca blanca dentro del ecosistema Kiel.

El modelo se distribuye tanto en formato safetensors (compatible con transformers y text-generation-inference) como en formato GGUF cuantizado (Q8_0 y Q4_K_M), lo que facilita su despliegue en entornos de inferencia local mediante llama.cpp u Ollama. Su relevancia practica radica en que ofrece una alternativa ligera, con licencia Apache 2.0 y compatible con los endpoints de Hugging Face, que puede ejecutarse en hardware de consumo.

Al estar construido sobre Qwen2.5-1.5B-Instruct, hereda la arquitectura transformer decoder-only de Qwen2.5 y su capacidad conversacional, aunque la model card no documenta el proceso de ajuste fino ni los datos utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1,5 mil millones (segun el modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32 768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M; safetensors en precision completa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
Kiel-2-Jotex es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-1.5B-Instruct. La model card indica explicitamente que el modelo fue ajustado y convertido a formato GGUF utilizando Unsloth, una libreria de entrenamiento optimizada que acelera el fine-tuning de modelos LLM. No se proporcionan detalles sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO o SFT.

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion por ventana deslizante y RoPE, disenado para generacion de texto conversacional. No se documentan innovaciones tecnicas adicionales introducidas por el ajuste fino. El proceso de conversion a GGUF mediante Unsloth sugiere que el modelo fue entrenado con tecnicas de cuantizacion-aware o al menos exportado siguiendo el flujo estandar de Unsloth para modelos Qwen2.

## Capacidades
- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas especificamente para este ajuste).
- Soporte de tool calling y function calling: no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct lo soporta, pero no se confirma para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el modelo base soporta multiples idiomas, pero no se documenta para este ajuste).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso
- Asistentes conversacionales ligeros en local: el modelo puede ejecutarse en un portatil o mini-PC con llama.cpp u Ollama gracias a su tamano de 1,5B y sus versiones GGUF Q4_K_M y Q8_0, gestionando conversaciones multi-turno con un consumo de memoria reducido.
- Prototipado rapido de aplicaciones de chat: al ser compatible con text-generation-inference y endpoints de Hugging Face, permite desplegar un endpoint conversacional en minutos para validar flujos de producto antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: adecuado para aplicaciones embebidas o edge donde no hay GPU dedicada, usando la cuantizacion Q4_K_M para minimizar el uso de RAM.
- Filtrado y clasificacion de texto: el modelo puede utilizarse para tareas de etiquetado o resumen de documentos cortos en pipelines de procesamiento de lenguaje natural, aprovechando su ventana de contexto (sujeta a confirmacion).
- Base para ajustes finos adicionales: al estar bajo licencia Apache 2.0 y en formato safetensors, sirve como punto de partida para fine-tuning especifico de dominio con Unsloth o transformers.
- Educacion y experimentacion: util para investigadores que necesitan un modelo pequeno y reproducible para estudiar tecnicas de cuantizacion, despliegue con Ollama o comparativas de rendimiento en hardware de consumo.
- Integracion en asistentes de marca: dado el etiquetado "kiel-branded" y "jotex", puede emplearse como modelo de marca blanca en productos o demos internas del ecosistema Kiel.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantizacion Q4_K_M y 2-2,5 GB en Q8_0; en precision completa (safetensors) alrededor de 3-4 GB incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); en datacenter, A100, H100 o L4 son sobredimensionadas para este modelo, pero compatibles.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf kiel2/Jotex --jinja`), Ollama (incluye Modelfile), transformers, text-generation-inference (TGI) y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kiel-2-Jotex | 1,5B | no disponible | Apache 2.0 | safetensors, GGUF | Ajuste fino de Qwen2.5-1.5B-Instruct |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32 768 tokens (segun documentacion del modelo base) | Apache 2.0 | safetensors, GGUF | Modelo base original, ampliamente documentado |
| Llama-3.2-1B-Instruct | 1,2B | 128 000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa de Meta con contexto mucho mayor |
| Gemma-2-2B-it | 2,6B | 8 192 tokens | Gemma Terms of Use | safetensors, GGUF | Alternativa de Google con tamano ligeramente superior |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al heredar el comportamiento de Qwen2.5-1.5B-Instruct, es probable que presente sesgos similares a los del modelo base, pero no se documentan.
- Riesgo de alucinacion: presente, como en cualquier LLM de 1,5B; su tamano reducido limita la fiabilidad en tareas de razonamiento complejo o conocimiento factual.
- Limitaciones de contexto o idioma: la model card no especifica la longitud de contexto efectiva ni los idiomas soportados tras el ajuste fino; se recomienda validar antes de usar en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se incluya el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: la model card es muy escasa en documentacion tecnica (no hay datos de entrenamiento, benchmarks ni evaluaciones); el modelo tiene solo 1 like y 626 descargas en el momento de la consulta, lo que sugiere poca validacion comunitaria. La model card menciona un ejemplo de uso con `llama-mtmd-cli` para modelos multimodales, pero no se confirma que este modelo tenga capacidades multimodales. Se recomienda evaluar exhaustivamente antes de desplegarlo en entornos criticos.

## Enlaces
- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Jotex
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
