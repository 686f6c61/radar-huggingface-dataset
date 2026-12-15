# egolearn/babycl-resnext50-krishnacam-supcon-seed2002

## Resumen

BabyCL sobre KrishnaCam es un modelo de extraccion de caracteristicas visuales basado en ResNeXt-50, desarrollado por la organizacion EgoLearn. Aprende representaciones de imagen mediante discriminacion de instancias con NT-Xent y aprendizaje contrastivo supervisado (SupCon) sobre segmentos globales, dentro de un marco de aprendizaje autosupervisado orientado a experiencia visual egocentrica. El checkpoint corresponde a una ejecucion con semilla 2002 sobre el conjunto de datos KrishnaCam, entrenada siguiendo un orden de flujo concreto con replay.

El modelo no es un generador de texto ni un modelo multimodal: es un extractor de caracteristicas que produce embeddings de imagen y proyecciones de segmento de 128 dimensiones. Su relevancia es de investigacion: permite reproducir y comparar representaciones aprendidas de flujo visual continuo, un escenario poco cubierto por los modelos contrastivos habituales entrenados sobre imagenes estaticas. El repositorio ocupa 0,1 GB y contiene los pesos en safetensors junto con metadatos de construccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNeXt-50 (red convolucional) con cabeza de proyeccion separada para SupCon |
| Parametros totales | 31.965.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (sin codificador de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (acompanado de model.json y checksums.sha256) |

## Arquitectura y entrenamiento

La columna vertebral es una ResNeXt-50, una CNN con convoluciones agrupadas, sobre la que se anade una cabeza de proyeccion de segmento que genera embeddings de 128 dimensiones. El entrenamiento combina dos objetivos: discriminacion de instancias con NT-Xent y aprendizaje contrastivo supervisado (SupCon) usando identificadores globales de segmento, con temperatura 0,2. Cada perdida activa tiene un peso de 0,5.

El entrenamiento se realizo sobre KrishnaCam con semilla 2002, siguiendo el orden de flujo seleccionado, con replay y ocho actualizaciones remuestreadas por cada segmento admitido. La ejecucion completa el flujo seleccionado y el checkpoint guardado corresponde al paso de optimizador 15.080. El export contiene unicamente pesos y metadatos de construccion; los fotogramas de entrenamiento, transcripciones, vocabulario, estado del optimizador y buffers de replay quedan excluidos. La validacion del export se limita a comprobar que todos los tensores coinciden con el checkpoint fuente, contienen valores finitos y cargan con la arquitectura registrada.

## Capacidades

- Extraccion de caracteristicas de imagen: produce features de imagen a partir de entradas visuales.
- Proyeccion de segmento: genera embeddings de 128 dimensiones para segmentos globales.
- Aprendizaje contrastivo: representaciones entrenadas con NT-Xent y SupCon.
- Procesamiento de flujo visual: disenado para datos de video egocentrico en streaming.
- Sin codificador de texto: no procesa ni genera lenguaje.
- Sin prediccion de clases semanticas: la cabeza de proyeccion no clasifica objetos.
- Sin tool calling, agentes ni razonamiento multi-paso: no aplica a este tipo de modelo.

## Casos de uso

- Investigacion en representaciones egocentricas: usar los embeddings de imagen para estudiar que informacion visual captura un modelo entrenado con flujo continuo frente a uno entrenado con imagenes estaticas, comparando con lineas base contrastivas.
- Recuperacion de segmentos de video: indexar segmentos de video egocentrico mediante las proyecciones de 128 dimensiones y recuperar fragmentos visualmente similares por similitud coseno.
- Preentrenamiento para tareas descendentes: congelar el backbone ResNeXt-50 y entrenar clasificadores ligeros sobre las features para tareas de reconocimiento en datos egocentricos con pocas etiquetas.
- Analisis de deriva de representaciones: comparar checkpoints de distintas semillas (como la 2002) para medir la estabilidad de las representaciones aprendidas bajo orden de flujo y replay.
- Validacion de pipelines de aprendizaje autosupervisado: reproducir el flujo de entrenamiento con SupCon y NT-Xent para verificar que la configuracion de temperatura, pesos de perdida y actualizaciones por segmento produce representaciones utiles.
- Extraccion de features en CPU: cargar el modelo en CPU con EgoLearn y generar features para conjuntos pequenos de imagenes sin requerir GPU, gracias al tamano reducido del checkpoint (0,1 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones de benchmark no se incluyen en esta version y que la evaluacion se limita a la validacion del export.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 31,97 millones de parametros, los pesos en precision completa ocupan aproximadamente 128 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo esta pensado para cargarse en CPU segun la model card.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM; tambien en CPU.
- Opciones de despliegue: carga mediante la libreria `egolearn` (extra `train`) con `load_model(directory, device="cpu")`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un extractor de features convolucional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BabyCL ResNeXt-50 KrishnaCam (este) | 31,97 M | no aplica | sin benchmarks publicados | no disponible | publico en Hugging Face |
| Otros modelos contrastivos visuales de la coleccion EgoLearn | no disponible | no aplica | no disponible | no disponible | publico en Hugging Face |
| ResNeXt-50 preentrenado en ImageNet | ~25 M | no aplica | no disponible en esta ficha | no disponible | ampliamente disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena sobre un unico conjunto de datos egocentrico (KrishnaCam), lo que puede limitar su generalizacion a otros dominios visuales.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las representaciones no deben interpretarse como predicciones semanticas; la cabeza de proyeccion no clasifica objetos.
- Limitaciones de contexto o idioma: el modelo no tiene codificador de texto ni soporte linguistico; no procesa lenguaje.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de usarlo en produccion.
- Caveats para produccion: la model card indica que el modelo esta orientado a investigacion; la evaluacion se limita a validacion del export y no hay benchmarks publicados. Se recomienda registrar el commit del repositorio al citar resultados. El checkpoint corresponde al paso de optimizador 15.080 y a una unica semilla (2002), sin evidencia de robustez entre semillas.

## Enlaces

- Hugging Face: https://huggingface.co/egolearn/babycl-resnext50-krishnacam-supcon-seed2002
- Organizacion EgoLearn: https://huggingface.co/egolearn
