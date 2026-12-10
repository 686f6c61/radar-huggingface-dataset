# aspect-ratio-scaling/hc-muon-lr1e-3-llama-400M-L20-pretrain

## Resumen

hc-muon-lr1e-3-llama-400M-L20-pretrain es un checkpoint de preentrenamiento de un modelo de lenguaje causal de aproximadamente 400 millones de parametros y 20 capas, desarrollado por el usuario aspect-ratio-scaling en el marco del proyecto OLMo-core. El nombre del repositorio indica que se trata de un experimento sobre escalado de la relacion de aspecto (aspect ratio) en arquitecturas tipo Llama, entrenado con el optimizador Muon y una tasa de aprendizaje de 1e-3. No es un modelo listo para usar en produccion, sino un artefacto de investigacion que recoge el estado de los pesos en el paso 7600 del entrenamiento.

El modelo emplea una arquitectura transformer decoder-only de tipo Llama, con 20 capas y en torno a 400 millones de parametros, segun se deduce de la nomenclatura del identificador. El repositorio contiene el checkpoint distribuido en formato nativo de OLMo-core, junto con el tokenizador, y no incluye una exportacion compatible con `from_pretrained()` de Hugging Face Transformers. Su relevancia es, por tanto, estrictamente experimental: sirve para reproducir estudios sobre optimizadores alternativos (Muon) y sobre el efecto de la relacion de aspecto en el entrenamiento de modelos pequenos.

La ficha se elabora exclusivamente a partir de la informacion publica disponible en Hugging Face, que es muy limitada. No hay model card descriptiva, ni resultados de benchmarks, ni especificaciones detalladas de contexto, licencia o idiomas. Los datos que se indican como "no disponible" reflejan esa ausencia de informacion y no deben interpretarse como carencias confirmadas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (causal LM) |
| Parametros totales | ~400 millones (segun nomenclatura del ID) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido nativo de OLMo-core (no safetensors/GGUF exportado) |
| Capas | 20 (segun nomenclatura del ID) |
| Optimizador | Muon (segun nomenclatura del ID) |
| Tasa de aprendizaje | 1e-3 (segun nomenclatura del ID) |
| Paso de entrenamiento incluido | step7600 |
| Tamano del repositorio | 2.5 GB (2.34 GiB de ficheros seleccionados) |
| Libreria | olmo-core |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con atencion causal, siguiendo el diseno Llama, con 20 capas y aproximadamente 400 millones de parametros. El identificador del repositorio sugiere que el experimento forma parte de un estudio sobre escalado de la relacion de aspecto (aspect ratio scaling), probablemente variando la relacion entre la dimension del modelo y el numero de capas o cabezas de atencion. El entrenamiento se realizo con el optimizador Muon, una alternativa a AdamW basada en actualizaciones ortogonalizadas, con una tasa de aprendizaje de 1e-3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste fino supervisado. El checkpoint corresponde al paso 7600 y conserva el layout original del directorio de entrenamiento para facilitar la reproducibilidad. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, mezcla de expertos) mas alla del uso de Muon y del estudio de relacion de aspecto.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un modelo causal de 400 M de parametros.
- Razonamiento y conocimiento general limitados por el tamano y por tratarse de un checkpoint de preentrenamiento sin ajuste instructivo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion publicada.
- No se documentan capacidades especiales (modo thinking, vision, audio).
- Al ser un checkpoint de preentrenamiento crudo, no esta alineado para seguir instrucciones ni para conversacion.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reproducir el estado del entrenamiento en el paso 7600 para estudios sobre el optimizador Muon y el escalado de relacion de aspecto.
- Analisis de optimizadores alternativos: util para comparar curvas de perdida y comportamiento de Muon frente a AdamW en modelos de ~400 M de parametros.
- Estudio de dinamica de entrenamiento: al conservar el layout original, permite inspeccionar estados intermedios y analizar la evolucion de los pesos.
- Base para ajuste fino supervisado: puede servir como punto de partida para experimentos de fine-tuning en tareas concretas, siempre que se convierta el checkpoint a un formato compatible con las herramientas de entrenamiento habituales.
- Investigacion sobre relacion de aspecto: permite analizar como afecta la eleccion de aspect ratio a la calidad del modelo en tareas downstream.
- Docencia y formacion: adecuado para ilustrar el ciclo completo de entrenamiento con OLMo-core, desde el checkpoint crudo hasta la evaluacion.
- Conversion y publicacion de checkpoints: util como caso practico para aprender a convertir checkpoints distribuidos de OLMo-core a formatos estandar (safetensors, GGUF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1,6 GB solo para pesos, mas memoria para activaciones y KV cache.
- VRAM estimada en bf16/fp16: aproximadamente 0,8 GB para pesos, mas overhead de inferencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para inferencia en bf16; para entrenamiento o ajuste fino se recomienda al menos 24 GB de VRAM.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama media.
- Opciones de despliegue: el checkpoint no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion previa. Requiere cargarse con las utilidades de OLMo-core (`load_model_and_optim_state()`) y, si se desea usar en esos frameworks, convertir los pesos a safetensors o GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hc-muon-lr1e-3-llama-400M-L20-pretrain | ~400 M | no disponible | no disponible | Checkpoint crudo OLMo-core | Experimental, sin benchmarks |
| TinyLlama 1.1B | 1,1 B | 2048 | Apache 2.0 | Pesos safetensors, ampliamente soportado | Modelo mayor y alineado |
| Pythia-410M | 410 M | 2048 | Apache 2.0 | Pesos safetensors, suite de investigacion | Comparable en tamano, con benchmarks publicados |
| OLMo-1B | 1,2 B | 2048 | Apache 2.0 | Pesos safetensors, ecosistema OLMo | Mayor, con model card completa |

La comparativa es orientativa: el modelo analizado carece de datos publicados de contexto, licencia y rendimiento, por lo que la comparacion se limita a tamano y naturaleza del artefacto.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un checkpoint de preentrenamiento crudo sin alineacion ni ajuste instructivo.
- No dispone de model card descriptiva, por lo que se desconocen sesgos, composicion del dataset y riesgos especificos.
- Riesgo elevado de alucinacion y de generar contenido incoherente o toxico, dado el preentrenamiento sin filtros documentados.
- Limitaciones de contexto e idioma desconocidas por ausencia de informacion.
- Licencia no especificada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier uso productivo.
- Requiere conversion manual para integrarse en frameworks estandar de inferencia (vLLM, llama.cpp, TGI, Ollama).
- El checkpoint esta ligado a la version concreta de OLMo-core usada en el entrenamiento; cambios de version pueden romper la carga.
- Sin garantias de mantenimiento ni soporte por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aspect-ratio-scaling/hc-muon-lr1e-3-llama-400M-L20-pretrain
- Proyecto OLMo-core: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
