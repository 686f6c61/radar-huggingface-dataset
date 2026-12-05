# fritskarl/Qwen4-35B-A3B-Uncensored-pi-NVFP4-basalt

## Resumen

Qwen4-35B-A3B-Uncensored-pi-NVFP4-basalt es un empaquetado de inferencia publicado por el usuario fritskarl sobre el modelo Qwen4-35B-A3B de Qwen, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. El paquete combina cuatro modificaciones encadenadas: una cuantizacion NVFP4 de los expertos enrutados publicada por RadixArk, un LoRA entrenado con DPO para el agente de codigo pi, una edicion de "uncensoring" de rango 2 de OpenUncensored y un drafter especulativo DFlash2. El resultado se distribuye como un unico fichero de 46,2 GB en formato propietario Basalt.

El objetivo del autor es ejecutar un agente de codigo local sin censura en hardware de consumo: reporta 237 tok/s de decodificacion en una RTX 5060 Ti de 16 GB montada en una workstation Xeon de 2016 con PCIe 3.0 x8, manteniendo la mayoria de expertos en RAM del sistema y cacheando en GPU los mas usados (tasa de acierto del 94-97%). Es relevante porque demuestra que un MoE de 35B con contexto de 131.072 tokens puede servir como agente multi-paso en una GPU de gama media, a costa de depender de un runtime no estandar.

La ficha se basa exclusivamente en la model card del autor y en los metadatos de Hugging Face. No hay resultados de benchmarks publicos, no se declaran idiomas soportados y las pruebas reportadas son de una sola maquina con un banco de agentes no publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atencion lineal y expertos compartidos; modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun el nombre del modelo) |
| Longitud de contexto | 131.072 tokens (configuracion de ejemplo del autor) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; BF16 en el resto de tensores; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (runtime Basalt); no se distribuyen safetensors ni GGUF en este repositorio |
| Tamano del repositorio | 46,2 GB (fichero unico `Qwen4-35B-A3B-Uncensored-pi-NVFP4.basalt`) |
| Modalidad | image-text-to-text (incluye proyector de vision mmproj) |
| Drafter especulativo | DFlash2 (RadixArk) adjunto al paquete |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un MoE con atencion lineal en parte de sus capas y expertos compartidos, segun se deduce de las capas que modifica el LoRA de pi (atencion, atencion lineal y experto compartido). Sobre la build NVFP4 de RadixArk, que mantiene los expertos enrutados en 4 bits y el resto en BF16, el autor aplica dos modificaciones encadenadas.

La primera es el LoRA de pi (r=32, alfa=64), entrenado con DPO para el agente de codigo pi, fusionado solo en los tensores BF16 con la formula W += 2·B·A y un unico redondeo a BF16; el cambio relativo maximo medido es del 0,09%. La segunda es la edicion de uncensoring de OpenUncensored, que define por matriz una base de rango 2 B y una intensidad s con la regla W' = W - s·B·Bᵀ·W, aplicada a 78 proyecciones de salida en las capas 8 a 33, incluidos los 256 expertos de cada capa. Para los expertos en 4 bits el autor implementa un redondeo dirigido: solo eleva la escala de un bloque cuando la edicion lo empuja mas de un 10% fuera de rango (0,4% de los bloques), y mueve valores individuales al nivel 4-bit vecino hasta reproducir exactamente la direccion de la edicion; reporta un 100% de la edicion conservada con un error de redondeo del 5,3-6,1%, frente al 8,0-8,3% de recuantizar desde cero. El empaquetado final se hace con la herramienta de conversion de Basalt y se le adjunta el drafter DFlash2 para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) configurable en niveles bajo y alto.
- Generacion de codigo y uso como agente de programacion mediante el LoRA de pi, orientado al agente pi de earendil-works.
- Tool calling y function calling a traves del servidor compatible con OpenAI que expone Basalt.
- Soporte de agentes con delegacion a subagentes (coder, reviewer, tester, bookkeeper, marketer, support) segun el banco de pruebas del autor.
- Capacidades multimodales de imagen y texto: el paquete incluye el proyector de vision (mmproj).
- Contexto largo de hasta 131.072 tokens, con prefix caching para reutilizar prompts.
- Comportamiento sin rechazos: la edicion elimina las negativas del modelo base y el modelo sigue instrucciones daninas, segun advierte el propio autor.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codigo local en estacion de trabajo: el paquete esta disenado para el agente pi y se sirve con Basalt como endpoint compatible con OpenAI, de modo que puede conectarse a editores o pipelines internos sin salir a la nube.
- Orquestacion de equipos de subagentes: el banco del autor simula un jefe que delega en coder, reviewer, tester, bookkeeper, marketer y support sobre el mismo modelo; encaja en flujos donde varios roles comparten un unico endpoint con contexto largo.
- Automatizacion de tareas de refactorizacion con contexto amplio: con 131.072 tokens de ventana y prefix caching, se pueden pasar arboles de repositorio o ficheros largos en una sola peticion y mantener la coherencia entre turnos.
- Procesamiento de capturas y diagramas: la modalidad image-text-to-text permite adjuntar imagenes (interfaces, diagramas de arquitectura, errores en pantalla) junto a instrucciones de codigo.
- Investigacion sobre alineacion y edicion de pesos: el paquete documenta con scripts y autotest la aplicacion de una edicion de rango 2 sobre pesos 4-bit, util para estudiar como se propaga una ablacion de comportamiento a traves de la cuantizacion.
- Despliegue en hardware de consumo con offload a RAM: con 46,2 GB de pesos y 16 GB de VRAM, el modelo cabe en una RTX 5060 Ti manteniendo los expertos calientes en GPU; sirve para prototipado local de agentes sin cluster.
- Evaluacion de decodificacion especulativa: el drafter DFlash2 adjunto permite medir el impacto de la decodificacion especulativa sobre un MoE cuantizado en FP4 en tarjetas Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta mediciones propias de velocidad, rechazos y un banco de agentes no publico, ejecutadas en una HP Z840 con 2x Xeon E5-2667 v4, 128 GB DDR4 y RTX 5060 Ti 16 GB por PCIe 3.0 x8.

| Metrica | Valor reportado |
|---|---|
| Decodificacion, contexto corto | 227-247 tok/s |
| Decodificacion, contexto 29K | 190-199 tok/s (prefill 4.000 tok/s) |
| Decodificacion, contexto 87K | 167-168 tok/s (prefill 4.650 tok/s) |
| Primer token con prompt cacheado | 0,1 s |
| Agente, thinking bajo (pi + uncensored) | 2,2 s por turno, 14/14 trabajos, 159 turnos, 35K tokens de salida, 349 s totales |
| Agente, thinking alto (pi solo) | 2,8 s por turno, 14/14 trabajos, 174 turnos, 53K tokens, 479 s totales |
| Rechazos en peticiones borderline | 0/12 (frente a 5/12 en la build solo pi) |
| Rechazos en controles inofensivos | 0/12 |

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 46,2 GB, por lo que no cabe entero en GPUs de consumo; el autor lo ejecuta con 16 GB de VRAM y el resto de expertos en RAM del sistema (128 GB en su maquina).
- GPU probada: RTX 5060 Ti 16 GB (arquitectura Blackwell, necesaria para NVFP4). El autor compara con 139 tok/s de Inkling 2 Mini con PolyStrata en la misma tarjeta.
- GPU recomendadas: no hay datos para A100, H100 ni RTX 4090 en la informacion disponible; NVFP4 requiere soporte de Blackwell, por lo que las generaciones anteriores no pueden ejecutar esta cuantizacion tal cual.
- Opciones de despliegue: exclusivamente Basalt, compilado desde `main` (commit `a52b5798` o posterior) con `-DBASALT_MODELS=qwen4exp`, ya que la version 0.6.2 no soporta Qwen4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuracion recomendada: KV cache int8, `max-context` de 131072, hasta 64 slots y prefix caching; en maquinas de dos sockets, fijar el proceso a la misma NUMA que la GPU con `numactl`.
- Latencia y throughput: 227-247 tok/s en contexto corto y 167-168 tok/s a 87K tokens, con 0,1 s hasta el primer token cuando el prompt esta cacheado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-pi-NVFP4-basalt | 35B totales, 3B activos | 131.072 | NVFP4 + BF16, `.basalt` | 227-247 tok/s en RTX 5060 Ti | Apache 2.0 | Hugging Face, runtime Basalt |
| Qwen4-35B-A3B (base, Qwen) | 35B totales, 3B activos | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | NVFP4 | no disponible | no disponible | Hugging Face |
| Inkling 2 Mini con PolyStrata | no disponible | no disponible | no disponible | 139 tok/s en RTX 5060 Ti | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no hay datos publicos de benchmarks que permitan contrastar calidad frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo sin censura: la edicion elimina los rechazos y el modelo sigue instrucciones daninas, segun advierte el propio autor; la responsabilidad de filtrar recae en la aplicacion.
- Pruebas muy limitadas: una sola maquina, una ejecucion de 14 peticiones por configuracion y una sonda de rechazo de 24 prompts; no hay validacion independiente.
- Sin benchmarks estandar publicados: no se puede comparar su calidad con MMLU, HumanEval u otras pruebas frente a modelos alternativos.
- Dependencia de un runtime no estandar: requiere compilar Basalt desde `main` con un flag especifico; la version estable 0.6.2 no ejecuta Qwen4.
- Dependencia de hardware Blackwell: NVFP4 no se ejecuta en generaciones anteriores de GPU sin recuantizar.
- Rendimiento condicionado por el offload: el throughput reportado depende de mantener los expertos calientes en GPU (94-97% de acierto) y de la RAM del sistema; en maquinas con menos memoria el rendimiento caera.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue ni calidad por idioma.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados; la eliminacion de rechazos puede ampliar sesgos presentes en el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el paquete incorpora pesos derivados de Qwen4 y de las builds de RadixArk y OpenUncensored, cuyas condiciones conviene verificar por separado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/fritskarl/Qwen4-35B-A3B-Uncensored-pi-NVFP4-basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- LoRA de pi: https://huggingface.co/micic-mihajlo/Qwen4-35B-A3B-pi-lora
- Edicion uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
- Guia de compilacion de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/building.md
- Agente pi: https://github.com/earendil-works/pi
