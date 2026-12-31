# beomi/MIR-11B-base-preview

## Resumen

MIR-11B-base-preview es un checkpoint de investigacion en fase temprana publicado por beomi (Junbum Lee) en diciembre de 2026. Se trata de un modelo de lenguaje de 11B de parametros construido sobre la arquitectura `deepseek_v4` en su variante diffusion-language-model (dLLM) con block-diffusion, es decir, un modelo que no genera token a token de forma autoregresiva clasica, sino desenmascarando bloques de tokens en paralelo mediante un proceso de difusion. El repositorio esta marcado explicitamente como `experimental`, `research` y `early-checkpoint`.

El modelo esta entrenado en ingles y coreano, según los tags del repositorio, y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. El repositorio ocupa 33.4 GB en safetensors, lo que es coherente con un modelo de ~11B en precision alta junto con posibles pesos adicionales, aunque la model card no desglosa el contenido del repo. El recuento de parametros no ha sido verificado.

Su relevancia radica en que los modelos de difusion aplicados a texto (dLLM) son una alternativa emergente a los transformers autoregresivos: permiten decodificacion paralela, mejor control sobre el orden de generacion y, potencialmente, menor latencia en generacion. MIR-11B es un ejemplo abierto y reciente de esta familia, aun sin validacion de calidad en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion language model (dLLM) con block-diffusion sobre `deepseek_v4` |
| Parametros totales | 11B (según nomenclatura; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | Ingles y coreano (según tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de modelo | Preentrenado (base, sin fine-tuning instructivo confirmado) |
| Acceso | Restringido (gated en Hugging Face) |
| Tamano del repositorio | 33.4 GB |

## Arquitectura y entrenamiento

MIR-11B-base-preview implementa un modelo de lenguaje de difusion por bloques (block-diffusion), una tecnica en la que el texto se genera en varios pasos desenmascarando simultaneamente bloques de tokens ruidados o enmascarados, en lugar de una unica pasada autoregresiva. La implementación se apoya en la arquitectura `deepseek_v4`, lo que sugiere que reutiliza componentes del backbone de DeepSeek (probablemente atención con mecanismos eficientes y normalizacion asociada a esa familia) pero aplicados a un paradigma de difusion, no a decodificacion autoregresiva.

No se ha publicado informacion sobre volumen de datos de entrenamiento, composicion del corpus, uso de RLHF o DPO, ni detalles sobre el horario de ruido o el numero de pasos de decodificacion. Tampoco hay datos sobre tecnicas auxiliares como decodificacion especulativa, aunque por diseño un dLLM ya ofrece paralelismo en decodificacion. Al tratarse de un `early-checkpoint`, es probable que el entrenamiento no este completado o que el estado sea intermedio.

## Capacidades

- Generacion de texto no autoregresiva mediante block-diffusion (el paradigma dLLM permite generar bloques de tokens en paralelo).
- Modelo de tipo `base`: no consta que exista un post-entrenamiento instructivo, por lo que su uso esperado es como base para fine-tuning o investigacion.
- Soporte de conversacion segun el tag `conversational`, aunque sin garantia de calidad al no haber fine-tuning instructivo confirmado.
- Idiomas: ingles y coreano.
- No se documentan capacidades de tool calling, function calling, agentes ni multi-step reasoning.
- No se documentan capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Pipeline declarado: `text-generation`.

## Casos de uso

- Investigacion sobre modelos de difusion en texto: el modelo sirve como base abierta para estudiar decodificacion paralela, planificacion de generacion y el efecto de block-diffusion sobre la calidad del texto.
- Fine-tuning academico para tareas de generacion en ingles o coreano: al ser un checkpoint base con licencia Apache 2.0, es un punto de partida para experimentos controlados.
- Experimentos de eficiencia de inferencia: comparar latencia y throughput frente a un transformer autoregresivo de tamano similar para estudiar el coste real de la decodificacion paralela.
- Generacion de texteo con restricciones de orden controlado: el paradigma de difusion permite hipoteticamente condicionar regiones del texto sin una causalidad estricta, util para experimentos de infilling (relleno de texto).
- Reproduccion de estudios sobre arquitecturas `deepseek_v4` aplicadas a difusion: al estar el codigo y pesos disponibles, permite validar resultados de articulos de investigacion.
- Analisis de sesgo en modelos coreanos: el sesgo linguistico bilingue ingles-coreano permite estudiar comportamientos especificos en coreano en comparacion con modelos multilingues mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona desglose en la informacion. Como orientacion general para un modelo de ~11B, la inferencia completa suele requerir del orden de 22 GB en FP16/BF16, pero esta cifra no ha sido verificada por el autor del repositorio y debe tomarse solo como estimacion aproximada.
- GPU recomendadas: no disponible. Para un 11B en precision alta se requeriria una GPU con >=24 GB (p. ej., A10G, L4 24GB, RTX 4090 24GB, A100 40GB/80GB, H100).
- Cabida en GPU consumer: incierta; con cuantizacion de 8 bits o 4 bits el requisito de VRAM se reduce y podría caber en RTX 3090/4090 (24 GB), pero no se documentan formatos de cuantizacion publicados para este checkpoint.
- Opciones de despliegue: no se documentan. La integracion en vLLM, llama.cpp, Ollama o TGI depende del soporte de la arquitectura `deepseek_v4` y del paradigma dLLM, y no hay confirmacion en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion por bloques puede cambiar el trade-off entre latencia y calidad, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| MIR-11B-base-preview | 11B (sin verificar) | dLLM block-diffusion sobre deepseek_v4 | no disponible | Apache 2.0 | Checkpoint experimental, gated |
| DeepSeek-V4 (backbone de referencia) | no disponible | Transformer | no disponible | no disponible | no disponible |
| Modelos dLLM abiertos tipo Diffusion-Llama / LLaDA | 7B-8B aprox. | Difusion en espacio latente o discreto | no disponible | Mixtas | Investigacion |
| Modelos autoregresivos de ~11B (p. ej., familia Llama 3) | 8B-11B | Transformer causal | 8K-128K | Mixtas | Produccion |

La informacion disponible no incluye resultados cuantitativos para realizar una comparativa de rendimiento fiable con modelos dLLM similares. Cualquier comparacion debe hacerse tras evaluar el modelo en benchmarks estandar (MMLU, HumanEval, GSM8K, korean benchmarks) con herramientas propias.

## Limitaciones y advertencias

- Es un `early-checkpoint` experimental: se desaconseja su uso en produccion.
- Modelo base: no consta fine-tuning instructivo, RLHF ni DPO, por lo que las respuestas pueden ser incoherentes en instrucciones y formato conversacional.
- No hay resultados de benchmarks publicados, por lo que no se puede confirmar calidad frente a modelos comparables.
- Tamano del repo de 33.4 GB sin desglose: no se documenta si contiene pesos FP16, BF16, cuantizaciones u otros artefactos.
- Acceso gated: requiere aceptar condiciones en Hugging Face; revisar los terminos de uso especificos antes de utilizarlo.
- Licencia Apache 2.0 permite uso comercial segun la licencia, pero al estar marcado como `experimental` y `research`, el autor puede no garantizar idoneidad para uso comercial.
- Idiomas limitados a ingles y coreano; no hay soporte declarado para castellano ni otras lenguas.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas.
- El paradigma dLLM puede manifestar modos de fallo distintos a los transformers autoregresivos (repetic \({}\)incompleta, coherencia dependiente del orden de desenmascarar bloques); requiere evaluacion especifica.
- Sesgos: al no publicarse detalles del dataset, no se conocen sesgos especificos; se recomienda evaluacion de sesgo antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/beomi/MIR-11B-base-preview
- Perfil del autor: https://huggingface.co/beomi
- Paper, blog, codigo o demos: no disponibles en la informacion proporcionada.
