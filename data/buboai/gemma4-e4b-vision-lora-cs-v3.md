# BuboAI/gemma4-e4b-vision-lora-cs-v3

## Resumen

`BuboAI/gemma4-e4b-vision-lora-cs-v3` es un adaptador LoRA de precision FP16 publicado por BuboAI sobre el modelo base `google/gemma-4-E4B-it`. No se distribuye como un modelo completo, sino como un adaptador de rango 32 (`r=32`, `scale=1.0000`, `use_rslora=False`) que debe cargarse dinamicamente sobre los pesos del modelo base. El repositorio ocupa 0,4 GB e incluye 516 tensores repartidos en 42 capas, con un tamano unificado de 139,6 MB.

El adaptador esta orientado a tres objetivos concretos: tool calling con esquemas JSON de OpenAI, integracion con Home Assistant (`hyb5`), y citas RAG mediante la convencion `# KNOWLEDGE`, ademas de fluidez nativa en checo (cs) e ingles (en). El autor marca el checkpoint del paso 60 como el mejor estado publicado, con una perdida de evaluacion de 0,9738.

Su relevancia actual radica en que esta empaquetado para ejecutarse en Apple Silicon mediante dos runtimes: `mlx-swift-lm` (a traves de `LoRAContainer`) y `BuboCoreMLRunner` (con `lora_pack` sobre IOSurface en la Neural Engine). Tambien es compatible con la libreria `peft` de Hugging Face, lo que permite cargarlo en entornos Python convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base `google/gemma-4-E4B-it`); rango 32, `scale=1.0000`, `use_rslora=False` |
| Parametros totales | No disponible (el adaptador tiene 516 tensores en 42 capas; el modelo base no especifica cifra en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en FP16; cuantizaciones del modelo base no disponibles |
| Idiomas soportados | Checo (cs) e ingles (en), segun las etiquetas del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptador LoRA); compatible con `mlx`, `coreml` y `peft` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 aplicado sobre `google/gemma-4-E4B-it`, con `scale=1.0000` y sin RSLoRA. El adaptador contiene 516 tensores distribuidos en 42 capas y pesa 139,6 MB en FP16, lo que indica que unicamente se ajustan las matrices de proyeccion de atencion y/o MLP del modelo base, sin modificar el resto de los pesos. El modelo base es un transformer multimodal de la familia Gemma 4 en su variante E4B, orientada a eficiencia; la informacion disponible no detalla el numero exacto de parametros ni la longitud de contexto del base.

El entrenamiento se realizo sobre el dataset `BuboAI/bubo-vlm-sft-v3`, con objetivos de ajuste fino supervisado (SFT) centrados en tool calling con esquemas JSON de OpenAI, integracion con Home Assistant (`hyb5`), citas RAG mediante la convencion `# KNOWLEDGE`, brevedad en modo voz y fluidez en checo e ingles. El autor reporta un mejor checkpoint en el paso 60 con una perdida de evaluacion de 0,9738. No se indica en la informacion disponible si hubo etapas de RLHF, DPO, cantidad de tokens de entrenamiento ni composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento multimodal heredados del modelo base `google/gemma-4-E4B-it` (vision, segun la etiqueta `vision` del nombre del adaptador).
- Tool calling y function calling con esquemas JSON compatibles con la especificacion de OpenAI.
- Integracion con Home Assistant mediante el formato `hyb5`.
- Citas RAG mediante la convencion `# KNOWLEDGE`, pensada para respuestas con trazabilidad documental.
- Modo voz con respuestas breves (Voice Mode brevity), orientado a asistentes por voz.
- Fluidez nativa en checo (cs) e ingles (en).
- Ejecucion en Apple Silicon mediante `mlx-swift-lm` y `BuboCoreMLRunner` (ANE).
- Compatibilidad con `peft` de Hugging Face para carga en Python.

## Casos de uso

- Asistente de voz en checo e ingles: el adaptador esta ajustado para respuestas breves en modo voz, lo que reduce la latencia percibida en asistentes conversacionales por audio y evita respuestas largas innecesarias.
- Automatizacion del hogar con Home Assistant: el formato `hyb5` permite al modelo emitir comandos estructurados para entidades y servicios de Home Assistant, integrandose en flujos de domotica sin postprocesado adicional.
- Agente con tool calling en produccion: al seguir esquemas JSON de OpenAI, puede conectarse a pipelines existentes de function calling sin reescribir el cliente, por ejemplo para consultar APIs internas o bases de datos.
- Respuestas con citas RAG: la convencion `# KNOWLEDGE` facilita que el modelo marque las fuentes recuperadas en un pipeline de generacion aumentada por recuperacion, util en documentacion tecnica o atencion al cliente con trazabilidad.
- Despliegue en aplicaciones nativas de Apple Silicon: gracias a `mlx-swift-lm` y `BuboCoreMLRunner`, el adaptador puede cargarse en apps macOS/iOS que ejecuten inferencia local sobre GPU o Neural Engine, sin depender de la nube.
- Asistente multimodal en checo: para usuarios checos que necesiten descripcion de imagenes o preguntas sobre contenido visual, el adaptador mantiene las capacidades de vision del base y mejora la fluidez en checo.
- Prototipado rapido con `peft`: investigadores que quieran evaluar el efecto del ajuste fino sobre Gemma 4 E4B pueden cargar el adaptador en Python con `peft` y comparar contra el base sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la perdida de evaluacion del checkpoint seleccionado: 0,9738 en el paso 60.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador en si ocupa 139,6 MB en FP16; el requisito real vendra determinado por el modelo base `google/gemma-4-E4B-it` y su cuantizacion.
- GPU recomendadas: no disponibles. El repositorio esta orientado a Apple Silicon (etiquetas `apple-silicon`, `mlx`, `coreml`), por lo que el hardware objetivo son equipos Mac con chip de la serie M.
- Cabe en GPU consumer: no disponible como dato explicito; el empaquetado para MLX y CoreML sugiere ejecucion en Apple Silicon de gama consumer, pero no se especifican modelos concretos.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (`lora_pack` sobre IOSurface en ANE) y `peft` de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este adaptador con alternativas equivalentes, ya que no se han publicado benchmarks ni especificaciones del modelo base en la informacion proporcionada. Como referencia estructural, se compara con el propio modelo base y con adaptadores LoRA genericos:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BuboAI/gemma4-e4b-vision-lora-cs-v3` | Adaptador LoRA (r=32) sobre Gemma 4 E4B | No disponible (adaptador de 139,6 MB) | No disponible | Apache 2.0 | Hugging Face, MLX, CoreML |
| `google/gemma-4-E4B-it` | Modelo base multimodal | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Adaptador LoRA generico con `peft` | Adaptador LoRA | Depende del rango y capas | Heredado del base | Segun autor | Hugging Face |

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autonomo: requiere cargar `google/gemma-4-E4B-it` como base y aplicar el adaptador con el runtime adecuado (`mlx-swift-lm`, `BuboCoreMLRunner` o `peft`).
- No se han publicado benchmarks que cuantifiquen la mejora frente al modelo base; la unica metrica disponible es la perdida de evaluacion (0,9738 en el paso 60), insuficiente para evaluar calidad en produccion.
- Los idiomas declarados son checo e ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- El ajuste esta especializado en tool calling JSON de OpenAI, Home Assistant (`hyb5`), citas `# KNOWLEDGE` y modo voz; fuera de esos dominios el adaptador puede degradar el rendimiento del base o inducir formatos no deseados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para este adaptador.
- La licencia Apache 2.0 del adaptador no cubre necesariamente los terminos del modelo base `google/gemma-4-E4B-it`, cuyas condiciones no se detallan en la informacion disponible; conviene revisar la licencia del base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- La longitud de contexto y el soporte multimodal efectivo tras el ajuste no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/gemma4-e4b-vision-lora-cs-v3
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento citado: `BuboAI/bubo-vlm-sft-v3` (no se proporciona URL directa en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
