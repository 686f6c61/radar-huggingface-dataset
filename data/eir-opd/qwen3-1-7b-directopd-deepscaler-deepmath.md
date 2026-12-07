# EIR-OPD/Qwen3-1.7B-DirectOPD-DeepScaleR-DeepMath

## Resumen

Qwen3-1.7B-DirectOPD-DeepScaleR-DeepMath es un modelo de generacion de texto especializado en razonamiento matematico, desarrollado por EIR-OPD. Se trata de un estudiante denso de 2.031.739.904 parametros (aproximadamente 2,03 mil millones) obtenido mediante destilacion Direct-OPD sobre el modelo base Qwen/Qwen3-1.7B, utilizando dos profesores entrenados con post-RL: DeepScaleR-1.5B-Preview y DeepMath-1.5B, con DeepSeek-R1-Distill-Qwen-1.5B como referencia.

El modelo resuelve el problema de obtener capacidades de razonamiento matematico avanzado en un tamano compacto, apto para despliegue con recursos limitados. La relevancia actual radica en que demuestra que la destilacion desde profesores especializados en matematicas permite a un modelo de 1,7B alcanzar resultados notables en competiciones tipo AIME y HMMT sin necesidad de un entrenamiento RL completo desde cero.

La ficha se basa exclusivamente en la model card publicada por el autor y en los metadatos de Hugging Face. No se dispone de informacion sobre licencia ni idiomas soportados, por lo que estos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (aprox. 2,03 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 65,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un transformer denso que hereda la arquitectura de Qwen3-1.7B. El entrenamiento se realizo mediante destilacion Direct-OPD (on-policy distillation) desde dos profesores post-RL: DeepScaleR-1.5B-Preview y DeepMath-1.5B, tomando DeepSeek-R1-Distill-Qwen-1.5B como referencia. El dataset utilizado es skywork-or1-math-dapo-original, con semilla 42 y un total de 300 pasos de entrenamiento, guardando y evaluando cada 20 pasos.

El mejor checkpoint segun validacion es el global_step_120, con un promedio avg@32 de 0,4688 en AIME24+AIME25. La rama `main` contiene el paso final 300, y cada checkpoint guardado esta disponible como una rama `global_step_*`. Los pesos, la configuracion del modelo y el tokenizer se almacenan en formato Hugging Face. No se detalla en la model card la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del proceso de destilacion.

## Capacidades

- Generacion de texto conversacional y de razonamiento matematico de varios pasos.
- Resolucion de problemas matematicos de competicion (AIME, HMMT) mediante cadenas de razonamiento extendidas.
- Destilacion orientada a matemticas: el modelo esta especializado en este dominio, no en proposito general.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a razonamiento matematico multi-paso; no se documenta soporte de agentes generico.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documenta modo thinking explicito ni vision/audio; el entrenamiento se centra en razonamiento matematico.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado sobre problemas tipo AIME y HMMT, por lo que es adecuado para generar soluciones paso a paso en entornos educativos o de evaluacion.
- Tutoria matematica automatizada: puede gestionar la resolucion guiada de ejercicios de algebra, teoria de numeros y combinatoria, explicando el razonamiento intermedio.
- Generacion de datos sinteticos de razonamiento: util para producir trazas de solucion etiquetadas que sirvan para entrenar o evaluar otros modelos matematicos.
- Verificacion de soluciones: dado un problema y una solucion candidata, el modelo puede emplearse para razonar sobre su correccion en pipelines de evaluacion automatica.
- Investigacion en destilacion: sirve como estudiante de referencia para comparar tecnicas de destilacion desde profesores especializados en matematicas.
- Despliegue en entornos con recursos limitados: con aproximadamente 2,03 mil millones de parametros, puede ejecutarse en GPU de consumo para prototipos de razonamiento matematico.

## Benchmarks y rendimiento

Resultados publicados en la model card (avg@32 y Mean@32):

| Benchmark | Metrica | Resultado |
|---|---|---|
| AIME24 + AIME25 | avg@32 | 0,4688 (global_step_120) |
| AIME26 | Mean@32 | 0,4344 (held-out, global_step_120) |
| HMMT Nov | Mean@32 | 0,3000 (held-out, global_step_120) |
| HMMT Feb | Mean@32 | 0,2964 (held-out, global_step_120) |

No se han publicado comparaciones directas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,03 mil millones de parametros, en precision completa (fp16/bf16) requeriria del orden de 4-5 GB de VRAM para los pesos, y en cuantizacion de 8 bits o 4 bits menos, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor; por tamano, cabria en GPU de consumo como RTX 3060/4070/4090 en cuantizacion.
- Cabe en GPU de consumo: probable por tamano, pero no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-DirectOPD-DeepScaleR-DeepMath | 2,03 mil millones | no disponible | Destilacion matematica | no disponible | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (referencia) | 1,5 mil millones | no disponible | Destilacion de razonamiento | no disponible | Hugging Face |
| DeepScaleR-1.5B-Preview (profesor) | 1,5 mil millones | no disponible | RL matematico | no disponible | Hugging Face |
| DeepMath-1.5B (profesor) | 1,5 mil millones | no disponible | Razonamiento matematico | no disponible | Hugging Face |

Los datos de contexto, licencia y rendimiento comparado de los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para matematicas; su rendimiento en tareas generales puede degradarse respecto al Qwen3-1.7B base.
- Riesgo de alucinacion en razonamientos largos: como todo modelo de razonamiento, puede producir pasos intermedios plausibles pero incorrectos.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse antes de produccion.
- Idiomas no disponibles: no se documenta soporte multilingue.
- Contexto no disponible: se desconoce la ventana maxima, lo que limita la planificacion de despliegues con entradas largas.
- Repo de 65,0 GB: incluye multiples ramas de checkpoints, lo que aumenta el coste de almacenamiento y descarga.
- Sin datos de benchmarks frente a alternativas: no es posible situar su rendimiento relativo con rigor.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/EIR-OPD/Qwen3-1.7B-DirectOPD-DeepScaleR-DeepMath
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor DeepScaleR-1.5B-Preview: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Profesor DeepMath-1.5B: https://huggingface.co/zwhe99/DeepMath-1.5B
- Referencia DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
