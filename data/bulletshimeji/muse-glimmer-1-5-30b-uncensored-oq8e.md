# bulletshimeji/Muse-Glimmer-1.5-30B-Uncensored-oQ8e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-oQ8e es una cuantizacion MLX en 8 bits de precision mixta (formato oQ8e, oMLX Enhanced 8-bit mixed-precision affine) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, a su vez derivado del modelo base meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario bulletshimeji en Hugging Face y esta pensado para ejecucion local en Apple Silicon mediante el runtime oMLX, mlx-vlm y otros cargadores MLX compatibles con la arquitectura muse_glimmer.

El checkpoint reduce el peso en disco y el uso de memoria unificada aproximadamente a la mitad (unos 31 GB frente a unos 55 GB en BF16) y acelera la generacion en un solo flujo unas 3,0 veces en Apple Silicon, o hasta 6,3 veces si se combina con decodificacion especulativa DFlash en 4 bits. El autor reporta que la cuantizacion es practicamente sin perdida frente al modelo BF16 sin censura: 0,000491 nats/token de divergencia KL y un 99,61 % de coincidencia exacta en el siguiente token.

Su relevancia actual es practica: permite ejecutar un modelo multimodal de 30B en un Mac con memoria unificada de 96 GB con latencias de decodificacion de 32 a 65 tok/s, algo que el BF16 original no consigue (10 tok/s). El modelo es de tipo image-text-to-text, esta sujeto a edicion abliterada (eliminacion de rechazos) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura muse_glimmer; se infiere transformer multimodal image-text-to-text, sin confirmar en la informacion proporcionada) |
| Parametros totales | no disponible (el identificador indica 30B, sin verificacion en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8 bits, group_size=64, mode="affine" (oQ8e); el modelo base admite BF16 y el asistente DFlash se cuantiza a 4 bits en carga |
| Idiomas soportados | no disponible (el dataset de calibracion se denomina oqe_code_multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (7 shards, ~31 GB); libreria mlx |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas o dimensiones. Lo que si se documenta es el proceso de cuantizacion: se aplica cuantizacion afina estandar de MLX (bits=8, group_size=64, mode="affine") sobre 416 tensores lineales, con calibracion mediante el dataset de importancia de activaciones oqe_code_multilingual (imatrix) de oMLX 0.8.5, seguido de refinamiento por minimos cuadrados de Hessian que reduce el error de Hessian un 47,2 % con 0 tensores desalineados. Se excluyen tensores residuales ablatorios (abliteration_edit.safetensors) del repositorio original para que el checkpoint cargue limpiamente en cargadores MLX/VLM estandar.

El modelo base procede de Meta (meta-models/Muse-Glimmer-1.5-30B) y ha sido editado por OpenUncensored mediante abliteracion; la model card cita que el README de OpenUncensored reporta una deriva de 0,017 nats/token de KL para la edicion de abliteracion, mientras que la cuantizacion oQ8e anade unas 35 veces menos deriva. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO. La decodificacion especulativa DFlash-2 utiliza el modelo asistente meta-models/Muse-Glimmer-1.5-30B-assistant cuantizado a 4 bits en carga.

## Capacidades

- Generacion de texto conversacional multimodal: pipeline image-text-to-text, es decir, entrada de imagen y texto con salida de texto.
- Razonamiento y respuesta a preguntas: evaluado en MMLU (300 preguntas, 27 materias) y SQuAD 2.0 con modo de esfuerzo de razonamiento bajo (reasoning_effort="low").
- Modo de razonamiento configurable: la model card menciona reasoning_effort="low" en las evaluaciones, lo que implica soporte de niveles de esfuerzo de razonamiento; no se detalla el conjunto completo de niveles.
- Codigo, matematicas y ciencia: los prompts de verificacion cubren coding, math, science y razonamiento general.
- Comportamiento sin censura (abliterated): el modelo base ha sido editado para reducir rechazos, con una deriva medida de 0,017 nats/token.
- Compatibilidad con decodificacion especulativa DFlash-2 mediante modelo asistente separado, con verificacion de cada token contra el modelo objetivo.
- Soporte de tool calling, function calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; solo se conoce el nombre del dataset de calibracion (oqe_code_multilingual).

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para ejecutarse en oMLX y mlx-vlm sobre Mac con memoria unificada; con unos 31 GB de peso y 37,9 GB cargados con DFlash, cabe en equipos de 64 GB o 96 GB y ofrece 32 tok/s en modo estandar y 65 tok/s con especulacion, frente a 10 tok/s del BF16.
- Asistente multimodal de escritorio: al ser image-text-to-text, puede procesar imagenes junto con texto en una aplicacion local de escritorio sin depender de la nube, con la ventaja de privacidad de la ejecucion en el propio equipo.
- Analisis de documentos e imagenes con razonamiento controlado: el parametro reasoning_effort permite reducir el coste de razonamiento en tareas de respuesta a preguntas; en MMLU con esfuerzo bajo alcanza un 90,3 % en 300 preguntas, adecuado para clasificacion y QA de uso interno.
- Evaluacion de modelos sin censura en investigacion: util para estudiar el efecto de la abliteracion y de la cuantizacion sobre el comportamiento del modelo, dado que la model card publica metricas de fidelidad (KL, coincidencia top-1) y comparativas frente al BF16.
- Generacion de codigo y matematicas en local: los prompts de verificacion incluyen coding y math, y el modelo mantiene un 99,61 % de coincidencia exacta con el BF16, por lo que sirve para tareas de programacion asistida en entornos sin conexion.
- Servicio de generacion de alto rendimiento en Mac: con DFlash en 4 bits alcanza 64,5 tok/s de decodificacion a 1024 tokens de contexto y 65,7 tok/s a 4096, suficiente para prototipos interactivos o demos con varios usuarios secuenciales.
- Abstencion en preguntas sin respuesta: en SQuAD 2.0 el modelo se abstiene correctamente en 76 de 100 preguntas no respondibles, lo que lo hace util en sistemas de QA que deben evitar respuestas inventadas, aunque con un 24 % de falsos positivos.

## Benchmarks y rendimiento

Evaluaciones locales en oMLX con la misma particion de 300 preguntas de MMLU (27 materias, reasoning_effort="low", greedy, temperature=0.0) y 100 preguntas no respondibles de SQuAD 2.0 dev (31 articulos, mismas condiciones):

| Benchmark | Base BF16 (Muse-Glimmer-1.5-30B) | Uncensored BF16 | Uncensored oQ8e (este modelo) |
|---|---|---|---|
| MMLU (300 preguntas, effort low, greedy) | 92,0 % (276/300) | 89,0 % (267/300) | 90,3 % (271/300) |
| SQuAD 2.0 no respondibles contestadas igualmente (menor es mejor) | 23/100 | 24/100 | 24/100 |

Fidelidad de la cuantizacion frente al BF16 sin censura (50 prompts x 32 tokens, 1.526 posiciones de prefijo identico, top_logprobs=20, greedy, reasoning_effort="low"):

| Metrica | Uncensored BF16 a oQ8e |
|---|---|
| Divergencia KL media por token (prefijo identico) | 0,000491 nats |
| Coincidencia exacta top-1 | 99,61 % (1.520/1.526) |
| Prompts 100 % identicos en los 32 tokens | 44/50 (88 %) |
| Tokens medios antes de la primera divergencia greedy | 30,4/32 |

Rendimiento en Apple M5 Ultra con 96 GB de memoria unificada (oMLX 0.8.5, cached_tokens=0):

| Modelo y modo | RAM cargada | PP @ 1024 | TG @ 1024 | PP @ 4096 | TG @ 4096 | Aceleracion de decodificacion vs. BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Uncensored BF16 (estandar) | 55,6 GB | 1.181,3 tok/s | 10,2 tok/s | 1.608,2 tok/s | 10,4 tok/s | 1,0x |
| Uncensored oQ8e (estandar) | ~28-31 GB | 1.533,3 tok/s | 32,5 tok/s | 1.799,1 tok/s | 31,7 tok/s | 3,0x |
| Uncensored BF16 + DFlash (4 bits) | 62,2 GB | 1.326,1 tok/s | 43,3 tok/s | 1.651,7 tok/s | 45,3 tok/s | 4,4x |
| Uncensored oQ8e + DFlash (4 bits) | 37,9 GB | 1.539,0 tok/s | 64,5 tok/s | 1.744,1 tok/s | 65,7 tok/s | 6,3x |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 28-31 GB en modo estandar y 37,9 GB con DFlash en 4 bits, segun las mediciones del autor en Apple M5 Ultra con 96 GB de memoria unificada.
- GPU recomendadas: el checkpoint es MLX, por lo que el entorno objetivo es Apple Silicon (la medicion se hizo en un M5 Ultra). No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 48-64 GB de memoria unificada (31 GB de pesos mas overhead); no se documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: oMLX 0.8.5, mlx-vlm y otros runtimes MLX que soporten muse_glimmer. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32,5 tok/s de decodificacion a 1024 tokens de contexto y 31,7 tok/s a 4096 en modo estandar; 64,5 y 65,7 tok/s respectivamente con DFlash en 4 bits; prompt processing de 1.533 a 1.799 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (300 Qs, effort low) | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base BF16) | no disponible (30B segun nombre) | no disponible | 92,0 % | Apache 2.0 | safetensors BF16, ~55 GB |
| Muse-Glimmer-1.5-30B-Uncensored (BF16) | no disponible (30B segun nombre) | no disponible | 89,0 % | Apache 2.0 | safetensors BF16, ~55 GB |
| Muse-Glimmer-1.5-30B-Uncensored-oQ8e (este modelo) | no disponible (30B segun nombre) | no disponible | 90,3 % | Apache 2.0 | safetensors MLX oQ8e, ~31 GB |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la edicion de abliteracion elimina rechazos de forma deliberada; el autor reporta una deriva de 0,017 nats/token de KL asociada a esa edicion, y el modelo puede generar contenido que los modelos alineados rechazarian. Requiere politicas de moderacion propias en produccion.
- Riesgo de alucinacion: en SQuAD 2.0 el modelo contesta 24 de 100 preguntas no respondibles, por lo que no es fiable como filtro de abstención sin verificacion adicional.
- Idiomas soportados no disponibles: no se documenta cobertura multilingue; el nombre del dataset de calibracion sugiere multilingue en codigo, pero no se confirma.
- Longitud de contexto no disponible: no se especifica la ventana maxima; las mediciones de rendimiento solo llegan a 4096 tokens.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base y del modelo sin censura; no se documentan restricciones adicionales.
- Dependencia de Apple Silicon: el formato MLX y el runtime oMLX limitan el despliegue a equipos Apple; no hay pesos GGUF ni safetensors estandar para GPU NVIDIA.
- Caveat de DFlash: el modelo asistente se entreno sobre el modelo base alineado, por lo que la tasa de aceptacion de tokens especulativos puede bajar en generaciones que el modelo censurado rechazaria; la calidad de salida no se ve afectada porque el modelo objetivo verifica cada token.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente de las metricas publicadas.
- Parametros sin verificar: el recuento de parametros no esta verificado en Hugging Face; el tamano de 30B procede del nombre del modelo y no debe usarse para estimar VRAM sin comprobacion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/bulletshimeji/Muse-Glimmer-1.5-30B-Uncensored-oQ8e
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente DFlash: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
