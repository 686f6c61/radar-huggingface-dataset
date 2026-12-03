# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit es una cuantizacion en 4 bits para MLX del fine-tune Tenet-24B-Mistral3.1-Unslop-v2, desarrollado por el laboratorio independiente de Andrey Isachenko (mr-andrey-isachenko). Parte del checkpoint instructivo multimodal mistralai/Mistral-Small-3.1-24B-Instruct-2503 y aplica una intervencion quirurgica de de-refusal y de-slop (eliminacion de rechazos y de muletillas estilisticas) bautizada como motor Lancet, seguida de una conversion con la receta de precision mixta Strata-MLX en lugar de un `mlx_lm.convert` uniforme.

El modelo conserva la arquitectura Mistral 3.1 de 24.011.361.280 parametros, con torre de vision y capacidad image-text-to-text, pero esta empaquetado para ejecutarse de forma nativa en Apple Silicon mediante `mlx`, `mlx-lm` y `mlx-vlm`. Su interes practico radica en que reduce el peso del repositorio a 16 GB manteniendo routers MoE, torre de vision y capas quirurgicas en mayor precision, lo que permite desplegar un modelo de 24B multimodal en equipos con memoria unificada de gama alta.

La relevancia actual es doble: por un lado, demuestra una receta de cuantizacion selectiva orientada a preservar comportamiento tras un fine-tune agresivo; por otro, ofrece una variante sin censura (abliterated) con licencia Apache 2.0, pensada para entornos de investigacion y despliegue local donde los rechazos del modelo base resultan un obstaculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3.1 (base Mistral-Small-3.1-24B-Instruct-2503) con torre de vision |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit con precision mixta Strata-MLX (media de 5,051 bpw); routers MoE y torre de vision en BF16/8-bit; capas quirurgicas CKA en 6-bit; expertos frios en 4-bit |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 16,0 GB; existe escalera GGUF oficial en un repositorio hermano |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral 3.1 del checkpoint base, un transformer multimodal con torre de vision y proyector que permite entrada image-text-to-text. Sobre esa base, el autor aplica un fine-tune quirurgico de de-refusal y de-slop (motor Lancet) entrenado con los datasets propios Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que segun la model card sustentan la intervencion sobre el subespacio de comportamiento del modelo. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica principal es la receta de conversion Strata-MLX: en lugar de cuantizar uniformemente a 4 bits, congela en BF16 los routers MoE (`ffn_gate_inp`) y los pesos del `shared_expert` para que los logits de enrutamiento de expertos permanezcan identicos a la salida de la cirugia; mantiene la torre de vision y el proyector multimodal en BF16; conserva en 6 bits las capas cuyas activaciones portan el subespacio de de-refusal/de-slop; y solo comprime a 4 bits los expertos y pesos MLP restantes. El resultado es una tasa media de 5,051 bits por peso y un tamano convertido de 15,963 GB.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas (GSM8K, MATH-500).
- Comprension de imagenes y respuesta image-text-to-text mediante la torre de vision conservada en BF16.
- Seguimiento de instrucciones con formato estricto (IFEval).
- Generacion de SQL y tareas de recuperacion de incidentes, segun el dataset Tenet-Incident-SQL-RLVR empleado en el entrenamiento.
- Comportamiento sin rechazos (abliterated/uncensored) y estilo depurado de muletillas (unslop).
- Compatibilidad con LM Studio y con el ecosistema MLX (`mlx-lm`, `mlx-vlm`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta de forma nativa en Apple Silicon mediante `mlx-vlm` y LM Studio, lo que permite desplegar un asistente de 24B sin conexion a la nube y con los pesos en 16 GB.
- Analisis de documentos con imagenes: gracias a la torre de vision en BF16, puede recibir capturas de graficos, tablas o formularios y describirlos o extraer informacion, como muestra el ejemplo de quickstart con "Describe this chart".
- Generacion y depuracion de SQL en pipelines de datos: el fine-tune incluye el dataset Tenet-Incident-SQL-RLVR, por lo que esta orientado a tareas de consulta y recuperacion de incidentes sobre bases de datos.
- Razonamiento matematico asistido: con un 89,8 % de accuracy en GSM8K y un 51,2 % en MATH-500, es adecuado para tutoria o verificacion de calculos de nivel escolar y competicion basica.
- Investigacion sobre alineacion y censura: al ser una variante abliterated con licencia Apache 2.0, sirve para estudiar el efecto de la de-refusal sobre el comportamiento del modelo base en entornos controlados.
- Evaluacion de recetas de cuantizacion: el checkpoint permite comparar la precision mixta Strata-MLX frente a una conversion uniforme de 4 bits, midiendo la degradacion en tareas de instrucciones y matematicas.
- Prototipado multimodal en local: investigadores sin acceso a GPU pueden validar flujos image-text-to-text en un portatil o Mac Studio antes de escalar a infraestructura CUDA.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos sobre el checkpoint padre en FP8 y que la conversion Strata-MLX a 4 bits conserva dentro del ruido de medicion. Fuente: Tenet OpenEvals (vLLM).

| Benchmark | Metrica | Resultado |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 16 GB para los pesos en 4 bits con precision mixta (15,963 GB convertidos), mas overhead de contexto y del runtime MLX.
- Plataforma objetivo: Apple Silicon exclusivamente para estos pesos MLX; requiere `mlx`, `mlx-lm` y `mlx-vlm`.
- Equipos recomendados: Mac con memoria unificada de 24 GB o superior (MacBook Pro M-series, Mac Studio); en configuraciones de 16 GB el margen para contexto es muy reducido.
- GPU NVIDIA: estos pesos no estan pensados para CUDA; para llama.cpp, Ollama o Linux/Windows existe la escalera GGUF oficial en el repositorio hermano Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF.
- Opciones de despliegue: `mlx-vlm` (Python y CLI), `mlx-lm`, LM Studio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit | 24,0B | no disponible | Apache 2.0 | MLX safetensors 4-bit mixto | Fine-tune abliterated/unslop, vision, solo Apple Silicon |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 24,0B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base oficial, con rechazos y estilo original, multiplataforma |
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF | 24,0B | no disponible | Apache 2.0 | GGUF | Misma cirugia, escalera de cuantizacion para llama.cpp/Ollama |
| Tenet-24B-Mistral3.1-Unslop-v2 (padre FP8) | 24,0B | no disponible | Apache 2.0 | safetensors FP8 | Checkpoint de referencia sobre el que se midieron los benchmarks |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido que el modelo base rechazaria; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: como cualquier LLM de 24B, puede inventar hechos, citas o resultados, especialmente en GPQA Diamond, donde solo alcanza 0,39 de accuracy.
- Cobertura idiomatica limitada: solo se declaran en, zh y ru; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no especificada en la informacion disponible; conviene validarla empiricamente antes de disenar flujos con documentos largos.
- Benchmarks no verificados (`verified: false`) y medidos sobre el checkpoint padre FP8, no directamente sobre estos pesos MLX 4-bit.
- Dependencia de plataforma: los pesos MLX solo funcionan en Apple Silicon; para CUDA o Windows hay que usar el repositorio GGUF hermano.
- Fine-tune y cuantizacion realizados por un laboratorio unipersonal: menor garantia de mantenimiento y soporte que un modelo oficial.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la de-refusal.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit
- Modelo padre (FP8): https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Version GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
