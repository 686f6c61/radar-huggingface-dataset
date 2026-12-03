# gubbers12/Qwen2-0.5B-Instruct-GGUF

## Resumen

Qwen2-0.5B-Instruct-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen2-0.5B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. Este repositorio, publicado por el usuario gubbers12, empaqueta el modelo instructivo de 0,5 mil millones de parametros en ocho niveles de cuantizacion (q2_k, q3_k_m, q4_0, q4_k_m, q5_0, q5_k_m, q6_k y q8_0) para su ejecucion eficiente con llama.cpp.

El modelo resuelve el problema de desplegar un asistente conversacional ligero en hardware muy modesto, incluyendo CPU y GPUs de consumo con poca VRAM. Al estar basado en la arquitectura Qwen2 con atencion de consulta agrupada (GQA) y tokenizador multilingue mejorado, ofrece una relacion calidad/tamano competitiva dentro de su escala, aunque su ventana de contexto y capacidades quedan lejos de los modelos grandes de la misma familia.

La relevancia actual del repositorio radica en su utilidad como modelo de referencia para pruebas, prototipado rapido y despliegues en el borde (edge), con licencia Apache 2.0 y compatibilidad con la API de OpenAI a traves de llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con SwiGLU, atencion QKV con bias y group query attention (GQA) |
| Parametros totales | 494.032.768 (aproximadamente 0,5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q2_k, q3_k_m, q4_0, q4_k_m, q5_0, q5_k_m, q6_k, q8_0 (y fp16 como referencia) |
| Idiomas soportados | en (segun metadatos; el modelo base Qwen2 se entrena con tokenizador multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Transformer decoder de la familia Qwen2, con activacion SwiGLU, bias en las proyecciones QKV y atencion de consulta agrupada (GQA) para reducir el coste de memoria del KV cache. Incorpora un tokenizador mejorado adaptado a multiples lenguajes naturales y codigo, segun la model card del autor.

El entrenamiento del modelo base consistio en un preentrenamiento con grandes volumenes de datos seguido de un post-entrenamiento con supervised fine-tuning (SFT) y direct preference optimization (DPO). No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset. La version GGUF es una conversion/cuantizacion del checkpoint original, no un reentrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento basico y respuesta a instrucciones (modelo instructivo).
- Generacion de codigo y matematicas a nivel introductorio, limitado por su tamano.
- Soporte de plantilla ChatML (etiquetas im_start / im_end) para formato de chat.
- Compatibilidad con la API de OpenAI mediante llama-server.
- Capacidades multilingues limitadas: los metadatos declaran solo ingles, aunque el tokenizador base cubre mas idiomas.
- No se documenta soporte nativo de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: permite validar prompts, plantillas ChatML y flujos de chat en local antes de escalar a modelos mayores, gracias a su reducido tamano y a la disponibilidad de multiples cuantizaciones.
- Despliegue en el borde (edge) y dispositivos con poca memoria: las variantes q4_k_m o q5_k_m caben en entornos con pocos cientos de MB de RAM, lo que facilita su uso en Raspberry Pi, portatiles antiguos o contenedores ligeros.
- Pruebas de integracion con llama.cpp y llama-server: sirve como modelo de referencia para validar pipelines que consumen la API compatible con OpenAI antes de conectar modelos de produccion.
- Generacion de texto de bajo coste en tareas simples: clasificacion de intenciones, resumenes cortos o reescritura de frases donde no se requiere razonamiento profundo.
- Educacion y demostraciones: util para ensenar conceptos de cuantizacion GGUF, perplexity y despliegue local sin necesidad de GPUs de gama alta.
- Filtrado o preprocesado en pipelines: puede actuar como modelo auxiliar para tareas de etiquetado ligero o generacion de borradores antes de una revision por un modelo mayor.

## Benchmarks y rendimiento

La model card proporciona valores de perplexity (PPL) sobre wikitext medidos con llama.cpp para distintas cuantizaciones. Se reproduce la fila del modelo 0.5B:

| Cuantizacion | Perplexity (wikitext) |
|---|---|
| fp16 | 15,11 |
| q8_0 | 15,13 |
| q6_k | 15,14 |
| q5_k_m | 15,24 |
| q5_0 | 15,40 |
| q4_k_m | 15,36 |
| q4_0 | 16,28 |
| q3_k_m | 15,70 |
| q2_k | 16,74 |
| iq1_m | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB para cuantizaciones q4/q5; alrededor de 1 GB para fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF tambien Ollama u otros runners basados en llama.cpp. vLLM y TGI no son el objetivo principal de este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2-0.5B-Instruct-GGUF (este) | 0,5B | no disponible | Apache 2.0 | GGUF | Cuantizaciones q2_k a q8_0 |
| Qwen2-1.5B-Instruct (GGUF) | 1,5B | no disponible | Apache 2.0 | GGUF | Mayor calidad, PPL 10,43 en fp16 |
| Qwen2-7B-Instruct (GGUF) | 7B | no disponible | Apache 2.0 | GGUF | Mucho mayor calidad, requiere mas VRAM |

La comparativa se limita a la propia familia Qwen2 porque la informacion proporcionada no incluye datos de otros modelos comparables (por ejemplo, Llama 3.2 1B o Gemma 2 2B). Los valores de PPL de las alternativas Qwen2 se toman de la tabla de la model card.

## Limitaciones y advertencias

- Tamano muy reducido: la calidad de razonamiento, codigo y matematicas es limitada y notablemente inferior a modelos de 7B o superiores.
- Riesgo elevado de alucinacion en preguntas factuales, especialmente con cuantizaciones agresivas (q2_k, q3_k_m).
- Idiomas: los metadatos declaran solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Ventana de contexto: no especificada en la informacion disponible; conviene verificarla en la configuracion del modelo base antes de usarla en produccion.
- Sin soporte documentado de tool calling ni agentes; no es adecuado para flujos que requieran function calling fiable.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2 para confirmar compatibilidad.
- Repositorio de terceros: la conversion GGUF la publica el usuario gubbers12, no el equipo oficial de Qwen; conviene validar la integridad de los ficheros.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/gubbers12/Qwen2-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2-0.5B-Instruct
- Blog de Qwen2: https://qwenlm.github.io/blog/qwen2/
- GitHub de Qwen2: https://github.com/QwenLM/Qwen2
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- llama.cpp: https://github.com/ggerganov/llama.cpp
