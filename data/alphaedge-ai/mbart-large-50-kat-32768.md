# alphaedge-ai/mbart-large-50-kat-32768

## Resumen

`alphaedge-ai/mbart-large-50-kat-32768` es una version podada (trimmed) del modelo multilingue `facebook/mbart-large-50`, publicada por el usuario alphaedge-ai y optimizada para georgiano (codigo de idioma `ka`). La poda consiste en reducir el vocabulario del tokenizador de 250.054 a 32.768 tokens, lo que elimina el 86,90% de las entradas y reduce el numero de parametros del modelo de 611.129.542 a 388.411.392, es decir, un 36,44% menos.

El modelo conserva los 52 codigos de idioma de mBART-50 y el token de mascara, manteniendo el formato original del tokenizador. Al eliminar los tokens poco frecuentes en georgiano, el modelo reduce su huella de memoria y mantiene un rendimiento esperado similar al original en ese idioma, aunque pierde capacidad para otros idiomas cuyos tokens han sido eliminados.

Es relevante para desarrolladores que necesitan desplegar traduccion o generacion de texto en georgiano con un modelo seq2seq de referencia, con un ahorro de mas de un tercio en parametros y con licencia MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART), text2text-generation |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | georgiano (`ka`); se conservan los 52 codigos de idioma de mBART-50 en el tokenizador |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia mBART, derivado de `facebook/mbart-large-50` mediante la tecnica de trimming descrita en el blog de Hugging Face. La modificacion afecta al vocabulario del tokenizador: se seleccionaron 32.768 tokens a partir de un corpus de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando los tokens no utilizados en georgiano. Como consecuencia, las matrices de embedding y de proyeccion de salida se reducen, lo que explica la bajada de 611.129.542 a 388.411.392 parametros.

No se ha realizado un reentrenamiento completo del modelo con el vocabulario reducido; la model card indica que el modelo podado "deberia comportarse de forma similar al original" con 32.768 tokens, pero no detalla si hubo ajuste fino posterior ni datos de entrenamiento adicionales. La arquitectura interna (capas, dimensiones, cabezas de atencion) no se especifica en la informacion disponible.

## Capacidades

- Generacion de texto y traduccion automatica en georgiano mediante el formato `[lang_code] X [eos]`.
- Conserva los 52 codigos de idioma de mBART-50 y el token `<mask>`, lo que permite tareas de denoising y generacion condicionada.
- Pipeline `text2text-generation` de transformers.
- Capacidad multilingue limitada: el vocabulario reducido esta optimizado para georgiano y puede degradar el rendimiento en otros idiomas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento o thinking: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Traduccion georgiano-ingles y ingles-georgiano en servicios web: el modelo conserva los codigos de idioma de mBART-50 y el formato original del tokenizador, por lo que puede integrarse en un pipeline de traduccion seq2seq con `AutoModel` y `AutoTokenizer`.
- Traduccion georgiano-espanol o georgiano-frances en aplicaciones multilingues: aunque el vocabulario esta optimizado para georgiano, los codigos de idioma de destino se mantienen, lo que permite experimentar con pares de idiomas adicionales.
- Generacion de resumenes o parafraseo en georgiano: al ser un modelo seq2seq, puede ajustarse con fine-tuning para tareas de resumen y reescritura en ese idioma.
- Clasificacion o etiquetado de texto georgiano mediante fine-tuning de la cabeza de secuencia: el encoder reducido facilita el ajuste en entornos con VRAM limitada.
- Despliegue en servidores con recursos modestos: la reduccion del 36,44% en parametros y del 86,90% en vocabulario disminuye el uso de memoria, lo que permite servir el modelo en GPUs consumer o en CPU con cuantizacion.
- Prototipado de sistemas de atencion al cliente en georgiano: el modelo puede usarse como base para fine-tuning en dominios concretos (preguntas frecuentes, respuestas automaticas) con un coste de entrenamiento menor que el modelo original.
- Investigacion sobre poda de vocabulario: el modelo sirve como referencia reproducible para estudiar el impacto del trimming en el rendimiento multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,55 GB solo para pesos (388,4 M de parametros), mas memoria para activaciones y cache de atencion.
- VRAM estimada en fp16/bf16: aproximadamente 0,78 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU con cuantizacion.
- Opciones de despliegue: transformers (libreria indicada en la model card), vLLM, TGI, llama.cpp u Ollama si se dispone de pesos convertidos a GGUF (no se confirma su disponibilidad en la informacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-kat-32768 | 388,4 M | no disponible | georgiano (52 codigos conservados) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | 50 idiomas | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-ka-en | no disponible en la informacion | no disponible | georgiano-ingles | no disponible en la informacion | Hugging Face |

El modelo podado ofrece un 36,44% menos de parametros que `facebook/mbart-large-50` a cambio de una cobertura linguistica reducida en la practica al georgiano. Frente a modelos de traduccion especificos como los de Helsinki-NLP, la ventaja es la conservacion de los codigos de idioma de mBART-50 y el formato estandar de transformers.

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens poco frecuentes en georgiano, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- La model card no reporta metricas de evaluacion (BLEU, chrF, MMLU u otras); el rendimiento real frente al modelo original no esta cuantificado.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq, especialmente en traduccion de textos largos o dominios especializados.
- No se especifica la longitud de contexto soportada; mBART-50 tiene un limite de 1024 tokens en su configuracion original, pero este dato no se confirma en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero el modelo base `facebook/mbart-large-50` tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene 25 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se han publicado datos sobre sesgos, evaluaciones de seguridad ni comportamiento en produccion.
- La fecha de creacion (2026-03-12) y actualizacion (2026-12-22) son posteriores a la mayoria de referencias conocidas; conviene verificar la reproducibilidad del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-kat-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
