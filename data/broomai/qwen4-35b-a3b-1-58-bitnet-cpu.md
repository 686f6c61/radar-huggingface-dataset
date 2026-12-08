# BroomAI/Qwen4-35B-A3B-1.58-Bitnet-CPU

## Resumen

Broom-Qwen4-35B-A3B es una conversion del modelo base Qwen4-35B-A3B a un formato ternario de 1,58 bits denominado `.broom`, acompanada de un motor de inferencia propio en C++ con soporte AVX2 y OpenMP. El trabajo lo firma BroomAI (fundador: kushagra singh), que no entrena el modelo original sino que se encarga de la cuantizacion ternaria, del formato de pesos y del runtime de CPU. El objetivo es claro: hacer que un modelo de 35.000 millones de parametros totales quepa en unos 10 GB y se pueda ejecutar en un procesador convencional sin GPU ni CUDA.

La arquitectura es un transformer de mezcla de expertos (MoE) con 40 capas que combinan Gated DeltaNet y atencion dispersa con indexador, ademas de hyper-connections. Activa aproximadamente 3.320 millones de parametros por token (8 de 256 expertos enrutados mas un experto compartido), lo que reduce drasticamente el ancho de banda de memoria necesario en cada paso de decodificacion. El contexto declarado en la configuracion alcanza 1.048.576 tokens, aunque la propia model card reconoce que en esta release solo se han probado contextos cortos.

La relevancia de esta ficha es doble: por un lado, demuestra que la cuantizacion extrema (ternaria) aplicada a un MoE grande permite inferencia en CPU con un consumo de RAM de unos 7,8 GB; por otro, expone las limitaciones de una release muy temprana (0 descargas, sin benchmarks publicados, prefill de un token cada vez y velocidades de 2,6 tokens/s en una VM de 4 vCPU). Es una pieza interesante para investigacion y experimentacion, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas de atencion dispersa con indexador, patron DDDA repetido, hyper-connections de 4 flujos |
| Parametros totales | 35,04B |
| Parametros activos | ~3,32B por token (top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | Hasta 1.048.576 tokens segun config; solo se han probado contextos cortos en esta release |
| Tipos de cuantizacion | Ternaria de 1,58 bits (formato `.broom` v4); no se documentan otras variantes |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.broom` v4 (aprox. 10,3 GB); no se distribuyen safetensors ni GGUF |
| Tamano del repo | 10,6 GB |
| Tamano oculto | 2048 |
| Ancho de experto | 512 |
| Vocabulario | 248.320 tokens |
| Modalidad | Texto en esta release (los modulos de vision no se usan, pese al pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida poco habitual: 40 capas en las que se alternan bloques Gated DeltaNet (un tipo de atencion lineal con estado recurrente) y bloques de atencion dispersa con un indexer que selecciona que posiciones atender, siguiendo un patron DDDA repetido. Sobre esa columna vertebral se monta una capa MoE con 256 expertos enrutados de ancho 512, de los que se activan los 8 mejores por token, mas un experto compartido siempre activo. Las hyper-connections de 4 flujos conectan las capas con caminos residuales multiples.

BroomAI no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF, DPO u otra fase de alineamiento; la model card se limita a atribuir el entrenamiento a los autores del modelo base. La innovacion tecnica de esta release es la conversion a ternario: los pesos de los expertos se almacenan como valores de 1,58 bits (esencialmente -1, 0 y +1 con escalas), lo que reduce el modelo completo a unos 10,3 GB. El runtime es un motor C++ propio con kernels AVX2 y OpenMP, compilado en tiempo de ejecucion desde `engine/broom_runtime.py`, que carga el archivo `.broom`, ejecuta una autocomprobacion del camino rapido y abre una consola de chat. El prefill en esta version procesa los tokens de uno en uno, lo que explica su baja velocidad.

## Capacidades

- Generacion de texto en ingles e hindi, con soporte de conversacion multi-turno mediante plantilla de chat propia.
- Razonamiento y generacion de codigo: la model card incluye un ejemplo de generacion de una funcion Python para invertir una cadena.
- Mezcla de expertos con enrutamiento top-8, lo que permite especializacion interna por tipo de tarea sin activar todos los parametros.
- Inferencia en CPU sin GPU, con un unico archivo de pesos y un runtime autocontenido.
- Contexto teorico de hasta 1.048.576 tokens declarado en configuracion (no validado en esta release).
- Capacidad multimodal (image-text-to-text) declarada en el pipeline, pero no operativa: los modulos de vision no se usan en esta release.
- No se documenta soporte de tool calling, function calling ni razonamiento agentico multi-paso.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Experimentacion con cuantizacion ternaria: investigadores que quieran estudiar el impacto de pesos de 1,58 bits en un MoE de 35B pueden cargar el modelo en una maquina de 16 GB de RAM y comparar salidas con el modelo base en fp16.
- Inferencia en entornos sin GPU: servidores, portatiles o instancias cloud solo-CPU donde no hay acelerador disponible y se necesita un modelo grande con consumo de RAM contenido (unos 7,8 GB tras la carga).
- Educacion y docencia: el runtime se compila y se lanza con un solo script, lo que facilita explicar en clase como funciona un MoE, el enrutamiento de expertos y la decodificacion token a token.
- Procesamiento por lotes de baja prioridad: tareas de generacion de texto en ingles o hindi donde el throughput no es critico (2,6 tokens/s en 4 vCPU) y se prefiere no ocupar GPUs.
- Prototipado de asistentes conversacionales en hindi: el soporte declarado de hindi permite probar respuestas y plantillas de chat en ese idioma antes de invertir en infraestructura GPU.
- Investigacion sobre arquitecturas hibridas: las capas Gated DeltaNet y la atencion dispersa con indexador se pueden instrumentar y perfilar con el desglose de tiempos por componente que ofrece la model card (MoE, DeltaNet, atencion, hyper-connections, LM head).
- Pruebas de concepto de despliegue en Kaggle: el notebook de inicio rapido permite ejecutar el modelo en una VM gratuita de 4 vCPU con Internet activado, util para validar pipelines antes de comprar hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye mediciones de velocidad y memoria, realizadas en una VM de Kaggle con 4 vCPU, batch size 1 y en estado estacionario:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion | ~2,6 tokens/s (386 ms por token) |
| Velocidad de prefill | ~5,5 tokens/s (procesamiento token a token) |
| RAM en uso tras la carga | ~7,8 GB |
| Peso del archivo `.broom` | ~10,3 GB |

Desglose del tiempo por token decodificado:

| Componente | ms por token |
|---|---|
| MoE disperso + experto compartido | 142 |
| Gated DeltaNet (30 capas) | 90 |
| Atencion dispersa (10 capas) | 59 |
| Hyper-connections | 43 |
| LM head | 37 |
| Otros | 15 |

## Requisitos de hardware

- RAM: al menos 16 GB recomendados para cargar el modelo (unos 7,8 GB en uso tras la carga y 10,3 GB de archivo en disco).
- CPU: se requiere AVX2 y FMA; el numero de nucleos y el ancho de banda de memoria son los factores que mas afectan a la velocidad.
- GPU: no se necesita ni se soporta CUDA en esta release; el motor es exclusivamente de CPU.
- Caben en GPU consumer: no aplica, ya que el formato `.broom` no se puede cargar en GPUs con los runtimes habituales.
- Opciones de despliegue: unicamente el runtime propio `engine/broom_runtime.py` (C++ con AVX2/OpenMP). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: Python 3.10+, PyTorch (CPU), g++ y una build de transformers desde GitHub, ya que la arquitectura `qwen4_moe` aun no esta en una release estable.
- Latencia y throughput: ~2,6 tokens/s de decodificacion y ~5,5 tokens/s de prefill en 4 vCPU; se espera mejora con mas nucleos y memoria mas rapida, aunque no se aportan cifras para otras configuraciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B ni de alternativas ternarias comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible. A continuacion se comparan solo los atributos estructurales conocidos:

| Modelo | Parametros totales / activos | Contexto | Formato / cuantizacion | Licencia | Ejecucion en CPU |
|---|---|---|---|---|---|
| Broom-Qwen4-35B-A3B (esta ficha) | 35,04B / ~3,32B | Hasta 1.048.576 (no validado) | `.broom` ternario 1,58 bits, ~10,3 GB | Apache 2.0 | Si, motor propio AVX2 |
| Qwen4-35B-A3B (base) | 35B / ~3B | No disponible en la informacion | Pesos originales (no disponible) | No disponible en la informacion | No documentado |
| Alternativas ternarias de gran escala | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Release muy temprana: 0 descargas, 1 like y creada el 2026-12-08, sin validacion externa ni benchmarks publicados.
- Solo se han probado contextos cortos, pese a que la configuracion declara hasta 1.048.576 tokens; no hay evidencia de que el modelo funcione correctamente con contextos largos.
- Idiomas limitados a ingles e hindi; no se documenta soporte de castellano ni de otros idiomas.
- La modalidad de vision no esta operativa en esta release, aunque el pipeline figure como image-text-to-text.
- Prefill token a token: la velocidad de procesamiento inicial es muy baja (~5,5 tokens/s), lo que penaliza prompts largos.
- Throughput de decodificacion de ~2,6 tokens/s en 4 vCPU, insuficiente para aplicaciones interactivas en tiempo real.
- Dependencia de una build de transformers desde GitHub (`qwen4_moe` no esta en release), lo que puede romper la reproducibilidad si el repositorio cambia.
- Riesgo de alucinacion y sesgos: no se documenta ninguna evaluacion de sesgos, seguridad ni alineamiento; el modelo base tampoco se describe en ese aspecto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de la conversion ternaria ni sobre el cumplimiento de las condiciones del modelo base.
- El runtime es custom y no se integra con el ecosistema estandar (vLLM, llama.cpp, TGI), lo que limita el despliegue en produccion.
- El modelo base no fue entrenado por BroomAI; cualquier problema de calidad del modelo original se hereda en la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BroomAI/Qwen4-35B-A3B-1.58-Bitnet-CPU
- Notebook de inicio rapido en Kaggle: https://www.kaggle.com/kernels/welcome?src=https://huggingface.co/BroomAI/Qwen4-35B-A3B-1.58-Bitnet-CPU/resolve/main/Broom_Kaggle_Quickstart.ipynb
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios adicionales ni demos del autor.
