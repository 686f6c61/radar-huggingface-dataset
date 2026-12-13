# AsystemAReno/AReno-Jev-4B

## Resumen

AReno-Jev-4B es un adaptador LoRA de tipo "decision model" construido sobre Qwen/Qwen3.5-4B y afinado con el framework AReno del proyecto inclusionAI. No es un modelo generativo al uso: su funcion es puntuar un conjunto de candidatos frente a un estado o contexto dado y devolver probabilidades, lo que lo convierte en un componente de evaluacion y seleccion dentro de pipelines mas amplios. Soporta tres tipos de pregunta: `choice` (elegir entre opciones), `noul` (si/no) y `score` (puntuacion directa).

El modelo se distribuye exclusivamente como adaptador LoRA (repo de 0,2 GB), por lo que requiere descargar por separado el modelo base Qwen3.5-4B y fusionar los pesos antes de servirlo. Una particularidad tecnica relevante es que las capas de atencion completa usan atencion bidireccional tanto en entrenamiento como en inferencia, mientras que las capas de atencion lineal de Qwen3.5 conservan su comportamiento original; el script de fusion fija `text_config.is_causal=false` en la configuracion del modelo fusionado.

Su interes actual reside en que ofrece un enfoque poco habitual (scoring de candidatos en lugar de generacion libre) empaquetado con soporte para CUDA y MLX, despliegue via SGLang y un endpoint dedicado `/v1/systemone` que admite hasta 255 opciones por pregunta. La licencia Apache 2.0 facilita su integracion comercial, aunque el ecosistema (libreria `areno`, benchmark JevBench) es todavia muy de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Qwen3.5: capas de atencion completa + capas de atencion lineal), con atencion bidireccional en las capas de atencion completa |
| Parametros totales | 4B (heredados del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (valor usado en los comandos de servicio y entrenamiento) |
| Tipos de cuantizacion | QLoRA en entrenamiento (CUDA); q4 en entrenamiento (MLX); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere fusion con el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, una arquitectura hibrida que combina capas de atencion completa con capas de atencion lineal. Sobre esa base se aplica un afinado LoRA (rank 16, alpha 32, learning rate 2e-4, contexto maximo de 4096 tokens, 1 epoch en los ejemplos de la model card) mediante el framework AReno. La innovacion clave es el uso de atencion bidireccional en las capas de atencion completa: el modelo no procesa la entrada de forma causal, sino que ve el prompt completo de una vez, lo que encaja con su tarea de puntuar candidatos frente a un estado dado. Las capas lineales mantienen el comportamiento causal original del modelo base.

El entrenamiento se realiza sobre pares de estado y preguntas con candidatos, con el objetivo de producir probabilidades calibradas sobre las opciones. La model card reporta QLoRA sobre CUDA y cuantizacion q4 sobre MLX como opciones de reentrenamiento. No se especifica el volumen de datos de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El despliegue se apoya en SGLang (probado con la version 0.5.23) con backend FlashInfer y `chunked-prefill-size -1`, o bien en el servidor propio de AReno con soporte `--bi-attn` sobre CUDA o MLX.

## Capacidades

- Puntuacion de candidatos: dado un estado y una pregunta de tipo `choice`, devuelve probabilidades sobre hasta 255 opciones.
- Preguntas de tipo `noul` (si/no): evaluacion binaria de una condicion sobre el estado.
- Preguntas de tipo `score`: asignacion de una puntuacion directa.
- Calibracion de probabilidades: la model card reporta una metrica de calibracion de 81,29 en JevBench231.
- Razonamiento sobre estados textuales: interpreta contexto en lenguaje natural (por ejemplo, horarios y duraciones) para resolver la seleccion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa; el modelo esta pensado como componente de decision dentro de un sistema mayor.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales: atencion bidireccional en capas completas, endpoint dedicado `/v1/systemone`, soporte de backend MLX para Mac y CUDA para GPU.

## Casos de uso

- Seleccion de respuestas en pipelines RAG: tras recuperar varios fragmentos o respuestas candidatas, el modelo puntua cada una contra la consulta del usuario y devuelve la mas probable, aprovechando su calibracion reportada.
- Enrutamiento de decisiones en agentes: dado el estado de una conversacion o de un sistema, el modelo evalua opciones discretas (herramienta A o B, escalar o no escalar) y devuelve probabilidades que el orquestador puede usar con umbrales.
- Validacion de condiciones en automatizacion: preguntas de tipo `noul` permiten comprobar si un estado cumple una condicion (por ejemplo, si una solicitud cumple los requisitos) sin generar texto libre.
- Clasificacion con candidatos acotados: cualquier tarea de clasificacion se puede formular como pregunta `choice` con las etiquetas como opciones, con hasta 255 alternativas por consulta.
- Puntuacion de calidad o relevancia: preguntas de tipo `score` para ordenar resultados de busqueda, respuestas generadas o candidatos en un sistema de recomendacion.
- Evaluacion y anotacion asistida: uso como juez automatico de respuestas en experimentos de investigacion, con probabilidades calibradas en lugar de etiquetas duras.
- Despliegue en estaciones Mac: el backend MLX permite ejecutar el modelo fusionado en hardware Apple Silicon para prototipado local sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre JevBench231 (231 tareas publicas, CLI oficial, SGLang FlashInfer, protocolo de etiquetas por defecto, temperatura 1):

| Metrica | Valor |
|---|---|
| Aciertos | 190/231 |
| Precision | 82,25% |
| Capability | 69,05 |
| Intelligence | 56,80 |
| Calibration | 81,29 |

La model card indica que la puntuacion Capability O1S publica se calculo a partir de las predicciones y que la comparativa con modelos abiertos de clase 4B procede de la tabla Capability de la pagina de JevBench (v1.8.15, 17 de noviembre de 2026). No se proporcionan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos en bfloat16 un modelo de 4B requiere del orden de 8-10 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica backend CUDA con SGLang y FlashInfer.
- Compatibilidad con GPU de consumo: probable en GPUs con suficiente VRAM para un modelo de 4B, pero no confirmado por el autor.
- Opciones de despliegue: SGLang (`sglang serve` con `--attention-backend flashinfer`), servidor AReno (`areno serve --sgl-jev --bi-attn`) con backend CUDA o MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Benchmark reportado |
|---|---|---|---|---|---|
| AReno-Jev-4B | 4B | 4096 | Decision model (LoRA sobre Qwen3.5-4B) | Apache 2.0 | JevBench231: 82,25% precision, Capability 69,05 |
| Qwen3.5-4B (base) | 4B | no disponible | LLM generativo | no disponible en la informacion | no disponible |
| Otros modelos abiertos de clase 4B en JevBench | 4B | no disponible | no disponible | no disponible | Referenciados en la tabla Capability de JevBench, sin cifras concretas en la informacion |

La model card menciona una comparativa grafica con modelos abiertos de clase 4B del ranking de JevBench, pero no se incluyen los valores numericos de esos competidores en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo: solo devuelve probabilidades sobre candidatos; no puede producir texto libre ni mantener conversaciones.
- Requiere fusion previa con el modelo base Qwen3.5-4B; el repositorio solo contiene el adaptador LoRA.
- El contexto maximo documentado es de 4096 tokens, insuficiente para documentos largos.
- La atencion bidireccional obliga a fijar `text_config.is_causal=false`; usar la configuracion por defecto puede producir resultados incorrectos.
- El limite de 255 opciones en `choice` depende de un tokenizer compatible; superarlo puede fallar.
- No se declaran idiomas soportados, por lo que el rendimiento fuera del ingles es incierto.
- El ecosistema AReno y el benchmark JevBench son de nicho y poco contrastados; las metricas reportadas no son comparables con benchmarks estandar.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un modelo de scoring, el riesgo se traslada a probabilidades mal calibradas en dominios fuera de la distribucion de entrenamiento.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar la licencia del modelo base Qwen3.5-4B antes de desplegar en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AsystemAReno/AReno-Jev-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Framework AReno: https://github.com/inclusionAI/AReno
- Pagina de JevBench: https://benchmarkheaven.com/jev-models
