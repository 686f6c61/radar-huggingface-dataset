# manyuan97/SPAR-9B-CoSFT

## Resumen

SPAR-9B-CoSFT es un checkpoint de la familia SPAR (Scaling Native Robot Use in Foundation Models from Pre-Training to Real-Time Deployment), desarrollado por Meituan Robotics y publicado por el usuario manyuan97. Se trata de un modelo de vision-lenguaje (VLM) de 9.409.813.744 parametros construido sobre el backbone sin modificar Qwen/Qwen3.5-9B, orientado a robotica y agentes de uso de robot en entornos embodied.

El checkpoint corresponde a la etapa 2 del ciclo de entrenamiento (Co-SFT multi-fuente de episodio completo con anclas VLM) y se inicializa desde SPAR-9B-CPT. Se entrena sobre aproximadamente 550.000 episodios verificados por replay en 7 suites de simulacion de manipulacion (incluidas 46 tareas RoboDojo de doble brazo) y entre un 8 % y un 16 % de anclas espaciales y de texto VLM, con episodios de hasta 278.000 tokens sin truncar.

Su relevancia radica en que unifica en un unico modelo tareas de manipulacion robotica y comprension visual-lenguaje, con dos modos de control (Think con CoT cinematico compacto y 0-CoT Fast) y sin cabezas de accion adicionales ni modificaciones del vocabulario, lo que facilita el despliegue con vLLM o en un stack de servido de GPU unica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet + 8 capas de atencion completa (backbone Qwen/Qwen3.5-9B sin modificar) |
| Parametros totales | 9.409.813.744 (~9,4 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Episodios de entrenamiento de hasta 278.000 tokens sin truncar; el ejemplo de servido usa `--max-model-len 32768` |
| Tipos de cuantizacion | No disponible (el ejemplo de servido usa `bfloat16`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B sin modificar, con 24 capas Gated DeltaNet y 8 capas de atencion completa, y sin cabezas de accion extra ni cambios en el vocabulario. Esta etapa 2 (Co-SFT) se inicializa desde SPAR-9B-CPT y se entrena con aproximadamente 550.000 episodios verificados por replay procedentes de 7 suites de simulacion de manipulacion, incluidas 46 tareas de doble brazo RoboDojo, combinados con un 8-16 % de anclas espaciales y de texto VLM. Los episodios llegan hasta 278.000 tokens sin truncar.

El checkpoint actua como inicializacion previa al RL para todos los checkpoints de etapa 3. El control es dual: modo Think, con CoT cinematico compacto, y modo 0-CoT Fast. Para la inferencia en modo Fast, la model card indica que se debe hacer prefill hasta los dos puntos de apertura de coordenada (`build_bpe_safe_json_prefill` en `spar.protocol`) sin espacios finales, de modo que la tokenizacion BPE de numeros negativos coincida con la del entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Control de robots y agentes de uso de robot en entornos embodied (manipulacion simulada, tareas de doble brazo).
- Modo Think con CoT cinematico compacto y modo 0-CoT Fast para inferencia de baja latencia.
- Anclas espaciales y de texto VLM integradas en el entrenamiento para razonamiento espacial.
- Comprension visual-lenguaje evaluada en un conjunto de 16 benchmarks VLM (59.214 muestras).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de manipulacion robotica en LIBERO: el modelo se emplea en evaluacion cerrada (closed-loop) sobre LIBERO-2000, LIBERO-Plus y LIBERO-Pro, con los scripts `examples/eval/eval_libero.sh`, alcanzando 94,05 % en LIBERO-2000 en modo Think.
- Despliegue en robotica de tiempo real: el modo 0-CoT Fast permite inferencia sin cadena de pensamiento, adecuado para bucles de control donde la latencia es critica (90,75 % en LIBERO-2000 en este modo).
- Servido en GPU unica: el stack de servido para RTX 5090D y vLLM permite ejecutar el modelo en una sola GPU consumer de gama alta, con `--max-model-len 32768` y prefix caching.
- Inicializacion para RL: el checkpoint sirve como punto de partida para los checkpoints de etapa 3 con aprendizaje por refuerzo.
- Agente embodied multimodal: al combinar anclas VLM con control de robot, el modelo puede interpretar instrucciones en lenguaje natural y generar acciones de manipulacion.
- Investigacion en generalizacion OOD: los benchmarks LIBERO-Plus y LIBERO-Pro (perturbaciones) permiten estudiar la robustez del modelo ante cambios de distribucion.

## Benchmarks y rendimiento

| Benchmark | Think Mode | 0-CoT Fast Mode |
|---|---|---|
| LIBERO-2000 | 94,05 % | 90,75 % |
| LIBERO-Plus (OOD) | 81,21 % | 78,91 % |
| LIBERO-Pro (4-Perturbation OOD) | 73,95 % | 68,86 % |
| 16-Benchmark VLM (59.214 muestras) | 73,09 % (+4,93 pp vs. Base) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,4 mil millones de parametros en `bfloat16` se requieren aproximadamente 19 GB solo para pesos, mas KV cache y activaciones.
- GPU recomendadas: el stack de servido documentado esta pensado para una RTX 5090D de GPU unica; tambien se menciona vLLM como opcion de servido.
- Cabe en GPU consumer: si, segun la model card, en RTX 5090D con el stack de servido incluido.
- Opciones de despliegue: vLLM (`vllm serve manyuan97/SPAR-9B-CoSFT --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`) y el motor de servido RTX 5090D del repositorio SPAR. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-9B-CoSFT | 9,4 mil millones | Hasta 278.000 tokens en entrenamiento; 32.768 en el ejemplo de servido | LIBERO-2000: 94,05 % (Think); VLM 16 benchmarks: 73,09 % | Apache 2.0 | Hugging Face (manyuan97/SPAR-9B-CoSFT) |
| Qwen/Qwen3.5-9B (base) | 9,4 mil millones (mismo backbone) | No disponible | 16-Benchmark VLM: 4,93 pp por debajo de SPAR-9B-CoSFT | No disponible en la informacion proporcionada | Hugging Face |
| SPAR-9B-CPT (etapa previa) | No disponible | No disponible | No disponible | Apache 2.0 (segun la coleccion SPAR) | Hugging Face (coleccion manyuan97/spar) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un VLM de 9,4 mil millones de parametros, conviene validar salidas en produccion.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto de entrenamiento llega a 278.000 tokens, pero el ejemplo de servido limita a 32.768 tokens.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribucion y aviso de licencia.
- Caveat de produccion: en modo 0-CoT Fast es necesario aplicar `build_bpe_safe_json_prefill` hasta los dos puntos de apertura de coordenada sin espacios finales para que la tokenizacion BPE de numeros negativos coincida con la del entrenamiento.
- El checkpoint es una etapa intermedia (etapa 2) pensada como inicializacion para RL; los checkpoints de etapa 3 pueden ofrecer mejor rendimiento.
- El modelo esta orientado a robotica y manipulacion simulada; su rendimiento fuera de esos dominios no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-CoSFT
- Project Page: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- Paper PDF: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- GitHub: https://github.com/manyuan97/spar
- Coleccion SPAR en Hugging Face: https://huggingface.co/collections/manyuan97/spar
