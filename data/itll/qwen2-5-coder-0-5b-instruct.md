# ITLL/Qwen2.5-Coder-0.5B-Instruct

## Resumen

Qwen2.5-Coder-0.5B-Instruct es la variante instruida del modelo de lenguaje especializado en codigo mas pequeno de la familia Qwen2.5-Coder, desarrollada por Alibaba Cloud (Qwen Team). Esta finetuneada sobre la base Qwen2.5-Coder-0.5B y distribuida en este repositorio por el usuario ITLL bajo licencia Apache 2.0. El modelo resuelve tareas de generacion, razonamiento y correccion de codigo con un coste computacional minimo, lo que lo hace adecuado para entornos con recursos restringidos, prototipado rapido y despliegue en CPU o GPUs de gama baja.

La familia Qwen2.5-Coder se entreno sobre 5,5 billones de tokens que combinan codigo fuente, datos de grounding texto-codigo y datos sinteticos, e incluye seis tamanos (0,5B, 1,5B, 3B, 7B, 14B y 32B). Esta variante de 0,5B conserva la arquitectura transformer de Qwen2.5 con RoPE, SwiGLU, RMSNorm y atencion con sesgo QKV, con 24 capas y una longitud de contexto completa de 32.768 tokens. Su reducido tamano (494 millones de parametros totales) permite ejecutarla en hardware muy modesto manteniendo capacidades basicas de asistencia conversacional y generacion de codigo.

Es relevante ahora porque ofrece un punto de entrada de bajo coste al ecosistema Qwen2.5-Coder, compatible con `transformers` y con text-generation-inference, y porque permite experimentar con agentes de codigo y pipelines de generacion sin necesidad de GPUs de datacenter. No obstante, al ser un modelo de 0,5B, sus capacidades de razonamiento complejo y su fiabilidad en tareas de codigo de produccion son limitadas en comparacion con sus hermanos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, atencion QKV con sesgo y word embeddings atados |
| Parametros totales | 494.032.768 (0,49B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con cuantizaciones estandar de transformers/GGUF por su arquitectura) |
| Idiomas soportados | Ingles (segun model card y metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 24 capas, 14 cabezas de atencion para las consultas (Q) y 2 para claves y valores (GQA), lo que reduce el coste de memoria de la cache KV. Emplea RoPE para el codificado posicional, activacion SwiGLU, normalizacion RMSNorm y embeddings de palabra atados. Los parametros no correspondientes a embeddings son 0,36B, lo que indica que una parte significativa del total (unos 0,13B) reside en la matriz de embeddings.

El entrenamiento parte de la base Qwen2.5-Coder-0.5B, que se preentreno sobre 5,5 billones de tokens con codigo fuente, datos de grounding texto-codigo y datos sinteticos, y posteriormente recibio un post-entrenamiento para la variante instruct. La model card no detalla la composicion exacta del dataset de instrucciones ni si se aplicaron tecnicas especificas de RLHF o DPO en esta variante de 0,5B; esa informacion no esta disponible. La familia Qwen2.5-Coder declara mejoras en generacion, razonamiento y correccion de codigo, y mantiene competencias en matematicas y tareas generales.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, con soporte de plantillas de chat mediante `apply_chat_template`.
- Razonamiento sobre codigo y correccion de errores (code fixing) segun las mejoras declaradas de la familia Qwen2.5-Coder.
- Generacion de texto conversacional en formato chat (roles system, user, assistant).
- Capacidades basicas de matematicas y competencias generales heredadas de Qwen2.5.
- Soporte de tool calling / function calling: no confirmado explicitamente para esta variante en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: la familia se presenta como base para code agents, aunque en 0,5B las capacidades son limitadas.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en esta variante.

## Casos de uso

- Autocompletado de codigo en editores e IDE: el modelo puede generar snippets y completar funciones en tiempo real gracias a su bajo coste de inferencia, ejecutable incluso en CPU o GPU integrada.
- Asistente de chat para dudas de programacion: con 32.768 tokens de contexto puede mantener conversaciones multi-turno con historial de codigo y explicaciones, adecuado para herramientas de soporte a desarrolladores.
- Generacion de tests unitarios y ejemplos de uso: util para crear scaffolding de pruebas a partir de firmas de funciones o descripciones, en pipelines de integracion continua.
- Prototipado rapido y demos educativas: su tamano de 0,5B permite desplegarlo en notebooks y entornos de ensenanza sin infraestructura dedicada.
- Preprocesamiento y transformacion de codigo: tareas de refactorizacion sencilla, traduccion entre lenguajes o generacion de documentacion a partir de codigo, donde la latencia y el coste importan mas que la precision maxima.
- Filtrado y clasificacion de fragmentos de codigo: como modelo ligero puede etiquetar o resumir bloques de codigo en pipelines de datos a gran escala.
- Base para finetuning especifico de dominio: al ser Apache 2.0 y de reducido tamano, sirve como punto de partida para ajustar a lenguajes o frameworks concretos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para la variante de 0,5B en la informacion disponible. La model card remite a los resultados detallados del blog de la familia Qwen2.5-Coder, pero no incluye cifras concretas para este tamano. No se inventan numeros.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1 GB para los pesos (0,49B parametros), mas la cache KV para el contexto. Con 32.768 tokens de contexto la cache KV crece de forma notable, por lo que conviene limitar la longitud efectiva.
- Cuantizacion a 8 bits: en torno a 0,5-0,6 GB de pesos; a 4 bits: en torno a 0,3 GB, lo que permite ejecucion en CPU con llama.cpp u Ollama.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs integradas y en CPU para cuantizaciones de 4-8 bits.
- Opciones de despliegue: transformers (recomendado version reciente, ya que `transformers<4.37.0` falla con `KeyError: 'qwen2'`), text-generation-inference (el repo es compatible con endpoints), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card remite al benchmark de velocidad de la documentacion de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-Coder-0.5B-Instruct (este) | 0,49B | 32.768 | Apache 2.0 | Variante instruida especializada en codigo, solo ingles |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Misma familia, mayor capacidad a coste moderado |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Apache 2.0 | Misma familia, calidad notablemente superior, requiere GPU con mas VRAM |
| CodeLlama-7B-Instruct | 7B | 16.384 | Llama 2 Community License | Alternativa de Meta, contexto menor y licencia mas restrictiva |

La comparativa se limita a modelos de la misma familia y alternativas de codigo de tamano comparable; no se dispone de datos de rendimiento comparativos para esta variante de 0,5B en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano reducido: con 0,49B parametros, la calidad en razonamiento complejo, codigo de produccion y tareas multi-paso es limitada frente a modelos de 7B o superiores; no debe usarse como sustituto de modelos grandes en entornos criticos.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar APIs, funciones o sintaxis inexistentes, especialmente en lenguajes poco representados.
- Idioma: los metadatos declaran solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: aunque soporta 32.768 tokens, la calidad de atencion sobre contextos muy largos en un modelo de este tamano puede degradarse; conviene validar el comportamiento real.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio original de Qwen para confirmar condiciones.
- Repositorio de terceros: este repo (ITLL) es una redistribucion de la finetune oficial de Qwen; conviene verificar la integridad de los pesos y preferir el repositorio oficial de Qwen para produccion.
- Compatibilidad: requiere `transformers` reciente (>=4.37.0) para evitar errores de carga.
- Sin datos de benchmarks publicados para esta variante: no hay evidencia cuantitativa de rendimiento en la informacion disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ITLL/Qwen2.5-Coder-0.5B-Instruct
- Repositorio oficial del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Blog de la familia Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- GitHub del proyecto: https://github.com/QwenLM/Qwen2.5-Coder
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Paper Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Benchmark de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Licencia: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct/blob/main/LICENSE
