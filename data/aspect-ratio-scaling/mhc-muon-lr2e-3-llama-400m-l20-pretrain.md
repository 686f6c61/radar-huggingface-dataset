# aspect-ratio-scaling/mhc-muon-lr2e-3-llama-400M-L20-pretrain

## Resumen

mhc-muon-lr2e-3-llama-400M-L20-pretrain es un checkpoint de entrenamiento (pretraining) de un modelo de lenguaje causal de aproximadamente 400 millones de parametros, con arquitectura tipo Llama y 20 capas, desarrollado por el usuario u organizacion "aspect-ratio-scaling" en el marco de experimentos de investigacion sobre escalado de proporciones (aspect ratio). El modelo se ha entrenado con el optimizador Muon y una tasa de aprendizaje de 2e-3, segun se deduce del propio identificador del repositorio.

No se trata de un modelo listo para usar con `from_pretrained()`: el repositorio contiene los ficheros de checkpoint distribuido en formato nativo de OLMo-core (raw checkpoint), pensados para cargarse con las utilidades de esa libreria. Esto lo convierte en material de investigacion y reproducibilidad, no en un modelo de produccion.

La relevancia es acotada: sirve como artefacto de un estudio experimental sobre arquitecturas y optimizadores, util para quien quiera reproducir el entrenamiento o analizar el efecto de Muon y del aspect ratio en un transformer pequeno. La informacion publica disponible es minima: no hay model card descriptiva, ni datos de entrenamiento, ni resultados de benchmarks, ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (deducido del nombre), 20 capas |
| Parametros totales | Aproximadamente 400M (deducido del nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors ni GGUF); incluye directorio `tokenizer/` |
| Tamano del repositorio | 2.5 GB (2.36 GiB de ficheros seleccionados, 110 ficheros) |
| Paso de entrenamiento incluido | `step7600` |
| Libreria | olmo-core |
| Optimizador | Muon (deducido del nombre), learning rate 2e-3 |

## Arquitectura y entrenamiento

El nombre del repositorio indica una arquitectura Llama con 400M de parametros y 20 capas, entrenada con el optimizador Muon y una tasa de aprendizaje de 2e-3. El prefijo "mhc" sugiere alguna variante o configuracion experimental especifica del estudio, pero no se documenta en la informacion disponible. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint de pretraining, es probable que no las haya, pero no puede confirmarse.

El checkpoint se ha generado con OLMo-core y se distribuye en su formato distribuido original, preservando la estructura de directorios del entrenamiento para permitir la reproducibilidad y una eventual conversion. Incluye un tokenizer propio en el subdirectorio `tokenizer/`. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto causal basica, propia de un modelo de lenguaje entrenado desde cero (pretraining).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- No se documenta modo thinking, vision ni audio.
- Al ser un checkpoint de pretraining sin ajuste fino, es esperable un rendimiento limitado en tareas instruccionales, aunque esto no se confirma con datos.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint con `load_model_and_optim_state()` de OLMo-core para replicar el entrenamiento o continuar desde `step7600` en estudios de escalado.
- Analisis del optimizador Muon: comparar este checkpoint (lr 2e-3) con variantes del mismo estudio para evaluar el impacto del optimizador y la tasa de aprendizaje en un modelo de 400M.
- Estudio del aspect ratio: el prefijo del autor ("aspect-ratio-scaling") sugiere que el modelo forma parte de una familia de experimentos sobre proporciones de arquitectura; sirve como punto de comparacion controlado.
- Base para ajuste fino posterior: al ser un checkpoint de pretraining, puede servir como inicializacion para tareas downstream en entornos de investigacion con recursos limitados.
- Conversion de formato: util para quien quiera practicar o validar pipelines de conversion de checkpoints OLMo-core a safetensors u otros formatos.
- Docencia y formacion: ejemplo real de estructura de checkpoint distribuido para explicar como se organizan los artefactos de entrenamiento en proyectos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 400M en fp16 requiere aproximadamente 0.8 GB solo para pesos; en fp32, unos 1.6 GB. La carga del checkpoint distribuido puede requerir memoria adicional para el estado del optimizador si se restaura completo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090) es suficiente para inferencia; para reanudar entrenamiento se recomienda al menos una A100 o H100 por comodidad, aunque un modelo de este tamano puede entrenarse en GPUs consumer con suficiente VRAM.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas para inferencia.
- Opciones de despliegue: al ser un checkpoint raw de OLMo-core, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin una conversion previa a un formato estandar. La carga debe hacerse con las utilidades de OLMo-core.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mhc-muon-lr2e-3-llama-400M-L20-pretrain | ~400M | No disponible | No disponible | Checkpoint raw en HF |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Pesos safetensors, ampliamente soportado |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Pesos safetensors, integrado en transformers |

La comparacion con alternativas establecidas es limitada porque este checkpoint no es un modelo listo para uso y carece de datos publicos de rendimiento. Frente a TinyLlama o SmolLM, la diferencia clave es la usabilidad: aquellos se cargan directamente con `transformers`, mientras que este requiere OLMo-core y una conversion.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un checkpoint de pretraining en formato raw, no un export de `from_pretrained()`.
- No se declara licencia, por lo que el uso comercial es incierto y debe consultarse con el autor.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion y comportamiento no alineado esperable en un modelo sin ajuste instruccional.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide planificar su uso en aplicaciones reales.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Requiere conocer OLMo-core para cargarlo; no hay scripts de conversion incluidos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aspect-ratio-scaling/mhc-muon-lr2e-3-llama-400M-L20-pretrain
- OLMo-core (libreria de carga): https://github.com/allenai/OLMo-core
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
