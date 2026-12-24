# mysimpus/llama-3.2-3b-legal-id-grpo

## Resumen

`mysimpus/llama-3.2-3b-legal-id-grpo` es un ajuste fino del modelo Llama 3.2 de 3.000 millones de parametros orientado al ambito legal en indonesio, desarrollado por el usuario `mysimpus` y publicado bajo licencia Apache 2.0. Se trata de la segunda etapa de un pipeline de alineamiento: parte del checkpoint `mysimpus/llama-3.2-3b-legal-id-sft` (ajustado por instrucciones) y aplica GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, para refinar las respuestas.

El problema que aborda es la adaptacion de un modelo generalista pequeno a terminologia y razonamiento juridico en un idioma de bajos recursos como el indonesio, donde los modelos base suelen rendir peor que en ingles. Al ser un modelo de 3B, es desplegable en GPU de consumo, lo que resulta relevante para despachos, ONG y equipos que necesitan inferencia legal local sin depender de APIs externas.

El modelo es muy reciente (publicado el 24 de diciembre de 2026) y no presenta descargas ni documentacion tecnica detallada mas alla de la plantilla generica de Unsloth. La informacion disponible sobre datos de entrenamiento, benchmarks y recetas de cuantizacion es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se asume 8.192 segun Llama 3.2 3B, sin confirmar) |
| Tipos de cuantizacion | no disponible (el repo es de 0,0 GB, sin pesos alojados) |
| Idiomas soportados | `en` declarado en la model card (el objetivo declarado por el nombre es indonesio, pero no aparece en el campo `language`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3.2, con el mismo esquema de atencion por cabezas agrupadas (GQA) del checkpoint base. El proceso de entrenamiento consta de dos fases segun la cadena de model cards: primero un ajuste supervisado de instrucciones (`llama-3.2-3b-legal-id-sft`) y despues una etapa de aprendizaje por refuerzo con GRPO aplicada sobre el anterior.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun declara el autor, lo que explica la ausencia de hiperparametros detallados. No se especifican el numero de tokens de entrenamiento, la composicion del corpus legal, la existencia de fases de RLHF/DPO adicionales ni la funcion de recompensa empleada en GRPO. Tampoco se documenta si hubo mezcla de datos en ingles o solo datos legales en indonesio.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Orientacion declarada al dominio legal en indonesio, aunque este idioma no figura en el campo `language` de la model card.
- Capacidad multilingue: solo `en` esta declarado oficialmente; no hay evidencia publicada de calidad en indonesia.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: el uso de GRPO sugiere entrenamiento hacia respuestas mejor alineadas, pero no hay evaluaciones publicadas.
- Modo "thinking" explicito: no disponible.
- Vision o audio: no disponible (es un modelo solo de texto).

## Casos de uso

- Asistencia legal en indonesio: el modelo puede generar borradores de respuestas a consultas sobre legislacion local, formateo de clausulas o explicaciones de terminos juridicos, aprovechando el ajuste dual SFT+GRPO.
- Analisis de contratos y clausulas: extraccion y resumen de obligaciones, fechas y penalizaciones de documentos en indonesio y ingles, con verificacion humana obligatoria por el riesgo de alucinacion.
- Despliegue local en entornos con confidencialidad legal: al ser 3B y Apache 2.0, puede ejecutarse on-premise en GPU de consumo sin enviar datos de clientes a APIs externas.
- Clasificacion y triaje de consultas juridicas: categorizacion de tickets o correos por area de derecho (laboral, civil, mercantil) antes de su derivacion a especialistas.
- Generacion de primeros borradores de respuestas a FAQ legales: para despachos o portales de atencion ciudadana, reduciendo el tiempo de redaccion inicial.
- Traduccion juridica asistida entre indonesio e ingles: el modelo, al haber sido entrenado sobre la base Llama 3.2 (multilingue en origen) y con datos legales indonesios, puede servir de apoyo en tareas bilingues, aunque la calidad no esta validada.
- Prototipos de investigacion en RLHF/GRPO: al publicar ambas etapas (`-sft` y `-grpo`), es un caso de estudio util para reproducir pipelines de aprendizaje por refuerzo en dominios de nicho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en precision completa (bf16/fp16): aproximadamente 6-7 GB de VRAM para pesos, mas overhead de cache KV (~8.192 tokens de contexto) que puede anadir 1-2 GB en cargas altas.
- Cuantizacion 8 bits (GPTQ/AWQ/INT8): alrededor de 3,5-4 GB de VRAM; cuantizacion 4 bits (GGUF Q4_K_M): ~2-2,5 GB. No obstante, el repo no contiene archivos GGUF ni cuantizaciones publicadas (tamano 0,0 GB).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para fp16 con contexto largo; RTX 3060 (12 GB) o RTX 4070 es suficiente con cuantizacion 8 o 4 bits; A100/H100 no son necesarias pero aceleran el throughput en despliegues concurrentes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas con cuantizacion, y en tarjetas con 12 GB o mas en precision completa.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI (el repo incluye el tag `text-generation-inference`). Para Ollama/llama.cpp habria que convertir los safetensors a GGUF manualmente, dado que no hay cuantizaciones listas.
- Latencia y throughput: no disponibles oficialmente; en RTX 4090 con bf16 y vLLM se pueden esperar valores orientativos de ~100-150 tokens/s en un solo flujo, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mysimpus/llama-3.2-3b-legal-id-grpo` | 3B | no confirmado | no disponible | Apache 2.0 | Repo sin archivos (0,0 GB) |
| Llama 3.2 3B Instruct (Meta) | 3B | 128K tokens | Si, benchmarks oficiales publicados | Llama 3.2 Community License | Repos oficiales con pesos |
| Llama 3.2 3B base/Instruct fine-tunes legales en ingles (comunidad) | 3-3,8B | 8K-128K | Variable, raramente publicado | Suelen heredar la licencia de Meta | Generalmente con pesos |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Si, benchmarks oficiales | Apache 2.0 | Repos con pesos |

No hay modelos directamente comparables por dominio (legal indonesio + GRPO + 3B) con datos publicados. La comparativa con modelos genericos de 3B solo es valida en terminos de tamano y licencia.

## Limitaciones y advertencias

- Ausencia de pesos verificables: el repositorio figura con un tamano de 0,0 GB, lo que sugiere que los archivos de safetensors no estan alojados o la subida fue incompleta; el modelo podria no ser descargable.
- Documentacion practicamente nula: la model card es la plantilla automatica de Unsloth, sin datos de entrenamiento, hiperparametros, corpus ni evaluacion.
- Discrepancia idiomatica: el nombre indica indonesio ("legal-id"), pero el campo `language` declara solo `en`; no hay evidencia de validacion en indonesio.
- Riesgo alto de alucinacion en dominio legal: sin guias jurisprudenciales verificadas ni evaluaciones, el modelo puede citar normativa o articulos inexistentes.
- Sesgos desconocidos: no se han realizado evaluaciones de sesgo, pues no hay datos del corpus de entrenamiento.
- Uso comercial permitido por la licencia Apache 2.0 (a nivel del finetune), pero conviene revisar la herencia de Llama 3.2, cuya licencia comunitaria impone condiciones adicionales al modelo base, incluyendo clausulas de atribucion y politica de uso aceptable.
- GRPO sin funcion de recompensa documentada: no se puede auditar que criterio de calidad se premio, lo que dificulta prever comportamientos en produccion.
- Recomendacion de uso responsable: cualquier salida en contexto legal debe pasar por revision de un profesional; el modelo no sustituye asesoramiento juridico.
- No apto para contextos superiores a la ventana real del checkpoint base sin validacion empirica.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/mysimpus/llama-3.2-3b-legal-id-grpo
- Modelo base SFT: https://huggingface.co/mysimpus/llama-3.2-3b-legal-id-sft
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Modelo base original Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
