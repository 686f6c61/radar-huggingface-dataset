# Hearmeman/pov-classifier

## Resumen

POV classifier es un clasificador de imagenes binario desarrollado por el usuario Hearmeman que determina si una fotografia corresponde al punto de vista (POV) de uno de los participantes en la escena, es decir, si la camara esta sostenida o montada sobre una persona y enfoca su propio cuerpo o el de su pareja. Cualquier otra perspectiva (terceros, selfies, tripode) se clasifica como no POV. El modelo se construyo especificamente para ordenar conjuntos de datos de imagenes para adultos (NSFW) por angulo de camara, y solo se entreno y evaluo con ese tipo de material.

Tecnicamente es un ensemble de dos componentes: un DINOv2-base afinado parcialmente (bloques superiores, normalizacion final y cabeza lineal) y una regresion logistica sobre caracteristicas congeladas de DINOv2-base y SigLIP2-so400m-patch14-384. La salida final es la media de ambas puntuaciones. Con 28,3 millones de parametros y un repositorio de 0,1 GB, es un modelo ligero orientado a inferencia rapida en GPU de consumo.

Su relevancia es acotada pero concreta: cubre una necesidad de filtrado muy especifica en pipelines de curacion de datasets visuales, con un ROC AUC de 0,97 y curvas de precision/recall documentadas por umbral. No es un modelo de proposito general ni un clasificador de contenido; es una herramienta de dominio estrecho con metricas honestas y limitaciones explicitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: DINOv2-base afinado (ViT) + regresion logistica sobre caracteristicas congeladas de DINOv2-base y SigLIP2-so400m-patch14-384 |
| Parametros totales | 28.364.546 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (clasificacion de imagen, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (solo bloques afinados, cabeza y pesos de regresion; los modelos base se descargan del Hub) |

## Arquitectura y entrenamiento

El modelo combina dos ramas. La primera es `facebook/dinov2-base` con sus cuatro bloques superiores de transformer, la normalizacion final y una cabeza lineal afinados sobre las etiquetas, manteniendo congelados los primeros ocho bloques. Esta rama utiliza el token CLS junto con la media de los tokens de parche, promediados sobre la imagen y su version espejada. La segunda rama es una regresion logistica sobre caracteristicas congeladas: por un lado, caracteristicas [CLS, media de parches] L2-normalizadas de DINOv2-base; por otro, caracteristicas [pooled, media de parches] de `google/siglip2-so400m-patch14-384`. La puntuacion final es la media de ambas salidas.

El entrenamiento se realizo con aproximadamente 1.300 imagenes fijas de contenido para adultos etiquetadas manualmente (219 de ellas POV), mas 117 imagenes confirmadas como no POV. Las etiquetas provienen de un unico anotador y las imagenes no se distribuyen con el modelo. La evaluacion se hizo mediante validacion cruzada de 5 pliegues, de modo que cada imagen fue puntuada por un modelo que nunca la habia visto. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con la naturaleza puramente discriminativa del modelo.

## Capacidades

- Clasificacion binaria de imagenes: distingue perspectiva POV frente a no POV (terceros, selfies, tripode).
- Salida de probabilidad calibrada de forma aproximada, apta para aplicar umbrales operativos.
- Procesamiento por lotes de imagenes mediante la clase `POVClassifier`, con seleccion automatica de CUDA, MPS o CPU.
- Ensemble de dos vistas complementarias (DINOv2 afinado y regresion sobre caracteristicas de DINOv2 + SigLIP2) que aporta robustez frente a una sola rama.
- Uso de aumento por espejo en la inferencia para estabilizar la prediccion.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Curacion de datasets NSFW: ordenar y separar lotes de imagenes por angulo de camara antes de entrenar o publicar un dataset, usando el umbral 0,8-0,9 para aceptar POV automaticamente.
- Etiquetado asistido con revision humana: enviar la banda 0,3-0,8 a un anotador y reservar la decision automatica para los extremos, reduciendo coste de etiquetado sin sacrificar precision.
- Filtrado previo en pipelines de moderacion: descartar o agrupar imagenes no POV en un flujo de revision de contenido, aprovechando el recall del 84 % con umbral 0,5 para no perder casos positivos.
- Deduplicacion semantica por perspectiva: agrupar imagenes de un mismo conjunto segun angulo de camara para construir subconjuntos homogeneos de entrenamiento o evaluacion.
- Auditoria de datasets de terceros: verificar la composicion por perspectiva de un corpus adquirido, detectando desequilibrios entre POV y no POV (tasa base documentada del 15 %).
- Prototipado rapido en local: ejecutar el clasificador en una estacion de trabajo con GPU de consumo para explorar un corpus pequeno antes de escalar a un servicio gestionado.
- Integracion en herramientas de anotacion: incorporar la prediccion como sugerencia previa en una interfaz de etiquetado, con el anotador confirmando o corrigiendo.

## Benchmarks y rendimiento

Evaluacion mediante validacion cruzada de 5 pliegues sobre el conjunto de imagenes para adultos etiquetadas:

| Umbral | Precision | Recall |
|---|---|---|
| 0,5 | 75 % | 84 % |
| 0,7 | 83 % | 72 % |
| 0,8 | 90 % | 64 % |
| 0,9 | 91 % | 49 % |

Metricas globales: ROC AUC 0,97 y average precision 0,86, con una tasa base de POV del 15 %. No se han publicado comparaciones con otros clasificadores de perspectiva en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio pesa 0,1 GB, pero deben cargarse ademas los modelos base DINOv2-base (unos 86 M de parametros) y SigLIP2-so400m-patch14-384 (unos 400 M), lo que situa el consumo tipico en el rango de 2-4 GB en precision completa.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El modelo no requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo, e incluso en CPU o en Apple Silicon via MPS.
- Opciones de despliegue: transformers con PyTorch, safetensors, script `pov_classifier.py` proporcionado por el autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen de este tipo.
- Latencia y throughput: no disponibles de forma numerica; al tratarse de un ViT-base mas un SigLIP-so400m, se espera inferencia por debajo de decenas de milisegundos por imagen en GPU moderna, aunque el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de clasificadores publicos directamente comparables de perspectiva de camara POV en la informacion proporcionada. Como referencia de la familia de modelos base empleados:

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| POV classifier (Hearmeman) | 28,3 M (repo) + bases | Clasificacion binaria POV / no POV | apache-2.0 | Hugging Face |
| facebook/dinov2-base | ~86 M | Vision auto-supervisada, backbone | apache-2.0 | Hugging Face |
| google/siglip2-so400m-patch14-384 | ~400 M | Vision-lenguaje, embeddings | no disponible en la informacion | Hugging Face |
| Clasificadores de perspectiva genericos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo imagenes fijas: los fotogramas de video no fueron validados.
- Los casos mas dificiles son tomas en tercera persona cercanas a POV (encuadre cerrado o vision hacia el propio cuerpo); la mayoria de falsos positivos son de este tipo.
- La definicion de POV corresponde a un unico anotador, por lo que los casos limite reflejan su criterio subjetivo.
- Conjunto de entrenamiento pequeno (unas 1.300 imagenes): la calibracion de confianza es aproximada.
- Entrenado y evaluado solo con material para adultos; se espera un rendimiento notablemente inferior en otros dominios.
- Riesgo de sesgo por la composicion del dataset y por el criterio de una sola persona.
- La licencia apache-2.0 permite uso comercial, pero el modelo esta etiquetado como `not-for-all-audiences` y su dominio de aplicacion es contenido NSFW; conviene revisar las implicaciones legales y de politica de contenido antes de desplegarlo en produccion.
- Depende de la descarga de los modelos base desde el Hub, por lo que la reproducibilidad exige fijar sus revisiones.
- No debe usarse como unico filtro en decisiones sensibles: el autor recomienda enviar la banda 0,3-0,8 a revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hearmeman/pov-classifier
- Modelo base DINOv2: https://huggingface.co/facebook/dinov2-base
- Modelo base SigLIP2: https://huggingface.co/google/siglip2-so400m-patch14-384
