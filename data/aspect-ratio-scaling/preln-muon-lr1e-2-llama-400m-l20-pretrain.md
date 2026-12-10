# aspect-ratio-scaling/preln-muon-lr1e-2-llama-400M-L20-pretrain

## Resumen

`preln-muon-lr1e-2-llama-400M-L20-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de tipo transformer con pre-normalización (pre-LN), entrenado con el optimizador Muon a una tasa de aprendizaje de 1e-2, y con un tamaño nominal de aproximadamente 400 millones de parámetros distribuidos en 20 capas (L20). El nombre sugiere que forma parte de un estudio sobre el escalado de la relación de aspecto (aspect ratio scaling) en arquitecturas transformer, probablemente comparando distintas profundidades y anchuras a parámetro constante.

La relevancia de este artefacto es fundamentalmente metodológica: no es un modelo listo para producción, sino un checkpoint crudo (raw checkpoint) del framework OLMo-core, subido directamente desde el directorio de salida del entrenamiento. Sirve para reproducir experimentos, auditar curvas de entrenamiento y convertir los pesos a formatos estándar si se desea. El repositorio incluye el paso `step7600`, el tokenizador y 110 ficheros que suman 1,76 GiB.

Al no existir model card descriptiva, licencia declarada, idiomas ni pipeline, cualquier evaluación de capacidades debe considerarse provisional. La ficha refleja exclusivamente lo que puede inferirse del identificador, las etiquetas y la estructura del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con pre-normalizacion (pre-LN), variante Llama, 20 capas |
| Parametros totales | Aproximadamente 400 M (segun el identificador del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint crudo sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura se deduce del identificador: un transformer decoder-only de estilo Llama con pre-normalizacion, 20 capas y en torno a 400 millones de parametros. El sufijo `muon-lr1e-2` indica que el entrenamiento utilizo el optimizador Muon (un optimizador de segundo orden aproximado basado en ortogonalizacion de actualizaciones, popular en entrenamientos a gran escala) con una tasa de aprendizaje de 1e-2. El prefijo `preln` confirma la normalizacion previa a cada subcapa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, si hubo fases de RLHF o DPO, ni detalles sobre el tokenizador mas alla de que se incluye en el repositorio. El checkpoint corresponde al paso 7600 y se distribuye en formato crudo distribuido, pensado para cargarse con utilidades de OLMo-core como `load_model_and_optim_state()`. No es un export compatible con `from_pretrained()` de Hugging Face Transformers.

## Capacidades

- Generacion de texto autoregresiva como modelo de lenguaje causal.
- Razonamiento basico y continuacion de texto, limitado por el tamano de 400 M de parametros.
- Capacidad de ajuste fino posterior para tareas especificas (clasificacion, instrucciones, etc.).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no verificadas; el idioma de entrenamiento es desconocido.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de experimentos de escalado: el checkpoint permite replicar el estudio de relacion de aspecto y comparar curvas de perdida con otras configuraciones del mismo autor.
- Investigacion sobre el optimizador Muon: util para analizar el efecto de Muon frente a AdamW en modelos de 400 M con 20 capas.
- Punto de partida para ajuste fino: al ser un modelo preentrenado pequeno, puede servir como base para tareas de clasificacion o generacion acotada tras un fine-tuning supervisado.
- Conversion y publicacion de pesos: el layout original permite convertir el checkpoint a safetensors o GGUF para integrarlo en pipelines de inferencia estandar.
- Docencia y formacion: su tamano (1,76 GiB) permite cargarlo en entornos academicos con recursos limitados para explicar el ciclo completo de entrenamiento OLMo-core.
- Auditoria de checkpoints: util para estudiar la estructura interna de un checkpoint distribuido de OLMo-core y practicar su carga con las utilidades oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,8-1 GB solo para pesos, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto, no documentada).
- VRAM estimada en fp32: aproximadamente 1,6 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: carga nativa mediante OLMo-core; para inferencia estandar seria necesaria una conversion previa a safetensors y su carga con Transformers, vLLM o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| preln-muon-lr1e-2-llama-400M-L20-pretrain | ~400 M | No disponible | No disponible | Checkpoint crudo OLMo-core |
| OLMo 1B (AI2) | ~1 B | 2.048 tokens | Apache 2.0 | Pesos safetensors y variantes |
| TinyLlama 1.1B | ~1,1 B | 2.048 tokens | Apache 2.0 | Pesos safetensors, GGUF |
| Pythia 410M | ~410 M | 2.048 tokens | Apache 2.0 | Pesos safetensors |

La comparacion es orientativa: los modelos de referencia son checkpoints publicados con documentacion completa, mientras que este artefacto carece de model card descriptiva y de pesos en formato estandar.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un checkpoint crudo que requiere OLMo-core para cargarse.
- Ausencia total de model card descriptiva: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni evaluacion.
- Licencia no declarada: no puede asumirse uso comercial sin consultar al autor.
- Riesgo elevado de alucinacion y baja calidad en tareas complejas por su tamano (400 M) y su caracter de checkpoint intermedio de investigacion.
- Longitud de contexto desconocida, lo que impide planificar su uso en tareas de contexto largo.
- Sin garantias de soporte, mantenimiento ni actualizaciones por parte del autor.
- El repositorio excluye los logs de `wandb/`, por lo que no se pueden auditar las curvas de entrenamiento desde el propio repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr1e-2-llama-400M-L20-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Repositorio OLMo de AI2: https://github.com/allenai/OLMo
