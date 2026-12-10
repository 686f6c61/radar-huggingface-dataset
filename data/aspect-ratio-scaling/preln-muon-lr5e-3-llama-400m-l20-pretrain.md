# aspect-ratio-scaling/preln-muon-lr5e-3-llama-400M-L20-pretrain

## Resumen

Este repositorio contiene un checkpoint de entrenamiento (pretrain) de un modelo de lenguaje causal de aproximadamente 400 millones de parametros con arquitectura tipo Llama, subido por el usuario `aspect-ratio-scaling` como parte de un trabajo experimental sobre escalado de proporciones (aspect ratio scaling). El modelo se ha entrenado con el framework OLMo-core y emplea el optimizador Muon con una tasa de aprendizaje de 5e-3, segun se deduce del nombre del repositorio.

No se trata de un modelo listo para usar con `from_pretrained()`: es un checkpoint distribuido en bruto (raw distributed checkpoint) que conserva el diseno original del directorio de entrenamiento, con un unico paso guardado (step7600) y el tokenizer incluido. Esto lo convierte en material de reproducibilidad e investigacion mas que en un artefacto de despliegue.

Su relevancia es acotada: sirve a investigadores interesados en recetas de entrenamiento con Muon, en estudios de escalado de arquitectura o en la reproduccion de experimentos con OLMo-core. No hay informacion publicada sobre licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (pre-LN, segun el prefijo "preln"), implementada en OLMo-core |
| Parametros totales | aproximadamente 400M (segun el nombre del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bruto, no cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (no safetensors ni GGUF estandar); incluye directorio `tokenizer/` |

## Arquitectura y entrenamiento

El modelo es un transformer causal con normalizacion previa a la atencion y a la MLP (pre-LN), con 20 capas (L20) y aproximadamente 400 millones de parametros, siguiendo el esquema de Llama. Se ha entrenado con OLMo-core, la libreria de entrenamiento del ecosistema OLMo, y utiliza el optimizador Muon con una tasa de aprendizaje de 5e-3, una eleccion poco habitual frente a AdamW que es el foco del experimento.

El checkpoint corresponde al paso 7600 de entrenamiento. No se especifican en la model card el numero de tokens vistos, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste fino. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.). El nombre "preln-muon-lr5e-3-llama-400M-L20-pretrain" y el contexto "depthbench" en la ruta de origen sugieren que forma parte de un barrido de hiperparametros sobre profundidad y optimizador.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un modelo causal preentrenado.
- Razonamiento y conocimiento general limitados por su tamano (400M) y por el hecho de ser solo preentrenamiento, sin ajuste por instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (no se especifican idiomas de entrenamiento).
- No dispone de modo thinking, vision ni audio.
- Al ser un checkpoint en bruto, no es directamente consumible por pipelines de Hugging Face sin conversion previa.

## Casos de uso

- Reproducibilidad de experimentos: descargar el checkpoint con `snapshot_download` y cargarlo con `load_model_and_optim_state()` de OLMo-core para verificar los resultados del entrenamiento publicado.
- Investigacion sobre el optimizador Muon: comparar el comportamiento de este modelo (Muon, lr 5e-3) con variantes entrenadas con AdamW u otras tasas de aprendizaje dentro del mismo barrido.
- Estudios de escalado de arquitectura: analizar como varia el rendimiento con la profundidad (L20) y el tamano (400M) en el marco del proyecto "aspect-ratio-scaling".
- Punto de partida para ajuste fino: convertir el checkpoint a formato estandar y continuar el entrenamiento o aplicar SFT/DPO sobre el para tareas concretas.
- Evaluacion de recetas de preentrenamiento: medir perplejidad y metricas downstream en step7600 para validar la receta de preentrenamiento.
- Docencia y formacion: usar el checkpoint como ejemplo practico de como se estructura un checkpoint distribuido de OLMo-core y como se carga.
- Base para destilacion o experimentos de compresion: al ser un modelo pequeno, es adecuado como profesor o alumno en estudios de destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 400M parametros, en fp16/bf16 se requieren aproximadamente 0,8 GB solo para pesos; en fp32 unos 1,6 GB. El repo ocupa 1,9 GB porque incluye estado del optimizador y otros artefactos del checkpoint.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para cargar el modelo en memoria; para entrenamiento o carga del checkpoint completo con optimizador se recomienda al menos 16-24 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 8 GB o mas, una vez convertido a un formato de inferencia.
- Opciones de despliegue: al ser un checkpoint OLMo-core en bruto, requiere conversion previa a safetensors o GGUF para usarlo con vLLM, llama.cpp, Ollama o TGI. La carga nativa se hace con las utilidades de OLMo-core.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| preln-muon-lr5e-3-llama-400M-L20-pretrain | ~400M | no disponible | no disponible | Checkpoint en bruto OLMo-core | Optimizador Muon, paso 7600 |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Pesos safetensors, listo para usar | Mayor tamano y ajuste instruct disponible |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Pesos safetensors, listo para usar | Suite de investigacion con checkpoints intermedios |
| OLMo-1B | 1B | 2048 | Apache 2.0 | Pesos safetensors, listo para usar | Ecosistema OLMo con receta documentada |

La comparativa se basa en caracteristicas generales de modelos de tamano similar; no hay datos de rendimiento de este checkpoint para comparar numericamente.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un checkpoint distribuido en bruto que requiere conversion y carga con utilidades especificas de OLMo-core.
- Sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas de entrenamiento no documentados: el soporte multilingue es incierto.
- Riesgo de alucinacion y sesgos: al ser un modelo preentrenado de 400M, es probable que genere contenido incorrecto o sesgado; no se han publicado evaluaciones al respecto.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Solo hay un paso guardado (step7600): no se puede analizar la evolucion del entrenamiento ni elegir un checkpoint alternativo.
- El repositorio no incluye los logs de wandb, lo que limita la trazabilidad del experimento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr5e-3-llama-400M-L20-pretrain
- OLMo-core (framework de entrenamiento): no disponible en la informacion proporcionada
- Paper o blog del proyecto aspect-ratio-scaling: no disponible en la informacion proporcionada
