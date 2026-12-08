# Lulu300/gemma-4-e2b-dictation-fr-4bit

## Resumen

Gemma 4 E2B French Dictation Cleanup (4-bit MLX) es un ajuste fino del modelo instructivo google/gemma-4-E2B-it, publicado por el usuario Lulu300, orientado especificamente a la limpieza de dictado por voz en frances y a la correccion de errores foneticos introducidos por sistemas ASR. No es un modelo de proposito general, sino un componente especializado dentro de la aplicacion Sasayaki, un pipeline de dictado local. El modelo parte de la familia Gemma 4 en su variante E2B (aproximadamente 4.646 millones de parametros reales en el repositorio) y se distribuye cuantizado en 4 bits para el framework MLX de Apple Silicon, con un peso en disco de unos 2,5 GB.

La relevancia de esta ficha es acotada pero concreta: demuestra el patron de especializacion de modelos pequenos para tareas de postprocesado ASR, con datos de entrenamiento 100% sinteticos y un enfoque de evaluacion ciega sobre dictados reales. El modelo reporta mejoras medibles de la tasa de error de palabra (WER) respecto al ASR en bruto, pasando de un 4,4% a un 3,2% en un conjunto de 22 dictados, y de un 6,1% a un 4,8% en dictados largos.

Su interes practico esta en el despliegue on-device: cuantizacion de 4 bits, compatibilidad con mlx-swift-lm y un stub de vision minimo que permite cargar el modelo a traves de la fabrica de modelos VLM y aprovechar el drafter especulativo de Google para acelerar la inferencia aproximadamente 2x. La licencia es Apache 2.0 y el unico idioma declarado es el frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B); stub de vision minimo de 5 tensores y 0 capas de vision, sin torre de audio |
| Parametros totales | 4.646.067.491 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con group_size=64 (MLX) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2,5 GB en disco (repo de 2,7 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del instructivo google/gemma-4-E2B-it, por lo que hereda la arquitectura transformer de la familia Gemma 4 en su variante E2B. Sobre esa base se aplica una cuantizacion de 4 bits con group_size=64 para MLX, orientada a Apple Silicon. Una particularidad tecnica es el injerto de un stub de vision "slim" de solo 5 tensores y cero capas de vision reales, sin torre de audio: el objetivo no es dotar al modelo de capacidad visual, sino permitir que se cargue limpiamente a traves de la fabrica de modelos VLM de mlx-swift-lm y que funcione el drafter especulativo de Google (mlx-community/gemma-4-E2B-it-assistant-bf16), que acelera la decodificacion aproximadamente 2x.

El entrenamiento se realizo exclusivamente con datos sinteticos y neutros: 7.642 pares de ASR multi-motor generados a partir de Parakeet, Whisper y Apple Dictation, junto con gemelos foneticos y homofonos y pistas de vocabulario tecnico general. La model card declara explicitamente cero datos privados de usuarios. El modelo admite pistas opcionales en el prompt mediante las etiquetas `Vocabulary:` y `Uncertain:` para incorporar vocabulario y niveles de confianza del ASR. Esta disenado para combinarse con un adaptador LoRA personal local de Sasayaki para personalizacion por hablante. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Limpieza de dictado en frances: correccion de puntuacion, mayusculas, muletillas y segmentacion del texto dictado.
- Reparacion de errores foneticos y homofonos tipicos de sistemas ASR (Parakeet, Whisper, Apple Dictation).
- Aceptacion de pistas de vocabulario y confianza mediante `Vocabulary:` y `Uncertain:` en el prompt.
- Compatibilidad con decodificacion especulativa mediante el drafter de Google, con ganancia de velocidad de aproximadamente 2x.
- Carga a traves de la fabrica de modelos VLM de mlx-swift-lm gracias al stub de vision.
- Integracion con adaptadores LoRA personales por hablante en el ecosistema Sasayaki.
- Capacidades de vision y audio: no disponibles como funcionalidad real (el stub de vision no aporta percepcion visual).
- Tool calling, function calling y razonamiento multi-paso orientado a agentes: no declarados en la informacion disponible.

## Casos de uso

- Dictado por voz en frances en escritorio macOS: el modelo recibe la transcripcion bruta del ASR y devuelve texto limpio con puntuacion y mayusculas, aprovechando la cuantizacion de 4 bits para ejecutarse en local en Apple Silicon.
- Postprocesado de transcripciones de reuniones: se aplicaria sobre la salida de Whisper o Parakeet para corregir homofonos y nombres propios, usando la pista `Vocabulary:` con la lista de participantes y terminos del dominio.
- Correccion de errores foneticos en dominios tecnicos: con vocabulario tecnico inyectado en el prompt, el modelo repara terminos mal transcritos por similitud sonora, un escenario habitual en dictado de documentacion o codigo.
- Integracion en el pipeline Sasayaki: el modelo actua como etapa de limpieza entre el ASR y la entrega final, con el drafter especulativo activo para reducir latencia en dictados largos.
- Personalizacion por hablante: combinado con el adaptador LoRA local de Sasayaki, permite adaptar el estilo de limpieza a la forma de dictar de cada usuario sin reentrenar el modelo completo.
- Procesado por fragmentos de dictados largos: la evaluacion reporta resultados en modo chunked sobre dictados de hasta 4.160 palabras, adecuado para sesiones de dictado prolongadas.
- Prototipado de postprocesado ASR en otros idiomas: aunque solo declara frances, sirve como referencia de metodologia (datos sinteticos multi-motor y evaluacion ciega) para construir variantes en otras lenguas.

## Benchmarks y rendimiento

Evaluacion ciega sobre dictados reales en frances con el drafter activo, segun la model card:

| Conjunto | Dictados | Palabras | WER ASR bruto | WER modelo (one-call) | WER modelo (chunked) |
|---|---|---|---|---|---|
| gold.jsonl | 22 | 3.078 | 4,4% | 3,2% | 3,6% |
| verbatim-ten.jsonl | 10 | 4.160 | 6,1% | 5,1% | 4,8% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en disco: aproximadamente 2,5 GB para los pesos cuantizados a 4 bits; el repositorio completo ocupa 2,7 GB.
- Plataforma: MLX, orientado a Apple Silicon (macOS). No esta pensado para CUDA ni para GPUs de escritorio convencionales.
- GPU recomendadas: chips Apple Silicon con memoria unificada suficiente para alojar los pesos y el drafter; no se especifican modelos concretos en la informacion disponible.
- Cabe en equipos consumer Apple Silicon: si, dado el tamano de 2,5 GB en disco y la cuantizacion de 4 bits.
- Opciones de despliegue: MLX y mlx-swift-lm (fabrica VLMModelFactory); compatible con el drafter mlx-community/gemma-4-E2B-it-assistant-bf16. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica una aceleracion de aproximadamente 2x con el drafter activo, pero no publica cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lulu300/gemma-4-e2b-dictation-fr-4bit | 4.646.067.491 | no disponible | Postprocesado ASR en frances, 4 bits MLX | Apache 2.0 | Hugging Face, MLX |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Instructivo generalista | no disponible en la informacion | Hugging Face |
| mlx-community/gemma-4-E2B-it-assistant-bf16 | no disponible | no disponible | Drafter especulativo para Gemma 4 E2B | no disponible en la informacion | Hugging Face, MLX |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: solo declara soporte de frances y esta disenado para limpieza de dictado, no como modelo generalista.
- Riesgo de alucinacion: al reescribir texto dictado puede introducir correcciones incorrectas, especialmente con vocabulario fuera del dominio o audio de baja calidad.
- Dependencia de plataforma: el formato MLX limita su uso a Apple Silicon; no es portable directamente a CUDA sin conversion.
- Stub de vision sin capacidades reales: el injerto de vision existe solo para compatibilidad de carga, no debe interpretarse como capacidad multimodal.
- Datos de entrenamiento sinteticos: aunque se declaran 7.642 pares multi-motor, la ausencia de datos reales puede limitar la cobertura de acentos, jerga y ruido del mundo real.
- Sin datos publicados de contexto maximo, parametros activos ni composicion detallada del dataset.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B-it, no detalladas en la informacion disponible.
- En produccion, debe combinarse con un ASR upstream y, opcionalmente, con el adaptador LoRA de Sasayaki; su calidad final depende de toda la cadena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lulu300/gemma-4-e2b-dictation-fr-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Drafter especulativo: https://huggingface.co/mlx-community/gemma-4-E2B-it-assistant-bf16
- Repositorio Sasayaki: https://git.simonl.fr/Lulu300/sasayaki
