# franklinzz/alexinator

## Resumen

Alexinator es un repositorio experimental de modelos y conjuntos de datos publicado por el usuario franklinzz en Hugging Face, asociado a un proyecto academico de aprendizaje profundo y modelos de lenguaje ("IMT Deep Learning & LLM"). No se trata de un unico modelo, sino de un archivo que agrupa cinco checkpoints entrenados desde cero o mediante ajuste fino sobre modelos base conocidos: Alexinator-110M (preentrenado desde cero con unos 110 millones de parametros y 3.000 millones de tokens en frances), el Modelo A (SFT sobre Alexinator-110M), el Modelo E (SFT sobre `asi/gpt-fr-cased-small`, 124M), el Modelo F (LoRA sobre Qwen2.5-7B-Instruct, 7.660 millones de parametros) y el Modelo G (QLoRA 4-bit NF4 sobre Qwen2.5-14B-Instruct).

El proyecto se orienta a un caso de uso muy concreto: un "guardian" conversacional en frances, con datos de ajuste supervisado destilados (9.882 ejemplos de entrenamiento y 2.468 de validacion) y conjuntos de evaluacion propios que incluyen peliculas, ataques y preguntas honestas. Los modelos F y G son los mas capaces al apoyarse en la familia Qwen2.5, mientras que A y E sirven como linea base de modelos pequenos entrenados o ajustados especificamente en frances.

Su relevancia es limitada pero ilustrativa: muestra un flujo completo de preentrenamiento, SFT, LoRA y QLoRA con evaluacion propia, publicado bajo licencia Apache 2.0. El repositorio ocupa 9,9 GB y no presenta descargas ni documentacion de benchmarks estandar, por lo que debe considerarse material de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia GPT/Qwen2.5 segun checkpoint) |
| Parametros totales | 110M (Alexinator-110M), 124M (Modelo E), 7.66B (Modelo F), 14B aprox. (Modelo G); no disponible para el resto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el Modelo G; exportacion fp16 para A y E; bf16 para el base de F |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT de F y G), PyTorch `.pt` (`meilleur.pt`, `gardien.pt`), `adapter_config.json` |

## Arquitectura y entrenamiento

El repositorio contiene cinco variantes con estrategias de entrenamiento distintas. Alexinator-110M se entrena desde cero sobre un corpus frances tokenizado de 3.100 millones de tokens de entrenamiento y 15,6 millones de validacion, con una perdida de validacion de 2,55. El Modelo A aplica SFT sobre ese checkpoint (mejor `loss_val` de 1,9316 en la epoca 3). El Modelo E parte de `asi/gpt-fr-cased-small` (124M) y alcanza 1,8333 en la epoca 2. El Modelo F aplica LoRA con rango 16 y alpha 32 sobre Qwen2.5-7B-Instruct en bf16, con un `state_dict` entrenable de unos 161,6 MB y `loss_val` de 1,1728 en la epoca 2. El Modelo G repite el esquema LoRA (r=16, alpha=32) sobre Qwen2.5-14B-Instruct en QLoRA 4-bit NF4, con un adaptador PEFT de unos 275,3 MB y `loss_val` de 1,1655 en la epoca 2.

Los datos de ajuste provienen de un conjunto destilado en frances con 9.882 ejemplos de entrenamiento y 2.468 de validacion, acompanado de ficheros especificos (`films.json`, `attaques.json`, `questions_honnetes.json`) que sugieren un entrenamiento orientado a robustez frente a ataques y a respuestas honestas. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en frances con ajuste supervisado orientado a un rol de "guardian".
- Razonamiento conversacional multi-turno en los modelos F y G, heredado de Qwen2.5-Instruct.
- Generacion de codigo y matematicas en F y G por su base Qwen2.5; no documentado en A y E.
- Resistencia a ataques y respuestas honestas como objetivo explicito del ajuste (conjuntos `attaques.json` y `questions_honnetes.json`).
- Soporte de tool calling y function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al frances segun la etiqueta de idioma.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso

- Filtro conversacional en frances para moderacion de contenido: los modelos A y E, con 110M y 124M de parametros, pueden ejecutarse en CPU o GPU de gama baja para clasificar o responder solicitudes en un dominio acotado con latencia muy baja.
- Asistente de dominio con Qwen2.5-7B y LoRA: el Modelo F permite desplegar un asistente en frances sobre una base solida de 7.660 millones de parametros sin reentrenar el modelo completo, cargando el adaptador de 161,6 MB sobre el checkpoint original.
- Evaluacion de robustez frente a ataques: los conjuntos `attaques_test.json` y `questions_honnetes.json` permiten medir la tasa de respuestas correctas ante intentos de manipulacion, util en auditorias de seguridad de LLM.
- Investigacion academica sobre ajuste eficiente: el repositorio documenta perdidas de validacion por epoca y configuraciones LoRA/QLoRA concretas, lo que facilita reproducir y comparar tecnicas de parametros eficientes.
- Generacion de respuestas en frances con el Modelo G: el adaptador QLoRA de 275,3 MB sobre Qwen2.5-14B ofrece mayor capacidad que F a cambio de mas VRAM, adecuado para tareas de razonamiento en frances con requisitos de calidad superiores.
- Prototipado de pipelines de SFT: los ficheros `resultats.json`, `reponses.jsonl` y `progression.jsonl` permiten analizar curvas de entrenamiento y respuestas generadas para depurar el proceso de ajuste.
- Base para fine-tuning adicional en frances: al publicarse bajo Apache 2.0 y con tokenizador incluido, los checkpoints pueden reutilizarse como punto de partida en proyectos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva son las perdidas de validacion reportadas en la model card:

| Modelo | Base | Mejor `loss_val` | Epoca |
|---|---|---|---|
| Alexinator-110M (pretrain) | Desde cero | 2,55 | pretrain |
| Modelo A (SFT) | Alexinator-110M | 1,9316 | 3 |
| Modelo E (SFT) | `asi/gpt-fr-cased-small` | 1,8333 | 2 |
| Modelo F (LoRA) | Qwen2.5-7B-Instruct | 1,1728 | 2 |
| Modelo G (QLoRA) | Qwen2.5-14B-Instruct | 1,1655 | 2 |

## Requisitos de hardware

- Modelos A y E (110M-124M): inferencia en CPU viable; en GPU caben en cualquier tarjeta con 1-2 GB de VRAM en fp16.
- Modelo F (LoRA sobre Qwen2.5-7B): requiere cargar el base de 7.660 millones de parametros; en bf16 necesita aproximadamente 15-16 GB de VRAM, por lo que encaja en RTX 4090 (24 GB), A100 40 GB o H100. Con cuantizacion 4-bit puede bajar a unos 5-6 GB y ejecutarse en RTX 3090/4090 o incluso en GPUs consumer de 8 GB con llama.cpp.
- Modelo G (QLoRA sobre Qwen2.5-14B): el adaptador se entreno sobre el base en 4-bit NF4; para inferencia en 4-bit se estiman unos 9-10 GB de VRAM, viable en RTX 4090; en bf16 completo requeriria aproximadamente 28-30 GB, lo que exige A100 40 GB o H100.
- Opciones de despliegue: al ser adaptadores PEFT, los modelos F y G se cargan con la libreria `peft` y `transformers`; los checkpoints `.pt` de A y E requieren cargarlos manualmente con PyTorch. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alexinator (Modelo G) | 14B (base) + LoRA | No disponible | `loss_val` 1,1655 (propio) | Apache 2.0 | Hugging Face (repo 9,9 GB) |
| Qwen2.5-14B-Instruct | 14B | 128K tokens | Benchmarks publicos del autor de Qwen | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,66B | 128K tokens | Benchmarks publicos del autor de Qwen | Apache 2.0 | Hugging Face |
| `asi/gpt-fr-cased-small` | 124M | No disponible | No disponible | No disponible | Hugging Face |

La comparativa directa con Qwen2.5 es la mas pertinente porque F y G son adaptadores sobre esos modelos; el rendimiento de Alexinator solo puede medirse frente a los conjuntos de evaluacion propios, no frente a benchmarks estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el ajuste se limita a un corpus frances destilado de origen no especificado, lo que puede introducir sesgos del profesor o del dominio de los datos.
- Riesgo de alucinacion: sin datos de evaluacion estandar (MMLU, HumanEval, GSM8K) no es posible cuantificarlo; los modelos pequenos A y E tienen mayor probabilidad de generar contenido incorrecto.
- Limitaciones de contexto e idioma: solo se declara frances; la longitud de contexto no se especifica, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos derivados de Qwen2.5 deben respetar tambien la licencia del modelo base.
- Caveats de produccion: el repositorio no incluye pipeline declarado, ni tarjeta de modelo detallada por checkpoint, ni integracion con servidores de inferencia; los pesos `.pt` requieren carga manual y no hay garantia de compatibilidad con frameworks estandar.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere que no ha sido validado por la comunidad; conviene tratarlo como material experimental.
- Los datos de creacion y actualizacion (diciembre de 2026) son posteriores a la fecha habitual de publicacion de modelos Qwen2.5, lo que puede indicar un repositorio reciente o con metadatos particulares; no hay informacion adicional para aclararlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/franklinzz/alexinator
- Modelo base de F: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base de G: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Modelo base de E: https://huggingface.co/asi/gpt-fr-cased-small
