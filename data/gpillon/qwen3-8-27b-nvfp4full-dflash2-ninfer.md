# gpillon/Qwen3.8-27B-nvfp4full-dflash2-NInfer

## Resumen

Qwen3.8-27B-nvfp4full-dflash2-NInfer es un artefacto de pesos cuantizados del modelo multimodal Qwen3.8-27B, publicado por el usuario gpillon. No es un checkpoint de Transformers ni un fichero GGUF o safetensors: se distribuye en el formato propietario `.ninfer`, que solo leen los motores ignis y NInfer. El artefacto empaqueta el perfil de cuantizacion `nvfp4full` (pesos y activaciones en NVFP4, es decir, W4A4) junto con el modulo de decodificacion especulativa DFlash2, un drafter de 5 capas con ventana deslizante que se injerto sobre los tensores base originales sin reconvertirlos.

El modelo base, Qwen3.8-27B, es un modelo multimodal de tipo image-text-to-text de la familia Qwen3.8, con una ventana de contexto que este artefacto extiende hasta 1.048.576 tokens mediante escalado YaRN x4. La relevancia de esta publicacion es doble: por un lado, demuestra que es posible servir un modelo de 27B en una sola GPU consumer Blackwell (RTX 5090 o RTX PRO 6000) gracias a la cuantizacion NVFP4; por otro, el fork gpillon/ninfer anade optimizaciones especificas para cargas de trabajo de agentes de codigo, con reutilizacion de prefijo, cache KV en RAM del host y carriles de peticion etiquetados.

El artefacto tiene 19,4 GB, 694 descargas y 5 likes, y se publico bajo licencia Apache 2.0. Esta pensado para despliegues de un solo nodo con una unica tarjeta Blackwell, no para servir en cluster.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificacion especulativa DFlash2 |
| Parametros totales | 27B (heredados del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (YaRN x4); 524.288 con YaRN x2 |
| Tipos de cuantizacion | NVFP4 full (W4A4) en pesos y activaciones; tensores de norma y conv-base en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato nativo de NInfer; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto parte de Qwen3.8-27B, un transformer multimodal que acepta imagen y texto como entrada. Sobre el se aplica una cuantizacion NVFP4 completa (pesos y activaciones a 4 bits en formato de coma flotante de NVIDIA), lo que reduce el peso en disco y en VRAM hasta los 19,4 GB del repositorio. El proceso de cuantizacion se realizo en dos etapas: primero se genero el artefacto v1 (1.259 objetos base) y despues se injerto el modulo DFlash2, compuesto por 66 objetos adicionales (34 matrices de pesos NVFP4 y 32 tensores BF16 de norma y conv-base). Los tensores base son identicos bit a bit a los de la version v1.

DFlash2 es un drafter de decodificacion especulativa de 5 capas con atencion de ventana deslizante, que opera a la anchura oculta del modelo objetivo. El fork gpillon/ninfer corrige errores de direccionamiento en gather/selector y anade arrastre de cache KV en el nivel de RAM para el drafter, ademas de dos correcciones de corrupcion silenciosa de cache KV. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagen (image-text-to-text) con el flag `--vision-enabled` del servidor ignis.
- Razonamiento y codigo, heredados del modelo base Qwen3.8-27B.
- Decodificacion especulativa DFlash2 para acelerar la generacion.
- Soporte de tool calling y function calling, con parseo endurecido en el fork ninfer.
- Cargas de agente multi-paso: el fork incorpora carriles etiquetados `@main`, `@agents` y `@classifier` para proteger conversaciones largas de la expulsion por trafico corto.
- Reutilizacion de prefijo entre peticiones concurrentes que comparten system prompt y esquemas de herramientas.
- Contexto largo de hasta 1M tokens con YaRN x4.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en local: el modelo esta optimizado para el patron de rafaga de subagentes casi identicos que generan herramientas como Qwen Code. El fork reutiliza hasta el 99% de un prefijo compartido de sistema y herramientas, de modo que una rafaga de subagentes no encola prefill completo para cada uno.
- Servidor OpenAI-compatible en una sola GPU: ignis expone la API en `http://127.0.0.1:8000/v1`, lo que permite conectar clientes existentes sin cambios y desplegar en una RTX 5090 o RTX PRO 6000.
- Asistente de codigo con contexto de repositorio: con 1M tokens de contexto y reutilizacion de prefijo, se puede inyectar un repositorio grande o una conversacion larga y mantenerla en cache entre peticiones.
- Analisis de imagenes en flujo conversacional: al aceptar image-text-to-text, sirve para tareas de descripcion, extraccion de datos de capturas o diagramas dentro de un chat multi-turno.
- Clasificacion y enrutado de peticiones: el carril `@classifier` permite ejecutar llamadas cortas de clasificacion sin que el planificador las confunda con la conversacion principal ni la expulse.
- Prototipado e investigacion en cuantizacion NVFP4: el artefacto es un caso practico de W4A4 sobre un modelo de 27B en hardware Blackwell, util para medir calidad y latencia frente a BF16.
- Despliegue en estaciones de trabajo Windows o Linux: hay builds y una imagen de contenedor en la pagina de releases de ignis, lo que facilita entornos de desarrollo sin cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de throughput medidos por el autor en una RTX 5090 con este artefacto y su drafter DFlash2:

| Carga | Throughput |
|---|---|
| Un carril, prosa libre hasta respuesta JSON | ~190-800 tok/s |
| Ocho carriles simultaneos, pico agregado | 2.160 tok/s |
| Un carril, respuesta a un prompt de 253K tokens | 288 tok/s |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 19,4 GB en disco; en inferencia hay que sumar cache KV para contexto largo, que crece con la ventana configurada.
- GPU objetivo: una tarjeta Blackwell, RTX 5090 o RTX PRO 6000, segun la model card. El perfil integrado `rtx5090` de ignis 0.11.2 activa DFlash2, entrada de imagen y 1.048.576 tokens de contexto, y se adapta a la baja si el escritorio deja menos memoria libre.
- No cabe en GPUs consumer de generaciones anteriores segun la informacion disponible, ya que el formato NVFP4 requiere Blackwell.
- Despliegue: motor ignis (servidor compatible con OpenAI, con Playground y metricas Prometheus) o NInfer. No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque el formato `.ninfer` no es safetensors ni GGUF.
- Instalacion: `ignis-server model download qwen3.8-27b` descarga el fichero y verifica su SHA-256. Ejemplo de arranque con 512K de contexto: `ignis-server --model-max-context 524288 --model-rope-scaling yarn:2 --spec-backend dflash2 --vision-enabled`.
- Latencia y throughput: ver la tabla de benchmarks; 288 tok/s de decodificacion con un prompt de 253K tokens y 2.160 tok/s agregados con ocho carriles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-nvfp4full-dflash2-NInfer (este) | 27B | 1.048.576 (YaRN x4) | `.ninfer` | Apache 2.0 | Hugging Face, motor ignis/NInfer |
| cometkim/Qwen3.8-27B-nvfp4full-NInfer (v1) | 27B | no disponible | `.ninfer` | no disponible | Hugging Face |
| unsloth/Qwen3.8-27B-NVFP4 | 27B | no disponible | safetensors NVFP4 | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors | no disponible | Hugging Face |

La diferencia principal frente a la v1 de cometkim es el modulo DFlash2 injertado y las correcciones del fork ninfer. Frente a la version de unsloth, este artefacto no es un checkpoint de Transformers y solo funciona en los motores citados. No se dispone de datos de rendimiento comparativos entre estas variantes.

## Limitaciones y advertencias

- Formato cerrado: solo lo leen ignis y NInfer; no se puede cargar con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Requiere hardware Blackwell para NVFP4; no hay ruta de ejecucion en GPUs anteriores segun la informacion disponible.
- La cuantizacion W4A4 puede degradar la calidad frente al modelo en BF16; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Riesgo de alucinacion inherente al modelo base; no hay datos especificos en la informacion proporcionada.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- El contexto de 1M tokens depende de YaRN x4 y consume VRAM proporcional; en una RTX 5090 con escritorio activo el perfil se reduce automaticamente.
- El artefacto lo mantiene un autor individual (gpillon) sobre un fork de NInfer, con menor garantia de soporte a largo plazo que un modelo oficial.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar las condiciones del modelo Qwen3.8-27B original para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/gpillon/Qwen3.8-27B-nvfp4full-dflash2-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- Artefacto v1 de referencia: https://huggingface.co/cometkim/Qwen3.8-27B-nvfp4full-NInfer
- Motor ignis: https://github.com/gpillon/ignis
- Releases de ignis: https://github.com/gpillon/ignis/releases
- Guia para agentes de ignis: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Documentacion de ignis en Markdown: https://gpillon.github.io/ignis/llms.txt
- NInfer original: https://github.com/Neroued/ninfer
- Fork gpillon/ninfer: https://github.com/gpillon/ninfer
- Cambios del fork: https://github.com/gpillon/ninfer/blob/feat/dflash2-local/docs/maintainer/gpillon-fork-changes.md
