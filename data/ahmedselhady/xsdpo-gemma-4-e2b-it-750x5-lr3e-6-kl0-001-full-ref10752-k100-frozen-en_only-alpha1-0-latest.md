# ahmedselhady/XSDPO-Gemma-4-E2B-it-750x5-lr3e-6-kl0.001-full-ref10752-k100-frozen-en_only-alpha1.0-latest

## Resumen

XSDPO-Gemma-4-E2B-it-750x5 es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-E2B-it, publicado por el usuario ahmedselhady en Hugging Face. Se trata de una ejecucion de entrenamiento archivada, orientada a la alineacion mediante una variante de DPO (XSDPO) con una configuracion concreta de hiperparametros que queda reflejada en el propio nombre del repositorio: 750 pasos por 5, learning rate de 3e-6, coeficiente KL de 0.001, referencia de 10752 tokens, k=100, capas congeladas, datos en ingles y alpha de 1.0.

El modelo hereda la arquitectura y las capacidades del Gemma 4 E2B-it original, un modelo multimodal de tipo image-text-to-text, y pesa 5.506.950.723 parametros segun los pesos en safetensors. El repositorio ocupa 11.0 GB y solo ha recibido 27 descargas, sin ningun "like", lo que indica que es un experimento de investigacion mas que un modelo listo para produccion.

Su relevancia es limitada y muy especifica: sirve como referencia de una receta de alineacion concreta sobre Gemma 4 y como ejemplo de fine-tune multimodal con capas congeladas. La model card es minima, no declara licencia ni idiomas, y el autor marca el repositorio como archivado, indicando que el checkpoint final corresponde al paso 125 y debe cargarse con la revision `step-125`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de google/gemma-4-E2B-it |
| Parametros totales | 5.506.950.723 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la referencia de entrenamiento usa 10752 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el sufijo "en_only" sugiere entrenamiento solo en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo multimodal de la familia Gemma 4 que procesa entradas de imagen y texto y genera texto. Sobre esa base se aplica un ajuste fino de alineacion con XSDPO (una variante de Direct Preference Optimization), segun se deduce del nombre del repositorio. Los hiperparametros declarados en el nombre son: 750 pasos x 5 (750x5), learning rate 3e-6, coeficiente KL 0.001, longitud de referencia 10752 tokens, k=100, capas congeladas ("frozen"), datos solo en ingles ("en_only") y alpha 1.0.

No se dispone de informacion sobre el volumen total de tokens de entrenamiento, la composicion del dataset de preferencias ni si hubo etapas adicionales de RLHF o SFT mas alla del ajuste DPO. La model card no aporta detalles tecnicos sobre la innovacion del metodo XSDPO ni sobre cambios en la atencion o la decodificacion. El autor indica que la ejecucion esta archivada y que el checkpoint final guardado es el paso 125, que debe cargarse con `revision="step-125"`.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Gemma 4 E2B-it.
- Procesamiento de imagen y texto (pipeline image-text-to-text): puede recibir imagenes junto con prompts de texto.
- Razonamiento y respuesta multi-turno, al ser un modelo de tipo conversational.
- Capacidades de codigo y matematicas: no confirmadas de forma especifica para este fine-tune; dependen del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no confirmadas; el sufijo "en_only" apunta a un entrenamiento solo en ingles.
- Modo thinking, vision o audio especial: vision confirmada por el pipeline; modo thinking no disponible.

## Casos de uso

- Investigacion en alineacion: el modelo sirve como checkpoint de referencia para reproducir o comparar la receta XSDPO sobre Gemma 4 E2B-it con los hiperparametros documentados en el nombre del repositorio.
- Experimentos de fine-tune multimodal: util para estudiar el efecto de congelar capas ("frozen") en un ajuste DPO sobre un modelo image-text-to-text.
- Evaluacion de deriva respecto al modelo base: permite medir cuanto se aleja un fine-tune DPO con KL 0.001 y learning rate 3e-6 del Gemma 4 E2B-it original.
- Pruebas de pipelines de transformers: al cargarse con `revision="step-125"`, sirve para validar flujos de carga de checkpoints archivados en entornos de investigacion.
- Analisis de preferencias en ingles: dado el entrenamiento "en_only", es adecuado para estudiar el comportamiento de alineacion en tareas de preferencia en ingles.
- Docencia y divulgacion: como ejemplo practico de como se nombra y versiona un experimento de alineacion con todos sus hiperparametros en el propio identificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.506.950.723 parametros, en precision completa (fp32) se necesitarian aproximadamente 22 GB solo para pesos; en bf16/fp16, unos 11 GB; en cuantizacion de 8 bits, unos 5,5 GB; en 4 bits, unos 3 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: para bf16, una GPU con 16 GB o mas (RTX 4090, A100 40 GB, H100); para cuantizacion 4/8 bits, GPUs consumer de 8-12 GB podrian ser suficientes, aunque no hay datos oficiales.
- Cabe en GPU consumer: probablemente si en cuantizacion baja (RTX 3060 12 GB, RTX 4070, RTX 4090), sin confirmacion del autor.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XSDPO-Gemma-4-E2B-it-750x5 (este) | 5.506.950.723 | no disponible | no disponible | Hugging Face, 27 descargas |
| google/gemma-4-E2B-it (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo archivado: el autor indica que la ejecucion esta archivada y que solo el checkpoint del paso 125 esta guardado; no habra actualizaciones.
- Licencia no declarada: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido. Al derivar de Gemma, habria que verificar los terminos de la licencia de Gemma aplicables al modelo base.
- Idiomas: el sufijo "en_only" sugiere entrenamiento solo en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen para este fine-tune.
- Sesgos: no documentados; al entrenarse con datos de preferencias en ingles, puede heredar sesgos del dataset y del modelo base.
- Contexto: la referencia de entrenamiento de 10752 tokens no equivale necesariamente a la ventana de contexto maxima del modelo; no se confirma el limite real.
- Sin benchmarks: no hay datos que permitan validar la calidad del ajuste frente al modelo base.
- Uso en produccion: no recomendado sin evaluacion previa, dado el caracter experimental, la falta de licencia y la ausencia de metricas.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedselhady/XSDPO-Gemma-4-E2B-it-750x5-lr3e-6-kl0.001-full-ref10752-k100-frozen-en_only-alpha1.0-latest
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
