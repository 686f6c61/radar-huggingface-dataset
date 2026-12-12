# miyuki17/openevo-h143-qwen25-7b-webshop

## Resumen

`openevo-h143-qwen25-7b-webshop` es un adaptador PEFT (SD-LoRA) publicado por el usuario `miyuki17` como artefacto del experimento H1.43-ON de la campaña OpenEVO. No es un modelo completo: el repositorio contiene únicamente estados de adaptador sobre `Qwen/Qwen2.5-7B-Instruct`, junto con metadatos de reproducibilidad. El objetivo científico era evaluar si una evolución endógena de SD-LoRA sin profesor (teacher-free) podía mejorar el rendimiento del modelo base en el entorno WebShop bajo el mismo presupuesto nominal de interacciones que la receta pública SEED de dos etapas.

El experimento se detuvo de forma anticipada el 2026-08-27 en el rollout 12.448 de 21.920 previstos, tras detectar un problema de validez en el muestreo de la etapa 1: con `temperature=0.0` y ocho rollouts por tarea, las 180 tareas produjeron secuencias de acciones y completions idénticas en sus ocho intentos (172 tareas a 0/8 y 8 tareas a 8/8). El panel final fijo de 128 tareas nunca se ejecutó, por lo que no existe puntuación final ni conclusión causal.

Por tanto, el valor de este repositorio es documental y de trazabilidad, no de rendimiento: sirve como evidencia de procedencia, auditoría y cierre de un experimento fallido, y no como un modelo listo para producción. El adaptador de la etapa 1 sí pasó verificación de recarga (SHA-256 `72735e698344bd3219d568e4a898664aded8e9c65124f710ed0db4193c09455f`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT SD-LoRA sobre transformer decoder-only (Qwen2.5-7B-Instruct); el repositorio no incluye pesos del modelo base |
| Parametros totales | No disponible (el adaptador no declara recuento; el base es de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct, sin confirmar en la card) |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors del adaptador) |
| Idiomas soportados | Ingles y chino (tags `en`, `zh`); el campo de idioma de Hugging Face lista solo `en` |
| Licencia | `other` (el modelo base Qwen2.5-7B-Instruct se indica como Apache-2.0; la licencia del codigo fuente OpenEvo no tiene credencial original fiable y no se publica) |
| Formato de pesos | safetensors (adaptador PEFT); sin GGUF ni pesos completos |

## Arquitectura y entrenamiento

El artefacto es un adaptador SD-LoRA (Low-Rank Adaptation con descomposición de rangos, según la nomenclatura del proyecto) aplicado sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.000 millones de parámetros. El entrenamiento se realizó en el entorno WebShop small con un flujo de tareas compatible con SEED y limpiado de held-out, con horizonte de 15 acciones y un presupuesto nominal de 21.920 oportunidades de rollout: etapa 1 con 1.440 rollouts y un bootstrap endógeno, y etapa 2 con 80 bloques de 256 rollouts.

La innovación declarada es la evolución endógena sin profesor (zero teacher calls), frente a la receta SEED que emplea información de profesor en la etapa 1. No obstante, la auditoría posterior reveló que la etapa 1 usó `temperature=0.0`, lo que colapsó el presupuesto de exploración en repetición determinista. Además, todos los bloques cerrados de la etapa 2 fueron `NO_UPDATE`: no se generaron nuevos bytes de política y cada bloque apunta al adaptador de la etapa 1. El bloque 43 parcial quedó en cuarentena y no se publica como checkpoint cerrado. No hay datos sobre composición del dataset, número de tokens ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen2.5-7B-Instruct, condicionados por el adaptador de la etapa 1.
- Interacción multi-turno orientada a tareas de compra en WebShop (selección de producto, navegación y acciones de compra).
- Seguimiento de instrucciones en inglés y chino, según los tags del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este adaptador.
- Capacidades de agente y razonamiento multi-paso: el adaptador fue entrenado para un horizonte de 15 acciones en WebShop, pero no se documenta un modo de agente general.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Auditoría de experimentos de aprendizaje por refuerzo: el repositorio permite reconstruir la procedencia del run H1.43-ON, verificar hashes del adaptador y revisar la decisión de parada anticipada; es adecuado porque incluye manifiestos, recibos y registro de cierre.
- Reproducción de fallos metodológicos: sirve para estudiar el efecto de `temperature=0.0` en presupuestos de exploración con múltiples rollouts por tarea, usando las 180 tareas auditadas como evidencia concreta.
- Investigación sobre SD-LoRA: el adaptador de la etapa 1, verificado por recarga, puede cargarse sobre Qwen2.5-7B-Instruct para inspeccionar qué cambios induce un entrenamiento sin profesor en un dominio de compra.
- Docencia y formación en MLOps científico: el caso ilustra controles de licencia, escaneo de secretos, verificación de recarga y publicación condicionada de checkpoints.
- Desarrollo de pipelines de evaluación con panel fijo: el diseño del panel de 128 tareas test-last, nunca usado para selección de checkpoint, es reutilizable como plantilla de evaluación honesta en otros experimentos.
- Comparación de recetas de entrenamiento: permite contrastar la receta SEED con profesor frente a la aproximación teacher-free de OpenEVO en igualdad de presupuesto nominal de interacción, aunque sin resultados finales válidos.
- Referencia para trazabilidad entre plataformas: el bloque de identidad cross-platform y el binding con el registro sirven como ejemplo de gobernanza de artefactos en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el panel final fijo de 128 tareas no se ejecutó y que no se reclama puntuación final ni conclusión de efecto causal. El único dato cuantitativo publicado es el recuento de rollouts: 12.448 de 21.920 (56,8 % del presupuesto), con 172 tareas a 0/8 y 8 tareas a 8/8 en la etapa 1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para el modelo base Qwen2.5-7B-Instruct en FP16 se requieren aproximadamente 15-16 GB, y en cuantización de 4 bits alrededor de 5-6 GB (estimación estándar para 7B, no publicada en la card).
- GPU recomendadas: no disponibles en la información proporcionada; para el base, A100 40 GB, H100 o RTX 4090 24 GB son suficientes en FP16.
- Cabe en GPU de consumo: el modelo base sí en RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización; el adaptador en sí ocupa 0,1 GB.
- Opciones de despliegue: PEFT sobre transformers para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openevo-h143-qwen25-7b-webshop | Adaptador sobre 7B | No disponible | SD-LoRA PEFT | `other` | Público en HF, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | Modelo completo | Apache-2.0 | Público en HF |
| Receta SEED (dos etapas) | Depende del base | No disponible | Entrenamiento con profesor | No disponible | Referencia metodológica, no artefacto comparable |
| Adaptadores LoRA genéricos sobre Qwen2.5-7B | Adaptador | Heredado del base | LoRA estándar | Variable | Amplia disponibilidad en HF |

La comparación es limitada: este repositorio no es un modelo autónomo y no ofrece métricas de rendimiento que permitan situarlo frente a alternativas.

## Limitaciones y advertencias

- No es un modelo completo: requiere descargar por separado `Qwen/Qwen2.5-7B-Instruct` y aceptar sus términos.
- El experimento se detuvo antes de tiempo y el panel final de 128 tareas no se ejecutó; no hay evidencia de mejora sobre el modelo base.
- La etapa 1 usó `temperature=0.0`, lo que invalidó el presupuesto de exploración y convierte el run en evidencia diagnóstica, no en resultado de eficacia.
- Todos los bloques cerrados de la etapa 2 fueron `NO_UPDATE`; el adaptador publicado es esencialmente el de la etapa 1.
- El bloque 43 parcial está en cuarentena y no debe tratarse como checkpoint válido.
- Licencia `other` sin texto claro en la información disponible; la licencia del código OpenEvo no tiene credencial original fiable, lo que genera incertidumbre para uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al ser un adaptador de dominio WebShop, su comportamiento fuera de ese entorno no está caracterizado.
- Idiomas: los tags incluyen chino e inglés, pero el campo de idioma de Hugging Face solo lista inglés; no hay evaluación multilingüe.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validación externa.
- No apto para producción sin una evaluación propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miyuki17/openevo-h143-qwen25-7b-webshop
- Colección OpenEvo WebShop: https://huggingface.co/collections/miyuki17/openevo-webshop-6a91a3b9f4b19ace3f777e30
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de gobernanza: `mykcs/openevo-experiment` en el commit `bb57c88eb5de3036dee3ea9b095bc550dd6882c8`
- Estándar de idioma: `mykcs/openevo-experiment` en el commit `a1994980f16a922374f25442a599031825b2cf03`
- Fuente OpenEvo: `CompLifeLab-ZJU/OpenEvo`, pin estable `796e6248a61112a61c880885844d3b0420c0b6ae`
- Documentos internos citados: `README.zh-CN.md`, `EARLY_STOP_2026-08-27.md`
- Entorno WebShop: no se proporciona enlace en la información disponible
