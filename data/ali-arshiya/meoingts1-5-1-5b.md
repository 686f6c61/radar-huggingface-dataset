# ali-arshiya/meoinGTS1.5-1.5B

## Resumen

moeinGTS1.5-1.5B es un ajuste fino mediante LoRA y SFT sobre Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario ali-arshiya en Hugging Face. El autor lo presenta como un modelo ligero orientado a tareas en persa (farsi) y en ingles, pensado para despliegue local eficiente. Se distribuye como adaptador PEFT (con pesos en safetensors y una conversion GGUF en el repositorio), de modo que requiere cargar el modelo base Qwen2.5-1.5B-Instruct para su uso completo.

La relevancia del modelo es limitada pero concreta: cubre el nicho de asistentes conversacionales en persa sobre una base solida y bien documentada como Qwen2.5, con un coste de inferencia muy bajo. La ficha tecnica del autor es escasa y contiene marcadores de plantilla sin rellenar (por ejemplo, referencias genericas a la familia Qwen y una clausula de licencia abierta), por lo que buena parte de las especificaciones deben inferirse del modelo base y de los metadatos del repositorio.

El dato de parametros totales en safetensors (494.032.768) corresponde al adaptador LoRA, no al modelo completo; el modelo base Qwen2.5-1.5B-Instruct tiene aproximadamente 1.540 millones de parametros. El repositorio ocupa 3,0 GB y acumula 176 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5 mil millones (modelo base); 494.032.768 en safetensors del adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible en la model card; el repositorio incluye pesos GGUF |
| Idiomas soportados | persa (farsi) e ingles, segun el autor |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con SFT (supervised fine-tuning) mediante la libreria TRL sobre Qwen2.5-1.5B-Instruct. La arquitectura subyacente es la de Qwen2: un transformer decoder-only con atencion causal, RoPE, normalizacion RMSNorm y sesgo de atencion QKV, en una configuracion de aproximadamente 1,5 mil millones de parametros. El adaptador modifica un subconjunto de las matrices de proyeccion, lo que explica que sus pesos sumen unos 494 millones de parametros y que el repositorio incluya tanto los pesos del adaptador como una exportacion GGUF.

La model card no aporta informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, la mezcla de idiomas ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales ni procesos de decodificacion especulativa. El objetivo declarado es mejorar el comportamiento en persa y en tareas multilingues manteniendo un coste de despliegue bajo.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste instructivo del modelo base.
- Razonamiento basico y respuesta a instrucciones en persa e ingles, segun el autor.
- Generacion de codigo y matematicas elementales, limitada por el tamano de 1,5 mil millones de parametros.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que el ajuste LoRA lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: persa e ingles declarados; el resto de idiomas del modelo base no se confirman.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales en persa para atencion al cliente: el modelo puede gestionar dialogos multi-turno en farsi sobre una base instruct ya alineada, con un coste de inferencia bajo que permite desplegarlo en una sola GPU consumer.
- Traduccion y adaptacion de contenido entre persa e ingles: util para localizar documentacion, correos o interfaces donde se requiere un modelo ligero que quepa en infraestructura modesta.
- Prototipado rapido de chatbots: al ser un adaptador PEFT, permite experimentar con distintos adaptadores sobre el mismo modelo base sin duplicar el almacenamiento de pesos completos.
- Generacion asistida de texto en entornos con recursos limitados: adecuado para portatiles con GPU de 8 GB o para despliegue en CPU mediante los pesos GGUF incluidos.
- Educacion y practica de idiomas: puede generar ejercicios, correcciones o conversaciones guiadas en persa con latencia baja.
- Filtrado y clasificacion de texto en persa: con prompting adecuado, sirve para tareas de extraccion o resumen en pipelines de procesamiento por lotes donde el throughput prima sobre la precision maxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB para los pesos del modelo base de 1,5 mil millones de parametros, mas overhead de activaciones y cache KV (en torno a 4-5 GB en total con contexto moderado).
- Cuantizacion de 8 bits: aproximadamente 1,6 GB de pesos; en 4 bits, en torno a 0,9-1,0 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en centros de datos, A100 o H100 quedan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB de VRAM, especialmente con cuantizacion.
- Opciones de despliegue: transformers con PEFT, llama.cpp u Ollama mediante los pesos GGUF del repositorio, vLLM o TGI tras fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponibles; por tamano, se espera una latencia de decodificacion de decenas de tokens por segundo en GPU consumer y throughput alto en lote con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moeinGTS1.5-1.5B | 1,5 B (adaptador LoRA) | no disponible (base: 32.768) | persa, ingles | Apache 2.0 | Hugging Face, pesos PEFT y GGUF |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | multilingue (incluye persa) | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-3B-Instruct | 3 B | 32.768 tokens | multilingue | Qwen Research License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | principalmente ingles | Apache 2.0 | Hugging Face |

No hay datos de rendimiento publicados para moeinGTS1.5-1.5B que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- La model card es incompleta y contiene plantillas sin rellenar, incluida una referencia generica al modelo base y una clausula de licencia ambigua; conviene verificar la licencia efectiva antes de uso comercial.
- El identificador del ejemplo de codigo de la model card (moeinGTS/moeinGTS1.5-1.5B) no coincide con el ID real del repositorio (ali-arshiya/meoinGTS1.5-1.5B), lo que puede provocar errores de carga.
- No se documentan datos de entrenamiento, por lo que se desconoce el riesgo de sesgos y la calidad del ajuste en persa.
- Riesgo de alucinacion propio de un modelo de 1,5 mil millones de parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- El soporte de tool calling y de agentes no esta garantizado tras el ajuste LoRA.
- El contexto efectivo depende del modelo base; la model card no confirma la ventana soportada.
- El modelo esta pensado para persa e ingles; su rendimiento en castellano u otros idiomas no esta evaluado.
- Al ser un adaptador PEFT, el despliegue requiere fusionar o cargar conjuntamente el modelo base, lo que anade complejidad operativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ali-arshiya/meoinGTS1.5-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria TRL: https://huggingface.co/docs/trl
