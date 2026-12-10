# ltg/norbert4-base

## Resumen

NorBERT 4 base es un modelo de lenguaje desarrollado por el grupo Language Technology Group (LTG) de la Universidad de Oslo, cuarta generacion de la familia NorBERT especializada en noruego (bokmal y nynorsk) y sami septentrional. Su innovacion principal es que combina en un mismo checkpoint la capacidad de funcionar como encoder bidireccional estilo BERT y como decoder unidireccional estilo GPT, lo que permite reutilizarlo tanto para tareas de comprension (clasificacion, NER, question answering, masked language modeling) como para generacion de texto autoregresiva.

El modelo se entreno desde cero sobre 600.000 millones de tokens procedentes de HPLT 2.0, FineWeb2 y Mimic Core, con una ventana de entrenamiento de 16.384 tokens y atencion de ventana deslizante que puede generalizar a secuencias aun mas largas. Emplea FlashAttention 2 con unpadding para reducir el coste de memoria en secuencias largas. Con 182.129.704 parametros reales en safetensors (la model card indica 149M, discrepancia que conviene verificar), es un modelo compacto orientado a eficiencia.

Es relevante ahora porque ofrece una licencia Apache 2.0 completamente permisiva (a diferencia de muchos modelos nordicos con restricciones), cubre idiomas de bajos recursos como el sami septentrional y unifica en un solo artefacto los dos regimenes de inferencia (encoder y decoder) que normalmente requieren modelos separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-BERT (encoder bidireccional y decoder unidireccional en un mismo checkpoint) |
| Parametros totales | 182.129.704 (segun safetensors); la model card indica 149M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens de entrenamiento; la atencion de ventana deslizante permite generalizar a secuencias mayores |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Noruego bokmal (nb), noruego nynorsk (nn), sami septentrional (se); etiqueta generica "no" |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y el wrapper `modeling_gptbert.py`) |

## Arquitectura y entrenamiento

NorBERT 4 base es un transformer con atencion de ventana deslizante y FlashAttention 2 con unpadding, disenado para procesar textos largos de forma eficiente en memoria. La innovacion clave es el esquema GPT-BERT descrito por Charpentier y Samuel (2024): el mismo conjunto de pesos puede operar como encoder bidireccional (mediante `AutoModelForMaskedLM` y las cabezas derivadas) o como decoder causal (mediante `AutoModelForCausalLM`), segun la mascara de atencion aplicada. Esto se implementa en un wrapper personalizado (`modeling_gptbert.py`) que debe cargarse con `trust_remote_code=True`.

El entrenamiento se realizo desde cero sobre 600.000 millones de tokens de noruego bokmal, nynorsk y sami septentrional, combinando los corpus HPLT 2.0, FineWeb2 y Mimic Core. La model card menciona una mejora en la calidad de los corpora y un ajuste cuidadoso de los hiperparametros respecto a NorBERT 3, pero no detalla la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO (no disponible). Se recomienda instalar FlashAttention 2 y aplicar `torch.compile` para maximizar la eficiencia.

## Capacidades

- Masked language modeling (relleno de tokens enmascarados) mediante `AutoModelForMaskedLM`.
- Generacion de texto autoregresiva causal mediante `AutoModelForCausalLM`, incluida la traduccion zero-shot con plantillas de prompt (el ejemplo de la model card traduce del ingles al bokmal).
- Clasificacion de secuencias (`AutoModelForSequenceClassification`).
- Clasificacion de tokens, por ejemplo NER (`AutoModelForTokenClassification`).
- Question answering extractivo (`AutoModelForQuestionAnswering`).
- Multiple choice (`AutoModelForMultipleChoice`).
- Procesamiento de textos largos gracias a la ventana de 16.384 tokens y a la atencion deslizante.
- Capacidades multilingues limitadas a noruego (bokmal y nynorsk) y sami septentrional.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (no disponible).

## Casos de uso

- Clasificacion de documentos en noruego: usar `AutoModelForSequenceClassification` para etiquetar articulos, correos o tickets con categorias predefinidas; el contexto de 16K permite clasificar documentos completos sin truncar.
- Reconocimiento de entidades nombradas (NER) en corpus nordicos: `AutoModelForTokenClassification` sobre textos de bokmal, nynorsk y sami, util para anonimizacion o extraccion de entidades en pipelines de datos.
- Question answering extractivo sobre bases documentales: `AutoModelForQuestionAnswering` para localizar respuestas en pasajes largos de documentacion administrativa noruega.
- Relleno y correccion de texto (masked LM): deteccion de errores o sugerencia de palabras en herramientas de escritura para noruego, aprovechando la cabeza de language modeling.
- Generacion de texto y traduccion zero-shot: con `AutoModelForCausalLM` y plantillas de prompt, generar resumenes o traducciones aproximadas del ingles al bokmal en entornos con recursos limitados.
- Procesamiento de textos legales o historicos largos: la ventana de 16K con atencion deslizante permite manejar contratos o actas extensas sin fragmentacion agresiva.
- Investigacion en lenguas de bajos recursos: fine-tuning para sami septentrional, donde escasean los modelos preentrenados con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de rendimiento (`model_performance.png`) que compara con NorBERT 3, pero no se proporcionan cifras numericas en el texto. Existe el benchmark NorBench (Samuel et al., 2023) para noruego, pero no se aportan resultados concretos de este modelo en la informacion recibida.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7 GB solo para pesos (182M parametros x 4 bytes); en fp16/bf16, unos 0,36 GB.
- La memoria real necesaria crece con la longitud de secuencia: con 16.384 tokens y atencion de ventana deslizante el consumo es moderado, pero conviene reservar varios GB para activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090) es suficiente para inferencia; para entrenamiento o fine-tuning con secuencias largas se recomienda A100 o H100.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 8 GB o menos para inferencia con secuencias cortas.
- Opciones de despliegue: PyTorch con Transformers y `trust_remote_code=True`; se recomienda FlashAttention 2 y `torch.compile`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NorBERT 4 base | 182M (safetensors) | 16.384 tokens (entrenamiento) | nb, nn, se | Apache 2.0 | Encoder y decoder en un mismo checkpoint |
| NorBERT 3 base | no disponible | no disponible | nb, nn, se | no disponible | Generacion anterior; NorBERT 4 declara mejor rendimiento y eficiencia |
| NorBERT 4 large | 360M | 16.384 tokens (entrenamiento) | nb, nn, se | Apache 2.0 | Misma familia, mayor capacidad |
| NorBERT 4 xlarge | 987M | 16.384 tokens (entrenamiento) | nb, nn, se | Apache 2.0 | Version mas grande de la familia |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo con NorBERT 3 ni con otros modelos nordicos como NB-BERT o Scandinavian BERT (no disponible).

## Limitaciones y advertencias

- Cobertura idiomatica restringida: solo noruego (bokmal y nynorsk) y sami septentrional; el rendimiento fuera de estos idiomas sera pobre.
- Requiere `trust_remote_code=True` y un wrapper personalizado (`modeling_gptbert.py`), lo que implica ejecutar codigo del repositorio y anade riesgo de seguridad en produccion.
- Discrepancia entre los parametros de la model card (149M) y los pesos reales en safetensors (182M); conviene verificar antes de dimensionar infraestructura.
- Riesgo de alucinacion en el modo decoder causal, especialmente en generacion libre y traduccion zero-shot sin fine-tuning.
- Sesgos potenciales derivados de los corpus web (HPLT 2.0, FineWeb2) no documentados en la informacion disponible.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia optimizados, lo que limita el despliegue de alto throughput.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el autor no ofrece garantias sobre el modelo.
- El rendimiento declarado frente a NorBERT 3 no se respalda con cifras publicas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltg/norbert4-base
- NorBERT 4 xsmall: https://huggingface.co/ltg/norbert4-xsmall
- NorBERT 4 small: https://huggingface.co/ltg/norbert4-small
- NorBERT 4 large: https://huggingface.co/ltg/norbert4-large
- NorBERT 4 xlarge: https://huggingface.co/ltg/norbert4-xlarge
- Paper GPT or BERT: why not both? (Charpentier y Samuel, 2024): https://aclanthology.org/2024.conll-babylm.24/
- Paper NorBench (Samuel et al., 2023): https://aclanthology.org/2023.nodalida-1.61/
- Contacto: davisamu@uio.no
