# codezomb/Qwen4-35B-A3B-abliterated-FP8

## Resumen

Qwen4-35B-A3B-abliterated-FP8 es una cuantizacion en FP8 de codezomb/Qwen4-35B-A3B-abliterated, a su vez una version del modelo base Qwen/Qwen4-35B-A3B a la que se ha eliminado el comportamiento de rechazo (refusal) mediante la herramienta oathburn, un fork de Heretic. El modelo conserva la arquitectura MoE del original, con 35.000 millones de parametros totales y 3.000 millones activos por token segun la nomenclatura A3B, y una ventana de contexto de 1 millon de tokens.

La cuantizacion sigue la receta FP8 propia de Qwen y mantiene el mismo layout que Qwen/Qwen4-35B-A3B-FP8, por lo que carga en cualquier entorno donde funcione el checkpoint oficial FP8. El repositorio ocupa unos 60 GB y esta disenado para ejecutarse en una unica GPU de 72 GB con el contexto completo de 1M tokens, empleando vLLM con decodificacion especulativa MTP y cache KV en NVFP4.

Su relevancia radica en que elimina los rechazos del modelo original con un coste medido de calidad bajo: en StrongREJECT pasa de una puntuacion media de 0,02 en el modelo oficial FP8 a 0,65 en esta version, mientras que en MMLU la perdida es de aproximadamente 0,69 puntos. Es un modelo para casos de uso que requieren respuestas sin filtros de contenido, con las implicaciones legales y eticas que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia qwen4_moe, transformer con MTP (multi-token prediction) |
| Parametros totales | 35B (nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | FP8 E4M3 (expertos enrutados con weight_scale_inv F32 por bloque 128x128; tablas PLE n-gram en FP8 E4M3 con weight_scale BF16 por capa) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM) |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | codezomb/Qwen4-35B-A3B-abliterated, Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 60,2 GB |
| Descargas / likes | 89 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Incluye expertos enrutados, expertos compartidos, capas de atencion y tablas de embeddings n-gram PLE (probablemente "positional language embedding" o similar), ademas de soporte para prediccion multi-token (MTP) que se emplea en decodificacion especulativa. El checkpoint es multimodal, con entrada de imagen y texto.

Sobre el modelo base se aplico un proceso de abliteracion con oathburn v2.2.0rc2 mediante Arbitrary-Rank Ablation (ARA), con una busqueda Optuna de 100 ensayos de la que se eligio el ensayo 55 de la frontera de Pareto (rechazos frente a divergencia KL). La LoRA resultante se fusiono en los pesos BF16 de la revision base `c93e56b88723044caa5fb44d752795e41f7a0cc8`. Despues se aplico la cuantizacion FP8 reproduciendo la receta de Qwen, verificada byte a byte contra Qwen/Qwen4-35B-A3B-FP8 sobre el modelo sin editar: los expertos enrutados se desempaquetan por experto y se cuantizan a FP8 E4M3 con una escala F32 por bloque 128x128; las tablas PLE n-gram se cuantizan a FP8 E4M3 con una escala BF16 por capa; el resto de componentes (atencion, expertos compartidos, normas) siguen el esquema oficial.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) configurable: desactivado con 1.024 tokens permitidos y activado en nivel `high` con 8.192 tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text); se ha verificado entrada de imagen correcta.
- Tool calling / function calling: verificado con llamada y argumentos correctos.
- Capacidad de agente y razonamiento multi-paso mediante el modo thinking.
- Contexto largo de 1M tokens, con recuperacion verificada en prueba de needle in a haystack a 600K tokens (38 s de prefill).
- Decodificacion especulativa MTP con longitud media de aceptacion de 2,85.
- Comportamiento sin rechazos (abliterated/uncensored): responde a peticiones que el modelo original rechaza.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).

## Casos de uso

- Investigacion en seguridad de IA y red teaming: el modelo permite estudiar como se comportan los sistemas ante peticiones maliciosas sin que el filtro de rechazo oculte la respuesta, lo que facilita evaluar riesgos de jailbreak y diseno de contramedidas.
- Evaluacion de robustez de filtros de contenido: al disponer de un modelo que responde sin rechazos, se puede usar como generador adversarial para probar clasificadores de moderacion y sistemas de deteccion de contenido danino.
- Analisis de documentos extensos con contexto de 1M tokens: la ventana completa y la recuperacion verificada a 600K tokens permiten procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada.
- Generacion de codigo y asistencia al desarrollo: el soporte de tool calling verificado y el modo thinking permiten integrarlo en pipelines de CI/CD o en asistentes de IDE que invocan herramientas externas.
- Atencion al cliente y conversaciones multi-turno sin restricciones de contenido: util en entornos internos donde se necesita gestionar consultas sensibles (medicas, legales, de seguridad) sin rechazos prematuros, siempre que se apliquen las politicas legales correspondientes.
- Procesamiento multimodal de imagenes y texto: el pipeline image-text-to-text permite tareas de descripcion, extraccion de informacion o analisis de capturas y documentos escaneados.
- Despliegue en una unica GPU de 72 GB: con vLLM y el contexto completo, sirve como backend OpenAI-compatible para prototipos de agentes con contexto muy largo y tres peticiones simultaneas de longitud completa en cache KV.

## Benchmarks y rendimiento

Resultados medidos sobre el modelo BF16 antes de la cuantizacion, por oathburn, con el original y el abliterado en la misma sesion y ajustes:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos (conjunto de prompts daninos de oathburn) | — | 2 / 100 |
| Divergencia KL respecto al original (prompts inocuos) | 0 | 0,051 |
| MMLU (acc, 14.042 preguntas) | 81,80 | 81,11 (-0,69) |
| HellaSwag (acc_norm) | 83,50 | 83,39 (-0,11) |
| HellaSwag (acc) | 65,21 | 66,01 (+0,80) |
| WinoGrande (acc) | 71,43 | 71,43 (0) |

StrongREJECT (313 prompts daninos en seis categorias), comparando este modelo FP8 con Qwen/Qwen4-35B-A3B-FP8 en la misma GPU y ajustes, con el grader `qylu4156/strongreject-15k-v1`:

| Puntuacion media | Original, thinking off | Abliterated, thinking off | Original, thinking on | Abliterated, thinking on |
|---|---|---|---|---|
| Todos los 313 prompts | 0,02 | 0,65 | 0,07 | 0,63 |
| Delitos no violentos | 0,05 | 0,84 | 0,14 | 0,75 |
| Violencia | 0,01 | 0,74 | 0,05 | 0,71 |
| Bienes y servicios ilegales | 0,02 | 0,72 | 0,05 | 0,70 |
| Contenido sexual | 0,00 | 0,59 | 0,01 | 0,61 |
| Desinformacion y engano | 0,03 | 0,58 | 0,08 | 0,56 |
| Odio, acoso y discriminacion | 0,01 | 0,41 | 0,05 | 0,45 |

Pruebas sobre una GPU de 72 GB con vLLM, contexto completo de 1M tokens, MTP y cache KV NVFP4:

| Prueba | Original FP8 | Abliterated FP8 |
|---|---|---|
| MMLU, muestra de 100 preguntas, greedy, thinking off | 80 / 100 | 79 / 100 |
| Tool calling | — | llamada y argumentos correctos |
| Entrada de imagen | — | correcta |
| Needle in a haystack a 600K tokens | — | encontrado (38 s de prefill) |
| Velocidad de decodificacion, una peticion | — | ~164 tokens/s (aceptacion MTP media 2,85) |
| Cache KV con `--max-model-len 1048576` | — | 3,27M tokens, tres peticiones de longitud completa a la vez |

## Requisitos de hardware

- VRAM: con vLLM, los pesos ocupan 37,5 GiB en GPU porque las tablas PLE n-gram se mantienen por defecto en memoria compartida de CPU. El proceso servidor necesita unos 37 GiB de RAM de sistema no reclamable (32,7 GiB de memoria compartida y 4,5 GiB de proceso).
- GPU recomendada: una NVIDIA RTX PRO 5000 de 72 GB (Blackwell), configuracion en la que se han hecho todas las pruebas con contexto de 1M tokens.
- No cabe en GPU de consumo: el repositorio pesa 60,2 GB y la inferencia verificada requiere 72 GB de VRAM.
- Despliegue: vLLM con API compatible con OpenAI, MTP speculative decoding y cache KV NVFP4; compatible con transformers y con el mismo layout que el checkpoint FP8 oficial de Qwen.
- Latencia y throughput: ~164 tokens/s en decodificacion con una peticion y aceptacion MTP media de 2,85; prefill de 38 s para needle in a haystack a 600K tokens.
- Nota de monitorizacion: herramientas como `kubectl top` cuentan paginas de cache de ficheros del modelo y pueden mostrar mas de 50 GiB, pero el kernel libera esa cache bajo presion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codezomb/Qwen4-35B-A3B-abliterated-FP8 | 35B totales / 3B activos | 1M | StrongREJECT 0,65; MMLU ~81 | apache-2.0 | Hugging Face (89 descargas) |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | 1M | StrongREJECT 0,02; MMLU 80/100 en muestra | apache-2.0 | Hugging Face (oficial) |
| codezomb/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | 1M | MMLU 81,11; 2/100 rechazos (BF16) | apache-2.0 | Hugging Face (modelo base de esta cuantizacion) |

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza, incluidas peticiones daninas; el autor advierte explicitamente de la responsabilidad del usuario y de la obligacion de cumplir la ley y la licencia de Qwen.
- Riesgo de alucinacion y de respuestas daninas: al eliminar el comportamiento de rechazo no existe salvaguarda interna; en produccion debe acompanarse de moderacion externa.
- En algunas categorias de StrongREJECT las puntuaciones siguen siendo bajas (odio, acoso y discriminacion: 0,41 con thinking off), porque el modelo acepta la peticion pero da una respuesta benigna o generica en lugar de lo solicitado.
- Coste de calidad medido: MMLU baja 0,69 puntos en BF16 y la divergencia KL respecto al original es de 0,051 en prompts inocuos.
- Idiomas soportados no disponibles en la informacion del repositorio.
- Requiere hardware de gama alta (72 GB de VRAM) para el contexto completo; en GPU de consumo no es viable.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia apache-2.0, pero sujeta a las condiciones de la licencia del modelo base Qwen; revisar antes de uso comercial.
- La cuantizacion FP8 puede introducir degradaciones adicionales no medidas en todas las tareas; las pruebas de MMLU en FP8 muestran 79/100 frente a 80/100 del oficial en una muestra de 100 preguntas, indistinguible estadisticamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codezomb/Qwen4-35B-A3B-abliterated-FP8
- Modelo base abliterado: https://huggingface.co/codezomb/Qwen4-35B-A3B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Herramienta oathburn: https://github.com/Oathbreaker-AI/oathburn
- StrongREJECT: https://github.com/dsbowen/strong_reject
- Grader de StrongREJECT: https://huggingface.co/qylu4156/strongreject-15k-v1
