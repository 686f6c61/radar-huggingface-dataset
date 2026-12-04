# maximkozlov/cnn-transformer-demo28

## Resumen

`maximkozlov/cnn-transformer-demo28` es un repositorio experimental que implementa una arquitectura hibrida denominada "CNN Transformer" orientada a tareas de recuperacion (retrieval) multimodal o texto-imagen. Lo publica el usuario de Hugging Face maximkozlov bajo licencia MIT y se presenta explicitamente como una implementacion de referencia con configuracion "nano", no como un modelo entrenado ni evaluado. El checkpoint `model.safetensors` contiene unicamente una inicializacion valida para pruebas de humo (smoke tests), con 16.576 parametros totales, un tamano practicamente despreciable.

El interes del repositorio es pedagogico y de ingenieria: ofrece codigo transparente (`main.py`), un `config.json` con los hiperparametros de arquitectura y un `training_args.json` con la receta de entrenamiento por defecto (optimizador Lion con scheduler de tipo step). No incluye pesos entrenados, no declara resultados de benchmarks y el propio autor advierte que no ha sido auditado para robustez, equidad ni transferencia de dominio.

Por tanto, no debe confundirse con un modelo listo para produccion: es un punto de partida reproducible para quien quiera experimentar con fusiones CNN-Transformer en tareas de retrieval y comparar contra baselines de capacidad equivalente. La relevancia actual es limitada y acotada al ambito de investigacion y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN Transformer (hibrida CNN + Transformer) |
| Parametros totales | 16.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors de precision nativa) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

Detalles adicionales de arquitectura declarados en la model card: atencion multi-query, fusion mediante concatenacion seguida de MLP, activacion swish y normalizacion LayerNorm. Escala "nano".

## Arquitectura y entrenamiento

La arquitectura combina un extractor convolucional con un bloque Transformer. La informacion disponible no detalla el numero de capas, dimensiones ocultas, numero de cabezas ni el tamano del vocabulario o del encoder visual; solo se especifican los mecanismos de atencion (multi-query), la estrategia de fusion (concatenacion + MLP), la activacion (swish) y la normalizacion (LayerNorm). El checkpoint publicado es una inicializacion aleatoria valida, no el resultado de un entrenamiento.

La receta por defecto registrada en `training_args.json` emplea el optimizador Lion con un scheduler de tipo step. El autor subraya que estos valores son puntos de partida del script y no evidencia de una ejecucion completada. Para una evaluacion significativa recomienda entrenar todos los baselines con la misma exposicion de datos, presupuesto de ajuste y semillas aleatorias, y sugiere Flickr30k como primer conjunto de evaluacion reportando la metrica de la tarea en al menos tres semillas junto a un baseline de capacidad comparable. No se documenta volumen de tokens, composicion del dataset, ni fases de RLHF o DPO.

## Capacidades

- No hay capacidades verificadas: el checkpoint es una inicializacion sin entrenar.
- El codigo esta orientado a retrieval (recuperacion de elementos relevantes dada una consulta), presumiblemente en el escenario texto-imagen sugerido por la recomendacion de Flickr30k.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; la unica capacidad estructural es la fusion CNN-Transformer para retrieval.

## Casos de uso

- Prototipado de investigacion en retrieval: sirve como esqueleto reproducible para implementar y depurar un pipeline de recuperacion texto-imagen antes de escalar a modelos mayores.
- Docencia y formacion: util para explicar en un curso como se combina un extractor CNN con atencion multi-query y una fusion por concatenacion mas MLP, con un codigo de pocas lineas y un checkpoint de 16.576 parametros.
- Pruebas de humo de infraestructura: al ser un repo de tamano 0.0 GB, permite validar pipelines de carga de safetensors, entornos PyTorch y scripts de entrenamiento sin coste de computo apreciable.
- Benchmarking de recetas de entrenamiento: el `training_args.json` con Lion y scheduler step facilita comparar optimizadores y schedulers sobre un mismo esqueleto de modelo.
- Base para ablaciones de fusion: permite sustituir la fusion concat+MLP por alternativas (suma, atencion cruzada) y medir el efecto en la metrica de retrieval con datos como Flickr30k.
- Integracion en entornos de investigacion con requisitos de licencia permisiva: la licencia MIT facilita reutilizar el codigo en proyectos academicos o comerciales internos, siempre que se revise aparte la licencia de los datasets externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no reclama ninguna puntuacion y que el checkpoint no es un modelo entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 16.576 parametros el modelo ocupa unos pocos kilobytes en precision FP32.
- GPU recomendadas: cualquier GPU, incluida CPU; no requiere acelerador dedicado.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) y en la mayoria de CPUs modernas.
- Opciones de despliegue: al ser una implementacion personalizada, las APIs genericas de carga automatica (AutoModel, vLLM, TGI) requieren un adaptador explicito. El punto de entrada es `python main.py --help`. No se documenta compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles; al tratarse de un modelo sin entrenar, las mediciones no serian representativas de ninguna tarea real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maximkozlov/cnn-transformer-demo28 | 16.576 | no disponible | sin benchmarks | MIT | Hugging Face |
| CLIP (variantes pequenas, p. ej. ViT-B/32) | ~151 M | 77 tokens de texto | entrenado en 400 M pares imagen-texto | MIT (OpenAI) | Hugging Face, open_clip |
| ALIGN (base) | ~820 M | no disponible | entrenado en 1.800 M pares | no disponible | no disponible |
| BLIP (base) | ~224 M | no disponible | entrenado en datasets publicos | BSD-3 | Hugging Face |

La comparacion es estructural: el repositorio no es un competidor funcional de CLIP, ALIGN o BLIP porque carece de entrenamiento y de evaluacion. Se incluye como referencia de la categoria de retrieval texto-imagen en la que el autor enmarca su propuesta.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: cualquier salida sera aleatoria y no debe interpretarse como capacidad del modelo.
- No hay auditoria de robustez, equidad ni transferencia de dominio, segun reconoce el autor.
- Riesgo de alucinacion: no aplica en sentido estricto al no ser un modelo generativo entrenado, pero cualquier uso como generador produciria texto sin sentido.
- Limitaciones de contexto e idioma: no documentadas; no se puede asumir ninguna ventana de contexto ni cobertura linguistica.
- Restricciones de licencia: el codigo es MIT, pero el autor advierte de revisar por separado los terminos de los datos fuente cuando se use con datasets externos (por ejemplo, Flickr30k).
- Para produccion: no apto. Debe tratarse como punto de partida experimental; cualquier resultado de un futuro checkpoint entrenado debera documentarse de forma separada a los valores por defecto aqui publicados.
- Las APIs genericas de carga automatica no funcionan sin escribir un adaptador especifico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maximkozlov/cnn-transformer-demo28
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos asociados al modelo.
