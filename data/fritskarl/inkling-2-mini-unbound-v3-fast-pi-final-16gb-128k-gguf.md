# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF es una cuantizacion GGUF del checkpoint Inkling 2 Mini en su variante Unbound v3, optimizada por el usuario fritskarl para ejecutar un agente de programacion (pi) en una GPU de consumo de 16 GB con contexto completo de 128K y un modelo borrador (drafter) de decodificacion especulativa en la misma tarjeta. El modelo subyacente procede de thinkingmachines/Inkling-2-Mini y ha sido adaptado sucesivamente por nokeepai (eliminacion de rechazos, "Unbound"), harness-hub (adaptador pi) e incoai (drafter DFlash 2), ademas de apoyarse en el trabajo de cuantizacion de Lucebox.

La relevancia de esta ficha no esta en el checkpoint base sino en el empaquetado: un mapa de cuantizacion por capa (Q3mix) que reduce el peso del modelo a 10,3 GiB frente a los 12,0 GiB de una cuantizacion IQ3_M convencional, liberando 1,7 GiB que permiten alojar el drafter y la cache KV de 128K dentro de los 16 GB de VRAM. Segun el autor, el resultado son turnos de agente de aproximadamente 2,4 segundos en una RTX 5060 Ti, con todo el estado residente en la GPU.

La licencia declarada es Apache 2.0, aunque el autor advierte explicitamente de que la variante Unbound elimina los rechazos de seguridad y sigue instrucciones daninas, por lo que la responsabilidad de filtrado recae en quien despliega el modelo. El soporte de idiomas no esta documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), etiqueta `inkling2_loop` en llama.cpp |
| Parametros totales | 494.491.136 (dato de safetensors del repo); el nombre comercial del base alude a 26B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q3mix por capa (mapa por tensor), IQ3_M (build alternativo), Q8_0 para el drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); drafter en safetensors convertido a GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos segun la etiqueta `moe` y el identificador de familia `inkling2_loop` que emplea llama.cpp para cargarlo. La informacion disponible no detalla el numero de expertos, la proporcion de parametros activos, el volumen de tokens de entrenamiento ni la composicion del dataset. Tampoco se documentan las fases de alineacion (RLHF, DPO) del checkpoint original de thinkingmachines.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion y el empaquetado para inferencia. El autor aplica un mapa de tipos por tensor (`quant-map.txt`, usable con `llama-quantize --tensor-type-file`) que asigna precision de forma diferenciada por capa, logrando 10,3 GiB con una calidad que describe como "casi la misma" que IQ3_M. Sobre ese ahorro se anade el drafter DFlash 2 de incoai, cuantizado a Q8_0, que habilita decodificacion especulativa. El autor tambien cita el uso de imatrix y de la etiqueta `polystrata`, un motor alternativo a llama.cpp con nucleos tensoriales FP4 en GPUs RTX 50 que, segun sus mediciones, reduce un 30 % el tiempo por turno.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento agentico multi-paso: el autor lo evalua con el agente de programacion pi en modo de pensamiento `high` durante 170 a 330 turnos por ejecucion.
- Generacion de codigo y documentacion: la tarea de referencia consiste en escribir docstrings y tests para 80 modulos Python.
- Uso de herramientas (tool calling) a traves del harness pi, que ejecuta herramientas entre turnos del modelo.
- Contexto largo efectivo: 128K tokens con compactacion de conversacion a mitad de tarea, manteniendo 8 de 8 hechos plantados segun el autor.
- Decodificacion especulativa mediante el drafter DFlash 2 (solo en llama.cpp; PolyStrata descarga su propia version).
- Modo sin censura: la variante Unbound elimina los rechazos y sigue instrucciones daninas.
- Capacidades multimodales: no disponibles (el flag de vision se desactiva explicitamente en la configuracion de PolyStrata).
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion autonomo en estacion de trabajo: con 128K de contexto y un drafter en la misma GPU de 16 GB, el modelo puede recorrer repositorios de decenas de modulos, escribir tests y docstrings y ejecutar herramientas entre turnos con latencias de unos 2,4 s por paso en una RTX 5060 Ti, segun las mediciones del autor.
- Tareas largas con compactacion de contexto: el benchmark del autor simula un agente que compacta la conversacion a mitad de ejecucion; el modelo conserva hechos plantados (8 de 8) tras la compactacion, lo que lo hace apto para sesiones de refactorizacion prolongadas.
- Generacion de tests automatizados en CI: integrado mediante el harness pi o una API compatible con endpoints, el modelo puede generar suites de pruebas para modulos Python antes de fusionar cambios, aprovechando el tool calling para ejecutar y validar los tests generados.
- Asistencia de codigo en local sin conexion: al ser un GGUF que cabe entero en una GPU de consumo, permite desplegar un asistente de codigo en equipos sin acceso a la nube, con pesos bajo licencia Apache 2.0.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repo incluye el mapa de cuantizacion por tensor y mediciones comparativas entre PolyStrata y llama.cpp, lo que lo convierte en material de referencia para estudiar el equilibrio entre tamano, calidad y velocidad en GPUs de 16 GB.
- Evaluacion de robustez y seguridad: la variante Unbound, sin rechazos, sirve para probar filtros y clasificadores de seguridad propios en un entorno controlado, ya que el autor advierte que el modelo seguira instrucciones daninas.
- Procesamiento de documentos largos en local: la ventana de 128K permite resumir o extraer informacion de codebases y documentos extensos en una sola pasada, siempre que se acepte el riesgo de alucinacion del checkpoint.

## Benchmarks y rendimiento

El autor no publica benchmarks academicos (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones de velocidad de su propio benchmark de agente (pi escribiendo docstrings y tests para 80 modulos Python, pensamiento `high`, contexto 128K) en una RTX 5060 Ti de 16 GB:

| Configuracion | s/turno | Pausa en compactacion | VRAM en uso |
|---|---:|---:|---|
| Este archivo en PolyStrata, con pi-warm-compact | 2,48 / 2,26 / 2,40 | 0 s | 14,5 GB |
| Este archivo en PolyStrata, sin pi-warm-compact | 2,37 / 2,85 | 48-51 s | 14,5 GB |
| Este archivo en llama.cpp + DFlash 2, con pi-warm-compact | 3,40 / 3,45 / 3,32 | 0 s | 15,4 GB |
| IQ3_M (12,0 GiB) en llama.cpp, sin drafter, con pi-warm-compact | 5,31 | 0 s | 15,7 GB |
| IQ3_M en llama.cpp, sin drafter ni warm-compact | 5,30 | 93 s | 15,7 GB |

Segun el autor, todas las ejecuciones superaron los tests y conservaron 8 de 8 hechos plantados tras la compactacion. PolyStrata resulta un 30 % mas rapido por turno que llama.cpp con el mismo archivo y drafter. En un Mac M3 Max, el build oQ4e del mismo checkpoint alcanza 2,45-2,98 s/turno en oMLX + Splash.

## Requisitos de hardware

- VRAM estimada: 14,5 GB en PolyStrata y 15,4 GB en llama.cpp, incluyendo modelo, contexto de 128K y drafter; el archivo del modelo pesa 10,3 GiB y el drafter Q8_0 unos 0,5 GiB.
- GPU de referencia del autor: NVIDIA RTX 5060 Ti de 16 GB, con todo el estado residente en la tarjeta y sin derrame a RAM del sistema.
- GPU recomendadas: cualquier NVIDIA con 16 GB o mas de VRAM; en tarjetas RTX 50 el autor recomienda PolyStrata por sus nucleos tensoriales FP4.
- Cabe en GPU de consumo: si, en RTX 5060 Ti de 16 GB segun las mediciones; el build IQ3_M de 12,0 GiB tambien cabe pero deja solo 0,6 GB libres, sin espacio para el drafter.
- Opciones de despliegue: PolyStrata (recomendado por el autor, un request a la vez, estado experimental para Inkling) y llama.cpp b12898 con el drafter DFlash 2; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 2,26-2,48 s por turno de agente en PolyStrata y 3,32-3,45 s en llama.cpp con drafter; sin drafter y con IQ3_M, 5,3 s por turno. No se publican cifras de tokens por segundo.
- En Mac: usar el build oQ4e con oMLX + Splash; el autor no recomienda el IQ3_M sobre PolyStrata Metal (5,6-6,1 s/turno).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Q3mix + DFlash 2) | 494 M declarados en safetensors (base comercializado como 26B) | 128K | 2,26-2,48 s/turno en PolyStrata; 3,32-3,45 en llama.cpp | Apache 2.0 | GGUF en Hugging Face |
| Build IQ3_M del mismo autor | igual | 128K | 5,30-5,31 s/turno en llama.cpp, sin espacio para drafter | Apache 2.0 | GGUF en Hugging Face |
| Build oQ4e del mismo autor | igual | no disponible | 2,45-2,98 s/turno en M3 Max (oMLX + Splash) | Apache 2.0 | MLX en Hugging Face |

No se dispone de datos para comparar con modelos de otras familias de tamano o tarea similares; la informacion proporcionada solo permite contrastar los distintos empaquetados del mismo checkpoint.

## Limitaciones y advertencias

- Modelo sin censura: la variante Unbound elimina los rechazos y sigue instrucciones daninas; el autor delega en el usuario la responsabilidad de uso y el filtrado de la aplicacion.
- Pruebas limitadas: una sola maquina, diez ejecuciones de agente autonomo a 128K y las mediciones de cuantizacion; el checkpoint base se probo mas en el build oQ4e para MLX.
- Discrepancia de tamano: los safetensors declaran 494.491.136 parametros mientras el nombre comercial del base alude a 26B; la informacion no aclara si se trata de parametros activos, de un error de etiquetado o de otra convencion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el benchmark del autor mide retencion de hechos plantados, no veracidad general.
- Idiomas: sin documentar; no hay garantia de calidad fuera del ingles.
- Solo texto: la vision se desactiva explicitamente en la configuracion recomendada.
- Rendimiento dependiente del motor: PolyStrata esta en estado experimental para Inkling y sirve una peticion a la vez, lo que limita el despliegue multiusuario.
- Calidad de cuantizacion: el autor afirma calidad "casi la misma" que IQ3_M sin publicar metricas de perplejidad ni evaluaciones estandar.
- Trazabilidad de licencias: al encadenar cinco modelos base de terceros, conviene verificar las condiciones de cada uno antes de un uso comercial, aunque la licencia declarada del empaquetado sea Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Build IQ3_M del mismo autor: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Build oQ4e para Mac: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador pi: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Drafter DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Base de cuantizacion LuceLoop: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Motor PolyStrata: https://github.com/simplexai-labs/PolyStrata
- Agente pi: https://github.com/earendil-works/pi
- Benchmark pi-warm-compact: https://github.com/fritskarl/pi-warm-compact
