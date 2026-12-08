# AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-3bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-AD-3bit es una cuantizacion en formato MLX (Apple Silicon) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. Esta version concreta la publica el usuario AtomicChat e incorpora dos modificaciones sobre el modelo base: una cuantizacion mixta de 3 y 8 bits optimizada para el framework MLX, y una edicion de "abliteration" (eliminacion selectiva de la direccion de rechazo en el espacio de activaciones) que busca reducir las respuestas negativas del modelo ante peticiones que el modelo original declinaria.

El modelo resuelve el problema de ejecutar un MoE de gran escala en hardware de Apple Silicon con memoria unificada limitada, manteniendo las capacidades multimodales (entrada de imagen y texto) del modelo original. El repositorio ocupa 27 GB y declara 55.964.637.075 parametros totales en los tensores safetensors, aunque la nomenclatura comercial del modelo base es "35B-A3B" (35 mil millones totales, 3 mil millones activos por token segun la convencion de nombres de Qwen).

Es relevante ahora porque combina tres tendencias simultaneas: cuantizacion agresiva de MoE con precision mixta, soporte multimodal en el runtime MLX-VLM, y la practica de la abliteration para producir variantes sin filtros de rechazo. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 55.964.637.075 (segun safetensors del repo); nomenclatura comercial 35B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX AD-3bit: 3 bits afines en grupos de 64 para expertos enrutados y tablas n-gram; 8 bits para otros modulos de lenguaje; vision tower en BF16 |
| Idiomas soportados | no disponible (la model card menciona validacion EN/RU de la edicion de rechazo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: solo una fraccion de los parametros (los expertos enrutados por token, aproximadamente 3B) se activan en cada paso de inferencia, lo que reduce el coste computacional frente a un modelo denso del mismo tamano. Incluye una torre de vision que permite la entrada de imagenes junto con texto, de ahi el pipeline image-text-to-text. Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

Esta version concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento con precision mixta. Segun la model card, los expertos enrutados y las tablas n-gram usan pesos afines de 3 bits en grupos de 64, otros modulos de lenguaje elegibles usan 8 bits y la torre de vision se mantiene en BF16. Ademas, incorpora la misma edicion de rechazo ("scale-1.8 EN/RU") que la release GGUF del mismo autor, una tecnica de abliteration que modifica las activaciones para suprimir la direccion asociada al rechazo. El autor declara controles de calidad: carga estricta, verificacion aritmetica y una prueba de humo con imagen en color antes de publicar.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas.
- Generacion de codigo y matematicas (heredado del modelo base, sin datos especificos publicados).
- Entrada multimodal de imagen y texto (image-text-to-text).
- Capacidad multilingue: no disponible en detalle; la model card cita validacion en ingles y ruso para la edicion de rechazo.
- Respuestas sin filtros de rechazo en dominios que el modelo original declinaria (efecto de la abliteration).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Modo thinking explicito: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el formato MLX y la cuantizacion mixta de 3/8 bits permiten ejecutar un MoE multimodal en equipos Apple Silicon de gama alta, donde un checkpoint BF16 no cabria en memoria.
- Prototipado de asistentes multimodales: la torre de vision en BF16 permite pasar imagenes junto a texto en flujos de descripcion, extraccion de informacion o respuesta sobre capturas y fotografias.
- Investigacion sobre alineacion y rechazo: la variante abliterated sirve como objeto de estudio comparativo frente al modelo base para analizar como la edicion de activaciones afecta a la distribucion de respuestas.
- Generacion de contenido creativo sin restricciones de rechazo: escritura de ficcion, guiones o material donde el modelo original declinaria por contenido sensible, siempre con revision humana.
- Evaluacion de cuantizacion en MoE: util para medir el impacto de 3 bits en expertos enrutados frente a BF16, con la metrica KLD y top-1 publicadas por el autor.
- Despliegue de demostraciones offline en portatiles Apple: al no requerir GPU dedicada ni servicios en la nube, encaja en entornos con requisitos de privacidad donde los datos no deben salir del dispositivo.
- Pruebas de pipelines MLX-VLM: referencia practica para desarrolladores que integran modelos multimodales en el ecosistema MLX.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al profesor BF16 sin censura, no benchmarks de tareas.

| Metrica | Valor |
|---|---|
| KLD medio (vs. BF16 teacher) | 0.23102 |
| Top-1 agreement | 83.09% sobre 6.144 posiciones |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 27 GB, por lo que la inferencia requiere al menos unos 27-28 GB de memoria unificada o VRAM para cargar los pesos, mas overhead de activaciones y cache KV.
- Hardware objetivo: Apple Silicon con MLX; encaja en equipos con 32 GB o mas de memoria unificada (M-series Pro, Max y Ultra). En Mac de 16 GB no cabria.
- GPU NVIDIA: el formato MLX no es compatible con CUDA; para NVIDIA habria que usar la release GGUF del mismo autor o el modelo base.
- Cabe en consumer GPU: no en el formato MLX; en NVIDIA consumer (RTX 4090, 24 GB) seria ajustado incluso con la variante GGUF de menor precision.
- Opciones de despliegue: MLX y MLX-VLM (comando `mlx_vlm.generate`), con versiones fijadas en la model card (mlx 0.32.5, transformers 5.17.0 y un commit concreto de mlx-vlm). vLLM, llama.cpp, Ollama y TGI no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-3bit | 55,96B totales / 3B activos | no disponible | MLX safetensors 3/8 bits | apache-2.0 | Variante abliterated, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors BF16 | apache-2.0 | Modelo original con filtros de rechazo, multimodal |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | GGUF | apache-2.0 | Misma edicion de rechazo, para llama.cpp y GPUs |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo de forma global: puede aumentar la probabilidad de contenido danino, ilegal o inseguro y no equivale a un modelo alineado. Requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos publicados que cuantifiquen su tasa en esta variante.
- La cuantizacion a 3 bits en expertos enrutados degrada la fidelidad: el KLD de 0,231 y el top-1 del 83,09% indican divergencia apreciable frente al BF16, lo que puede afectar a tareas sensibles a la precision.
- Compatibilidad limitada al ecosistema MLX y Apple Silicon; no usable en CUDA ni en CPU convencional sin conversion.
- Idiomas soportados no documentados; la validacion de la edicion de rechazo solo cubre ingles y ruso, por lo que el comportamiento en castellano no esta verificado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin consultar la documentacion del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; la responsabilidad legal del contenido generado recae en el desplegador.
- Repositorio con pocas descargas y likes (674 y 2 en el momento de la consulta): ecosistema de validacion limitado y menor probabilidad de que terceros hayan auditado la variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-3bit
- Release GGUF del mismo autor: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MLX-VLM: https://github.com/Blaizzy/mlx-vlm
