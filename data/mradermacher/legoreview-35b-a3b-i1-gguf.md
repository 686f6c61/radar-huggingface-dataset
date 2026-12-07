# mradermacher/LegoReview-35B-A3B-i1-GGUF

## Resumen

LegoReview-35B-A3B-i1-GGUF es la distribucion en formato GGUF del modelo LegoReview-35B-A3B, un modelo especializado en revision de codigo (code review) y tareas agenticas de ingenieria de software, desarrollado por Lego-X. El modelo base es un fine-tuning supervisado (SFT) sobre la arquitectura Qwen3.5 MoE, orientado a flujos de trabajo tipo "swe-sweep" y razonamiento multi-paso sobre repositorios. Esta version concreta ha sido cuantizada por mradermacher usando tecnicas de imatrix (importance matrix) para preservar la calidad en tamanos reducidos.

El modelo cuenta con 34.660.610.688 parametros totales (aproximadamente 34,7 mil millones) y sigue una arquitectura Mixture of Experts (MoE) heredada de Qwen3.5. Esta disenado especificamente para el dominio de revision automatica de codigo, lo que lo diferencia de los modelos generalistas: en lugar de cubrir todas las tareas, concentra su entrenamiento en detectar problemas en pull requests, sugerir correcciones y ejecutar razonamientos agenticos sobre bases de codigo.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo especializado de revision de codigo en hardware de consumo o servidores modestos, gracias a la amplia gama de cuantizaciones disponibles (desde IQ1_S de 7,6 GB hasta Q6_K de 28,6 GB). La licencia Apache 2.0 facilita su uso comercial, y su compatibilidad con endpoints y herramientas de inferencia local lo hace atractivo para equipos que quieren automatizar revisiones sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3.5 (qwen3_5_moe) |
| Parametros totales | 34.660.610.688 (34,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base LegoReview-35B-A3B emplea una arquitectura Mixture of Experts (MoE) derivada de la familia Qwen3.5, con 34,7 mil millones de parametros totales. La naturaleza MoE implica que solo una fraccion de los parametros se activa por token, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano; sin embargo, el numero exacto de parametros activos no se especifica en la informacion disponible. El tag `qwen3_5_moe` confirma la base arquitectonica.

El entrenamiento se realizo mediante fine-tuning supervisado (SFT) sobre el dataset Lego-X/LegoReview-Traj, un conjunto de trayectorias orientadas a revision de codigo y tareas agenticas. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. La model card menciona el identificador arXiv:2612.00862, que probablemente corresponde al paper asociado, aunque su contenido no se ha facilitado. Los tags `code-review`, `swe-sweep` y `agentic` indican que el entrenamiento se centro en flujos de trabajo de ingenieria de software con multiples pasos de razonamiento.

## Capacidades

- Revision de codigo automatizada: deteccion de problemas, sugerencias de mejora y analisis de cambios en pull requests.
- Razonamiento agentico multi-paso: capacidad de encadenar acciones sobre repositorios y ejecutar tareas tipo "swe-sweep".
- Generacion y comprension de codigo en el contexto de revisiones tecnicas.
- Fine-tuning supervisado especializado en trayectorias de revision (dataset LegoReview-Traj).
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de vision: la model card indica explicitamente "This is a vision model", con ficheros mmproj (si existen) en el repositorio estatico.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Revision automatica de pull requests en CI/CD: el modelo puede analizar diffs y generar comentarios tecnicos sobre cambios de codigo, integrandose como paso previo a la revision humana para reducir carga del equipo.
- Deteccion de bugs y code smells en repositorios: gracias a su entrenamiento en trayectorias de revision, puede recorrer ficheros y senalar patrones problematicos de forma contextualizada.
- Asistente de desarrollo en IDE: desplegado localmente en formato GGUF (por ejemplo con llama.cpp u Ollama), ofrece sugerencias de revision sin enviar codigo propietario a servicios externos.
- Automatizacion de tareas agenticas de mantenimiento: el enfoque "swe-sweep" permite encadenar pasos como localizar el problema, proponer un parche y verificar la coherencia del cambio.
- Auditoria de calidad en pipelines de integracion: el modelo puede actuar como gate automatizado que evalua la calidad de un commit antes de fusionarlo, con un umbral configurable.
- Analisis de documentacion tecnica y comentarios de codigo: su capacidad conversacional permite generar explicaciones y resumenes de cambios para equipos distribuidos.
- Despliegue en hardware modesto: las cuantizaciones IQ2/IQ3 (entre 9,6 y 15,5 GB) permiten ejecutar el modelo en GPUs de consumo con 12-16 GB de VRAM, habilitando revision de codigo on-premise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamanos de fichero GGUF): IQ1_S ~7,6 GB; IQ2_XXS ~9,6 GB; IQ2_M ~11,8 GB; IQ3_XXS ~13,7 GB; IQ3_S ~15,4 GB; IQ4_XS ~18,8 GB; Q4_K_M ~21,3 GB; Q5_K_M ~24,8 GB; Q6_K ~28,6 GB. Anadir margen para KV cache y contexto.
- GPUs recomendadas: para cuantizaciones IQ2/IQ3, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q4_K_M y superiores se recomienda A100 40 GB, H100 o RTX 6000 Ada.
- Cabe en GPU de consumo: si, en modelos con 16-24 GB de VRAM usando cuantizaciones IQ2/IQ3/IQ4. Las cuantizaciones Q5/Q6 requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (sujeto a soporte de la arquitectura Qwen3.5 MoE).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| LegoReview-35B-A3B (este) | 34,7 B (MoE) | no disponible | Revision de codigo / agentico | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-Coder-32B | 32,5 B (denso) | 128K (tipico en la familia) | Codigo generalista | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-V2-Lite | 16 B (MoE) | 128K | Codigo generalista | DeepSeek License | safetensors, GGUF |
| Codestral-22B | 22 B (denso) | 32K | Codigo y FIM | MNPL (no comercial) | safetensors, GGUF |

Nota: los datos de contexto y rendimiento de los modelos comparados no se han verificado en la informacion proporcionada y se ofrecen como referencia general de categoria; no se dispone de comparaciones benchmark directas con LegoReview.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`language: en`); su rendimiento en castellano u otros idiomas no esta garantizado.
- Especializacion estrecha: al estar afinado para revision de codigo, puede rendir peor en tareas generales de conversacion o conocimiento enciclopedico que un modelo generalista del mismo tamano.
- Riesgo de alucinacion: como todo LLM, puede inventar APIs, funciones o lineas de codigo inexistentes; las sugerencias de revision deben validarse.
- Parametros activos desconocidos: al ser MoE sin dato de parametros activos publicado, el coste real por token es incierto.
- Longitud de contexto no documentada: no se puede garantizar el manejo de repositorios grandes en una sola pasada.
- Cuantizaciones muy agresivas (IQ1, IQ2) degradan la calidad; la propia model card advierte "for the desperate" en IQ1_S.
- Capacidad de vision declarada pero sin mmproj confirmado en este repositorio: verificar el repositorio estatico antes de asumir soporte multimodal.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen3.5) por si imponen restricciones adicionales.

## Enlaces

- Repositorio Hugging Face (esta version): https://huggingface.co/mradermacher/LegoReview-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/LegoReview-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Lego-X/LegoReview-Traj
- Pagina de descargas del autor: https://hf.tst.eu/model#LegoReview-35B-A3B-i1-GGUF
- Paper de referencia (identificador): arXiv:2612.00862
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
