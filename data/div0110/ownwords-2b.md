# Div0110/OwnWords-2B

## Resumen

OwnWords-2B es un modelo especializado de generacion de texto en ingles orientado a comunicacion asistida, desarrollado por Div0110. Se trata de una adaptacion mediante LoRA de Qwen/Qwen3.5-2B, convertida a GGUF y distribuida bajo licencia Apache 2.0. Su proposito no es la generacion generalista, sino asistir a personas que escriben con teclado adaptado o con interruptor (switch) en tareas concretas: completar palabras, proponer correcciones contextuales y reparar errores ortograficos sobre un borrador existente sin alterar el resto del texto.

El modelo se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de 1,29 GB, con 1.881.825.088 parametros en los metadatos del Hub y un tamano de repositorio de 1,3 GB. Esta disenado para ejecutarse en local con llama.cpp, incluso en CPU o en GPU integrada (se probo con Intel Arc Vulkan), y se expone como endpoint compatible con la API de OpenAI en loopback.

Su relevancia actual radica en el nicho: frente a modelos generalistas de mayor tamano, OwnWords-2B demuestra que una adaptacion LoRA ligera sobre un modelo base pequeno puede mejorar sustancialmente tareas de recuperacion exacta en escritura asistida (de un 19,46% a un 57,77% de coincidencia exacta en el conjunto prospectivo Taskmaster-2), con un consumo de recursos muy reducido y despliegue local sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-2B); 24 bloques, estado oculto de 2.048 |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (configuracion de ejecucion recomendada con `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion distribuida) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (284 tensores) |
| Modelo base | Qwen/Qwen3.5-2B (revision 15852e8) |
| Libreria de inferencia | llama.cpp |
| Tamano del archivo | 1,29 GB (Q4_K_M) |
| Tokenizador | 248.070 IDs publicos y 247.587 merges verificados; EOS de chat 248046 |

## Arquitectura y entrenamiento

OwnWords-2B es una adaptacion LoRA de Qwen3.5-2B, un transformer de 24 bloques con estado oculto de 2.048 dimensiones. La adaptacion se realizo con una ejecucion de AutoScientist (ID f80ceebb-01cc-4cdb-8aa3-99f8a770e1ce) con rango LoRA 64, alpha 128, dropout 0.05, tasa de aprendizaje 0.0001, tres epocas, programacion coseno y perdida solo sobre completaciones (completion-only loss). El curriculum reportado cubre 16.384 filas organizadas en cuatro tareas: iniciales, reparacion marcada, reparacion de prefijos y completado.

El modelo final es una conversion a GGUF del especialista, realizada con llama.cpp (revision 2d8a32502909ca065c41c4cf5f2fb1c427c047fc). El adaptador LoRA no se incluye en el repositorio; el autor indica que la revision exacta del proveedor de entrenamiento y el digest del archivo subido no han sido verificados de forma independiente, aunque si se han verificado localmente los bytes del GGUF y el tokenizador. La plantilla de chat embebida coincide con la suministrada, con la salvedad de que omite una guarda de ausencia de consulta de usuario respecto al archivo Jinja original. El modelo debe usarse con un unico turno de usuario, sin herramientas y con el razonamiento desactivado.

## Capacidades

- Generacion de texto en ingles orientada a escritura asistida: completado de palabras y propuesta de correcciones en contexto.
- Reparacion ortografica guiada: corrige palabras marcadas en un borrador preservando el resto de palabras, espacios y punturacion.
- Reparacion de prefijos: completa o corrige palabras a partir de un prefijo dado.
- Reparacion de iniciales: propone palabras a partir de iniciales en el contexto de la frase.
- Completado de palabras: sugiere la continuacion de una palabra incompleta.
- Instrucciones estructuradas de edicion: el prompt indica que palabras pueden modificarse y que el resto debe permanecer intacto.
- Capacidad de razonamiento desactivada por diseno: el despliegue recomendado usa `--reasoning off --reasoning-budget 0`.
- No soporta tool calling ni function calling segun las instrucciones del autor (uso con un unico turno de usuario, sin herramientas).
- No dispone de capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Comunicacion asistida con interruptor (switch): el modelo completa palabras y propone correcciones sobre el borrador de una persona que escribe con un dispositivo de acceso por interruptor, reduciendo el numero de acciones necesarias para producir un mensaje inteligible. Es adecuado porque opera en local, con latencia de cientos de milisegundos y sin envio de datos a la nube.
- Editor de escritura con validacion humana: integrado en un editor complementario que bloquea cada palabra, espacio y signo de puntuacion no marcado durante la reparacion, el modelo propone un candidato que la persona acepta o rechaza. Adecuado porque el modelo esta disenado para producir candidatos, no decisiones finales.
- Correccion ortografica contextual en textos cortos: dada una palabra marcada en una frase, el modelo propone una sustitucion coherente con el contexto (por ejemplo, cambiar "with" por "without" en "Send the email with the attachment"). Adecuado por su entrenamiento especifico en reparacion marcada.
- Completado de palabras en tiempo real: en un teclado predictivo o en un editor, el modelo sugiere la continuacion de una palabra incompleta. Adecuado porque el completado fue la tarea con mayor ahorro de esfuerzo simulado (13,13%).
- Reparacion de prefijos en dictado o tecleo parcial: cuando la persona escribe solo las primeras letras de una palabra, el modelo la completa atendiendo al contexto de la frase. Adecuado por su entrenamiento en reparacion de prefijos.
- Asistencia en entornos sin conectividad: al ejecutarse con llama.cpp en CPU o GPU integrada (por ejemplo, Intel Arc Vulkan con cuatro hilos de CPU), puede desplegarse en dispositivos de bajo consumo sin acceso a internet. Adecuado para entornos educativos, sanitarios o domesticos con requisitos de privacidad.
- Evaluacion e investigacion en comunicacion aumentativa y alternativa (AAC): el modelo sirve como punto de partida para experimentos de adaptacion LoRA sobre modelos pequenos en tareas de escritura asistida. Adecuado por su licencia Apache 2.0 y su trazabilidad de entrenamiento documentada.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto prospectivo de Taskmaster-2 con 1.120 tareas (280 dialogos de rol con cuatro tareas relacionadas cada uno), comparando el modelo adaptado con Qwen3.5-2B sin adaptar:

| Metrica | Qwen3.5-2B base | OwnWords-2B | Diferencia |
|---|---:|---:|---:|
| Coincidencia exacta global (de 1.120) | 218 (19,46%) | 647 (57,77%) | +38,30 pp [35,09; 41,52] |
| Iniciales (exactas de 280) | 1 | 9 | no disponible |
| Reparacion marcada (exactas de 280) | 103 | 205 | no disponible |
| Reparacion de prefijos (exactas de 280) | 100 | 226 | no disponible |
| Completado (exactas de 280) | 14 | 207 | no disponible |

| Tarea | Reduccion de esfuerzo simulado vs base |
|---|---:|
| Iniciales | 0% |
| Reparacion marcada | 4,46% |
| Reparacion de prefijos | 2,67% |
| Completado | 13,13% |
| Resultado primario global | 0,81% [0,56; 1,09] (por debajo del umbral del 3%) |

Otras metricas reportadas: la finalizacion de palabras alcanzo el 73,93% y la reparacion guiada por ortografia el 80,71%. La latencia mediana / p95 de inferencia fue de 696 / 1.298 ms para OwnWords-2B frente a 565,5 / 1.482 ms del base. El modelo base agoto el tiempo de espera 33 veces y OwnWords-2B ninguna. El resultado primario de ahorro de esfuerzo simulado (0,81%) quedo por debajo del umbral del 3% fijado, debido a que el 86% del coste del base se concentraba en la ruta compartida de iniciales. Los intervalos de confianza del 95% se obtuvieron remuestreando dialogos completos 10.000 veces. Los resultados por tarea son descriptivos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para el archivo GGUF Q4_K_M, mas la sobrecarga del contexto (2.048 tokens). El despliegue probado funciona con `-ngl 0` (sin descarga en GPU) o con `-ngl 99 --device Vulkan0` en Intel Arc.
- GPU recomendadas: el autor probo con Intel Arc Vulkan; por tamano, cualquier GPU con al menos 2 GB de VRAM libre es suficiente. No se han publicado pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM, y tambien en CPU con cuatro hilos (configuracion probada en Windows x64 b13171).
- Opciones de despliegue: llama.cpp (llama-server con endpoint compatible con la API de OpenAI en loopback), y en general cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: latencia mediana de 696 ms y p95 de 1.298 ms en el entorno de evaluacion del autor (Intel Arc Vulkan, prompts congelados, ejecuciones secuenciales). No se reporta throughput en tokens por segundo.
- Restricciones de despliegue: un proceso por escritor en un dispositivo de confianza, servidor en loopback (127.0.0.1), `-np 1`, `-c 2048`, `-t 4`, `--no-webui` y `--reasoning off --reasoning-budget 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OwnWords-2B | 1,88 mil millones | 2.048 | Apache 2.0 | GGUF (Q4_K_M) | Especializado en escritura asistida en ingles; 57,77% de coincidencia exacta en Taskmaster-2 |
| Qwen3.5-2B (base) | 2 mil millones (aprox.) | no disponible | no disponible | safetensors / GGUF | Modelo generalista; 19,46% de coincidencia exacta en el mismo conjunto |
| Modelos generalistas de 2B | 2 mil millones (aprox.) | variable | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa directa disponible es unicamente frente a su modelo base Qwen3.5-2B, donde la adaptacion LoRA mejora la coincidencia exacta en 38,30 puntos porcentuales. No se han publicado comparaciones con otros modelos especializados en comunicacion asistida.

## Limitaciones y advertencias

- El modelo genera candidatos no verificados: el autor advierte explicitamente que las salidas del modelo por si solas pueden cambiar el significado, los nombres o la negacion del texto original.
- Nunca debe conectarse la generacion directamente a voz, mensajeria o acciones sobre dispositivos; requiere un validador separado y un paso de confirmacion humana.
- El resultado primario de ahorro de esfuerzo simulado (0,81%) no alcanzo el umbral del 3% fijado por el autor, por lo que la mejora practica en el flujo completo es limitada.
- Solo soporta ingles (`language: en`); no se han evaluado otros idiomas.
- La ventana de contexto es de 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- El uso previsto es de un unico turno de usuario, sin herramientas y con el razonamiento desactivado; no esta disenado para tool calling ni para agentes.
- La plantilla de chat embebida omite una guarda de ausencia de consulta de usuario respecto al archivo Jinja original.
- No se debe sobrescribir el token de parada de chat del GGUF (248046); la configuracion de texto original usa 248044, que tambien sirve como relleno.
- La revision exacta del proveedor de entrenamiento y el digest del archivo subido no han sido verificados de forma independiente; el adaptador LoRA no se incluye en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos de sesgos ni tasas de alucinacion para este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Div0110/OwnWords-2B
- Editor complementario (demo): https://div0110-ownwords.static.hf.space/
- Probar el modelo en el navegador: https://div0110-ownwords.static.hf.space/?try=model
- Codigo fuente y evaluacion: https://github.com/10Stardust01/OwnWords
- Modelo base Qwen3.5-2B (revision 15852e8): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
