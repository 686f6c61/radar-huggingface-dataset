# chickenpwny/qwen2.5-3b-nist-lora

## Resumen

`qwen2.5-3b-nist-lora` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`, publicado por el usuario `chickenpwny`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador de bajo rango que deben cargarse junto al modelo base original, que no se incluye en el repositorio. El autor lo describe como el ciclo 8 de un bucle automatizado de ajuste de hiperparametros (`nist_training_loop.py`), lo que sugiere un proceso de experimentacion iterativa mas que un modelo final pulido para produccion.

El adaptador se ha entrenado sobre el dataset `chickenpwny/nist-multi-train-data` y se evalua contra `chickenpwny/nist-holdout-eval-data`, con un historial de ejecuciones en `chickenpwny/nist-hpo-history`. La referencia a "nist" en el nombre y en los datasets apunta a un ajuste orientado a contenido o dominios relacionados con estandares NIST, aunque la model card no detalla la composicion ni el proposito exacto de esos datos.

El modelo base, Qwen2.5-3B-Instruct, es un transformer decoder-only de 3.000 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante configuracion) y licencia Apache 2.0. La relevancia de este adaptador es limitada: cuenta con 4 descargas y 0 likes, el repositorio pesa 0.0 GB y el autor marca el estado como "private" sin registrar resultados de evaluacion, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 3.090 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el base soporta 32.768 tokens nativos (131.072 extendidos) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible en la model card; el base Qwen2.5 soporta 29 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango, no un modelo completo. Se aplica sobre `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only con atencion causal estandar, RoPE y capas de normalizacion RMSNorm. El adaptador se entrena mediante SFT (supervised fine-tuning) con la libreria PEFT, congelando los pesos del modelo base e insertando matrices de bajo rango en las proyecciones seleccionadas. El repositorio no especifica el rango (`r`), el alpha, el dropout ni que modulos se adaptan.

El entrenamiento se enmarca en un bucle automatizado de busqueda de hiperparametros (`nist_training_loop.py`), y este repositorio corresponde al ciclo 8. Los datos de entrenamiento provienen de `chickenpwny/nist-multi-train-data` y la evaluacion de `chickenpwny/nist-holdout-eval-data`, pero la model card no indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencia. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Qwen2.5-3B-Instruct.
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del base.
- Soporte de tool calling y function calling, siempre que el modelo base lo soporte y el adaptador no lo degrade.
- Razonamiento multi-paso y uso como agente, limitado por el tamano del modelo base (3B).
- Capacidades multilingues heredadas del base (29 idiomas), aunque el adaptador puede haber sesgado la distribucion hacia el dominio de entrenamiento.
- No se documentan capacidades especiales (vision, audio, modo thinking explicito) en el adaptador.

## Casos de uso

- Experimentacion con ajuste fino: el adaptador sirve como punto de partida reproducible para comparar ciclos de HPO sobre Qwen2.5-3B-Instruct en entornos de investigacion con recursos limitados.
- Clasificacion o extraccion de informacion en dominios tipo NIST: si los datasets de entrenamiento cubren normativa o estandares, el adaptador puede usarse para tareas de etiquetado y extraccion de entidades en ese dominio, con validacion humana.
- Prototipado de asistentes tecnicos: al ser un adaptador pequeno sobre un base de 3B, permite iterar rapidamente en local sobre respuestas especializadas antes de invertir en un modelo mayor.
- Evaluacion comparativa de tecnicas LoRA: util para estudiar el efecto del ciclo 8 de un bucle automatizado frente a otros ciclos o configuraciones.
- Generacion de borradores en pipelines internos: con cuantizacion del base en 4 bits, puede desplegarse en una GPU consumer para generar borradores que luego revise un humano.
- Reproduccion de experimentos: al estar publicados los datasets de entrenamiento y evaluacion y el historial de HPO, sirve para reproducir y auditar el proceso de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el estado es "private" y que los resultados de evaluacion no se registran en el repositorio.

## Requisitos de hardware

- VRAM estimada para el adaptador: inferior a 1 GB en safetensors (el repositorio pesa 0.0 GB), pero requiere cargar el modelo base Qwen2.5-3B-Instruct.
- Modelo base en FP16: aproximadamente 6-7 GB de VRAM.
- Modelo base en 8 bits: aproximadamente 3,5-4 GB de VRAM.
- Modelo base en 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 2-2,5 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegue a mayor escala.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en FP16 y en tarjetas con 4 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: PEFT + Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama solo si se fusiona el adaptador en el base y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen2.5-3b-nist-lora (este) | Adaptador sobre 3B | 32.768 (base) | Apache 2.0 | Hugging Face, 4 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3.090 M | 32.768 (131.072 extendido) | Apache 2.0 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M | 131.072 | Llama 3.2 Community License | Hugging Face, requiere aceptar terminos |
| google/gemma-2-2b-it | 2.610 M | 8.192 | Gemma Terms of Use | Hugging Face, requiere aceptar terminos |

No se dispone de datos de rendimiento del adaptador para comparar metricas; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Artefacto experimental: ciclo 8 de un bucle automatizado, sin resultados de evaluacion publicados; no se recomienda su uso en produccion sin validacion propia.
- El repositorio no incluye el modelo base; es imprescindible cargar `Qwen/Qwen2.5-3B-Instruct` por separado.
- La model card no documenta rango, alpha, modulos adaptados ni hiperparametros de entrenamiento, lo que dificulta la reproducibilidad.
- Riesgo de sobreajuste al dominio de `nist-multi-train-data`: puede degradar el rendimiento general del base fuera de ese dominio.
- Riesgo de alucinacion inherente a un modelo de 3B, agravado si el adaptador se entrena sobre datos muy especificos.
- Sesgos heredados del modelo base Qwen2.5, no evaluados en el adaptador.
- Idiomas soportados no documentados; el comportamiento multilingue puede haberse visto afectado por el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El estado "private" indicado en la model card sugiere que el autor no considera el modelo listo para uso publico general.

## Enlaces

- Hugging Face: https://huggingface.co/chickenpwny/qwen2.5-3b-nist-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/chickenpwny/nist-multi-train-data
- Dataset de evaluacion: https://huggingface.co/datasets/chickenpwny/nist-holdout-eval-data
- Historial de HPO: https://huggingface.co/datasets/chickenpwny/nist-hpo-history
