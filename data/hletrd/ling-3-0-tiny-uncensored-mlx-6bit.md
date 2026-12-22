# hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-6bit es una cuantizacion en 6 bits (formato MLX, `group_size=64`) del modelo hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" y sin censura del modelo base inclusionAI/Ling-3.0-tiny. Lo publica el usuario hletrd en Hugging Face y esta pensado para ejecutarse con la libreria `mlx-lm` de Apple en hardware con Apple Silicon.

El modelo conserva la arquitectura del original: un transformer hibrido de tipo MoE (mixture of experts) identificado en los tags como `bailing_hybrid`, con atencion y expertos enrutados. La cuantizacion aplica 6 bits con grupo de 64 a los expertos enrutados, atencion, expertos compartidos, capa 0, embeddings y `lm_head` en 8 bits, lo que reduce el peso del repositorio a 6,7 GB frente a los 8,40 GB de la version de 8 bits.

Su relevancia practica es doble: por un lado ofrece una version sin filtros de rechazo (abliterated) con licencia MIT, lo que facilita su uso comercial y su inspeccion; por otro, la cuantizacion de 6 bits mantiene una fidelidad alta respecto al BF16 original (KL media de 0,011992 y 94,57 % de acuerdo top-1 en WikiText-2), lo que la hace viable en equipos Apple con memoria unificada moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`bailing_hybrid`), con expertos enrutados y expertos compartidos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion de benchmarks se hizo con `max_len=8192`) |
| Tipos de cuantizacion | 6 bits (grupo 64) en expertos enrutados, atencion, expertos compartidos, capa 0 y embeddings; 8 bits (grupo 64) en `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (`mlx-lm`) |

## Arquitectura y entrenamiento

La ficha del repositorio indica que el modelo deriva de hletrd/Ling-3.0-tiny-Uncensored, a su vez una variante abliterated de inclusionAI/Ling-3.0-tiny. La arquitectura es un transformer hibrido con mezcla de expertos (`bailing_hybrid`, `moe`), con expertos enrutados y expertos compartidos. La cuantizacion se ha realizado con `mlx-lm` en 6 bits con `group_size=64` para los expertos enrutados, la atencion, los expertos compartidos, la capa 0 y los embeddings, dejando el `lm_head` en 8 bits con el mismo tamano de grupo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) se aplico en la variante base hletrd/Ling-3.0-tiny-Uncensored, no en esta cuantizacion, que solo comprime los pesos resultantes. La evaluacion de fidelidad de la cuantizacion se hizo con `mlx-lm 0.32.2` comparando contra el checkpoint BF16 abliterated en WikiText-2 (80x512), Chat (37x512) y Held-out (40x512).

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles y otros idiomas no especificados.
- Razonamiento y matematicas: el modelo base obtiene 67,70 % en MMLU (5-shot) y 66,34 % estricto / 81,65 % flexible en GSM8K (5-shot).
- Instrucciones: 75,05 % en prompt strict y 82,73 % en instruction strict de IFEval (0-shot) en el modelo base.
- Modo "thinking" desactivable: la evaluacion de benchmarks se realizo con thinking off, lo que indica que el modelo soporta etiquetas think.
- Sin censura ni rechazo: la variante abliterated elimina las direcciones de rechazo, por lo que no aplica filtros de contenido.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta cuantizado en formato MLX y se ejecuta con `mlx-lm` en equipos con memoria unificada, lo que permite generar texto sin GPU dedicada y con un peso de 6,7 GB en disco.
- Evaluacion de seguridad y red teaming: al ser una variante abliterated con licencia MIT, sirve para estudiar el comportamiento de modelos sin filtros de rechazo y medir sesgos o riesgos en entornos controlados.
- Generacion de codigo y respuestas tecnicas: con 67,58 % en MMLU y 83,09 % en instruction strict de IFEval, es adecuado para asistentes de programacion en local que no requieran conexion a la nube.
- Prototipado de chatbots conversacionales: el pipeline es `text-generation` con tag `conversational`, y la evaluacion en el conjunto Chat (37x512) muestra un KL de 0,008454 y 96,27 % de acuerdo top-1 frente al BF16, lo que indica que la cuantizacion preserva el comportamiento conversacional.
- Razonamiento matematico de nivel escolar: GSM8K flexible de 80,06 % en la variante uncensored permite resolver problemas aritmeticos de varios pasos en aplicaciones educativas o de calculo asistido.
- Investigacion reproducible: la licencia MIT y la disponibilidad de variantes de 8, 6, 4 y 3 bits con tablas de KL permiten comparar el impacto de la cuantizacion en la calidad del modelo dentro de un mismo pipeline.
- Despliegue en entornos con memoria limitada: la version de 6 bits (6,67 GB) ofrece un equilibrio entre fidelidad y huella, mientras que las de 4 y 3 bits (4,93 GB y 4,06 GB) estan pensadas para configuraciones con menos memoria.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al BF16 abliterated (medida en `mlx-lm 0.32.2`):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 | 6/7 |
| MLX 6-bit | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 | 6/7 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 | 6/7 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 | 6/7 |

Capacidad frente al modelo base (evaluado con `lm-evaluation-harness`, vLLM, greedy, thinking off, `max_len=8192`, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 6,7 GB; la model card indica 6,67 GB para el build de 6 bits. En Apple Silicon se usa memoria unificada, por lo que se recomienda al menos 8 GB de RAM unificada para dejar margen al contexto y a los buffers de inferencia.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4). No esta pensado para GPU NVIDIA o AMD, aunque el modelo base podria convertirse a otros formatos.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada de 8 GB o superior. Para GPU NVIDIA consumer (por ejemplo RTX 4090 con 24 GB) seria necesario reconvertir los pesos a otro formato, no disponible en este repositorio.
- Opciones de despliegue: `mlx-lm` (libreria oficial del repositorio, con el comando `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este build.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-6bit (este) | no disponible | no disponible (evaluado a 8192) | MMLU 67,58 %; GSM8K 61,56 %; IFEval 76,16 % | MIT | Hugging Face, formato MLX |
| Ling-3.0-tiny-Uncensored-MLX-8bit | no disponible | no disponible | MMLU no disponible; KL media 0,008450 | MIT | Hugging Face, formato MLX |
| Ling-3.0-tiny-Uncensored-MLX-4bit | no disponible | no disponible | MMLU no disponible; KL media 0,050874 | MIT | Hugging Face, formato MLX |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | MMLU 67,70 %; GSM8K 66,34 %; IFEval 75,05 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de direcciones de rechazo reduce la capacidad de negarse a peticiones daninas o sensibles, lo que incrementa el riesgo de generar contenido inapropiado en produccion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de este tamano, puede inventar hechos; no se han publicado tasas de alucinacion especificas.
- Idiomas soportados: no se especifican en la informacion disponible, por lo que el rendimiento multilingue no esta garantizado.
- Longitud de contexto: no se indica en la model card; la evaluacion se hizo con `max_len=8192`, pero no confirma el contexto maximo real del modelo.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso de un modelo sin filtros puede implicar responsabilidades legales segun la jurisdiccion.
- Formato MLX: los pesos solo son directamente utilizables en Apple Silicon con `mlx-lm`; para otros entornos es necesario reconvertir a safetensors estandar u otros formatos, lo que no esta documentado en el repositorio.
- Cuantizacion de 6 bits: aunque la fidelidad es alta (KL media 0,011992), existe una perdida medible frente al BF16, especialmente en tareas de razonamiento matematico (GSM8K estricto cae 4,78 pp respecto al base).
- Recuento de parametros no verificado: el repositorio no publica el numero de parametros totales ni activos, por lo que no se puede estimar con precision el coste computacional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Modelo base (uncensored): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Benchmarks detallados: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit/blob/main/NOTICE
