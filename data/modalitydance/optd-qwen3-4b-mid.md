# ModalityDance/OPTD-Qwen3-4B-Mid

## Resumen

OPTD-Qwen3-4B-Mid es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por ModalityDance, que aplica una tecnica de destilacion denominada On-Policy Transition Distillation (OPTD). El objetivo es transferir a un modelo estudiante de 4.400 millones de parametros no solo las predicciones finales de un profesor especializado en matematicas y codigo, sino tambien como evolucionan esas predicciones a traves de las capas intermedias. El checkpoint acompania al articulo arXiv 2610.28048.

La innovacion principal reside en el uso de respuestas generadas por el propio estudiante (on-policy) y en la supervision de transiciones entre capas (intermedias 7, 13 y 19 en base cero). El sufijo "Mid" identifica la ubicacion de esa supervision durante el entrenamiento, no una version ni un ranking de calidad. El modelo se distribuye como checkpoint completo listo para inferencia con Transformers, sin necesidad de los profesores ni del framework de entrenamiento.

Es relevante para quienes investigan destilacion de modelos pequenos orientados a razonamiento matematico y generacion de codigo, y como alternativa ligera a modelos mayores en tareas acotadas. La model card recomienda explicitamente el modo sin pensamiento (enable_thinking=False) para este tamano, siguiendo la configuracion del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | en |
| Licencia | no disponible (sujeta a las licencias upstream de Qwen3-4B y modelos especialistas) |
| Formato de pesos | safetensors (BF16), tokenizer y generation config incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only denso de 4.400 millones de parametros. Sobre esa inicializacion se aplica On-Policy Transition Distillation: el estudiante genera sus propias respuestas (on-policy) y recibe supervision tanto de la prediccion final del profesor como de la evolucion de sus predicciones a traves de las capas. En este checkpoint "Mid" la supervision de transicion se aplica en las capas intermedias 7, 13 y 19 (indexadas desde cero).

El entrenamiento consta de 50 actualizaciones y se centra en dos dominios: matematicas y codigo. Los profesores especialistas no se detallan en la informacion disponible. El repositorio incluye `training_metadata.json` con la configuracion de entrenamiento y `checksums.json` con hashes SHA256 del checkpoint y del tokenizer; el estado del optimizador no se incluye. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico: resolucion de ecuaciones y problemas aritmeticos/algebraicos (el ejemplo de la model card resuelve `2x + 5 = 17`).
- Generacion de codigo, orientada por el dominio de entrenamiento.
- Razonamiento en modo sin pensamiento (`enable_thinking=False`), que es el modo recomendado para este checkpoint.
- Plantilla de chat compatible con `apply_chat_template` de Transformers.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata (`language: en`).
- Vision, audio u otras modalidades: no soportadas.

## Casos de uso

- Asistencia en resolucion de problemas matematicos: el modelo esta especializado en matematicas y puede emplearse como tutor o corrector automatico de ejercicios algebraicos y aritmeticos en ingles, con generacion controlada por temperatura y top-p.
- Generacion de codigo en entornos de desarrollo: dado su entrenamiento en codigo, puede integrarse en asistentes de IDE o pipelines de generacion de fragmentos, siempre ejecutando el codigo resultante en un sandbox aislado, como advierte la model card.
- Investigacion en destilacion de modelos: sirve como checkpoint de referencia para reproducir o comparar la tecnica OPTD frente a destilacion clasica de logits finales, gracias a los metadatos de entrenamiento y checksums publicados.
- Evaluacion comparativa de modelos pequenos de razonamiento: util como linea base de 4.400 millones de parametros en benchmarks de matematicas y codigo, con la advertencia de replicar el modo de prompt, revisiones de dataset y graders del articulo.
- Prototipado de chatbots tecnicos en ingles: al ser un modelo completo y ligero, permite desplegar asistentes conversacionales de dominio tecnico en infraestructura modesta.
- Fine-tuning posterior: al publicarse pesos completos en BF16 y tokenizer, puede servir de punto de partida para ajustes especificos en dominios cientificos o educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo (arXiv 2610.28048) para la evaluacion, indicando que deben respetarse el modo de prompt, las revisiones de dataset, los tamanos de muestra y los graders del paper. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 12-16 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4,5-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB (estimaciones, no verificadas en la informacion disponible).
- GPU recomendadas: A100 o H100 para mayor throughput; RTX 4090 (24 GB) para BF16 sin problemas; GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) viables en cuantizacion o BF16 con contexto reducido.
- Cabe en GPU consumer: si, en modelos con al menos 12 GB en cuantizacion y 16-24 GB en BF16.
- Opciones de despliegue: Transformers con Accelerate (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados explicitamente para este checkpoint, aunque los tags incluyen `text-generation-inference`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPTD-Qwen3-4B-Mid | 4.411 M | no disponible | Destilacion OPTD, matematicas y codigo | no disponible (upstream Qwen3) | Hugging Face |
| Qwen/Qwen3-4B (base) | ~4.400 M | no disponible | Modelo generalista con modo thinking | licencia de Qwen3 | Hugging Face |
| Otros checkpoints OPTD de Qwen3-4B (Late) | ~4.400 M | no disponible | Misma tecnica, supervision en otras capas | no disponible | Coleccion OPTD en Hugging Face |

La comparacion cuantitativa de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados; al entrenarse solo en ingles y en dominios de matematicas y codigo, el comportamiento fuera de esos dominios puede ser limitado o sesgado.
- Riesgo de alucinacion: la propia model card advierte que las respuestas generadas pueden ser incorrectas.
- Seguridad del codigo: el codigo generado debe ejecutarse unicamente en un sandbox aislado.
- Idioma: soporte limitado al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no se especifica; no debe asumirse la del Qwen3-4B original sin verificar la configuracion de generacion.
- Licencia: no hay una licencia nueva otorgada; los pesos del estudiante y de los especialistas conservan sus terminos upstream. Antes de uso comercial o redistribucion debe consultarse la licencia de Qwen/Qwen3-4B.
- Modo de uso: debe emplearse en modo sin pensamiento; usar el modo thinking puede degradar el comportamiento previsto.
- Entrenamiento corto (50 actualizaciones): el alcance de la mejora frente al modelo base no esta cuantificado en la informacion disponible.
- Reproducibilidad de benchmarks: los resultados dependen del modo de prompt, revisiones de dataset y graders del articulo; no se deben comparar con otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModalityDance/OPTD-Qwen3-4B-Mid
- Articulo arXiv: https://arxiv.org/abs/2610.28048
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2610.28048
- Coleccion de modelos OPTD: https://huggingface.co/collections/ModalityDance/optd
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
