# ChengyiX/Qwen3.8-27B-DFlash2-LocalFlash-M4Max

## Resumen

LocalFlash es un artefacto de ingeniería publicado por ChengyiX que documenta el despliegue de Qwen3.8-27B en precisión de 4 bits sobre un Apple M4 Max con 64 GB de memoria unificada, combinando decodificación especulativa por difusión de bloques (DFlash 2, de z-lab) con reutilización de estado de prefijo. No es un modelo entrenado desde cero: es una receta reproducible de servicio (pesos, configuración del motor, scripts de benchmark y un paper en LaTeX) orientada a cargas de trabajo de agentes de código con contextos nativos de 50k tokens o más.

El problema que aborda es concreto: en un agente de código, cada turno de llamada a herramienta reenvía un prefijo creciente, de modo que un stack que gana en decodificación de un solo turno pero vuelve a prefillar en cada turno resulta inutilizable en local. El trabajo reproduce sobre memoria unificada el hallazgo central de FreeToken (arXiv:2608.16157): lo que gobierna la latencia percibida es la reutilización de estado, no la velocidad del kernel. Los números declarados son un TTFT de 486 s pagado una sola vez frente a 435 s por turno del baseline, y 8-16 s en turnos con prefijo cacheado.

La relevancia actual es doble. Por un lado, demuestra que es posible servir un modelo de 27B con 262k de contexto nativo en hardware de consumo de Apple Silicon, algo que el baseline con llama.cpp limitaba a 32k. Por otro, la propia model card incorpora una actualización de septiembre de 2026 que retira las afirmaciones de rendimiento más llamativas (los 809 tok/s) y las degrada a anomalía de medición no validada, lo que convierte al artefacto en un caso de estudio sobre higiene experimental tanto como en una receta de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con decodificación especulativa por difusión de bloques DFlash 2 |
| Parámetros totales | 27B (modelo objetivo); drafter no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262k nativo (verificado con sonda de agujas hasta 70k) |
| Tipos de cuantización | 4 bits para el modelo objetivo; drafter auto-cuantizado a 4 bits con group size 64 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | MLX (destinado a runtime oMLX fork 0.6.2-dflash2); existe variante GGUF de DFlash2 usada en el baseline |

## Arquitectura y entrenamiento

El componente generativo es Qwen3.8-27B, un transformer denso de 27B parámetros del que la información disponible no detalla composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO. El componente diferencial es DFlash 2, un cabezal de decodificación especulativa por difusión de bloques desarrollado por z-lab, que propone borradores de varios tokens por paso en lugar de un token a la vez. La configuración validada fija `dflash_block_size` en 5, con `dflash_verify_mode` nulo, caché en memoria activada y el drafter cuantizado a 4 bits con group size 64; el límite de bloque en 5 sigue la guía de z-lab porque la eficiencia de la matmul cuantizada de MLX se degrada con formas de verificación más anchas.

La contribución aceptada del trabajo no es el drafter sino la reutilización de estado de prefijo: el motor conserva el estado L1 del prefijo entre turnos, de forma que un contexto compartido de 32.5k tokens se prefillа una vez y los turnos siguientes solo procesan el delta. El estudio documenta explícitamente alternativas rechazadas por medición, no por opinión: llama.cpp build 10566 con GGUF de DFlash2 cae a decodificación autorregresiva por desajuste en el layout de tensores del drafter (353 tok/s de decodificación pero 373 s de prefill), mlx-lm vainilla rinde unos 10 tok/s sin features de servicio, y oMLX mainline con cabezal MTP resulta mucho más lento que el motor del fork. FreeToken se descarta por ser solo CUDA, aunque su idea se materializa aquí mediante la caché de prefijo.

## Capacidades

- Generación de texto y razonamiento en inglés, heredados de Qwen3.8-27B.
- Generación de código, con puertas de verificación específicas en `bench/qa_check.py`.
- Procesamiento de contexto largo: ventana nativa de 262k tokens, con recuperación ordenada verificada de 5 agujas sobre 5 a 70k tokens.
- Modo de razonamiento con presupuesto de tokens de pensamiento (etiquetas think), que el propio autor advierte que debe limitarse por encima del razonamiento del modelo en las pruebas de calidad.
- Servicio multi-turno con reutilización de prefijo, adecuado para bucles de agente con llamadas a herramienta.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Multilingüismo: limitado a inglés según el campo de idiomas del repositorio.

## Casos de uso

- Agentes de código locales sobre Apple Silicon: el escenario de diseño del artefacto. Un bucle de agente que reenvía un contexto compartido de 30-70k tokens se beneficia de que el prefill se paga una vez (486 s) y los turnos siguientes cuestan 8-16 s, en lugar de repetir el prefill completo en cada iteración.
- Asistentes de refactorización sobre repositorios medianos: con 262k de contexto nativo se puede cargar un conjunto amplio de ficheros relacionados y mantenerlos en la ventana durante toda la sesión, algo inviable con el límite de 32k del baseline en llama.cpp.
- Auditoría de recuperación en contexto largo: la sonda de agujas ordenadas a 70k sirve como verificación previa al despliegue de pipelines de RAG que inyectan muchos documentos y necesitan comprobar que el modelo no pierde el orden de la evidencia.
- Estaciones de trabajo de investigación sin GPU dedicada: un M4 Max de 64 GB permite servir un 27B en 4 bits en local, útil para prototipar agentes sin depender de APIs externas ni de clústeres CUDA.
- Evaluación comparativa de motores de inferencia: los scripts `bench_api.py` y `agent_turns.py` permiten reproducir la comparación entre llama.cpp, mlx-lm y el fork de oMLX con protocolos de turnos múltiples y métricas de TTFT separadas del throughput.
- Formación y revisión metodológica: el paper incluye resultados negativos y un post-mortem sobre el registro anómalo de 809 tok/s, lo que lo hace útil como material docente sobre invariantes de medición (identidad de proceso, build del motor, límites de temporización, presión de swap).

## Benchmarks y rendimiento

Los datos proceden de cargas sintéticas registradas en `results/raw/` (39 registros JSONL). El autor excluye explícitamente la fila de 809 tok/s de cualquier afirmación de rendimiento aceptada.

| Métrica | llama.cpp baseline | LocalFlash |
|---|---|---|
| Decodificación en contexto corto | ~15 tok/s | 809 tok/s registrados, excluidos de las afirmaciones de velocidad |
| TTFT con prompt nuevo de 32.5k | 435 s en cada turno | 486 s una sola vez |
| TTFT con prefijo cacheado | no aplicable (límite de 32k) | 8-16 s (26-52 veces mejor) |
| Ventana de contexto | 32k como máximo | 262k nativo |
| Sonda de recuperación en contexto largo | no probada | 5 de 5 agujas ordenadas a 70k |
| Turno 1 (frío, 32.5k) | no disponible | 428 s |
| Turno 2 (+35 tokens) | no disponible | 8.2 s (acierto de caché L1, 52 veces más rápido) |
| Turno 3 (seguimiento) | no disponible | 15.8 s (aún cacheado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no es VRAM sino memoria unificada; el estudio se ejecuta en un Apple M4 Max con 64 GB, suficiente para el objetivo de 27B en 4 bits más el drafter cuantizado a 4 bits y la caché de prefijo.
- GPU recomendadas: Apple M4 Max con 64 GB es la única configuración validada. Para CUDA no hay datos: FreeToken es solo CUDA y no se trasladó.
- Cabe en GPU de consumo: no hay evidencia para RTX 4090 ni similares; el artefacto está atado a MLX y a memoria unificada.
- Opciones de despliegue: runtime oMLX fork 0.6.2-dflash2 (obligatorio para el motor DFlash), controlador `deploy/local-llm.command` con subcomandos status/start/stop/test/logs, y configuración en `~/.omlx/model_settings.json`. llama.cpp se midió como baseline y no funciona con el drafter (cae a autorregresivo). Ollama, vLLM y TGI no están soportados por este artefacto.
- Latencia y throughput: TTFT de 486 s en frío con 32.5k tokens, 8-16 s con prefijo cacheado, decodificación de referencia del baseline en torno a 15 tok/s. El registro de 809 tok/s no se considera válido.
- Advertencia operativa: el autor documenta que un servicio del gestor de paquetes reasignó el puerto y invalidó lotes completos de benchmark; hay que verificar identidad de proceso, build del motor, límites de temporización y presión de swap antes de medir.

## Comparativa con modelos similares

| Stack | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalFlash (Qwen3.8-27B + DFlash2) | 27B | 262k nativo | 486 s TTFT en frío; 8-16 s con prefijo cacheado | MIT | MLX, Apple Silicon |
| llama.cpp build 10566 + DFlash2 GGUF | 27B | 32k | 353 tok/s decodificación, 373 s prefill, drafter inoperativo | MIT (artefacto) | GGUF multiplataforma |
| mlx-lm vainilla | 27B | no disponible | ~10 tok/s, sin features de servicio | no disponible | MLX |
| oMLX mainline + cabezal MTP | 27B | no disponible | mucho más lento que el fork con DFlash | no disponible | MLX |
| FreeToken | no disponible | no disponible | no disponible | no disponible | solo CUDA |

## Limitaciones y advertencias

- La actualización de despliegue del 28 de septiembre de 2026 retira las garantías de velocidad mínima y de fiabilidad general como agente: pruebas posteriores en el espacio de trabajo real con Pi expusieron costes de prefill en frío, fallos de presupuesto de salida en el cliente y limitaciones de calidad de respuesta.
- El registro de 809 tok/s se conserva solo para auditoría; no pudo separarse la identidad del motor de los efectos de límites de temporización con confianza suficiente.
- Todos los números proceden de cargas sintéticas, no de tráfico de producción.
- Riesgo de corrupción silenciosa de pesos: descargas interrumpidas y reanudadas produjeron shards con cabeceras válidas y payload corrupto; el modelo carga y emite texto sin sentido. Solo la verificación SHA-256 contra el manifiesto del hub lo detecta.
- Las pruebas de calidad deben acotar el presupuesto de tokens de pensamiento por encima del razonamiento propio del modelo, o generan fallos artificiales.
- Idiomas: solo inglés declarado; no hay evaluación multilingüe.
- La licencia MIT del artefacto no cubre automáticamente los términos del modelo base Qwen3.8-27B ni del drafter de z-lab; conviene verificar cada componente por separado antes de uso comercial.
- Dependencia fuerte de un fork concreto del runtime (oMLX 0.6.2-dflash2) y de Apple Silicon; no hay ruta validada a CUDA ni a GPUs de consumo NVIDIA.
- El límite de bloque de 5 en la verificación especulativa restringe el margen de optimización del drafter con objetivos cuantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChengyiX/Qwen3.8-27B-DFlash2-LocalFlash-M4Max
- Informe de auditoría y condiciones medidas: https://huggingface.co/datasets/ChengyiX/local-agent-256k-audit
- Paper de FreeToken citado: arXiv:2608.16157
- Fork de oMLX (runtime): https://github.com/z-lab/omlx-fork/releases
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Pesos MLX 4 bits: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
