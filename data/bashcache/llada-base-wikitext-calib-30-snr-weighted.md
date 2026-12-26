# BashCache/llada-base-wikitext-calib-30-snr-weighted

## Resumen

BashCache/llada-base-wikitext-calib-30-snr-weighted es una variante podada del modelo de difusion de lenguaje LLaDA-8B-Base, desarrollado originalmente por GSAI-ML. El autor del repositorio (BashCache) aplica una poda estructural con puntuaciones SNR-weighted K-FAC calibradas sobre WikiText-2 y un objetivo de esparsidad del 32 %, seguida de un ajuste mediante adaptador LoRA sobre WikiText-2 y C4.

El modelo pertenece a la familia LLaDA, un modelo de difusion de lenguaje enmascarado (masked diffusion language model) con 8.000 millones de parametros nominales, del cual se conservan 6.167.564.288 parametros en los pesos completos publicados en el Hub. El repositorio ocupa 12,3 GB y se distribuye en formato safetensors con codigo personalizado (custom_code).

Su relevancia es acotada: se trata de una publicacion reciente (creada y actualizada el 26 de diciembre de 2026) con cero descargas y cero likes, cuya finalidad aparente es experimental, orientada a investigar tecnicas de compresion de modelos de difusion. No hay informacion publica sobre licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de lenguaje enmascarado (LLaDA), tipo transformer con custom_code |
| Parametros totales | 6.167.564.288 (pesos publicados tras poda; base nominal de 8B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaDA de GSAI-ML/LLaDA-8B-Base, un modelo de difusion enmascarado para lenguaje: en lugar de generar token a token de forma autoregresiva, el modelo aprende a denoising de secuencias con tokens enmascarados, lo que permite generacion paralela y condicionamiento bidireccional sobre el contexto. El modulo `custom_code` indica que la implementacion requiere codigo propio del modelo base para cargarse correctamente.

Sobre esa base, BashCache ha aplicado una poda estructural guiada por puntuaciones SNR-weighted K-FAC (Fishers aproximados mediante factorizacion Kronecker con ponderacion de relacion senal-ruido), calibrada con WikiText-2 y con un objetivo de esparsidad del 32 %, reduciendo los pesos de 8B a aproximadamente 6,17B parametros. Posteriormente se realizo un ajuste fino con adaptadores LoRA entrenados sobre WikiText-2 y C4. No se dispone de informacion sobre el proceso de preentrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre el detalle del procedimiento de poda y recuperacion fine-tuning mas alla de lo indicado en la model card.

## Capacidades

- Generacion de texto por difusion enmascarada (no autoregresiva), propia de la familia LLaDA.
- Rellenado y denoising de secuencias con tokens enmascarados, gracias al condicionamiento bidireccional inherente al modelo de difusion.
- Capacidad multilingue: no disponible.
- Razonamiento, codigo, matematicas y otras habilidades: no disponible (no se han publicado evaluaciones).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en compresion de modelos: este checkpoint permite analizar el efecto de la poda SNR-weighted K-FAC con esparsidad del 32 % sobre un modelo de difusion, comparando los pesos podados con el base LLaDA-8B-Base para validar si la tecnica preserva el comportamiento generativo.
- Estudio de generacion paralela en modelos de difusion: permite experimentar con decodificacion no autoregresiva y relleno de texto enmascarado en entornos de investigacion, aunque sin garantias publicadas de calidad.
- Experimentos de recuperacion con LoRA: el adaptador asociado (`BashCache/llada-base-wikitext-calib-30-snr-weighted-adapters`) permite analizar hasta que punto el ajuste sobre WikiText-2 y C4 recupera la capacidad del modelo podado.
- Evaluacion de transferencia dominio: al estar calibrado y ajustado sobre WikiText-2 y C4, es un objeto de estudio sobre el sesgo de calibracion en dominios generalistas.
- Reproducibilidad de metodologias de poda: sirve como punto de partida para replicar podas estructurales con otras tecnicas de agregacion (magnitude, Wanda, SparseGPT) y comparar contra K-FAC ponderado por SNR.
- Docencia y formacion: util como ejemplo didactico de como se combinan poda estructural, LoRA y calibracion sobre datasets especificos en modelos de difusion, siempre advirtiendo de que no hay evaluaciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, los pesos completos en safetensors de 6,17B parametros (12,3 GB de repositorio) implican del orden de 12-13 GB en precision FP16/BF16 solo para pesos; en cuantizaciones de 8 bits o 4 bits el requisito se reduce, pero no hay cuantizaciones publicadas en este repositorio.
- GPU recomendadas: no disponible. Para la variante en BF16 se requieren GPUs con al menos 24 GB de VRAM (p. ej. A10G/RTX 4090) como suelo practico; para A100 40GB/H100 80GB si se desea mas margen de batch y contexto.
- Cabe en consumer GPU: en BF16 no cabe en GPUs de 16 GB; en cuantizacion de 8 bits podria caber en 24 GB; no hay versiones GGUF ni cuantizadas publicadas.
- Opciones de despliegue: no disponible. Por el uso de `custom_code` y de la arquitectura de difusion, el despliegue requerira cargar el codigo remoto (`trust_remote_code`), y no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BashCache/llada-base-wikitext-calib-30-snr-weighted | 6,17B (podado del 8B base) | no disponible | no disponible | Hub Hugging Face, 0 descargas |
| GSAI-ML/LLaDA-8B-Base | ~8B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hub Hugging Face (modelo base) |
| LLaDA-8B-Instruct | ~8B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hub Hugging Face |
| Otros modelos de difusion de lenguaje (p. ej. familia Diffusion-LM o SEDD) | variable | variable | variable | no disponible como comparativa concreta en esta ficha |

No se dispone de modelos comparables adicionales con datos que permitan una comparativa cuantitativa por contexto, licencia o rendimiento; las filas se limitan a lo que se conoce del ecosistema LLaDA.

## Limitaciones y advertencias

- La poda del 32 % sobre un modelo de difusion puede degradar la coherencia y el razonamiento; no hay evaluaciones publicadas que confirmen la calidad final tras la poda y el ajuste LoRA.
- El adaptador LoRA fue entrenado solo sobre WikiText-2 y C4, por lo que el modelo puede estar sesgado hacia el estilo y el dominio de esos corpora y no generalizar a otras tareas.
- No se especifica la licencia del checkpoint; no puede asumirse uso comercial. Ademas, la licencia del modelo base GSAI-ML/LLaDA-8B-Base condiciona la redistribucion y uso derivados, pero no se dispone de sus terminos en esta informacion.
- No se declaran idiomas soportados; los datasets usados (WikiText-2 y C4 son predominantemente en ingles) sugieren un sesgo hacia el ingles, aunque no esta confirmado.
- La ausencia de pipeline, descargas y benchmarks indica que es un artefacto experimental, no validado para produccion.
- Riesgo de alucinacion: no evaluado; en modelos de difusion de lenguaje, el relleno de tokens enmascarados puede producir contenido plausible pero incorrecto.
- Requiere `custom_code` para cargarse; la compatibilidad con frameworks de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) no esta confirmada.
- Se recomienda precaucion con despliegues de produccion sin una evaluacion independiente previa.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/llada-base-wikitext-calib-30-snr-weighted
- Adaptadores LoRA: BashCache/llada-base-wikitext-calib-30-snr-weighted-adapters (referenciado en la model card; URL construida: https://huggingface.co/BashCache/llada-base-wikitext-calib-30-snr-weighted-adapters)
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
