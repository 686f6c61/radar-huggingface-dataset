# HydraAiM/Qwen3.6-35B-A3B-EXL3-HalfRate-T5-FV

## Resumen

Qwen3.6-35B-A3B-EXL3-HalfRate-T5-FV es una cuantizacion EXL3 del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario HydraAiM. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada para velocidad de inferencia de un modelo MoE multimodal (texto e imagen) de la familia Qwen3.6. El prefijo "FV" indica "Faster Version": la build prima el rendimiento en decodificacion sobre la fidelidad bit a bit respecto al modelo BF16 original.

El modelo base declara 35B de parametros totales con 3B activos por token (MoE), aunque el recuento real de tensores en safetensors es de 11.886.843.904 parametros. Ocupa 23.9 GB en disco incluyendo la torre de vision y la cabeza MTP (multi-token prediction), y esta disenado para caber en un presupuesto de 24 GB repartido entre dos GPU de consumo. Emplea cuantizacion mixta por tensor con una media de 5.09 bits por peso, incluyendo tensores de 4.5 bits ("half rate") en las proyecciones gate/up de los expertos enrutados de las capas 8 a 29.

Su relevancia practica es doble: por un lado demuestra que un MoE multimodal de esta escala puede servirse a velocidades superiores a 200 tok/s en hardware consumer; por otro, requiere un fork no oficial de exllamav3 (hunterxma/exllamav3-half-bit) porque los tensores de 4.5 bits no son cargables por la libreria estandar. La licencia heredada del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet mixers + atencion) y cabeza MTP; torre de vision |
| Parametros totales | 11.886.843.904 (segun safetensors); el nombre del modelo base declara 35B-A3B |
| Parametros activos | 3B (denominacion del modelo base, no verificado en esta ficha) |
| Longitud de contexto | 96k en la configuracion probada (cache KV de 8 bits); el instalador ajusta a 32k por defecto, ampliable a 98.304 tokens |
| Tipos de cuantizacion | EXL3 mixta: 8 bits (experto compartido, cabeza MTP), 6 bits (atencion, mixers Gated DeltaNet, cabeza de salida, torre de vision), 5-6 bits (expertos enrutados capas 0-7 y 30-39), 5 bits (down projections de expertos capas 8-29), 4.5 bits (gate/up de expertos capas 8-29); media 5.09 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (requiere exllamav3 con soporte half-rate) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente es la del Qwen3.6-35B-A3B: un transformer con mezcla de expertos (MoE) que combina capas de atencion con "Gated DeltaNet mixers", ademas de una torre de vision para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa con borradores generados por el propio modelo. El modelo base incorpora modo de razonamiento (thinking) con un presupuesto maximo de 81.920 tokens segun la model card.

La innovacion tecnica de esta build es la asignacion granular de bits por tensor. Las proyecciones gate/up de los expertos enrutados de las capas 8-29 se rebajan de 5 a 4.5 bits, lo que ahorra 0.74 GB y permite que el modelo completo (con MTP y vision) entre por debajo de 24 GB. El resto de componentes mantiene precisiones mayores: 8 bits para el experto compartido y la cabeza MTP, 6 bits para atencion, mixers, cabeza de salida y torre de vision. La divergencia respecto al BF16 medida como KLD medio en texto retenido es de 0.0157, practicamente identica a la de la build hermana T5 (0.0156). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable y presupuesto de hasta 81.920 tokens.
- Procesamiento multimodal image-text-to-text mediante torre de vision integrada.
- Generacion de codigo: HumanEval 97.0% y LiveCodeBench hard 53.8% en las pruebas del autor.
- Razonamiento matematico: GSM8K 95.5% y AIME 90.0%.
- Tool calling / function calling: 200/200 en el conjunto propio del autor.
- Tareas de agente multi-paso: 40/40 en el conjunto propio del autor.
- Seguimiento de instrucciones: IFEval estricto 89.3% e IFBench 64.7%.
- Contexto largo: 14/14 en el conjunto propio con 96k de ventana.
- Decodificacion especulativa mediante cabeza MTP (siete borradores en la configuracion por defecto).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta imagenes y texto, por lo que puede emplearse en soporte tecnico donde el usuario adjunta capturas de pantalla o fotografias de errores, manteniendo conversaciones multi-turno con hasta 96k tokens de contexto.
- Generacion de codigo en produccion: con HumanEval al 97% y soporte de tool calling, puede integrarse en pipelines de CI/CD o en asistentes de IDE que invocan herramientas externas (ejecutar tests, consultar repositorios) mediante function calling.
- Agentes autonomos de multiple pasos: la puntuacion perfecta en el conjunto de tareas de agente del autor y la ventana de 96k lo hacen adecuado para flujos que requieren planificacion, lectura de documentos largos y ejecucion de acciones encadenadas.
- Analisis de documentos extensos con componentes visuales: informes con graficos, facturas escaneadas o articulos cientificos, aprovechando la ventana larga y la torre de vision en una sola pasada.
- Razonamiento matematico y cientifico asistido: con GSM8K al 95.5% y GPQA Diamond al 85.4%, sirve para tutoria o verificacion de calculos en entornos educativos o de investigacion, activando el modo thinking para problemas complejos.
- Despliegue en laboratorio con hardware de consumo: al caber en 24 GB repartidos entre dos GPU (por ejemplo, RTX 3060 12 GB + RTX 5060 Ti 16 GB) y alcanzar 213 tok/s, es viable para prototipado e investigacion sin acceso a clusters.
- Servidor compatible con OpenAI: el instalador genera un `serve.sh` que expone la API en el puerto 8000, lo que permite sustituir backends en aplicaciones existentes sin cambios de codigo.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados con thinking activado, muestreo de produccion, presupuesto maximo de 81.920 tokens y una sola semilla. Las puntuaciones de la model card de Qwen se incluyen solo como referencia y no son directamente comparables (subconjuntos distintos).

| Suite | T5 FV (esta build) | T5 (build hermana) | Qwen card (BF16) |
|---|---|---|---|
| MMLU-Pro (154 preguntas) | 130/154 (84.4%) | 132/154 | 85.2 |
| AIME (60 problemas) | 54/60 (90.0%) | 56/60 | 92.7 |
| GPQA Diamond | 169/198 (85.4%) | 162/198 | 86.0 |
| HLE (opcion multiple, 150) | 31/150 (20.7%) | 29/150 | 21.4 |
| LiveCodeBench hard (80) | 43/80 (53.8%) | 45/80 | no disponible |
| IFBench (300) | 194/300 (64.7%) | 180/300 | no disponible |
| IFEval (150, estricto) | 134/150 (89.3%) | 138/150 | no disponible |
| HumanEval | 159/164 (97.0%) | 163/164 | no disponible |
| GSM8K (200) | 191/200 (95.5%) | 191/200 | no disponible |
| Instruction following (200, propio) | 198/200 | 196/200 | no disponible |
| Tool calls (200, propio) | 200/200 | 200/200 | no disponible |
| Agent tasks (40, propio) | 40/40 | 40/40 | no disponible |
| Long context (14, propio) | 14/14 | 14/14 | no disponible |
| Total | 1.557/1.910 | 1.546/1.910 | no disponible |

Rendimiento de decodificacion medido en RTX 3060 12 GB + RTX 5060 Ti 16 GB, contexto de 96k cargado y cache KV de 8 bits: 213 tok/s para T5 FV frente a 177 tok/s para T5. Una instalacion limpia mediante el instalador sirvio entre 173 y 184 tok/s de extremo a extremo con respuestas de 768 tokens. KLD medio frente a BF16 en texto retenido: 0.0157.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 23.9 GB en disco; con cache KV de 8 bits y contexto de 96k se sirvio en 12 GB + 16 GB repartidos entre dos GPU. Una sola tarjeta de 24 GB no aloja el modelo completo.
- GPU probadas: RTX 3060 12 GB + RTX 5060 Ti 16 GB. Se requiere NVIDIA con compute capability 7.5 o superior.
- Cabe en GPU consumer: si, en configuracion multi-GPU de 24 GB agregados. Con menos VRAM, el fork permite mantener algunos expertos en CPU a costa de velocidad.
- Controladores: CUDA 12.6 o superior; 12.8+ para la serie RTX 50.
- Opciones de despliegue: exclusivamente exllamav3 con el fork half-rate (hunterxma/exllamav3-half-bit). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los tensores de 4.5 bits no son cargables por la libreria estandar.
- Instalacion: Linux, git, compilador de C++ y unos 12 GB de disco libre; el proceso tarda entre 15 y 40 minutos, mayoritariamente compilacion. No requiere el CUDA toolkit.
- Latencia y throughput: 213 tok/s de decodificacion en la configuracion probada; 173-184 tok/s de extremo a extremo con el instalador por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-EXL3-HalfRate-T5-FV (esta ficha) | 11,89B reales; 35B-A3B nominal | 96k probado | EXL3 (fork half-rate) | Apache-2.0 | 213 tok/s; 1.557/1.910 en benchmarks del autor |
| Qwen3.6-35B-A3B-EXL3-HalfRate-T5 | mismos | 96k probado | EXL3 (fork half-rate) | Apache-2.0 | 24.5 GB; 177 tok/s; KLD 0.0156; 1.546/1.910 |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B-A3B | no disponible | safetensors | Apache-2.0 | Referencia de fidelidad; requiere mucho mas VRAM |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos adicionales en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere un fork no oficial de exllamav3; la libreria estandar no carga los tensores de 4.5 bits. Esto implica dependencia de un repositorio de terceros y de un commit concreto (615291f) para reproducibilidad.
- No es compatible con los stacks de despliegue habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad a produccion.
- Todos los benchmarks proceden de una sola semilla y los kernels MoE no son deterministas bit a bit; repeticiones sucesivas varian en unas pocas preguntas.
- El KLD se midio sobre texto retenido propio del autor, no sobre un conjunto estandar publico.
- Las puntuaciones de la model card de Qwen corresponden a subconjuntos distintos y no son directamente comparables con las del autor.
- El recuento real de parametros en safetensors (11,89B) difiere de la denominacion nominal del modelo base (35B-A3B); conviene verificar la configuracion antes de dimensionar infraestructura.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados; se desconoce el comportamiento fuera del ingles y el chino.
- Riesgo de alucinacion inherente a los modelos generativos; el 20.7% en HLE multiple-choice sugiere cautela en tareas de conocimiento avanzado.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los terminos de Qwen/Qwen3.6-35B-A3B.
- El rendimiento medido corresponde a un hardware concreto (RTX 3060 + RTX 5060 Ti); en otras configuraciones las cifras de tok/s pueden diferir sustancialmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HydraAiM/Qwen3.6-35B-A3B-EXL3-HalfRate-T5-FV
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Build hermana (T5): https://huggingface.co/HydraAiM/Qwen3.6-35B-A3B-EXL3-HalfRate-T5
- Fork de exllamav3 con soporte half-rate: https://github.com/hunterxma/exllamav3-half-bit
- Commit probado del fork: https://github.com/hunterxma/exllamav3-half-bit/commit/615291fbdbddfa3b055ded1b791ee995c26ddf3c
