# AMAImediacom/Inkling-2-Mini-FP16-MLX-4bit

## Resumen

Inkling-2-Mini-FP16-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Inkling-2-Mini de Thinking Machines, preparada por AMAImediacom para su ejecucion local en macOS sobre Apple Silicon (chips M1 y posteriores) mediante MLX y Metal. No se trata de una conversion generica BF16 a 4 bits: los pesos no cuantizados, escalas y sesgos conservan la precision del modelo original donde el convertidor de origen produjo FP16, mientras que los pesos cuantizados usan almacenamiento afin de 4 bits con descompresion al vuelo en MLX.

El modelo pertenece a la arquitectura Inkling2LoopForConditionalGeneration, segun la configuracion incluida, y la cuantizacion declarada en `config.json` es de 4 bits con `group_size=16`. El paquete pesa 16 GB repartidos en cuatro shards de safetensors, un tamano que encaja en equipos Apple con 32 GB o mas de memoria unificada, pero no en configuraciones mas modestas.

Su relevancia es practica: ofrece una variante ejecutable con `mlx_lm` para portatiles y escritorios Mac sin acceso a GPUs dedicadas ni a entornos CUDA, y hereda la licencia Apache 2.0 del repositorio original. El modelo apenas tiene traccion (109 descargas y 0 likes en el momento de la consulta) y la informacion publicada sobre capacidades concretas es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (se desconoce si es transformer, MoE o hibrida; el tipo "loop" sugiere mecanismos de reutilizacion de capas, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group_size=16; tensores no cuantizados, escalas y sesgos en FP16/BF16/FP32 segun el shard |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (heredada de thinkingmachines/Inkling-2-Mini) |
| Formato de pesos | safetensors (4 shards) y configuracion MLX (`mlx`, `hf_quant_config.json`) |

Datos adicionales del paquete: 17 archivos en el directorio raiz, 16 GB de tamano de carpeta (19.2 GB de tamano de repo en Hugging Face), `config.json` con dtype `float16`, y recuento de dtypes en las cabeceras de safetensors: BF16=24, F16=1148, F32=133, U32=250, U8=72.

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible procede de la configuracion del paquete: la clase `Inkling2LoopForConditionalGeneration`, integrada en la libreria `mlx`. El sufijo "Loop" y la tipologia "ConditionalGeneration" apuntan a un modelo con alguna forma de bucle o reutilizacion de bloques y con condicionamiento de entrada, pero no se publican numero de capas, dimension de atencion, tipo de atencion ni si emplea mezcla de expertos.

No hay datos sobre el procedimiento de entrenamiento del modelo original: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF, DPO o cualquier otra fase de alineamiento. Tampoco se documenta en esta ficha si el modelo original incorpora vision, audio o solo texto; los archivos `processor_config.json` y los tags de pipeline ausente impiden confirmarlo. La cuantizacion si esta documentada: 4-bit affine con `group_size=16`, sin conversion silenciosa de dtypes, manteniendo los tensores no cuantizados en su precision de origen.

## Capacidades

- Generacion de texto autoregresiva mediante el cargador `mlx_lm.load` y `generate`, segun la model card.
- Plantilla de chat incluida (`chat_template.jinja`), lo que permite uso conversacional multi-turno en formatos compatibles con la plantilla del modelo original.
- Candidato a uso en pipelines de audio o TTS segun la propia model card, que menciona cargadores `mlx_audio` para arquitecturas `Inkling2LoopForConditionalGeneration`, sin especificar si esto aplica a este checkpoint concreto.
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.
- Capacidades multilingues: no disponibles (no se enumeran idiomas).
- Vision, audio o capacidades multimodales: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Inferencia local en portatiles Mac: cargar el paquete con `mlx_lm.load` en un Mac con Apple Silicon de 32 GB o mas de memoria unificada y ejecutar generacion de texto sin GPU dedicada ni CUDA.
- Evaluacion comparativa de cuantizaciones: usar esta variante 4-bit frente al modelo base de Thinking Machines para medir degradacion de calidad frente a ahorro de memoria en tareas propias.
- Prototipado de asistentes conversacionales en escritorio: la plantilla de chat incluida permite montar un bucle de conversacion multi-turno local dentro de una aplicacion macOS, sin enviar datos a la nube.
- Investigacion sobre mecanismos "loop": si el modelo usa realmente reutilizacion de capas, este checkpoint facilita reproducir experimentos de coste computacional y profundidad efectiva en hardware consumer.
- Despliegue en entornos sin CUDA: organizaciones con flotas Mac que necesitan ejecutar un LLM en local para documentos sensibles pueden usar MLX como runtime alternativo a llama.cpp o vLLM.
- Banco de pruebas de pipelines de audio o dubbing: la model card vincula el paquete a la plataforma NOESIS de automatizacion de doblaje multilingue; puede emplearse como pieza de prueba en flujos `mlx_audio` si la arquitectura lo confirma.
- Formacion y reproduccion academica: al ser Apache 2.0 y estar empaquetado en safetensors, sirve como base para experimentos de cuantizacion y estudios de precision numerica con mezclas de dtypes en un mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: el paquete ocupa 16 GB en disco; en memoria unificada de Apple Silicon se necesita un margen adicional para el contexto KV, por lo que un Mac con 32 GB de RAM unificada es el minimo realista y 64 GB da holgura.
- GPUs compatibles: exclusivamente Apple Silicon con Metal (M1, M1 Max, M2, M3, M4 y variantes), segun la model card, que menciona M1 Max como referencia; no es ejecutable en GPUs NVIDIA por el formato MLX.
- Cabe en GPU consumer: si, en Mac consumer con 32 GB o mas de memoria unificada; no cabe en Mac de 16 GB ni en GPUs dedicadas de 12 GB sin conversion a otro formato.
- Opciones de despliegue: `mlx_lm` para modelos de texto y `mlx_audio` para pipelines de audio/TTS; no requiere copia GGUF adicional. No es compatible directamente con vLLM, TGI ni Ollama sin reconvertir los pesos.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: 16-19,2 GB segun se mida el directorio o el repositorio en Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-FP16-MLX-4bit (este) | no disponible | no disponible | 4-bit affine, group_size=16 | MLX (Apple Silicon) | Apache 2.0 | Hugging Face, 109 descargas |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | pesos originales | no disponible | Apache 2.0 | Modelo base en HF |
| Alternativas comparables del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria y no se identifican en la informacion proporcionada alternativas equivalentes de Thinking Machines.

## Limitaciones y advertencias

- Alcance unico Apple Silicon: al ser un formato MLX, no se puede usar en CUDA, en CPUs Linux ni en entornos Windows; requiere macOS con Apple Silicon.
- Mezcla de dtypes: los tensores no son exclusivamente FP16; el propio autor advierte que las cabeceras contienen BF16, F16, F32, U32 y U8. No hay conversion silenciosa, pero el comportamiento numerico puede diferir del modelo base.
- Riesgo de alucinacion: no cuantificado ni documentado; al no haber benchmarks publicados no existe evidencia de calidad tras la cuantizacion 4-bit.
- Sesgos conocidos: no disponibles; no se documenta composicion del dataset ni evaluaciones de sesgo.
- Idiomas: no se enumeran. La vinculacion con una plataforma de doblaje multilingue en la model card no acredita capacidad multilingue del checkpoint.
- Licencia: Apache 2.0 heredada, pero sin garantia explicita por parte del empaquetador; los autores originales retienen los derechos sobre pesos y arquitectura.
- Traccion minima y soporte: 109 descargas, 0 likes, sin informes de uso; el autor declara que las cuantizaciones se financian con donaciones, lo que hace incierto el mantenimiento a largo plazo.
- Empaquetado en la nube con discos de una sola region: el paquete tiene 16 GB y una carga lenta desde Hugging Face; conviene descargar y conservar copia local.
- Uso comercial: la licencia Apache 2.0 lo permite en principio, pero no se han publicado condiciones de uso responsables, evaluaciones de seguridad ni limitaciones de despliegue del modelo base.
- El sufijo "FP16" del nombre no debe interpretarse como pureza de precision: es una generacion de paquetes, no una garantia de dtypes.

## Enlaces

- Repositorio del paquete: https://huggingface.co/AMAImediacom/Inkling-2-Mini-FP16-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Organizacion AMAImedia: https://www.amaimedia.com
- Perfil del empaquetador: Ilia Bolotnikov (responsable del paquete NOESIS / AMAImedia)
- Boosts y donaciones del autor (enlaces de la model card): boosty.to/amaimediacom, donatex.gg, donationalerts.com
