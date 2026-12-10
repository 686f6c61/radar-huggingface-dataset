# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Tenet-24B-Mistral3.1-Unslop-v2, un ajuste fino del Mistral-Small-3.1-24B-Instruct-2503 de Mistral AI realizado por el laboratorio independiente Tenet (mr-andrey-isachenko). El ajuste aplica el motor denominado Lancet para eliminar de forma quirurgica los comportamientos de rechazo y el estilo redundante ("slop") del modelo base, manteniendo el resto de capacidades intactas. La relevancia de esta version concreta reside en que no es una conversion uniforme a 4 bits con `mlx_lm.convert`, sino que emplea la receta de precision mixta Strata-MLX, que preserva en BF16 las capas sensibles y comprime solo la capacidad "fria" del checkpoint.

El modelo conserva la arquitectura Mistral 3.1 de 24.011 millones de parametros con capacidad multimodal (image-text-to-text), lo que permite entrada de imagenes ademas de texto. Esta pensado para ejecutarse de forma nativa en Apple Silicon mediante `mlx`, `mlx-lm` y `mlx-vlm`, y puede cargarse directamente en LM Studio. El repositorio ocupa 16,0 GB, coherente con pesos en 4 bits para un modelo de 24B.

Se trata de un proyecto de investigacion unipersonal, con 452 descargas y sin likes en el momento de la consulta, publicado bajo licencia Apache-2.0. La model card declara resultados de evaluacion medidos sobre el checkpoint padre en FP8, que la conversion a 4 bits pretende retener dentro del ruido de medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3.1 (base Mistral-Small-3.1-24B-Instruct-2503) |
| Parametros totales | 24.011.361.280 (24,0B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits con receta de precision mixta Strata-MLX (capas sensibles en BF16); existe una escalera GGUF oficial en repo separado |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Tamano del repositorio | 16,0 GB |
| Pipeline | image-text-to-text (vision + texto) |
| Modelo base | mistralai/Mistral-Small-3.1-24B-Instruct-2503 |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Mistral-Small-3.1-24B-Instruct-2503, un transformer denso de 24B parametros con capacidad de vision (pipeline image-text-to-text). Sobre ese checkpoint, el autor aplica un ajuste fino de "de-refusal" y "de-slop" mediante el motor Lancet, descrito como quirurgico: el objetivo es retirar los patrones de rechazo y el estilo verboso sin degradar el resto de competencias. Los datasets empleados en el proceso son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, segun los metadatos del repositorio.

La innovacion tecnica de esta ficha concreta es la receta de cuantizacion Strata-MLX, que en lugar de aplicar un 4-bit uniforme mantiene las partes fragiles del checkpoint en BF16 y comprime unicamente la capacidad menos sensible. La model card indica que los pesos congelados en BF16 corresponden a esas capas criticas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO mas alla de la mencion a los datasets citados.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y matematicas: resultados medidos en GSM8K, MATH-500 y MMLU-Pro.
- Vision e image-text-to-text: procesa imagenes junto a texto mediante `mlx-vlm`.
- Comprension de instrucciones complejas: evaluado con IFEval en modo estricto.
- Capacidades multilingues limitadas a ingles, chino y ruso segun los metadatos de idioma.
- Ajuste orientado a reducir rechazos y estilo redundante respecto al base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: cargar los pesos 4-bit en LM Studio o via `mlx-vlm` permite tener un modelo de 24B con vision funcionando en Apple Silicon sin GPU dedicada, aprovechando la memoria unificada.
- Analisis de imagenes y graficos: el pipeline image-text-to-text permite pasar un grafico o captura y pedir descripcion o extraccion de datos, como muestra el ejemplo de la model card ("Describe this chart").
- Generacion de codigo y SQL en entornos de analisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL para diagnostico, util en herramientas internas de observabilidad.
- Razonamiento matematico asistido: con un 89,8% en GSM8K (extraccion flexible) y 51,2% en MATH-500, es adecuado para tutoria o resolucion de problemas de nivel escolar y preuniversitario en local.
- Procesamiento de instrucciones estructuradas: el 82,7% de precision estricta a nivel de instruccion en IFEval lo hace util para pipelines que exigen seguir formatos y restricciones concretas.
- Prototipado de investigacion sobre alineacion y rechazo: al ser un fine-tune de de-refusal documentado, sirve para estudiar como afecta la eliminacion de rechazos al resto de comportamientos del modelo base.
- Despliegue offline en portatiles Apple: el formato MLX y el tamano de 16 GB permiten inferencia sin conexion en equipos con memoria unificada suficiente, util para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index), medidos sobre el checkpoint padre en FP8 con Tenet OpenEvals; la conversion a 4 bits pretende retenerlos dentro del ruido de medida. No verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy (zero-shot) | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

## Requisitos de hardware

- Inferencia nativa en Apple Silicon mediante `mlx`, `mlx-lm` y `mlx-vlm`; requiere memoria unificada suficiente para alojar los 16 GB de pesos mas el contexto y el procesador de vision.
- GPU CUDA, Linux o Windows no soportados por esta version MLX; el autor remite a la escalera GGUF en repo separado para `llama.cpp` u Ollama.
- Cabe en Mac con memoria unificada de 24 GB o superior; en equipos de 16 GB el margen es muy ajustado y no esta garantizado.
- No esta pensado para GPU consumer tipo RTX 4090 en esta variante; para CUDA habria que usar la version GGUF.
- Opciones de despliegue: `mlx-vlm` (Python y CLI), LM Studio (busqueda por nombre del modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit | 24,0B | no disponible | Apache-2.0 | safetensors MLX 4-bit | Fine-tune de de-refusal con vision, solo Apple Silicon |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 24,0B | no disponible | Apache-2.0 | safetensors | Modelo base original, sin de-refusal, disponible en todos los backends |
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF | 24,0B | no disponible | Apache-2.0 | GGUF | Misma familia, para `llama.cpp`/Ollama en CUDA, Linux y Windows |

## Limitaciones y advertencias

- Proyecto de un solo investigador sin validacion independiente; los benchmarks son autodeclarados y no verificados (`verified: false`).
- El ajuste de de-refusal puede incrementar la probabilidad de generar contenido que el modelo base rechazaria; conviene auditar el comportamiento antes de usarlo en produccion.
- Riesgo de alucinacion inherente a un modelo de 24B, especialmente en GPQA Diamond, donde el 39,4% indica capacidad limitada en preguntas cientificas de nivel experto.
- Idiomas limitados a ingles, chino y ruso; el castellano no figura entre los idiomas declarados.
- La version MLX solo funciona en Apple Silicon; no es portable a CUDA sin recurrir a la variante GGUF.
- La model card no especifica la longitud de contexto soportada; no asumir la del modelo base sin verificar.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo con rechazos reducidos requiere revision legal y de politica de contenido propia.
- El repositorio tiene muy poca traccion (452 descargas, 0 likes), lo que reduce la probabilidad de que los fallos hayan sido detectados por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit
- Modelo padre (FP8): https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Version GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
