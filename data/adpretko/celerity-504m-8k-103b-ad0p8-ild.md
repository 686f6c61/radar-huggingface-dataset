# adpretko/celerity-504m-8k-103b-ad0p8-ild

## Resumen

Celerity 504M 8K es un modelo de lenguaje de aproximadamente 504 millones de parametros publicado por el usuario adpretko en Hugging Face. Segun la model card, corresponde al experimento `cp_504_msl8k_103b/ad_0.8_ild_cbcore2.6.0`, entrenado sobre un dataset de 103B de tokens con una longitud maxima de secuencia de 8K (indicada por `msl8k`) y un esquema de dropout/regularizacion denominado `AD 0.8_ild` (ILD como probabilidad maxima de dropout). El checkpoint final es `checkpoint_18608.mdl`, convertido a bfloat16 para inferencia.

El modelo se distribuye con codigo personalizado (`custom_code` en los tags), lo que implica que debe cargarse con `trust_remote_code=True` y en modo evaluacion (`model.eval()`). El repositorio ocupa 1,0 GB, coherente con un modelo de ~504M de parametros en bfloat16.

Es relevante como pieza de una linea experimental de modelos compactos entrenados con datasets masivos a escala 100B+, aunque la informacion publica es minima: no hay datos de benchmarks, licencia, idiomas ni arquitectura detallada mas alla del nombre del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Celerity, codigo personalizado con `trust_remote_code=True`) |
| Parametros totales | ~504M (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 8K (indicado por `msl8k` en el identificador del experimento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint nativo `.mdl` reconvertido a bfloat16 para inferencia (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura concreta no esta documentada en la informacion disponible. El identificador del experimento (`cp_504_msl8k_103b`) sugiere un modelo de ~504M de parametros entrenado con longitud maxima de secuencia de 8K sobre un dataset de 103B de tokens. La model card menciona que el entrenamiento uso `AD 0.8_ild`, donde los valores ILD denotan probabilidades maximas de dropout, y que el checkpoint final corresponde al paso `18608` (`checkpoint_18608.mdl`).

No se detalla la composicion del dataset, si hubo fases de RLHF o DPO, ni innovaciones tecnicas especificas mas alla de la regularizacion por dropout mencionada. El modelo se publica como codigo personalizado, por lo que la implementacion exacta reside en el repositorio. El archivo `training_provenance.json` del repositorio contiene, segun la model card, los detalles de procedencia del entrenamiento.

## Capacidades

- Generacion de texto autoregresiva (capacidad esperable en un modelo de lenguaje, aunque no se documenta explicitamente).
- Razonamiento, codigo o matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.

## Casos de uso

- Experimentacion en investigacion sobre regularizacion: el modelo permite reproducir o analizar el efecto del esquema `AD 0.8_ild` comparando con checkpoints equivalentes del mismo autor, dado que se publica el checkpoint final y la procedencia de entrenamiento.
- Fine-tuning ligero en GPU de consumo: con ~504M de parametros en bfloat16 (aproximadamente 1 GB de pesos), es viable ajustar el modelo con LoRA o QLoRA en tarjetas de 16-24 GB para tareas de dominio especifico.
- Generacion de texto en local con ventana de 8K: adecuado para prototipos de summarizacion o continuacion de documentos de hasta ~8.000 tokens en entornos sin acceso a APIs.
- Base para evaluacion comparativa de modelos pequenos: sirve como punto de referencia en estudios sobre escalado de datos (103B de tokens en un modelo de 504M) frente a modelos de tamano similar.
- Docencia y formacion: el modelo y su codigo personalizado permiten ilustrar el ciclo completo de entrenamiento, conversion a bfloat16 y carga con `trust_remote_code`.
- Integracion en pipelines de investigacion: al ser un unico checkpoint en bfloat16, se puede cargar en scripts de PyTorch con `model.eval()` para inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos en bfloat16, mas memoria para el contexto de 8K (KV cache) y overhead de PyTorch; en la practica, entre 2 y 4 GB en funcion de la longitud de secuencia y el batch.
- GPU recomendadas: cualquier GPU con soporte de bfloat16 (Ampere o posterior), como RTX 3090, RTX 4090, A100 o H100; tambien es viable en GPUs mas modestas con fp16/float32.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: carga nativa en PyTorch con `trust_remote_code=True` y `model.eval()`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (los formatos disponibles son los del repo, sin GGUF documentado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (este) | ~504M | 8K | no disponible | Hugging Face, codigo personalizado | Entrenado con 103B de tokens segun el identificador |
| Alternativas de ~500M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No hay informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de calidad publicadas.
- Sesgos conocidos: no disponible; se desconoce la composicion del dataset de 103B de tokens.
- Idiomas: no se especifica que idiomas soporta el modelo.
- Licencia: no disponible, por lo que el uso comercial no puede asumirse permitido sin consultar al autor.
- Codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar los archivos antes de cargarlo en produccion.
- Formato de pesos propietario (`.mdl` reconvertido a bfloat16): puede complicar la integracion con servidores de inferencia estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente (creado el 2026-12-30) y sin validacion de la comunidad.
- No hay garantia de soporte a largo plazo ni mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ad0p8-ild
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
