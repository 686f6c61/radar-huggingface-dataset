# adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp64

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 906 millones de parametros con una ventana de contexto maxima de 8192 tokens, disenado para experimentacion en entrenamiento a gran escala sobre hardware Cerebras (CSX). El identificador del repositorio indica que este checkpoint concreto forma parte de una ablacion centrada en el schedule de attention dropout (TPP ablation, endpoint ad0.2, scaling linear, tpp64).

El modelo se entreno sobre un total de 58.010.763.264 tokens (unos 58.000 millones), lo que equivale a 64 tokens por parametro nominal, empleando el dataset CommonPile aumentado con un pool TPP de 103.000 millones de tokens con shuffle global. La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card orientada a uso en produccion, por lo que debe interpretarse como material de estudio sobre dinamicas de entrenamiento mas que como un modelo listo para despliegue.

No se dispone de informacion publica sobre la licencia, los idiomas soportados ni el pipeline de Hugging Face asociado. El autor indica explicitamente que la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Celerity), con position embedding ALiBi |
| Parametros totales | 906 millones (segun identificador del modelo) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 8192 tokens (maximum sequence length) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repo de 1,8 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Celerity, con embeddings posicionales de tipo ALiBi en lugar de posiciones aprendidas o RoPE. El entrenamiento se realizo sobre 4 sistemas CSX de Cerebras, con un maximo de 8192 tokens de secuencia y un batch global de 124. Se ejecutaron 57.108 pasos de entrenamiento, cubriendo 58.010.763.264 tokens sobre CommonPile aumentado con un pool TPP de 103.000 millones de tokens con shuffle global (con posible repeticion limitada para Pressbooks).

La innovacion tecnica destacable de este checkpoint es el schedule de attention dropout: el valor 0.2 es el endpoint de un schedule lineal dependiente de la capa, no una probabilidad uniforme de dropout. El peak learning rate fue 0.15, con weight decay de 0.0011967166900174744 y tau_ema de 0.09754846551842833. Residual dropout, stochastic depth y LayerDrop estan todos a 0.0. El dropout se desactiva durante la evaluacion ordinaria con `model.eval()`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un transformer decoder-only de 906M parametros.
- Razonamiento de contexto medio gracias a la ventana de 8192 tokens con ALiBi.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Modo de evaluacion con dropout desactivado via `model.eval()`.

## Casos de uso

- Investigacion sobre schedules de attention dropout: el checkpoint permite reproducir y comparar el efecto del endpoint ad0.2 con scaling linear frente a otras configuraciones de la ablacion, usando el mismo dataset y presupuesto de tokens.
- Estudio de eficiencia tokens-por-parametro: con 64 TPP nominales sobre 58.000 millones de tokens, sirve para analizar curvas de escalado y saturacion en regimenes de repeticion limitada.
- Experimentos con ALiBi en contextos de 8K: util para comparar extrapolacion posicional frente a RoPE en modelos de menos de 1.000 millones de parametros.
- Baseline academico en tareas de modelado de lenguaje: al ser un checkpoint intermedio de entrenamiento, puede emplearse como referencia en evaluaciones de perplejidad sobre CommonPile y dominios relacionados.
- Reproduccion de pipelines Cerebras a Hugging Face: el repositorio documenta el commit del conversor (`0e3d5d375695293479df9d2a3717f05f71a345b4`), lo que facilita validar el proceso de conversion de checkpoints `.mdl` a pesos PyTorch.
- Analisis de sesgos y calidad de datos en CommonPile: permite estudiar como el dataset afecta a un modelo de escala media con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB para secuencias de 8K.
- VRAM estimada en fp32: en torno a 3,6 GB solo de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100). Para contexto completo de 8192 tokens conviene disponer de 12-16 GB.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Opciones de despliegue: requiere `trust_remote_code=True` con la implementacion personalizada del repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. La conversion a GGUF no esta disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este) | 906M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` |
| Alternativas de ~1B en el ecosistema open | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria; los datos de rendimiento del checkpoint no se han publicado.

## Limitaciones y advertencias

- Checkpoint de investigacion sin model card orientada a produccion: cero descargas y cero likes en el momento de la consulta.
- Licencia no disponible: no puede asumirse uso comercial sin verificacion previa por parte del autor.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion inherente a un modelo de 906M parametros entrenado con repeticion limitada en parte del corpus (Pressbooks).
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de cargarlo en entornos sensibles.
- El dropout de atencion solo se desactiva con `model.eval()`; un uso incorrecto del modo de evaluacion degradaria las salidas.
- No se documenta soporte de tool calling, agentes ni cuantizacion, lo que limita su integracion en pipelines de produccion.
- El valor 0.2 de attention dropout es un endpoint de schedule, no una probabilidad uniforme; interpretarlo mal puede llevar a conclusiones erroneas en experimentos comparativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p2-ild-tpp64
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
