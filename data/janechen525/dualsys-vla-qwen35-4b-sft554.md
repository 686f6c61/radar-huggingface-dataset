# Janechen525/dualsys-vla-qwen35-4b-sft554

## Resumen

Dualsys VLA Qwen3.5-4B / SFT 554 es un modelo de vision-lenguaje-accion (VLA) publicado por el usuario Janechen525, obtenido mediante fine-tuning supervisado (SFT) completo de Qwen/Qwen3.5-4B sobre un conjunto de 554 trayectorias de robotica estrictamente exitosas. El modelo actua como planificador (planner) en un sistema de control de robots de doble sistema: recibe observaciones de imagen y texto y emite llamadas a herramientas (`sam`, `move_to`, `vla(instruction, duration_s)`, `stop`) que un framework de ejecucion traduce en acciones fisicas. Los modelos de accion subyacentes (OpenPI pi05_libero y SAM3) no forman parte de estos pesos.

El entrenamiento se realizo a partir de 4.989 turnos utiles (de 5.000 originales, tras eliminar 11 turnos con supervisacion de herramientas invalida) generados con Qwen3.8-27B como profesor y con el modo thinking desactivado. El checkpoint corresponde a la epoca 10 (paso 8.320) de un entrenamiento de 10 epocas con 2 GPU, micro-batch 1, acumulacion 3 y ZeRO-3. En la evaluacion fija LIBERO-160 el modelo alcanza 76/160 (47,50 %), con estados iniciales de validacion sin solapamiento con los datos de SFT.

Es relevante porque documenta de forma reproducible el punto de partida de un pipeline de RL (GRPO) sobre tareas LIBERO, con contrato de comportamiento cerrado (H1, protocolo 1, 20 turnos, limites de 400/600 pasos de control y 600 s de reloj) y porque separa explicitamente el planner de los modelos de accion, lo que facilita comparar y sustituir componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (base Qwen3.5-4B, image-text-to-text) |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB, incluye tokenizer, processor y chat template) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B (entrada imagen-texto, salida texto) y se especializa como planificador de alto nivel en un esquema de doble sistema: el planner decide que herramienta invocar y con que argumentos, mientras que los modelos de accion fijos (OpenPI pi05_libero para manipulacion y SAM3 para segmentacion) ejecutan las ordenes. El contrato de comportamiento es el framework 4 / comportamiento H1 / protocolo 1, con un conjunto cerrado de herramientas: `sam`, `move_to`, `vla(instruction, duration_s)` y `stop`.

El fine-tuning fue de parametros completos durante 10 epocas sobre 554 trayectorias exitosas (4.989 turnos de entrenamiento), con 2 GPU, micro-batch 1, acumulacion de gradiente 3 (batch efectivo 6), tasa de aprendizaje 1e-5 con decaimiento coseno y ZeRO-3. Los datos se generaron con Qwen3.8-27B como profesor con thinking desactivado. El checkpoint publicado corresponde a la epoca 10, paso 8.320, y es byte a byte identico al checkpoint fuente en pesos HF, tokenizer, processor y chat template; no incluye el estado del optimizador de SFT. La configuracion exacta esta en `training/sft_run.json` del repositorio.

## Capacidades

- Planificacion de tareas roboticas de horizonte largo mediante llamadas a herramientas estructuradas (`sam`, `move_to`, `vla`, `stop`).
- Razonamiento multimodal imagen-texto: interpreta observaciones visuales y las combina con instrucciones en lenguaje natural.
- Soporte de tool calling / function calling con un esquema de herramientas fijo y validado (se eliminaron 11 turnos con supervisacion invalida durante la curaduria).
- Ejecucion multi-turno con un limite de 20 turnos por episodio y presupuestos de control (400 pasos en tareas cortas, 600 en LIBERO-10/90) y de tiempo (600 s de reloj).
- Modo thinking desactivado (`enable_thinking=False`) en el contrato de uso; el chat template se conserva y debe respetarse.
- Capacidades generales de Qwen3.5-4B (generacion de texto, comprension de imagen) disponibles por herencia del modelo base, aunque el fine-tuning esta orientado a robotica.
- Capacidades multilingues: no disponible (los metadatos no declaran idiomas).

## Casos de uso

- Planificacion de manipulacion en simulacion LIBERO: el modelo actua como planner que emite `move_to`, `vla` y `stop` a partir de la observacion visual, con el contrato H1 y los limites de 400/600 pasos. Es adecuado porque fue entrenado y evaluado exactamente en ese entorno (47,50 % en LIBERO-160).
- Punto de partida para RL con GRPO: el checkpoint es el estado SFT de referencia del experimento A800 GRPO; sirve como inicializacion reproducible para nuevas rondas de refuerzo sin reconstruir el pipeline de datos.
- Segmentacion guiada por instruccion: el planner invoca `sam` para obtener mascaras de objetos relevantes antes de decidir un `move_to`, lo que permite tareas de "ir a objeto X" con localizacion visual.
- Evaluacion comparativa de planners VLA: al separar el planner de los modelos de accion (pi05_libero, SAM3), se puede sustituir el planner manteniendo fijos los ejecutores y medir el efecto aislado en LIBERO-160.
- Generacion de datos sinteticos de trayectorias: el modelo puede usarse para proponer secuencias de llamadas a herramientas que luego se filtran y validan, alimentando nuevos conjuntos de SFT.
- Investigacion en contratos de herramientas y seguridad: el esquema cerrado de cuatro herramientas y los limites de turnos y tiempo permiten estudiar fallos de planificacion (bucles, llamadas invalidas) en un espacio de acciones acotado.
- Despliegue en servidores de inferencia compatibles con Qwen3.5 (Transformers o vLLM) para prototipos de laboratorio, dado el tamano de 4,54 B en BF16.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| LIBERO-160 (evaluacion fija local) | 76/160 (47,50 %) | Estados iniciales de validacion sin solapamiento con los datos de SFT |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4,54 B x 2 bytes), mas overhead de activaciones y cache KV; el repositorio ocupa 9,1 GB.
- GPU recomendadas: el entrenamiento se realizo en 2 GPU A800; para inferencia son suficientes GPU con 16-24 GB (A10, L4, RTX 4090) en BF16, o menos con cuantizacion (no se publican pesos cuantizados).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB en BF16 con contexto corto; no se proporcionan pesos GGUF para llama.cpp.
- Opciones de despliegue: Transformers (compatible con Qwen3.5) y vLLM, segun indica la model card; el directorio del modelo se puede pasar directamente. El modelo no incluye el harness de robotica, que debe aportarse desde el repositorio de codigo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dualsys VLA Qwen3.5-4B SFT554 | 4,54 B | no disponible | LIBERO-160: 47,50 % | Apache 2.0 | Hugging Face (acceso privado segun la model card) |
| Qwen/Qwen3.5-4B (base) | 4 B | no disponible | no disponible para LIBERO | Apache 2.0 (segun el modelo base) | Publico en Hugging Face |
| OpenPI pi05_libero | no disponible | no disponible | no disponible | no disponible | Componente de accion fijo del sistema, no es planner |
| SAM3 | no disponible | no disponible | no disponible | no disponible | Componente de segmentacion fijo del sistema |

No se dispone de datos comparativos de otros planners VLA de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un planner: no ejecuta acciones fisicas por si mismo y no incluye los modelos de accion (pi05_libero, SAM3) ni el harness de robotica; cargar solo los pesos no reproduce el comportamiento completo.
- El fine-tuning se limita a 554 trayectorias de un unico dominio (LIBERO); la generalizacion fuera de ese entorno no esta demostrada.
- El rendimiento en LIBERO-160 es del 47,50 %, lo que deja un margen amplio de fallo en tareas de planificacion.
- Requiere `enable_thinking=False` y el chat template original con el system/tools H1; desviarse de ese contrato puede degradar el comportamiento.
- La model card indica que la descarga requiere estar autenticado y tener acceso a un repositorio privado, aunque los metadatos del Hub muestran el repositorio como publico; conviene verificar el acceso antes de integrarlo.
- El checkpoint no contiene el estado del optimizador de SFT, por lo que no permite reanudar el entrenamiento de forma exacta.
- Las rutas absolutas historicas en `training/` son solo de trazabilidad y deben reescribirse al migrar de servidor.
- Riesgo de alucinacion y sesgos: no disponible (no se documentan evaluaciones de sesgo ni tasas de alucinacion).
- Idiomas soportados: no disponible; el contrato de herramientas y los datos de entrenamiento estan orientados a instrucciones en el entorno LIBERO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Janechen525/dualsys-vla-qwen35-4b-sft554
- Dataset de SFT: https://huggingface.co/datasets/Janechen525/dualsys-vla-sft554
- Dataset de RL: https://huggingface.co/datasets/Janechen525/dualsys-vla-rl840
- Codigo: https://github.com/BettyChen0616/dualsys-vla
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
