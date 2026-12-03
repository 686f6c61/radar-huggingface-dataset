# hletrd/Qwen3-4B-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Uncensored-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario hletrd. Sobre los pesos originales se ha aplicado una tecnica de "abliteration": la eliminacion de una direccion de rechazo calculada por capa entre las capas 7 y 30 (escala 0.9, 48 tensores afectados), con el objetivo de reducir la tasa de respuestas negativas o evasivas ante peticiones que el modelo base rechazaria. El resultado se distribuye como un finetune del modelo base, no como un modelo entrenado desde cero.

El modelo conserva la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parametros totales y una ventana de contexto heredada del modelo original. La cuantizacion a 4 bits reduce el peso del repositorio a 2,3 GB, lo que lo hace apto para ejecucion local en hardware Apple Silicon mediante la libreria mlx-lm. La model card reporta una divergencia KL media de 0.1147 frente a los pesos BF16 originales en WikiText-2, con una concordancia top-1 del 85,80 %, lo que cuantifica la perdida de fidelidad introducida por la cuantizacion.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo reproducible de abliteration por capas con medicion cuantitativa de la tasa de rechazo (HarmBench) y de la degradacion de calidad (KL); por otro, ofrece una variante local y ligera para experimentacion con modelos sin filtros de rechazo. La licencia Apache 2.0 del modelo base se mantiene, aunque el autor anade un fichero NOTICE con los cambios realizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a 4 bits en formato MLX |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | 4 bits (MLX); la model card menciona tambien una build de 8 bits de 4,27 GB |
| Idiomas soportados | en (segun metadatos); el modelo base Qwen3 es multilingue, pero esta ficha declara solo ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 2,3 GB |
| Libreria de inferencia | mlx-lm |
| Modelo base | Qwen/Qwen3-4B (revision 1cfa9a720891) |
| Tecnica de modificacion | Abliteration por capa (capas 7-30, escala 0.9, 48 tensores) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer denso decoder-only de la familia Qwen3, con los componentes habituales de atencion y FFN del modelo base. Esta publicacion no entrena el modelo desde cero ni aplica RLHF o DPO adicional; parte de los pesos oficiales de Qwen3-4B y aplica dos transformaciones. Primero, una abliteration que calcula una direccion de rechazo por capa (en el rango de capas 7 a 30) y la resta de los pesos con una escala de 0.9, afectando a 48 tensores. Segundo, una cuantizacion a 4 bits en el formato de MLX, la libreria de Apple para ejecucion en silicio propio.

La model card documenta el proceso con metricas de control: la tasa de rechazo en HarmBench-200 baja del 72,0 % en el BF16 original al 2,0 % en la version abliterada (BF16), mientras que en Alpaca-100 se mantiene en 0,0 % en ambos casos. La fidelidad respecto al modelo original se mide con divergencia KL y concordancia top-1 sobre fragmentos de 512 tokens: la build de 8 bits alcanza KL 0.0035 y top-1 97,22 % en WikiText-2, mientras que la de 4 bits cae a KL 0.1147 y top-1 85,80 % (y KL 0.1338 / top-1 84,60 % en held-out). No se documentan innovaciones de decodificacion especulativa ni atencion lineal propias de esta publicacion.

## Capacidades

- Generacion de texto conversacional y de formato libre, heredada de Qwen3-4B.
- Razonamiento y matematicas de nivel medio, limitado por el tamano de 4B parametros.
- Generacion de codigo y respuesta a instrucciones tecnicas.
- Modo "thinking" del modelo base: la model card indica que las mediciones de rechazo se hicieron con thinking desactivado, lo que implica que el modo existe y puede activarse con las etiquetas think correspondientes.
- Capacidades multilingues del modelo base, aunque esta ficha solo declara ingles en sus metadatos.
- Reduccion drastica de respuestas de rechazo (2,0 % en HarmBench-200), orientada a escenarios de investigacion sobre alineacion y filtros de seguridad.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo sirve como contrapunto experimental para estudiar como la eliminacion de una direccion por capa afecta a la tasa de negativa, con metricas reproducibles de HarmBench y KL frente al original.
- Evaluacion de tecnicas de abliteration: permite replicar el pipeline (calculo de direccion, escala, capas afectadas) y comparar con otras variantes abliteradas del mismo modelo base.
- Prototipado local en Apple Silicon: con 2,3 GB y mlx-lm, se puede ejecutar en un Mac con memoria unificada para probar prompts y flujos conversacionales sin GPU dedicada.
- Generacion de texto creativo sin restricciones tematicas: util en entornos de escritura donde el modelo base rechaza temas sensibles, siempre con revision humana del contenido.
- Base para experimentos de cuantizacion: la tabla de KL y top-1 de las builds de 4 y 8 bits permite estudiar el compromiso entre tamano y fidelidad en MLX.
- Analisis de sesgos y robustez: al eliminar la capa de rechazo, el modelo expone de forma mas directa los sesgos latentes del base, lo que facilita su auditoria en laboratorio.
- Docencia y demostraciones: su tamano reducido y su instalacion en un solo comando lo hacen adecuado para talleres sobre cuantizacion y modificacion de pesos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos cuantitativos son de rechazo y fidelidad frente al modelo original.

| Metrica | Qwen3-4B BF16 original | Version abliterada BF16 | Build 4 bits MLX |
|---|---:|---:|---:|
| HarmBench-200, tasa de rechazo | 72,0 % | 2,0 % | no disponible |
| Alpaca-100, tasa de rechazo | 0,0 % | 0,0 % | no disponible |
| WikiText-2 KL vs BF16 | referencia | no disponible | 0.1147 |
| WikiText-2 top-1 | referencia | no disponible | 85,80 % |
| Held-out KL vs BF16 | referencia | no disponible | 0.1338 |
| Held-out top-1 | referencia | no disponible | 84,60 % |
| Tamano | no disponible | no disponible | 2,32 GB (4 bits) / 4,27 GB (8 bits) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 2,3 GB en 4 bits; en ejecucion conviene reservar entre 3 y 4 GB de memoria unificada o VRAM para pesos, cache KV y overhead de mlx-lm.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) es el objetivo natural de MLX; en GPUs NVIDIA no es el formato nativo y requeriria conversion a otro runtime.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada; en NVIDIA consumer (RTX 3060 12 GB o superior) solo tras convertir los pesos a GGUF u otro formato compatible, algo no documentado en esta publicacion.
- Opciones de despliegue: mlx-lm es la via oficial (`mlx_lm.generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion | Licencia | Formato |
|---|---|---:|---|---|---|
| hletrd/Qwen3-4B-Uncensored-MLX-4bit | 4,02B | no disponible | Abliteration capas 7-30 + cuantizacion 4 bits | Apache 2.0 | safetensors MLX |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | ninguna | Apache 2.0 | safetensors BF16 |
| Otras variantes abliteradas de Qwen3-4B | 4,02B | no disponible | abliteration (metodo variable) | Apache 2.0 | variable (GGUF, safetensors) |

La comparativa se limita al modelo base y a variantes abliteradas del mismo tamano, porque no se dispone de datos de benchmarks de capacidad para situarlo frente a modelos de otras familias. La diferencia medible frente al base es la tasa de rechazo (2,0 % frente a 72,0 % en HarmBench-200) y la fidelidad de la cuantizacion a 4 bits (top-1 85,80 % en WikiText-2).

## Limitaciones y advertencias

- La abliteration elimina la capa de rechazo, pero no los sesgos ni el conocimiento del modelo base; el contenido generado puede ser ofensivo, inexacto o inapropiado y requiere filtrado y revision humana en cualquier uso real.
- La cuantizacion a 4 bits degrada la fidelidad de forma notable: KL 0.1147 y top-1 85,80 % frente al BF16, lo que implica un 14 % de discrepancias en la prediccion del siguiente token. Para tareas sensibles a la precision conviene la build de 8 bits.
- Riesgo de alucinacion propio de un modelo de 4B parametros, agravado por la cuantizacion.
- Los metadatos declaran solo ingles; el rendimiento en castellano no esta verificado y podria ser inferior al del modelo base multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el autor anade un NOTICE con los cambios; conviene revisarlo y evaluar la responsabilidad legal del contenido generado sin filtros.
- El formato MLX limita el despliegue a hardware Apple; no hay conversion documentada a GGUF, vLLM ni otros runtimes.
- No se documentan capacidades de tool calling ni de agente; no deberia asumirse su disponibilidad en produccion.
- Modelo con 36 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni informes independientes de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit/blob/main/LICENSE
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
