# diyashetty/arten-vlm-9b

## Resumen

Arten VLM 9B es un adaptador LoRA sobre Qwen3.5-9B publicado por el usuario diyashetty, orientado a percepcion visual en entornos de vigilancia. El modelo convierte una imagen en una carga util JSON estricta que contiene cajas de personas (formato xyxy) y 17 keypoints COCO con visibilidad, emulando el contrato de observacion de un modelo de percepcion unificado propietario de Arten. No se trata de un modelo entrenado desde cero, sino de un surrogate que replica el formato de salida de un sistema no publicado.

El adaptador se entrena con LoRA de rango 16 sobre las capas lineales del modelo de lenguaje, manteniendo congelado el codificador visual. El modelo base Qwen3.5-9B es nativamente multimodal y declara una ventana de contexto de 262 000 tokens. La propuesta practica es un pipeline de dos etapas: deteccion sobre el fotograma completo y refinamiento de pose sobre recortes de cada persona con un 20 % de padding.

La relevancia actual es doble: por un lado, demuestra que un LoRA pequeno (29,1 millones de parametros entrenables, repo de 0,2 GB) puede llevar a un VLM generalista a producir JSON valido el 100 % de las veces con Box AP de 0,802; por otro, documenta con transparencia el salto de calidad que aporta la segunda etapa en la estimacion de pose. La licencia Apache 2.0 facilita su reutilizacion, aunque la calidad de pose sigue siendo moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen3.5-9B (vision-language) |
| Parametros totales | 29 097 984 (adaptador); modelo base 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M documentado; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (adaptador para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a todas las capas lineales del modelo de lenguaje; el codificador visual permanece congelado. El entrenamiento se realizo con Adaption AutoScientist en 2 iteraciones, seleccionando el mejor checkpoint a las 4 epocas, con tasa de aprendizaje 5e-5, schedule coseno y un 5 % de warmup. El dataset consta de 1010 filas de deteccion de persona y pose sobre fotogramas completos de COCO, mas 1010 filas de keypoints sobre recortes de persona con padding; las etiquetas originales se preservaron durante la adaptacion.

La salida se define como enteros normalizados de 0 a 1000. Las cajas usan formato xyxy y los keypoints son las 17 articulaciones COCO en orden canonico con visibilidad 0/1/2. El diseno de dos prompts (fotograma completo frente a recorte de persona) permite un pipeline en cascada: la primera pasada detecta y devuelve pose gruesa, la segunda refina la pose sobre el recorte y se mapea de vuelta a coordenadas del fotograma. La segunda etapa usa los keypoints del recorte cuando el modelo de recorte los marca visibles y recurre al keypoint del fotograma completo cuando son cero.

## Capacidades

- Deteccion de personas en imagen completa con salida JSON estricta de cajas xyxy.
- Estimacion de 17 keypoints COCO con visibilidad (0/1/2) sobre fotograma completo o sobre recorte de persona.
- Generacion de JSON valido en el 100 % de los casos evaluados tras el fine-tuning (frente al 67 % del base).
- Pipeline de dos etapas con refinamiento de pose sobre recortes y remapeo a coordenadas de fotograma.
- Inferencia local y offline en maquina de 16 GB mediante GGUF Q4_K_M y llama.cpp.
- Capacidades conversacionales y de texto heredadas del modelo base Qwen3.5-9B (no evaluadas en esta ficha).
- No soporta tracking, atributos, ReID, caras, matriculas ni embeddings de escena.

## Casos de uso

- Deteccion de personas en videovigilancia: el modelo procesa fotogramas individuales y devuelve cajas xyxy con confianza implicita en el JSON, adecuado para pre-filtrado en pipelines de analitica de video.
- Estimacion de pose para analisis de comportamiento: los 17 keypoints COCO permiten calcular angulos articulares y posturas en aplicaciones de ergonomia o seguridad laboral, siempre como senal auxiliar no critica.
- Refinamiento de pose en dos etapas: en escenarios donde la pose gruesa del fotograma completo no basta, el recorte con 20 % de padding y la segunda pasada elevan PCK@0.10 del 46,2 % al 59,3 %.
- Prototipado de contratos de percepcion: sirve para validar esquemas JSON de deteccion y pose antes de integrar un detector propietario, gracias a su salida estricta y reproducible a temperatura 0.
- Despliegue en edge sin GPU dedicada: con GGUF Q4_K_M cabe en 16 GB y corre en llama.cpp sobre Apple M4, util para entornos sin acelerador o con conectividad limitada.
- Generacion de datos sinteticos etiquetados: el modelo puede anotar fotogramas de dominios propios y producir pares imagen-JSON para arrancar un dataset de pose, con revision humana posterior.
- Investigacion en adaptacion de VLMs: el adaptador y sus artefactos de evaluacion permiten reproducir el efecto del fine-tuning LoRA sobre tareas de percepcion estructurada.

## Benchmarks y rendimiento

Evaluacion sobre el holdout COCO val2017 (primeras 100 de las 1000 filas de test, 136 personas), temperatura 0, 600 tokens de salida.

| Metrica | Qwen3.5-9B base | Fine-tuned una pasada | Fine-tuned dos etapas |
|---|---:|---:|---:|
| JSON valido | 67 % | 100 % | 100 % |
| Box AP | 0,447 | 0,802 | 0,802 |
| Box AP50 | 0,535 | 0,969 | 0,969 |
| Box AP75 | 0,469 | 0,844 | 0,844 |
| Pose AP | 0,0038 | 0,0308 | 0,0963 |
| Pose AP50 | 0,0213 | 0,1043 | 0,2572 |
| Pose AP75 | 0,0002 | 0,0090 | 0,0590 |
| PCK@0,05 | 13,8 % | 29,6 % | 39,9 % |
| PCK@0,10 | 22,2 % | 46,2 % | 59,3 % |
| IoU de caja emparejada | 0,9225 | 0,9208 | 0,9208 |

Latencia medida en Apple M4 de 16 GB con Qwen3.5-9B Q4_K_M, 4 slots y 1024 tokens de imagen: aproximadamente 36 s por fotograma en una pasada y 45 s por fotograma en dos etapas. Es una medicion local sin optimizar en llama.cpp, no una cifra de despliegue.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,2 GB; el modelo base de 9B en Q4_K_M ocupa aproximadamente 5-6 GB, por lo que el conjunto cabe en 16 GB de memoria unificada o VRAM.
- GPU recomendadas: no se documentan; el autor valida en Apple M4 de 16 GB. Para produccion con throughput alto se requeriria una GPU con al menos 16-24 GB (por ejemplo, RTX 4090, A100 40 GB, H100), sin datos publicados de rendimiento en estas.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas (RTX 4080, RTX 4090, Apple Silicon de 16 GB) usando cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp con el adaptador `qwen35-9b-combined-lora.gguf`; PEFT con safetensors para integracion en frameworks que soporten LoRA sobre Qwen3.5. vLLM, TGI u Ollama no estan documentados para este adaptador.
- Latencia y throughput: 36 s por fotograma (una pasada) y 45 s por fotograma (dos etapas) en Apple M4 con llama.cpp sin optimizar. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pose / deteccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arten VLM 9B (este) | 9B base + LoRA 29M | 262k | Box AP 0,802; Pose AP 0,096; PCK@0.10 59,3 % | Apache 2.0 | Hugging Face |
| Qwen3.5-9B base | 9B | 262k | Box AP 0,447; Pose AP 0,0038; JSON valido 67 % | Apache 2.0 | Hugging Face |
| Estimadores de pose especializados (p. ej. RTMPose, ViTPose) | 10-100M tipico | no aplica | Pose AP tipicamente >0,7 en COCO | variable (MIT/Apache en varios) | Hugging Face / repos |
| Detectores de persona genericos (p. ej. YOLOv8) | 3-70M | no aplica | Box AP alto en COCO | AGPL/GPL en versiones YOLO | Hugging Face / repos |

La comparativa con estimadores de pose y detectores especializados es orientativa: Arten VLM 9B no pretende sustituirlos, y sus cifras de pose (Pose AP 0,096) quedan muy por debajo de los modelos dedicados. Su ventaja es la salida JSON unificada y el contrato de observacion, no la precision absoluta.

## Limitaciones y advertencias

- Calidad de pose moderada: PCK@0.10 del 59,3 % y Pose AP de 0,096; no debe usarse para decisiones criticas de seguridad.
- Dominio COCO con 1-3 personas completamente anotadas por fotograma; escenas concurridas quedan fuera de alcance.
- Solo imagenes estaticas: sin tracking, estado del mundo, atributos, ReID, caras, matriculas ni embeddings de escena.
- Hereda los sesgos geograficos, de pose y demograficos de COCO.
- El adaptador se entreno sobre un VLM de 9B alojado, no en el edge; el rendimiento en Q4_K_M puede diferir del evaluado.
- El modelo base declara 262k de contexto, pero la tarea de percepcion no aprovecha esa ventana y no hay evaluacion de tareas de texto largo.
- Los idiomas soportados no estan declarados en la model card.
- Aunque la licencia es Apache 2.0, las imagenes COCO no se redistribuyen y las anotaciones son CC BY 4.0; conviene verificar el cumplimiento en uso comercial.
- No se han liberado pesos del modelo propietario de Arten; este adaptador es un surrogate y no replica su comportamiento exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diyashetty/arten-vlm-9b
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset `arten-vlm-coco-person-pose`: referenciado en la model card, disponible en Hugging Face
- Artefactos de evaluacion: `artifacts/eval/refined50_metrics.json` y `ft_vs_base_test100.md` en el repositorio del modelo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
