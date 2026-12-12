# divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

## Resumen

gemma-4-31b-it-abliterated-4bit-mlx es una cuantizacion de 4 bits en formato MLX del modelo null-space/gemma-4-31b-it-abliterated, que a su vez deriva de Gemma 4 31B instruct de Google con la direccion de rechazo ablacionada. El autor de la conversion es divinetribe (Matt Macosko), conocido por el stack claude-code-local para ejecutar Claude Code en local sobre Apple Silicon. El modelo resuelve el problema de ejecutar un LLM de ~31.000 millones de parametros en un Mac sin conexion a la nube, sin clave de API y sin filtros de rechazo.

La pieza central es la cuantizacion: 4 bits afines con group size 64 sobre pesos BF16 de aproximadamente 62 GB, reducidos a unos 17,3 GB de repositorio (unos 16 GB en disco). Esto lo hace viable en un Mac de 32 GB de RAM unificada y holgado en equipos de 64 GB o mas. El modelo base incorpora la ablacion de la direccion de rechazo segun el metodo de Arditi et al. (2024), de modo que responde a peticiones que el Gemma original rechazaria.

La relevancia actual esta en la combinacion de tres factores: tamano de 31B (capacidad cercana a modelos frontera de generacion anterior), cuantizacion agresiva a 4 bits y un runtime nativo para Apple Silicon (mlx-lm). El autor reporta aproximadamente 15 tokens por segundo en un M4 Max con mlx-lm 0.21 o superior. La licencia declarada es Apache 2.0, aunque el model card enlaza a la licencia especifica de Gemma 4 de Google, lo que introduce una ambiguedad juridica que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), multimodal segun tags del autor; detalles de atencion no disponibles |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (model card enlaza ademas a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors MLX (mlx-4bit) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente es la de Gemma 4 31B instruct de Google, un transformer denso de aproximadamente 30,7 mil millones de parametros. El model card etiqueta el modelo como multimodal, aunque la pipeline declarada es text-generation y no se detallan los modulos de vision ni la composicion del dataset de entrenamiento original. No se dispone de informacion sobre el numero de tokens de preentrenamiento, la mezcla de datos ni las fases de RLHF o DPO aplicadas por Google.

La innovacion tecnica relevante es doble. Por un lado, la ablacion de la direccion de rechazo (refusal-direction projection) descrita por Arditi et al. (2024), aplicada por null-space sobre el modelo instruct: se identifica la direccion en el espacio de activaciones que media el rechazo y se proyecta fuera, de modo que el modelo deja de negarse a responder. Por otro, la cuantizacion MLX de 4 bits con group size 64, que reduce el peso de unos 62 GB en BF16 a unos 16-17 GB manteniendo un throughput de aproximadamente 15 tok/s en un M4 Max segun el autor.

## Capacidades

- Generacion de texto conversacional en ingles, con modo instruct.
- Respuestas sin rechazo: la ablacion elimina la direccion de rechazo, por lo que el modelo no se niega a peticiones que el Gemma original bloquearia.
- Razonamiento multi-turno y conversacional, heredado del modelo instruct base.
- Capacidades multimodales segun los tags del autor (gemma4, multimodal), aunque no se documenta el uso practico de vision en esta cuantizacion.
- Generacion de codigo y tareas de agente, orientado al stack claude-code-local.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Inferencia on-device en Apple Silicon mediante mlx-lm, sin API ni conexion a la nube.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo se integra en claude-code-local a traves de un servidor MLX nativo con API compatible con Anthropic, permitiendo ejecutar un agente de codigo sin enviar codigo a la nube. Es adecuado por su tamano de 31B y su footprint de 16 GB.
- Desarrollo con requisitos de confidencialidad: equipos que trabajan con codigo propietario o bajo NDA pueden ejecutar el modelo en un Mac de 32-64 GB sin exposicion de datos, ya que toda la inferencia ocurre en el dispositivo.
- Prototipado de agentes multi-paso: el modelo puede orquestar tareas encadenadas en el leaderboard Agent-12 del autor, pensado para evaluar agentes locales con tareas reales juzgadas por el sistema de ficheros.
- Investigacion sobre alineacion y seguridad: la ablacion permite estudiar el comportamiento de un modelo sin direccion de rechazo, comparando respuestas con el Gemma original para analizar sesgos y mecanismos de negativa.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o material editorial que el modelo base rechazaria por sus filtros, en un entorno controlado por el usuario.
- Despliegue en entornos air-gapped: el autor comercializa AirGap AI para flujos legales, sanitarios y con NDA, donde el modelo corre aislado en hardware Apple Silicon.
- Evaluacion de cuantizaciones: sirve como referencia para medir la perdida de calidad de una cuantizacion 4-bit MLX frente al BF16 original en tareas de codigo y conversacion.

## Benchmarks y rendimiento

El model-index del autor declara una entrada sin resultados:

| Benchmark | Resultado |
|---|---|
| (ninguno declarado) | sin resultados |

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el throughput reportado por el autor: aproximadamente 15 tokens por segundo en un M4 Max con mlx-lm 0.21 o superior.

## Requisitos de hardware

- VRAM/RAM unificada estimada: unos 16-17 GB para los pesos en 4 bits; en la practica requiere al menos 32 GB de memoria unificada para dejar margen al contexto y al runtime.
- Cabe en Mac de 32 GB (ajustado) y va holgado en Mac de 64 GB o mas, segun el autor.
- GPU recomendadas: Apple Silicon (M-series); el autor cita M4 Max como referencia de rendimiento. No esta pensado para GPU NVIDIA ni CUDA.
- No cabe en GPUs consumer de 8-16 GB de VRAM en su formato MLX; para NVIDIA habria que recurrir a otras cuantizaciones (GGUF, AWQ) del modelo base.
- Opciones de despliegue: mlx-lm (libreria nativa), servidor MLX del stack claude-code-local con API compatible con Anthropic. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput: aproximadamente 15 tok/s en M4 Max segun el autor; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31b-it-abliterated-4bit-mlx (este) | ~30,7B | no disponible | 4-bit MLX | apache-2.0 (con enlace a licencia Gemma 4) | Hugging Face, mlx-lm |
| null-space/gemma-4-31b-it-abliterated | ~31B | no disponible | BF16 | no disponible en la informacion | Hugging Face |
| Gemma 4 31B instruct (original) | ~31B | no disponible | BF16 y otras | licencia Gemma 4 de Google | Hugging Face, Google AI |
| Llama 3.3 70B abliterated MLX (misma coleccion) | 70B | no disponible | 4-bit MLX | no disponible en la informacion | Hugging Face, mlx-lm |

La comparativa se limita a lo que consta en la informacion disponible; no hay datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo ablacionado: se ha eliminado la direccion de rechazo, por lo que puede generar contenido danino, ilegal o sensible sin filtros. El propio autor advierte que el usuario pasa a ser el moderador.
- Sesgos conocidos: hereda los sesgos del Gemma 4 original y la ablacion puede amplificar respuestas sesgadas al eliminar la capa de negativa.
- Riesgo de alucinacion: inherente a un LLM de 31B cuantizado a 4 bits; la cuantizacion puede degradar ligeramente la fidelidad respecto al BF16.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no se documenta en la informacion disponible, lo que impide planificar cargas de contexto largo.
- Licencia ambigua: el campo declara apache-2.0, pero el model card enlaza a la licencia de Gemma 4 de Google, que impone restricciones de uso comercial. Conviene verificar la licencia aplicable antes de produccion.
- Plataforma: el formato MLX solo funciona en Apple Silicon; no es portable a CUDA ni a CPU x86 sin reconvertir.
- Uso responsable: al tratarse de un modelo sin censura, su despliegue en productos de cara al publico exige moderacion externa obligatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/null-space/gemma-4-31b-it-abliterated
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Coleccion Abliterated MLX: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Portfolio de software: https://nicedreamzwholesale.com/software/
- AirGap AI: https://nicedreamzwholesale.com/airgap/
