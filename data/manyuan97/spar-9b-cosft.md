# manyuan97/SPAR-9B-CoSFT

## Resumen

SPAR-9B-CoSFT es un checkpoint de la etapa 2 del proyecto SPAR (Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment), desarrollado por Meituan Robotics. Se trata de un modelo de visión-lenguaje-acción (VLA) construido sobre el backbone sin modificar de Qwen/Qwen3.5-9B, con 9.409.813.744 parámetros, que integra el control nativo de robots directamente en un modelo fundacional sin cabezas de acción adicionales ni modificaciones del vocabulario.

El modelo resuelve el problema de conectar la comprensión visual y lingüística de un VLM con la generación de acciones motoras en entornos de manipulación robótica. Se inicializa desde SPAR-9B-CPT y se entrena mediante Co-SFT (co-supervisión de ajuste fino) sobre aproximadamente 550.000 episodios verificados por replay, procedentes de 7 suites de simulación de manipulación, incluidas 46 tareas bimanuales de RoboDojo, combinados con anclajes espaciales y textuales de VLM.

Su relevancia actual radica en que sirve como inicialización pre-RL para todos los checkpoints de la etapa 3 del proyecto, y demuestra que un VLM de propósito general puede adaptarse a control robótico de tiempo real manteniendo capacidades de razonamiento visual y espacial, con modos duales de inferencia (Think con cadena de pensamiento cinemática compacta y 0-CoT Fast).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet + 8 capas de atención completa (backbone Qwen3.5-9B sin modificar) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 278K tokens en entrenamiento (episodios sin truncar); serving recomendado con max-model-len 32768 |
| Tipos de cuantizacion | No disponible (el ejemplo de serving usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo emplea el backbone Qwen3.5-9B sin modificaciones: una arquitectura híbrida compuesta por 24 capas Gated DeltaNet (atención lineal con estado recurrente) y 8 capas de atención completa, lo que permite manejar secuencias muy largas con coste computacional reducido. No se añaden cabezas de acción ni se altera el vocabulario, de modo que el control robótico se expresa a través de la propia generación de tokens del modelo.

El entrenamiento corresponde a la etapa 2 (Full-Episode Multi-Source & VLM Co-SFT), partiendo de SPAR-9B-CPT. Se utilizaron aproximadamente 550.000 episodios verificados por replay de 7 suites de simulación de manipulación (incluyendo 46 tareas bimanuales de RoboDojo) y entre un 8% y un 16% de anclajes espaciales y textuales de VLM, con episodios de hasta 278K tokens sin truncar. El modelo soporta dos modos de control: Think, con cadena de pensamiento cinemática compacta, y 0-CoT Fast, sin cadena de pensamiento. Para la inferencia 0-CoT se requiere un prefill BPE-safe hasta los dos puntos de apertura de coordenada (función `build_bpe_safe_json_prefill` en `spar.protocol`) sin espacios finales, para que la tokenización BPE de números negativos coincida con la del entrenamiento.

## Capacidades

- Generación de acciones robóticas de manipulación en formato de coordenadas, con control nativo integrado en el espacio de tokens del VLM.
- Razonamiento visual y espacial: mantiene las capacidades del VLM base, con anclajes espaciales y textuales durante el ajuste.
- Modo Think: cadena de pensamiento cinemática compacta para tareas que requieren planificación explícita.
- Modo 0-CoT Fast: inferencia directa sin cadena de pensamiento, orientada a control en tiempo real.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text).
- Manejo de episodios de contexto largo, hasta 278K tokens en entrenamiento.
- Soporte de tareas bimanuales (46 tareas de RoboDojo) y manipulación en 7 suites de simulación.
- Compatible con endpoints (tag endpoints_compatible) y serving mediante vLLM.

## Casos de uso

- Manipulación robótica en simulación: evaluación cerrada en LIBERO y suites derivadas, usando el modelo como política de control que recibe observaciones visuales y genera comandos de acción. Adecuado por su entrenamiento específico en estas suites y su rendimiento del 94,05% en LIBERO-2000 en modo Think.
- Control de robots bimanuales: las 46 tareas de RoboDojo incluidas en el entrenamiento permiten abordar manipulación con dos brazos, donde el contexto largo ayuda a mantener coherencia entre subtareas.
- Despliegue en tiempo real en hardware de consumo: el modo 0-CoT Fast, junto con el stack de serving para RTX 5090D, permite ejecutar el modelo en una única GPU consumer para bucles de control cerrado.
- Inicialización para ajuste fino con RL: al ser el checkpoint pre-RL de la etapa 3, sirve como punto de partida para entrenamiento por refuerzo en tareas robóticas específicas.
- Investigación en VLA y modelos fundacionales: permite estudiar la transferencia de capacidades VLM a control motor sin modificar la arquitectura del backbone, útil para experimentos de ablación sobre modos Think frente a 0-CoT.
- Evaluación de robustez fuera de distribución: los benchmarks LIBERO-Plus y LIBERO-Pro (perturbaciones) permiten medir el comportamiento ante variaciones visuales y físicas, útil para validar políticas antes de pasar a hardware real.
- Anclaje de razonamiento espacial: el modelo conserva capacidades de VLM (evaluado en un conjunto de 16 benchmarks con 59.214 muestras), por lo que puede emplearse en tareas de comprensión visual que requieran localización y razonamiento espacial.

## Benchmarks y rendimiento

| Benchmark | Modo Think | Modo 0-CoT Fast |
|---|---|---|
| LIBERO-2000 | 94,05% | 90,75% |
| LIBERO-Plus (OOD) | 81,21% | 78,91% |
| LIBERO-Pro (4 perturbaciones OOD) | 73,95% | 68,86% |
| 16-Benchmark VLM (59.214 muestras) | 73,09% (+4,93 pp frente al base) | — |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19 GB solo para pesos (9,4B parámetros), más overhead de KV cache y activaciones; con contexto de 32K la demanda crece de forma notable.
- GPU recomendadas: A100 80 GB o H100 para contextos largos y serving con vLLM; RTX 5090D (32 GB) validada por el autor para el stack de serving de una sola GPU.
- Cabe en GPU consumer: sí, en RTX 5090D (32 GB) según el stack oficial; en GPUs de 24 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: vLLM (`vllm serve manyuan97/SPAR-9B-CoSFT --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`), stack de serving para RTX 5090D del repositorio SPAR, y evaluación cerrada mediante `examples/eval/eval_libero.sh`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-9B-CoSFT | 9,4B | Hasta 278K en entrenamiento; 32K en serving | VLA sobre Qwen3.5-9B, control robótico nativo | Apache 2.0 | Hugging Face (manyuan97) |
| Qwen3.5-9B (base) | 9,4B | No disponible | VLM de propósito general | No disponible en la información | Hugging Face (Qwen) |
| SPAR-9B-CPT | No disponible | No disponible | Etapa 1 del proyecto SPAR (pre-entrenamiento) | Apache 2.0 (según colección) | Hugging Face (manyuan97) |

No se dispone de datos de benchmarks comparativos con otros modelos VLA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en control robótico: su uso fuera de tareas de manipulación o de las suites de entrenamiento puede degradar el rendimiento; los benchmarks OOD (LIBERO-Plus, LIBERO-Pro) muestran caídas claras respecto a LIBERO-2000.
- El modo 0-CoT Fast exige un prefill BPE-safe específico; un prefill incorrecto altera la tokenización de números negativos y puede producir acciones erróneas.
- Sesgos conocidos: no documentados en la información disponible; al heredar el backbone Qwen3.5-9B, podría arrastrar sesgos del corpus del modelo base.
- Riesgo de alucinación: no evaluado específicamente para este checkpoint; en tareas de razonamiento visual podría generar descripciones o coordenadas no fundamentadas.
- Idiomas soportados: no disponibles; no se especifica el comportamiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento de simulación.
- Despliegue en producción: requiere el paquete SPAR y su protocolo de prefill; no es un modelo plug-and-play con transformers estándar para control robótico.
- Cuantizaciones no documentadas: no hay pesos GGUF ni cuantizados publicados, lo que limita el despliegue en GPUs de menos de 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-CoSFT
- Página del proyecto: https://manyuan97.github.io/spar/
- Informe técnico: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- Repositorio GitHub: https://github.com/manyuan97/spar
- Colección SPAR en Hugging Face: https://huggingface.co/collections/manyuan97/spar-6b1aea59cad86fb813852a13
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
