# Mspareek/Ambedkar-v1-Q4_K_M-GGUF

## Resumen

Ambedkar-v1-Q4_K_M-GGUF es una cuantizacion en formato GGUF del modelo bhimaailabs/Ambedkar-v1, un ajuste fino (SFT) orientado al dominio legal indio sobre una base Qwen/Qwen3.5-2B. El autor de esta conversion es Mspareek, que ha utilizado el espacio GGUF-my-repo de ggml.ai junto con llama.cpp para generar el fichero cuantizado Q4_K_M. El modelo original lo desarrolla bhimaailabs y esta pensado para tareas de derecho indio, con especial enfasis en escenarios de retrieval-augmented generation (RAG) sobre normativa y situaciones juridicas.

El modelo cuenta con aproximadamente 1.942 millones de parametros (cerca de 2B), lo que lo situa en la gama de modelos pequenos desplegables en hardware de consumo. Esta entrenado sobre el dataset bhimaailabs/indian-legal-situations y declara soporte para ingles (en) e hindi (hi). Su licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

La relevancia de esta ficha radica en que ofrece una version cuantizada lista para ejecutarse con llama.cpp en entornos con recursos limitados, algo especialmente util para prototipos de asistentes legales o pipelines RAG en el dominio juridico indio. La informacion publica disponible es escasa: la model card del repositorio GGUF remite a la model card original y no detalla hiperparametros, composicion del dataset ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.942.653.248 (aprox. 1,94B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta version); otras cuantizaciones no disponibles |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 1,3 GB); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base bhimaailabs/Ambedkar-v1 se construye sobre Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 2B parametros. Segun las etiquetas de la model card, el ajuste se realizo mediante SFT (supervised fine-tuning) con las librerias Unsloth y TRL, y el resultado se fusiono (merged) para producir los pesos finales. El dataset de entrenamiento declarado es bhimaailabs/indian-legal-situations, orientado a situaciones juridicas indias.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, la presencia de fases de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La version aqui descrita es unicamente una conversion a GGUF Q4_K_M realizada con llama.cpp mediante el espacio GGUF-my-repo, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles e hindi.
- Respuesta a consultas sobre derecho indio y situaciones juridicas, segun el dataset de ajuste.
- Orientado a escenarios de RAG (retrieval-augmented generation) sobre documentacion legal.
- Soporte de conversaciones multi-turno (etiqueta conversational en el repo).
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente legal de primera linea para ciudadanos: el modelo puede responder preguntas frecuentes sobre procedimientos y derechos en India, en ingles o hindi, apoyandose en un pipeline RAG que recupere la normativa vigente.
- Prototipado de chatbots juridicos en hardware de consumo: al estar cuantizado en Q4_K_M y ocupar aproximadamente 1,3 GB, permite desplegar un asistente legal local en portatiles sin GPU dedicada.
- Generacion de borradores de documentos legales sencillos: el ajuste sobre situaciones juridicas indias permite redactar plantillas y resumenes que luego revisa un profesional.
- Sistema de preguntas y respuestas sobre corpus normativo: integrado con un motor de recuperacion (por ejemplo, busqueda vectorial sobre leyes indias), el modelo sintetiza respuestas citando el contexto recuperado.
- Educacion juridica y divulgacion: explicar conceptos legales basicos a estudiantes o al publico general en un lenguaje accesible, en ingles e hindi.
- Soporte multilingue en atencion al cliente de despachos: gestionar consultas iniciales en hindi e ingles antes de derivar a un abogado humano.
- Evaluacion comparativa de modelos pequenos en dominio legal: servir como baseline cuantizado para experimentos de RAG juridico en entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para los pesos Q4_K_M, mas overhead de contexto KV; en la practica, entre 2 y 4 GB de VRAM o RAM segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en modelos con 4 GB o mas de VRAM; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (si se importa el GGUF), y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ambedkar-v1-Q4_K_M-GGUF (este) | aprox. 1,94B | no disponible | apache-2.0 | GGUF Q4_K_M | Ajuste legal indio sobre Qwen3.5-2B |
| Qwen/Qwen3.5-2B (base) | aprox. 2B | no disponible | no disponible en la informacion | safetensors | Modelo generalista sin ajuste legal |
| bhimaailabs/Ambedkar-v1 (original) | aprox. 1,94B | no disponible | apache-2.0 | safetensors | Version sin cuantizar del mismo modelo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o exactitud juridica; el modelo no debe usarse como sustituto de asesoramiento legal profesional.
- Riesgo de alucinacion: al ser un modelo de 2B ajustado con SFT, puede generar referencias normativas o citas legales incorrectas, especialmente fuera del contexto recuperado en un pipeline RAG.
- Limitaciones de idioma: solo se declaran ingles e hindi; el rendimiento en otros idiomas, incluido el castellano, no esta garantizado.
- Longitud de contexto no documentada: conviene verificar experimentalmente el limite real antes de disenar pipelines con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los datos de entrenamiento originales.
- La conversion GGUF la realiza un tercero (Mspareek); no hay garantia de que reproduzca exactamente el comportamiento del modelo original en safetensors.
- El repositorio no registra descargas ni likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mspareek/Ambedkar-v1-Q4_K_M-GGUF
- Modelo original: https://huggingface.co/bhimaailabs/Ambedkar-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/bhimaailabs/indian-legal-situations
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
