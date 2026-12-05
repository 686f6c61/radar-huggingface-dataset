# end433/EndiumLLM-100M-128

## Resumen

EndiumLLM-100M-128 es un modelo de lenguaje causal de tipo GPT, desarrollado por el usuario end433 como proyecto experimental de entrenamiento desde cero. Se trata de un transformer decoder-only de pequeno tamano, con aproximadamente 10,4 millones de parametros reales segun los pesos en safetensors (aunque la model card menciona cifras ligeramente distintas y el nombre del repositorio sugiere 100M, lo que no concuerda con los datos verificables). El modelo esta entrenado sobre WikiText-103 y ajustado con SFT sobre databricks-dolly-15k.

El modelo resuelve el problema de disponer de un LLM minimo, reproducible y entrenable en hardware muy modesto (el autor cita una GTX 1050 de 3 GB), orientado a experimentacion y aprendizaje mas que a uso en produccion. Su relevancia es limitada fuera del ambito educativo: el contexto es corto (256 tokens segun la model card), solo soporta ingles y la licencia es "other" sin terminos claros.

La ficha se basa unicamente en la informacion publicada en Hugging Face y en la model card; los datos no disponibles se indican explicitamente. Existe una discrepancia notable entre el nombre del repositorio (100M-128), el titulo de la model card (10M-256) y el recuento real de parametros (10.371.904), que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (causal-lm) |
| Parametros totales | 10.371.904 (segun safetensors); la model card indica 9.978.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (segun model card); el nombre del repo sugiere 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | other (terminos no especificados) |
| Formato de pesos | safetensors (PyTorch) |
| Vocabulario | 8192 tokens |
| Frameworks | PyTorch, Tokenizers |
| Datasets de entrenamiento | Salesforce/wikitext (WikiText-103), databricks/databricks-dolly-15k (SFT) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de estilo GPT, entrenado desde cero con PyTorch. La model card indica un vocabulario de 8192 tokens y una longitud de contexto de 256. El entrenamiento se realizo en dos fases segun la actualizacion v0.2: un preentrenamiento sobre WikiText-103 (36000 pasos) seguido de un ajuste supervisado (SFT) sobre databricks-dolly-15k (21400 pasos). No se especifican el numero total de tokens procesados, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Como innovacion tecnica destacable, no se documenta ninguna: no hay atencion lineal, decodificacion especulativa ni variantes arquitectonicas. El interes del proyecto reside en su caracter reproducible: el autor indica que el entrenamiento se llevo a cabo en una GTX 1050 de 3 GB (1.784 TFLOPS FP32), lo que lo convierte en un ejemplo de entrenamiento de bajo coste. No se detallan hiperparametros, funcion de perdida ni estrategia de tokenizacion mas alla del tamano de vocabulario.

## Capacidades

- Generacion de texto autoregresiva en ingles, limitada por un contexto de 256 tokens.
- Respuesta a instrucciones basicas gracias al ajuste SFT sobre dolly-15k (formato instruccion-respuesta).
- Modelado de lenguaje y continuacion de texto sobre dominios similares a WikiText.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion educativa: servir como modelo de referencia para estudiar el ciclo completo de preentrenamiento y SFT en hardware de gama baja, replicando el pipeline del autor con PyTorch.
- Pruebas de infraestructura de inferencia: validar pipelines de despliegue (servidores de inferencia, tokenizacion, carga de safetensors) con un modelo minimo antes de escalar a modelos mayores.
- Generacion de texto de relleno o prototipos: producir continuaciones cortas en ingles para maquetas de interfaz o demos, dado su bajo coste computacional.
- Fine-tuning academico: base para ejercicios de ajuste supervisado en cursos, ya que el modelo cabe en cualquier GPU consumer y el entrenamiento es rapido.
- Benchmarking de herramientas: comparar latencia y throughput de distintos runtimes (PyTorch nativo, llama.cpp si se convierte a GGUF) con un modelo de 10M de parametros como carga controlada.
- Investigacion sobre tokenizacion: estudiar el efecto de un vocabulario de 8192 tokens en un modelo pequeno y en contexto corto, analizando la calidad de las continuaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (unos 41 MB solo para los pesos de 10,4M de parametros, mas overhead de activaciones y tokenizador); el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con CUDA; el autor entreno en una GTX 1050 de 3 GB, por lo que la inferencia cabe en GPU integradas o de gama muy baja.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo y Tokenizers (los unicos documentados); no se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EndiumLLM-100M-128 | 10,4M | 256 | en | other | Hugging Face |
| GPT-2 small (referencia) | 124M | 1024 | en | MIT | Hugging Face |
| TinyLlama-1.1B (referencia) | 1,1B | 2048 | en (multilingue parcial) | Apache 2.0 | Hugging Face |
| SmolLM-135M (referencia) | 135M | 2048 | en | Apache 2.0 | Hugging Face |

La comparativa con GPT-2 small, TinyLlama y SmolLM es orientativa por categoria (modelos pequenos de generacion de texto); no se dispone de resultados de benchmarks de EndiumLLM que permitan una comparacion de rendimiento directa.

## Limitaciones y advertencias

- El contexto de 256 tokens es muy corto y limita conversaciones multi-turno y documentos largos.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo elevado de alucinacion y de respuestas incoherentes por el reducido tamano del modelo y del dataset de SFT.
- La licencia "other" no especifica terminos de uso comercial; se debe contactar con el autor o revisar el repositorio antes de cualquier uso en produccion.
- Discrepancias entre el nombre del repositorio (100M-128), el titulo de la model card (10M-256) y el recuento real de parametros (10,4M): conviene verificar la configuracion antes de integrarlo.
- No se documentan sesgos conocidos, pero al entrenarse sobre WikiText y dolly-15k hereda los sesgos de esas fuentes.
- No hay pesos cuantizados publicados ni soporte documentado en runtimes de produccion (vLLM, TGI, llama.cpp).
- Proyecto experimental sin garantias de mantenimiento ni versionado estable.

## Enlaces

- Hugging Face: https://huggingface.co/end433/EndiumLLM-100M-128
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
