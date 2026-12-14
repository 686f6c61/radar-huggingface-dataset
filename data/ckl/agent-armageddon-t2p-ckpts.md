# CKL/agent-armageddon-t2p-ckpts

## Resumen

`CKL/agent-armageddon-t2p-ckpts` es una coleccion de checkpoints de investigacion (solo pesos, sin estado del optimizador) publicada por el usuario CKL. Se trata de la etapa `T2p_b_sft` de un linaje experimental denominado "Halo-competition", construido sobre el modelo base Ministral 3 3B Base 2512 de Mistral AI (revision `6f9c4b12a95b139af68670a6713616b757923735`). El modelo no esta pensado para uso general: es material de investigacion sobre aprendizaje por imitacion y autoaprendizaje en un entorno de juego.

El escenario de entrenamiento es un juego de artilleria por turnos llamado Crater. El alumno parte del modelo base y se entrena con un prompt de completado simple; las etapas de SFT imitan movimientos de un profesor, las etapas de autoaprendizaje emplean GRPO ambiental de Halo con una recompensa de pago (payoff), y existe una etapa de control entrenada contra una recompensa aleatoria. Cada carpeta `ckpt/step-NNNN/` corresponde a un paso de optimizador guardado, y un `MANIFEST.json` lista cada fichero con su tamano, sha256 y su padre.

Por su naturaleza, el interes es metodologico: permite reproducir y auditar la evolucion de un linaje de entrenamiento por refuerzo sobre un modelo pequeno de 3B. No hay datos de evaluacion, logs ni estado del optimizador publicados, y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base 2512) |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints por paso en `ckpt/step-NNNN/`, con `MANIFEST.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral 3 3B Base 2512, un transformer decoder-only de aproximadamente 3.000 millones de parametros. Sobre esa base, el autor aplica un pipeline de entrenamiento por etapas centrado en el juego de artilleria por turnos Crater, usando un prompt de completado simple (plain-completion) en lugar de un formato de chat. El linaje combina etapas de SFT (imitacion de movimientos de un profesor) con etapas de autoaprendizaje que emplean GRPO ambiental de Halo y una recompensa de pago. Se incluye ademas una etapa de control entrenada contra una recompensa aleatoria, presumiblemente para medir hasta que punto el modelo aprende senal real frente a ruido.

El repositorio publica unicamente pesos, organizados como pasos de optimizador (`ckpt/step-NNNN/`), junto con un manifiesto que detalla tamano, sha256 y relacion padre de cada fichero. No se publican el estado del optimizador, los logs de entrenamiento, los datos ni los elementos de evaluacion, lo que limita la reproducibilidad completa del proceso. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto por completado simple, en el formato de prompt empleado durante el entrenamiento.
- Toma de decisiones secuenciales en el entorno del juego Crater (seleccion de movimientos por turnos).
- Aprendizaje por imitacion de un profesor en etapas SFT.
- Optimizacion por refuerzo con GRPO ambiental y recompensa de pago en etapas de autoaprendizaje.
- Etapa de control con recompensa aleatoria para analisis comparativo del aprendizaje.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el linaje de checkpoints permite estudiar la evolucion paso a paso de un modelo sometido a GRPO ambiental con recompensa de pago, comparando etapas SFT, de autoaprendizaje y de control.
- Auditoria de recetas de entrenamiento: el `MANIFEST.json` con tamanos, hashes y relaciones padre facilita verificar la integridad y la genealogia de cada checkpoint en un estudio de reproducibilidad.
- Analisis de recompensas en entornos de juego: el escenario Crater y la etapa de control con recompensa aleatoria sirven para medir la sensibilidad del modelo a senales de recompensa reales frente a ruido.
- Estudio de imitacion de profesor: las etapas SFT permiten analizar como un modelo de 3B adquiere politicas de juego a partir de movimientos de un profesor.
- Base para experimentos propios: al ser pesos Apache 2.0 sobre Ministral 3 3B, un investigador puede reutilizarlos como punto de partida para sus propios pipelines de RL en entornos de artilleria por turnos.
- Docencia y divulgacion: los checkpoints intermedios son utiles para ilustrar en cursos o articulos como cambia un modelo a lo largo de un entrenamiento por etapas, sin necesidad de infraestructura de entrenamiento propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3B en precision completa (fp16/bf16) se situaria en torno a 6-7 GB de pesos, y en cuantizaciones de 8 o 4 bits aproximadamente 3-4 GB y 2 GB respectivamente (estimacion general por tamano, no confirmada para estos checkpoints).
- GPU recomendadas: no disponible en la informacion. Por tamano, una GPU consumer con 8 GB o mas (por ejemplo, RTX 3060/4060 en cuantizacion) seria suficiente en teoria para inferencia en fp16; GPU de datacenter (A100, H100) solo necesarias para entrenamiento o lotes grandes.
- Cabe en GPU consumer: previsiblemente si, en funcion de la cuantizacion aplicada; no confirmado por el autor.
- Opciones de despliegue: no disponible. Los pesos se publican en safetensors, por lo que seria necesario convertirlos a formatos compatibles con vLLM, llama.cpp, Ollama o TGI si se desea servir; no se documenta ninguna integracion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CKL/agent-armageddon-t2p-ckpts | 3B (base Ministral 3 3B) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (checkpoints de investigacion) |
| mistralai/Ministral-3-3B-Base-2512 | 3B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (segun la informacion del repositorio) | Hugging Face |
| Alternativas comparables de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- Checkpoints de investigacion: el autor indica explicitamente que no estan ajustados para uso general; no deben emplearse en produccion sin validacion adicional.
- Ausencia de evaluacion: no se publican elementos de evaluacion, logs ni estado del optimizador, lo que impide verificar el rendimiento real de cada checkpoint.
- Especializacion estrecha: el entrenamiento se centra en el juego Crater con prompt de completado simple; el comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo base ajustado en un dominio acotado, es esperable un comportamiento poco fiable en tareas generales.
- Idiomas: no se documentan idiomas soportados; el modelo base es multilingue, pero el ajuste puede haber degradado el rendimiento fuera del formato de entrenamiento.
- Licencia: Apache 2.0 segun el autor, heredada del modelo base; conviene verificar los terminos del modelo base Ministral 3 3B Base 2512 antes de un uso comercial.
- Formato: solo se publican pesos en safetensors; no hay garantia de compatibilidad directa con frameworks de servido sin conversion.
- Fecha de creacion futura en los metadatos (2026-12-13), lo que sugiere que el repositorio puede ser experimental o de prueba; conviene tratarlo con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CKL/agent-armageddon-t2p-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
