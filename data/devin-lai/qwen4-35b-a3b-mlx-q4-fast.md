# devin-lai/Qwen4-35B-A3B-mlx-q4-fast

## Resumen

Qwen4-35B-A3B-mlx-q4-fast es una cuantizacion comunitaria en 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El autor, devin-lai, publica esta variante "Q4 Fast" como parte de una familia de conversiones MLX, con el objetivo de hacer viable un modelo de mezcla de expertos (MoE) de gran tamano en equipos Mac con memoria unificada, sin necesidad de GPU dedicadas.

El modelo base es un transformer MoE con 55.964.573.296 parametros totales segun los safetensors del repositorio, aunque la nomenclatura comercial del modelo base indica 35B de parametros y A3B de parametros activos por token (la discrepancia entre el nombre y el recuento real de tensores es habitual en checkpoints MoE, donde se almacenan todos los expertos). Esta variante concreta ocupa 32,24 GB en 60 shards y 2.604 tensores, con expertos y matrices densas en 4 bits calibrados, proyecciones de hiper-conexion en 6 bits y pesos de normalizacion en BF16.

La relevancia de esta ficha es doble: por un lado, documenta una conversion practica para el ecosistema MLX, con metricas de fidelidad numerica y velocidad declaradas por el autor; por otro, advierte de que se trata de un release independiente, sin afiliacion oficial con Qwen, y de que las cifras de rendimiento nativo dependen de un runtime distinto (Splash) y de un draft externo, no del propio MLX-LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), campo `qwen4_moe`; incluye proyecciones de hiper-conexion y tensores de vision |
| Parametros totales | 55.964.573.296 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, es decir, aproximadamente 3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible (las pruebas del autor se realizan a 32K, pero no se confirma la ventana maxima oficial) |
| Tipos de cuantizacion | 4 bits calibrado en expertos y matrices densas; 6 bits en proyecciones de hiper-conexion; BF16 en pesos de normalizacion; tablas n-gram en 4 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (60 shards, 2.604 tensores, 32,24 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos, segun el campo `qwen4_moe` y las etiquetas del repositorio. La model card de esta conversion menciona explicitamente "proyecciones de hiper-conexion" cuantizadas a 6 bits y "tensores de vision" retenidos en el checkpoint, lo que sugiere una arquitectura multimodal con torre visual, aunque las mediciones publicadas solo evaluan texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion principal de esta ficha no esta en el entrenamiento, sino en la conversion: el autor aplica una cuantizacion calibrada de 4 bits a expertos y matrices densas, mantiene BF16 en las normalizaciones para preservar estabilidad numerica y anade tablas n-gram en 4 bits incluidas en el propio checkpoint. El paquete es autocontenido: no requiere otro checkpoint del modelo objetivo ni ejecucion remota de codigo Python. Las pruebas de fidelidad numerica se realizaron sobre 256 posiciones puntuadas, comparando contra una referencia BF16 con normalizacion FP32 fiel, no contra un oraculo completo de Transformers.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat aplicada mediante `apply_chat_template`.
- Razonamiento con modos configurables: la model card muestra parametros `reasoning_effort` y `enable_thinking`, lo que indica soporte de modo de pensamiento (etiquetas think) desactivable.
- Capacidades multilingues limitadas a ingles y chino, segun los metadatos de idioma.
- Retencion de tensores de vision en el checkpoint, aunque el autor no publica evaluaciones multimodales.
- Soporte de tool calling y function calling inferido del modelo base Qwen4, con la advertencia de que el tokenizer portable upstream difiere del tokenizer Python original en ciertos casos de ordenacion de herramientas y mascaras.
- Compatibilidad con MLX-LM upstream (version 0.32.5 y revision fijada), sin necesidad de `trust_remote_code=True`.
- No se documentan capacidades de audio ni de agente autonomo multi-paso mas alla de lo que herede del modelo base.

## Casos de uso

- Inferencia local en Mac con memoria unificada: desarrolladores con un Mac de 64 GiB o mas pueden cargar el checkpoint completo en MLX y ejecutar generacion de texto sin GPU dedicada, aprovechando los 32,24 GB de pesos y la recomendacion del autor de 48 GiB o mas para uso residente comodo.
- Prototipado de asistentes conversacionales en ingles y chino: la plantilla de chat y el modo de pensamiento desactivable permiten construir dialogos multi-turno con control explicito del esfuerzo de razonamiento.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden reproducir las metricas de fidelidad numerica del autor (KL 0.05376, 91,41% de acuerdo en el token superior, perplejidad 4,2891 frente a 4,3249 en BF16) sobre el corpus de evaluacion incluido.
- Despliegue en pipelines de generacion de codigo y texto tecnico: al ser un modelo MoE de gran tamano con licencia Apache-2.0, puede integrarse en herramientas internas de autocompletado o resumen, siempre que el equipo trabaje en Apple Silicon.
- Experimentacion con decodificacion especulativa: el autor documenta el uso de un draft externo (Inco DFlash2) con el runtime Splash 1.8.0, lo que sirve como referencia para quienes quieran replicar decodificacion especulativa sobre MLX.
- Investigacion sobre tokenizers y plantillas de chat: la discrepancia documentada entre el tokenizer portable y el original de Qwen resulta util para estudiar casos limite de tool calling y enmascaramiento.
- Base para conversiones adicionales: el manifiesto de release con SHA-256 por shard y los ficheros de resultados facilitan auditorias de integridad y comparaciones entre variantes de la familia MLX.

## Benchmarks y rendimiento

| Metrica | Valor declarado | Referencia |
|---|---|---|
| KL divergence | 0,05376 | Frente a BF16 |
| Acuerdo en token superior | 91,41% | Frente a BF16 |
| Perplejidad | 4,2891 | BF16 de referencia: 4,3249 |
| Posiciones evaluadas | 256 | Corpus de evaluacion del autor |
| Velocidad nativa (Splash 1.8.0 + draft externo) | 141,94 tok/s a 32K | Pico de 23,79 GB de asignacion Metal |
| Velocidad en release check con entrenamiento concurrente | 112,95 tok/s a 32K | Misma configuracion |
| Hardware de prueba | M5 Pro, 16 nucleos GPU, 64 GiB | - |

El autor advierte explicitamente de que estas cifras no son benchmarks generales del modelo ni velocidades de generacion de MLX-LM estandar: la velocidad nativa usa un runtime distinto (Splash) y un draft especulativo externo. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 32,24 GB de pesos; el autor recomienda 48 GiB o mas para uso residente comodo en MLX. El despliegue con menos memoria esta "no verificado" segun la model card.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX). Probado en M5 Pro con 16 nucleos GPU y 64 GiB. No aplica a A100, H100 ni RTX 4090, que no ejecutan MLX de forma nativa.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 48-64 GiB o superior; no en GPUs consumer convencionales por incompatibilidad de runtime.
- Opciones de despliegue: MLX 0.32.5 con MLX-LM en la revision fijada `9e1accb772d078c8702a5173b0ba4dfc3d50d030`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 141,94 tok/s a 32K en la prueba controlada con Splash y draft externo; 112,95 tok/s en la comprobacion con entrenamiento concurrente. No se declaran latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-mlx-q4-fast (esta ficha) | 55,96B totales (A3B activos segun nombre) | no disponible | MLX safetensors 4 bits | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B segun nombre comercial | no disponible | safetensors originales | Apache-2.0 | Hugging Face oficial |
| Otras variantes de la familia devin-lai/Qwen4-35B-A3B-mlx | no disponible | no disponible | MLX, varias precisiones | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Release comunitario independiente: no existe afiliacion oficial con Qwen ni con Alibaba, aunque la licencia Apache-2.0 permite uso comercial con las obligaciones habituales de atribucion.
- Las metricas de fidelidad numerica se basan en 256 posiciones y no constituyen una evaluacion de calidad general; el propio autor senala que una perplejidad menor en la muestra no garantiza mayor calidad.
- La velocidad nativa declarada depende de Splash 1.8.0 y de un draft especulativo externo (Inco DFlash2), no del stack MLX-LM estandar; no debe interpretarse como throughput reproducible con la instalacion basica.
- El tokenizer portable upstream difiere del tokenizer Python original de Qwen en texto literal de tokens de control y en algunos casos de ordenacion de herramientas y mascaras, lo que puede afectar a tool calling en produccion.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la informacion disponible; al ser una cuantizacion de 4 bits, puede introducir degradaciones adicionales no medidas.
- Los tensores de vision se conservan pero no se evaluan; no debe asumirse capacidad multimodal funcional sin validacion propia.
- Despliegue en memoria inferior a 48 GiB no verificado; el tamano de los ficheros de pesos no equivale a la memoria en tiempo de ejecucion.
- Contexto maximo no confirmado: las pruebas se hacen a 32K, pero no se especifica la ventana oficial del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx-q4-fast
- Familia de variantes y benchmarks: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx
- Ficheros del repositorio: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx-q4-fast/tree/main
- Discusiones de la comunidad: https://huggingface.co/devin-lai/Qwen4-35B-A3B-mlx/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de compatibilidad del tokenizer: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/tokenizer-compat/chat_template.jinja
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
- Perfil del autor: https://huggingface.co/devin-lai
