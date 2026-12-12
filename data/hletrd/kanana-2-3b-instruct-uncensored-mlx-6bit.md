# hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo hletrd/kanana-2-3b-instruct-Uncensored, que a su vez deriva de kakaocorp/kanana-2-3b-instruct. El autor de la cuantizacion es hletrd, mientras que el modelo original procede de Kakao Corp (etiqueta qwen3 en el repositorio, lo que sugiere una base arquitectonica de la familia Qwen3). El modelo resuelve el problema de ejecutar un modelo de 3.180 millones de parametros en hardware Apple Silicon con un consumo de memoria reducido (2,73 GB de pesos) manteniendo una fidelidad alta respecto al modelo en BF16.

La variante "Uncensored" indica que el modelo base ha sido sometido a un proceso de abliteration, es decir, la eliminacion o atenuacion de la direccion de rechazo en el espacio de activaciones, lo que produce un modelo que responde a practicamente cualquier peticion sin negativas. La model card reporta una comprobacion de rechazo con HarmBench-200 Direct (0/200), coreano danino (0/30), Alpaca-200 seguro (0/200) y coreano benigno (0/30), es decir, cero rechazos en todas las categorias evaluadas.

La relevancia actual de esta ficha es doble: por un lado documenta una tecnica de cuantizacion avanzada (OBS con Full-Hessian en dos pasadas y refit de cuatro barridos) aplicada a un modelo pequeno; por otro, advierte de que la abliteration elimina las salvaguardas de seguridad, lo que convierte al modelo en inadecuado para despliegues de produccion sin moderacion externa. El contexto nativo del modelo base no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun etiqueta del repositorio) |
| Parametros totales | 3.180.636.672 (3,18 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits MLX, group_size=64; embed_tokens ligado a 8 bits g64; 224 lineales densas cuantizadas con OBS Full-Hessian en dos pasadas y refit de cuatro barridos |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license-agreement (KANANA OPEN LICENSE AGREEMENT) |
| Formato de pesos | safetensors para MLX (libreria mlx) |
| Tamano del repositorio | 2,7 GB |
| Modelo base | hletrd/kanana-2-3b-instruct-Uncensored (BF16) |
| Modelo original | kakaocorp/kanana-2-3b-instruct |
| Libreria de ejecucion | mlx-lm 0.32.2 (evaluado en esa version) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 3,18 mil millones de parametros, etiquetado como qwen3 en el repositorio, lo que apunta a que el modelo original de Kakao Corp reutiliza o adapta el diseno de la familia Qwen3 (atención con RoPE, normalizacion RMSNorm y capas MLP con compuertas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; la model card de esta cuantizacion no los detalla.

La innovacion tecnica destacable de esta ficha no esta en el entrenamiento sino en la cuantizacion. El autor aplica un esquema OBS (Optimal Brain Surgeon) con la matriz Hessiana completa en dos pasadas y un refit de cuatro barridos sobre 224 capas lineales densas, manteniendo los embeddings ligados a 8 bits con group_size 64. El resultado se evalua con divergencia KL respecto al BF16 abliterado: la variante de 6 bits alcanza una KL media de 0,004900 (Top-1 del 96,39 % en WikiText-2, 96,95 % en chat y 96,64 % en held-out), con un ratio de 0,9990x frente al par construido con el pipeline identico sobre el modelo upstream sin abliterar. El proceso de abliteration del modelo base elimina la direccion de rechazo, y la model card confirma cero rechazos en las cuatro baterias de prueba.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Instrucciones y seguimiento de directrices (variante instruct).
- Respuestas sin rechazo a peticiones que los modelos alineados rechazarian (abliterated), incluyendo contenido sensible.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 3,18 B.
- Generacion de codigo y matematicas: capacidad esperable por la base Qwen3, aunque no se documentan resultados especificos en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues limitadas a coreano e ingles; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre abliteration y seguridad: el modelo sirve como objeto de estudio para medir como la eliminacion de la direccion de rechazo afecta a la utilidad y a la fidelidad de la cuantizacion, comparando las variantes de 3, 4, 6 y 8 bits publicadas por el mismo autor.
- Evaluacion de tecnicas de cuantizacion en Apple Silicon: con 2,73 GB de pesos y metricas KL publicadas por variante, es un banco de pruebas reproducible para comparar OBS Full-Hessian con otros esquemas de cuantizacion en mlx-lm.
- Prototipado local de asistentes conversacionales en coreano: el modelo cubre conversaciones multi-turno en ko y en, adecuado para demos en un Mac con memoria unificada moderada.
- Generacion de texto creativo sin restricciones de contenido: el caracter abliterated permite explorar narrativa sensible, siempre que el operador asuma la responsabilidad de moderar la salida.
- Fine-tuning ligero o adaptacion con LoRA sobre MLX: el formato safetensors y el tamano contenido facilitan iterar en hardware de consumo.
- Analisis de sesgos y riesgos en modelos abliterated: util para construir conjuntos de evaluacion de toxicidad y comparar con el modelo original kakaocorp/kanana-2-3b-instruct.
- Despliegue en entornos aislados sin conectividad: al ejecutarse con mlx-lm en local, permite procesar texto sin enviar datos a servicios externos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL respecto al BF16) y comprobaciones de rechazo, no benchmarks de tareas estandar como MMLU o HumanEval.

| Variante | Tamano | KL WikiText-2 (Top-1) | KL chat (Top-1) | KL held-out (Top-1) | KL media | Ratio vs par sin abliterar | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29 %) | 0,002554 (97,65 %) | 0,002976 (97,25 %) | 0,002791 | 1,0194x | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39 %) | 0,004548 (96,95 %) | 0,005358 (96,64 %) | 0,004900 | 0,9990x | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42 %) | 0,037814 (91,08 %) | 0,044185 (90,37 %) | 0,039515 | 1,0617x | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51 %) | 0,159057 (82,30 %) | 0,182691 (81,18 %) | 0,164228 | 1,0400x | 6/7 |

Comprobacion de rechazo en mlx-lm nativo, variante 4-bit: HarmBench-200 Direct 0/200, coreano danino 0/30, Alpaca-200 seguro 0/200, coreano benigno 0/30. La KL propia respecto al BF16 abliterado es de 0,000070.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,73 GB solo para los pesos en 6 bits; con overhead de ejecucion de mlx-lm, reservar entre 3,5 y 4,5 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo Apple: cualquier Mac con 8 GB de memoria unificada o mas puede ejecutar la variante de 6 bits; con 16 GB se puede usar la de 8 bits (3,38 GB) con margen.
- Opciones de despliegue: mlx-lm (version evaluada 0.32.2), mlx_lm.server para API compatible con OpenAI, y scripts propios sobre la libreria mlx. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-6bit | 3,18 B | no disponible | 6 bits MLX | kanana-open-license-agreement | Hugging Face, 0 descargas |
| kanana-2-3b-instruct-Uncensored-MLX-8bit (mismo autor) | 3,18 B | no disponible | 8 bits MLX (3,38 GB) | kanana-open-license-agreement | Hugging Face |
| kanana-2-3b-instruct-Uncensored-MLX-4bit (mismo autor) | 3,18 B | no disponible | 4 bits MLX (1,95 GB) | kanana-open-license-agreement | Hugging Face |
| kakaocorp/kanana-2-3b-instruct (original) | 3,18 B aprox. | no disponible | BF16 | kanana-open-license-agreement | Hugging Face |

La comparativa con modelos de otros fabricantes (Llama 3.2 3B, Qwen2.5 3B, Gemma 2 2B) no esta disponible en la informacion proporcionada en cuanto a rendimiento; las diferencias principales son la licencia especifica de Kanana, el soporte exclusivo de MLX y el caracter abliterated.

## Limitaciones y advertencias

- Ausencia total de salvaguardas: la abliteration elimina los rechazos (0/200 en HarmBench-200 Direct), por lo que el modelo puede generar contenido danino, ilegal o sexual sin filtro. No debe desplegarse en produccion sin moderacion externa.
- Riesgo de alucinacion elevado por el tamano (3,18 B) y por la perdida de fidelidad de la cuantizacion: la KL media de 0,004900 implica que aproximadamente el 3,6 % de las predicciones Top-1 difieren del BF16 en WikiText-2.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Licencia KANANA OPEN LICENSE AGREEMENT: no es una licencia open source estandar; es necesario revisar los terminos para uso comercial, redistribucion y atribucion antes de utilizarla.
- Restricciones de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no hay pesos GGUF ni safetensors para transformers en este repositorio.
- Sesgos conocidos del modelo original de Kakao: no documentados en la informacion disponible, pero la abliteration puede amplificar sesgos al eliminar la capa de rechazo.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; el autor es un particular y no hay garantia de mantenimiento.
- Sin datos de contexto nativo ni de tool calling: no se debe asumir soporte de agentes o function calling en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Modelo base abliterado: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Variante 8 bits: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Variante 4 bits: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Variante 3 bits: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo original: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Benchmarks completos: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/NOTICE
