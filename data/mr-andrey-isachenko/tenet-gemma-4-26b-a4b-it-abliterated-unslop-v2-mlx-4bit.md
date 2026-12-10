# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit es una conversion a 4 bits en formato MLX del fine-tune Tenet-26B-A4B-Gemma4-Unslop-v2, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko (Tenet Lab). Se trata de un modelo derivado de google/gemma-4-26B-A4B-it, una arquitectura Mixture of Experts con unos 25.800 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token, al que se ha aplicado un proceso quirurgico de de-refusal y de-slop mediante el motor Lancet del autor. El resultado es un modelo conversacional multimodal (texto e imagen) orientado a instrucciones.

La relevancia de esta publicacion concreta reside en el metodo de cuantizacion: en lugar de un `mlx_lm.convert` uniforme a 4 bits, se emplea la receta Strata-MLX de precision mixta, que mantiene en BF16 o 8 bits las partes sensibles del checkpoint (routers MoE `ffn_gate_inp` y pesos `shared_expert`) y comprime unicamente la capacidad "fria". El autor afirma que la conversion conserva las puntuaciones del checkpoint padre FP8 dentro del ruido de medicion.

El modelo esta disenado para ejecutarse de forma nativa en Apple Silicon mediante mlx, mlx-lm y mlx-vlm, y tambien esta disponible en LM Studio. Existe una escalera de cuantizaciones GGUF protegida por CKA para despliegue en CUDA, Linux y Windows a traves de llama.cpp u Ollama. La licencia declarada es Apache 2.0 y los idiomas soportados son ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | Aproximadamente 4 mil millones (denominacion A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX con receta de precision mixta Strata-MLX (routers MoE y shared_expert en BF16/8 bits); escalera GGUF disponible en repo separado |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx; GGUF en repositorio alternativo |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer Mixture of Experts con 25,8 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, con capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text). Sobre ese checkpoint, el autor aplica el fine-tune Tenet-26B-A4B-Gemma4-Unslop-v2, descrito como una intervencion quirurgica de de-refusal y de-slop ejecutada con el motor Lancet. Los datasets empleados en el proceso, segun los metadatos, son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere tecnicas de preferencias contrastivas y RLVR (reinforcement learning con verificacion) orientadas a comportamiento conversacional y tareas SQL de incidentes.

La innovacion tecnica principal de esta ficha es la receta de cuantizacion Strata-MLX: mantiene sin cuantizar los pesos de los routers MoE (`ffn_gate_inp`) y de los expertos compartidos (`shared_expert`) en BF16 o 8 bits, y solo comprime a 4 bits la capacidad menos sensible. El objetivo declarado es preservar el enrutamiento de expertos, que es el punto mas fragil ante una cuantizacion agresiva. El autor indica que las puntuaciones del checkpoint padre FP8 se conservan dentro del ruido de medicion tras la conversion. No se detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat.
- Razonamiento matematico: MATH-500 con 0,87 de exactitud declarada.
- Seguimiento de instrucciones: IFEval estricto de 0,88 a nivel de prompt y 0,91 a nivel de instruccion.
- Vision e image-text-to-text: procesa imagenes junto a texto mediante mlx-vlm (ejemplo de la model card: descripcion de graficos).
- Capacidad multimodal de entrada, no se documenta salida de imagen.
- Multilinguee en ingles, chino y ruso.
- Ajuste especifico para SQL e incidentes (dataset Tenet-Incident-SQL-RLVR), orientado a tareas de AppSec offline.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripcion y analisis de graficos e imagenes tecnicas: el modelo acepta entrada image-text-to-text, por lo que puede recibir una captura de un panel de monitorizacion o un diagrama y generar una descripcion textual o un resumen de tendencias, segun el ejemplo de quickstart de la model card.
- Asistente conversacional local en Apple Silicon: al ejecutarse con mlx y mlx-lm de forma nativa en chips Apple, es adecuado para prototipos de chat privados sin conexion en Mac con memoria unificada suficiente para los aproximadamente 17,2 GB del repositorio.
- Analisis de incidentes de seguridad y consultas SQL: el fine-tune incluye el dataset Tenet-Incident-SQL-RLVR, lo que lo orienta a tareas de triage de incidentes y generacion o revision de consultas SQL en flujos de AppSec offline, integrable con la CLI tenet-lab.
- Evaluacion de instrucciones y formateo estricto: con un IFEval estricto de 0,88 a nivel de prompt, es util en pipelines que exigen cumplimiento literal de restricciones de formato, como generacion de informes estructurados o extraccion de campos.
- Razonamiento matematico asistido: con 0,87 en MATH-500, puede emplearse como tutor o verificador de pasos en problemas de nivel competicion, siempre con supervision humana dado el bajo rendimiento en GSM8K.
- Despliegue en LM Studio para pruebas de investigacion: el modelo esta indexado en LM Studio, lo que permite cargar los pesos MLX de 4 bits y comparar comportamiento frente al checkpoint base sin infraestructura adicional.
- Experimentacion con tecnicas de de-refusal: investigadores interesados en alineacion y edicion de comportamiento pueden usar este modelo como caso de estudio de un fine-tune que elimina rechazos, con las cautelas eticas correspondientes.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos con Tenet OpenEvals sobre el checkpoint padre FP8; el autor afirma que la conversion Strata-MLX 4 bits los conserva dentro del ruido de medicion). No estan verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy (zero-shot) | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

No se han publicado resultados comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 17,2 GB en 4 bits, por lo que se necesita al menos esa cantidad mas overhead de contexto y cache KV; en la practica, se recomienda disponer de 20-24 GB libres.
- Plataforma objetivo principal: Apple Silicon con memoria unificada (serie M con 24 GB o mas, preferiblemente 32 GB o superior para contextos largos).
- GPU NVIDIA: esta version MLX no esta pensada para CUDA; para A100, H100 o RTX se debe usar la escalera GGUF del repositorio Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF.
- Cabe en GPU de consumo: si, en el caso de Mac con memoria unificada suficiente; en GPU dedicada consumer (por ejemplo RTX 4090 de 24 GB) solo mediante la version GGUF cuantizada.
- Opciones de despliegue: mlx, mlx-lm, mlx-vlm, LM Studio (busqueda por nombre del modelo); llama.cpp, Ollama y vLLM para la variante GGUF o el checkpoint padre.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit | 25,8 B totales / ~4 B activos | no disponible | IFEval 0,88; MATH-500 0,87; MMLU-Pro 0,25 | Apache 2.0 | Hugging Face, LM Studio, GGUF en repo aparte |
| google/gemma-4-26B-A4B-it (base) | 25,8 B totales / ~4 B activos | no disponible | no disponible en esta ficha | Gemma (terminos propios del base; el derivado declara Apache 2.0) | Hugging Face |
| Tenet-26B-A4B-Gemma4-Unslop-v2 (padre FP8) | 25,8 B totales / ~4 B activos | no disponible | mismos valores declarados que esta version | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos base o padre en la informacion proporcionada para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El proceso de de-refusal elimina deliberadamente los rechazos del modelo base; esto puede facilitar la generacion de contenido danino y exige salvaguardas externas en produccion.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el propio model-index los marca como `verified: false`.
- Rendimiento bajo en GSM8K (0,43 estricto) y MMLU-Pro (0,25), muy por debajo de lo esperado en un modelo de este tamano; conviene validar en el dominio propio antes de desplegar.
- GPQA Diamond de 0,32 indica capacidad limitada en preguntas cientificas de nivel experto.
- Idiomas limitados a ingles, chino y ruso; no se declara soporte de castellano.
- La cuantizacion a 4 bits, aunque sea de precision mixta, introduce degradacion respecto al checkpoint FP8; el autor la situa dentro del ruido de medicion, pero no aporta comparacion detallada por tarea.
- La licencia del derivado se declara Apache 2.0, pero el modelo base es google/gemma-4-26B-A4B-it, sujeto a los terminos de Gemma; conviene revisar la compatibilidad para uso comercial.
- El proyecto es un laboratorio independiente de una sola persona, con 285 descargas y 0 likes en el momento de la consulta; el soporte y la mantenibilidad son limitados.
- No se documenta la longitud de contexto, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version GGUF para CUDA/Linux/Windows: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: doi:10.5281/zenodo.24845085
