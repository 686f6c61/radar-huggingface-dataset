# divinetribe/Hermes-4-14B-abliterated-4bit-mlx

## Resumen

Hermes-4-14B-abliterated-4bit-mlx es una cuantizacion de 4 bits en formato MLX del modelo Babsie/Hermes-4-14B-BF16-abliterated, publicada por el usuario divinetribe (Matt Macosko) para inferencia local en Apple Silicon. El modelo subyacente combina la arquitectura Qwen3 de Alibaba con el post-entrenamiento de instrucciones de Hermes 4 de NousResearch, y sobre esa base se aplica una ablacion de la direccion de rechazo (abliteration) segun el metodo de Arditi et al. (2024). El resultado es un modelo de 14.768.307.200 parametros que ocupa unos 8,3 GB en disco y esta pensado para ejecutarse en Macs con 16 GB de memoria unificada o mas.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 14B con capacidad de tool calling y salida estructurada completamente en local, sin claves de API ni telemetria, a traves de mlx-lm y de un servidor compatible con la API de OpenAI. La cuantizacion es afina de 4 bits con group size 64, en dos shards de safetensors (5,35 GB y 2,95 GB), y hereda sin cambios la ventana de contexto de 40.960 tokens del Hermes 4 14B original.

Conviene subrayar que este repositorio no aporta mejoras de capacidad respecto al modelo base: es una conversion de formato y precision. La abliteration suprime la direccion de rechazo, no incrementa las habilidades del modelo, y el autor lo advierte explicitamente. La licencia declarada es Apache 2.0, heredada de la familia Hermes 4 / Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 con post-entrenamiento Hermes 4 |
| Parametros totales | 14.768.307.200 (~14,77 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (~40 K), heredada del Hermes 4 14B |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX); el base existe en BF16 (~28 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dos shards: 5,35 GB + 2,95 GB) |
| Tamano en disco | ~8,3 GB |
| Libreria de inferencia | mlx-lm (conversion realizada con mlx-lm 0.31.2) |
| Modelo base | Babsie/Hermes-4-14B-BF16-abliterated |
| Tokenizer y plantilla de chat | Qwen3 (heredados) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3, sobre el que NousResearch aplico su post-entrenamiento Hermes 4. Esa fase de post-entrenamiento es la que aporta el comportamiento orientado a instrucciones, uso de herramientas y salida estructurada, mientras que la arquitectura y el tokenizer provienen de Qwen3. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO en la fase Hermes; esos datos corresponden al modelo base y no se reproducen en esta ficha.

La innovacion tecnica diferencial de este repositorio es doble. Por un lado, la abliteration aplicada por Babsie sobre los pesos BF16: se proyecta fuera la direccion de rechazo identificada en el espacio de activaciones, de modo que el modelo deja de anticipar negativas ante peticiones benignas pero incomodas, sin eliminar capacidades. Por otro, la conversion a MLX 4-bit affine con group size 64 realizada por divinetribe con mlx-lm 0.31.2, que reduce la huella de ~28 GB en BF16 a ~8,3 GB y permite ejecucion nativa y acelerada en Apple Silicon. No se documentan en la informacion disponible tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Seguimiento de instrucciones con el formato de chat de Qwen3 (plantilla `apply_chat_template`).
- Tool calling y function calling, heredados del post-entrenamiento Hermes 4.
- Salida estructurada, adecuada para integraciones que requieren JSON u otros formatos fijos.
- Razonamiento multi-paso y uso como agente local, segun el caso de uso documentado en claude-code-local.
- Generacion de codigo y asistencia a la programacion dentro de flujos de agente.
- Modo sin rechazos ante peticiones benignas pero delicadas, gracias a la abliteration.
- Despliegue local mediante servidor compatible con la API de OpenAI (`mlx_lm.server`).
- Capacidades multimodales: no disponibles en esta variante (existe una linea Qwen3-VL separada en la coleccion del autor).
- Capacidades de audio: no disponibles.
- Soporte multilingue: limitado al ingles segun la model card.

## Casos de uso

- Asistente de programacion en local sobre Mac: el modelo se integra en claude-code-local mediante la variable `MLX_MODEL` y un servidor MLX nativo de la API de Anthropic, de forma que Claude Code opera sin conexion a la nube. Es adecuado porque soporta tool calling y el contexto de 40 K cubre sesiones de edicion de varios ficheros.
- Automatizacion de agentes con tool calling: al exponer un endpoint `/v1/chat/completions` compatible con OpenAI, cualquier SDK cliente puede orquestar llamadas a funciones, lectura de ficheros o ejecucion de comandos en un pipeline local, sin coste por token.
- Procesamiento de documentos sensibles bajo NDA: el autor ofrece la linea AirGap AI para flujos legales y sanitarios; al ejecutarse en el dispositivo no hay telemetria ni salida de datos, lo que encaja con requisitos de confidencialidad estrictos.
- Prototipado rapido de aplicaciones conversacionales: con `mlx_lm.server` se levanta un backend compatible con OpenAI en el puerto 8080 en minutos, util para validar prompts, plantillas y flujos antes de migrar a produccion.
- Generacion de codigo en tareas de refactorizacion acotadas: el modelo puede recibir fragmentos de codigo y devolver parches estructurados, apoyandose en su entrenamiento Hermes para el formato de salida y en el contexto de 40 K para mantener varios ficheros en memoria.
- Experimentacion en investigacion sobre alineacion y rechazo: al estar ablacionado, sirve para estudiar como varia el comportamiento del modelo ante peticiones limite en comparacion con el Hermes 4 original, sin necesidad de infraestructura de GPU.
- Ejecucion de multiples modelos simultaneos en maquinas de 64 GB o mas: al ocupar solo ~8 GB, un Mac de gama alta puede mantener este modelo junto a otros de la coleccion del autor y enrutar peticiones segun la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas frente a otros modelos, y esta ficha no incorpora numeros que no esten documentados.

## Requisitos de hardware

- VRAM o memoria unificada estimada: ~8,3 GB de pesos en disco; en la practica el autor indica que funciona comodamente en un Mac de 16 GB y con holgura en equipos de 32 GB o mas.
- GPU recomendadas: exclusivamente Apple Silicon (serie M). El formato MLX no esta pensado para CUDA; para GPU NVIDIA habria que recurrir a otras cuantizaciones del modelo base.
- Cabe en GPU de consumo: si, en Macs con 16 GB de memoria unificada o superior. No aplica a tarjetas graficas dedicadas convencionales por el formato MLX.
- Opciones de despliegue: `mlx-lm` en Python, `mlx_lm.server` como servidor compatible con OpenAI, y la integracion con claude-code-local mediante `scripts/start-mlx-server.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor solo afirma que la conversion esta "tuned for fast on-device inference" y que "flies on 32 GB+", sin cifras de tokens por segundo.

## Comparativa con modelos similares

La model card incluye una tabla de la propia linea del autor que permite comparar dentro del mismo ecosistema MLX ablacionado:

| Modelo | Disco | Parametros | Uso recomendado |
|---|---|---|---|
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx | ~75 GB | 71 B | Razonamiento mas exigente, Macs de 96 GB o mas |
| gemma-4-31b-it-abliterated-4bit-mlx | ~16 GB | 31 B | Programacion diaria, Macs de 32 GB o mas |
| Hermes-4-14B-abliterated-4bit-mlx (este) | ~8 GB | 14 B | Macs de 16 GB, tool use, seguimiento de instrucciones |

Frente a alternativas fuera de esa coleccion, la informacion disponible no aporta comparaciones de rendimiento ni de contexto con otros modelos de tamano similar, por lo que no es posible establecer una comparativa cuantitativa con ellos.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo; el modelo puede responder a peticiones que el Hermes 4 original declinaria. El usuario asume el papel de moderador y debe aplicar sus propios filtros en produccion.
- No es una mejora general de capacidades: la supresion del rechazo no incrementa el rendimiento en tareas de razonamiento, codigo o matematicas.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual en la informacion disponible, por lo que debe asumirse el riesgo habitual en modelos de 14B.
- Cobertura idiomatica limitada al ingles segun la model card; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Ventana de contexto de 40 K, suficiente para muchas tareas pero inferior a la de modelos mas recientes con contextos de 128 K o superiores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor recuerda que se mantienen las obligaciones de las licencias upstream de Hermes 4 y Qwen3; conviene revisarlas antes de un despliegue comercial.
- Dependencia exclusiva de Apple Silicon y de mlx-lm: no hay pesos GGUF ni safetensors estandar en este repositorio, lo que limita el despliegue a Macs.
- La cuantizacion a 4 bits puede degradar ligeramente la calidad respecto al BF16 del modelo base; no se documenta la magnitud de esa perdida.
- El repositorio es una conversion de terceros, no una publicacion oficial de NousResearch ni de Alibaba; la trazabilidad de los pesos depende del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Hermes-4-14B-abliterated-4bit-mlx
- Modelo base ablacionado en BF16: https://huggingface.co/Babsie/Hermes-4-14B-BF16-abliterated
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Perfil de Hugging Face del autor: https://huggingface.co/divinetribe
- Coleccion Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Organizacion NousResearch en Hugging Face: https://huggingface.co/NousResearch
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen
- Perfil de Babsie en Hugging Face: https://huggingface.co/Babsie
- Portal de software del autor: https://nicedreamzwholesale.com/software/
- Linea AirGap AI: https://nicedreamzwholesale.com/airgap/
