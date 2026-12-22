# alphaedge-ai/mt5-base-snd-32768

## Resumen

`alphaedge-ai/mt5-base-snd-32768` es una version recortada (trimmed) de `google/mt5-base`, el transformer text-to-text multilingue de Google presentado en 2021. El recorte se ha realizado mediante reduccion del vocabulario, no mediante poda de capas ni cuantizacion de pesos: se ha pasado de 250.112 tokens en el vocabulario original a 32.768 tokens, lo que reduce el numero total de parametros un 57,32% (de 582.401.280 a 248.560.896) y el tamano del repositorio a 2,0 GB en formato safetensors.

El modelo esta optimizado para sindhi (`sd`), idioma para el que se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` con el fin de seleccionar los tokens mas frecuentes. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, necesarios para las tareas de span corruption propias de mT5.

Su relevancia practica es acotada pero clara: permite desplegar un encoder-decoder multilingue de ~249 M de parametros con una huella de memoria notablemente menor que el original, a costa de perder cobertura lexica fuera del sindhi. El pipeline declarado en el Hub es `fill-mask`, aunque la arquitectura subyacente es text-to-text generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5), text-to-text |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; el tag `base_model:quantized` se refiere a la reduccion de vocabulario, no a cuantizacion numerica) |
| Idiomas soportados | sindhi (`sd`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (original: 250.112; reduccion del 86,90%) |
| Modelo base | google/mt5-base |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |
| Libreria | transformers |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

La arquitectura es la de mT5-base: un transformer encoder-decoder con preentrenamiento mediante span corruption (denoising objetivo text-to-text), descrito en el paper arXiv:2010.11934. El modelo no se ha reentrenado desde cero: parte de los pesos de `google/mt5-base` y aplica la tecnica de *trimming* documentada en el blog de Hugging Face "Introduction to Trimming", que consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings y de la capa de salida (lm_head), conservando el resto de pesos intactos.

El proceso de seleccion de tokens se baso en el minado de 200.000 textos en sindhi del dataset `lbourdois/fineweb-2-trimming`. Se retuvieron los 32.768 tokens mas relevantes para ese idioma, junto con los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. No se aplico RLHF, DPO ni fine-tuning adicional sobre los pesos del encoder o del decoder. La innovacion tecnica es, por tanto, exclusivamente de eficiencia de vocabulario: no hay decodificacion especulativa, atencion lineal ni mecanismos híbridos.

## Capacidades

- Generacion de texto condicionada (text-to-text) en sindhi, heredada del preentrenamiento de mT5.
- Rellenado de mascaras (`fill-mask`), pipeline declarado en el Hub.
- Tareas de denoising y reconstruccion de spans mediante los tokens centinela `<extra_id_N>`.
- Capacidad multilingue residual: el modelo conserva la arquitectura multilingue de mT5, pero el vocabulario recortado degrada severamente el rendimiento fuera del sindhi.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- No se documenta razonamiento multi-paso ni capacidades de codigo o matematicas especificas.

## Casos de uso

- Normalizacion y correccion de texto en sindhi: el modelo puede usarse como denoiser text-to-text para limpiar, completar o reescribir fragmentos en sindhi, aprovechando su preentrenamiento de span corruption.
- Rellenado de huecos en documentos sindhi: con el pipeline `fill-mask`, sirve para autocompletar tokens en plantillas, formularios o corpus anotados en ese idioma.
- Preprocesamiento para pipelines de NLP en sindhi: al tener un vocabulario de 32.768 tokens y 249 M de parametros, es adecuado como encoder ligero en tareas downstream (clasificacion, NER) tras fine-tuning, con menor coste de memoria que el mT5-base original.
- Generacion aumentada para corpus de baja recursos: puede emplearse para aumentar datos sindhi mediante reescritura o parafraseo controlado, siempre con revision humana por el riesgo de alucinacion.
- Despliegue en entornos con VRAM limitada: al ocupar aproximadamente la mitad que el original, cabe en GPUs consumer para inferencia en batch pequeno, lo que facilita prototipos y demos locales.
- Traduccion o transliteracion asistida dentro del par sindhi-ingles: mT5 fue preentrenado en modo multilingue y el modelo conserva esa capacidad residual, aunque el recorte de vocabulario limita la calidad fuera del sindhi.
- Investigacion sobre trimming de vocabularios: sirve como referencia reproducible para estudiar el impacto de la reduccion de vocabulario en modelos multilingues, dado que el dataset de minado y el metodo estan documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de MMLU, HumanEval, GSM8K, XNLI, Belebele ni ninguna otra evaluacion. Solo se reportan estadisticas de tamano: reduccion del 86,90% en vocabulario y del 57,32% en parametros respecto a `google/mt5-base`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,0 GB para los 248,6 M de parametros, mas overhead de activaciones y tokenizador (del orden de 1,5-2 GB en total).
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB de pesos, con un total practico de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El modelo cabe holgadamente en GPUs consumer.
- Opciones de despliegue: `transformers` (libreria declarada en el Hub), y por arquitectura mT5 es compatible con `vLLM` y `TGI` para text-to-text, aunque no hay configuracion especifica publicada para este checkpoint. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-snd-32768 | 248,6 M | 32.768 | no disponible | sindhi | apache-2.0 | Hugging Face |
| google/mt5-base | 582,4 M | 250.112 | no disponible | multilingue (101 idiomas) | apache-2.0 | Hugging Face |
| google/mt5-small | 300 M aprox. | 250.112 | no disponible | multilingue | apache-2.0 | Hugging Face |
| google/mt5-base (fine-tuned en sindhi) | 582,4 M | 250.112 | no disponible | sindhi | apache-2.0 | no disponible en la informacion proporcionada |

La comparativa directa mas util es frente a `google/mt5-base`: el modelo recortado reduce parametros un 57,32% y vocabulario un 86,90%, pero pierde cobertura lexica fuera del sindhi. Frente a `mt5-small`, el recortado tiene menos parametros totales (248,6 M frente a ~300 M) pero un vocabulario mucho menor, lo que lo hace mas ligero en memoria a costa de menor generalidad.

## Limitaciones y advertencias

- Rendimiento degradado fuera del sindhi: la propia model card advierte de que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion: como todo modelo generativo preentrenado con span corruption, puede producir texto plausible pero incorrecto, especialmente en tareas abiertas.
- Sesgos: no se documenta analisis de sesgos; al derivar de mT5-base, hereda los sesgos del corpus de preentrenamiento original (mC4), no caracterizados en esta ficha.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; mT5-base original soporta secuencias de hasta 512 tokens en configuracion estandar, pero no se confirma para este checkpoint.
- Licencia: apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveat de produccion: el pipeline declarado es `fill-mask`, pero la arquitectura es text-to-text; conviene verificar el comportamiento real con `AutoModelForSeq2SeqLM` antes de integrarlo en produccion.
- El tag `base_model:quantized` hace referencia a la reduccion de vocabulario, no a cuantizacion numerica de pesos; no asumir pesos en int8 o int4.
- Descargas y likes muy bajos (12 descargas, 0 likes) en el momento de la consulta: no hay evidencia comunitaria de validacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-snd-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5 (arXiv:2010.11934): https://arxiv.org/abs/2010.11934
