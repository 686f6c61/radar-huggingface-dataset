# alphaedge-ai/mt5-base-kir-32768

## Resumen

`alphaedge-ai/mt5-base-kir-32768` es una version recortada por vocabulario (trimming) de `google/mt5-base`, optimizada para el idioma kirguis (`ky`). El autor, alphaedge-ai, aplica la tecnica de reduccion de vocabulario descrita en el blog de Hugging Face sobre trimming, pasando de 250.112 tokens a 32.768 tokens, lo que reduce el numero de parametros un 57,32 % (de 582.401.280 a 248.560.896) y el tamano del repositorio a 2,0 GB.

El modelo conserva la arquitectura mT5 original (transformer encoder-decoder text-to-text) y los 256 tokens de byte fallback junto con los 100 tokens centinela `extra_id_N`. Su proposito es ofrecer una huella de memoria mucho menor para tareas de generacion de texto y fill-mask en kirguis, a costa de perder cobertura en otros idiomas.

Es relevante porque demuestra una via practica de adaptar modelos multilingues masivos a un solo idioma sin reentrenar, manteniendo la licencia Apache 2.0 y la compatibilidad con `transformers`. No obstante, el modelo tiene un uso muy escaso (14 descargas) y no publica benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (mT5-base original: 512 tokens de entrada/salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | kirguis (`ky`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (Xue et al., 2021): un transformer encoder-decoder con atencion completa, preentrenado de forma masiva y multilingue sobre datos de mC4. Sobre esa base, alphaedge-ai aplica trimming de vocabulario: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar los 32.768 tokens mas relevantes para kirguis, eliminando el resto del vocabulario original de 250.112 tokens.

No se realizo un reentrenamiento completo ni ajuste fino supervisado documentado; el modelo resultante es una version cuantizada/recortada del original (`base_model_relation: quantized`). Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `extra_id_N` para mantener la funcionalidad de tokenizacion y las tareas de denoising de mT5.

## Capacidades

- Generacion de texto text-to-text en kirguis (pipeline `text2text-generation`).
- Relleno de mascaras (`fill-mask`) en kirguis.
- Tareas de denoising y reconstruccion de texto mediante tokens centinela `extra_id_N`.
- Tokenizacion con byte fallback para caracteres fuera del vocabulo reducido.
- No soporta tool calling, function calling ni modo agente.
- No soporta vision, audio ni razonamiento multi-paso.
- Capacidad multilingue muy limitada: solo kirguis de forma fiable; otros idiomas pueden degradarse por la eliminacion de tokens.

## Casos de uso

- Generacion de texto en kirguis para aplicaciones locales: el modelo puede producir resumenes o parafrasis de articulos en kirguis con un coste de memoria reducido (248 M de parametros frente a 582 M del original), adecuado para entornos con recursos limitados.
- Relleno de huecos (fill-mask) en textos kirguis: util para correccion ortografica, autocompletado o tareas de evaluacion linguistica en kirguis.
- Clasificacion y etiquetado mediante prompting text-to-text: se puede formular la tarea como generacion de una etiqueta concreta, aprovechando la naturaleza encoder-decoder.
- Traduccion asistida kirguis a otros idiomas: aunque el vocabulario se ha recortado, el modelo puede usarse como base para ajuste fino en pares de traduccion con kirguis, ya que el encoder-decoder soporta seq2seq.
- Prototipado y experimentacion academica: sirve para estudiar el impacto del trimming de vocabulario en modelos multilingues sin necesidad de GPUs de gran memoria.
- Despliegue en dispositivos con VRAM limitada: al reducir el tamano un 57,32 %, el modelo cabe en GPUs consumer modestas y en entornos de CPU para inferencia por lotes pequenos.
- Generacion de datos sinteticos en kirguis para aumentar datasets de entrenamiento de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB (248 M parametros x 4 bytes); en fp16/bf16, unos 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3050, RTX 3060, RTX 4090, A100 o H100 son validas, aunque el modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` (libreria nativa), servidores compatibles con endpoints de Hugging Face; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI (el formato safetensors y la arquitectura encoder-decoder limitan algunas de estas herramientas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-kir-32768 | 248,5 M | no disponible (base: 512) | kirguis | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | 512 | multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M | 512 | multilingue | Apache 2.0 | Hugging Face |
| google/mt5-base (vocab reducido generico) | variable | 512 | multilingue | Apache 2.0 | Hugging Face |

El modelo recortado ofrece un tamano similar a mt5-small pero con el vocabulario especializado en kirguis, lo que puede mejorar la eficiencia en ese idioma a costa de perder cobertura multilingue.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no usados en kirguis, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- No se han publicado evaluaciones cuantitativas; el rendimiento real en kirguis no esta verificado.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano, especialmente en tareas abiertas.
- La longitud de contexto no esta documentada en la model card; se asume la del mT5-base original (512 tokens), pero no se confirma.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base google/mt5-base tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El pipeline declarado es `fill-mask`, aunque la arquitectura es encoder-decoder text-to-text; puede haber inconsistencias al usar `AutoModelForMaskedLM` frente a `AutoModelForSeq2SeqLM`.
- Uso muy limitado (14 descargas, 0 likes) y sin mantenimiento documentado; no se recomienda para produccion sin validacion previa.
- El modelo se creo en 2026 y se actualizo en diciembre de 2026; no hay historial de versiones ni changelog.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-kir-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
