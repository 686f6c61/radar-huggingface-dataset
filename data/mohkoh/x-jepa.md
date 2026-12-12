# mohkoh/x-jepa

## Resumen

X-JEPA es una familia de checkpoints preentrenados de vision-lenguaje publicados por Mohammad Kohankhaki y colaboradores (RWTH Aachen y centros asociados), que acompaña al articulo "Latent Prediction Needs Alignment: A Controlled Study of Joint-Embedding Predictive Vision-Language Learning", aceptado en AACL-IJCNLP 2026. El modelo aborda el aprendizaje predictivo en espacio latente (JEPA) aplicado a pares imagen-texto, y estudia de forma controlada como la alineacion entre las representaciones predichas y las representaciones objetivo condiciona la calidad de los embeddings resultantes.

La propuesta parte de una arquitectura de doble torre con un predictor latente sobre la rama visual, evaluada en tareas de retrieval zero-shot y de composicionalidad. El checkpoint principal, X-JEPA [P,A] con lambda=0.10, ronda los 398,9 M de parametros y se distribuye en safetensors. Los autores demuestran que la prediccion latente por si sola colapsa el espacio de representaciones (retrieval practicamente nulo), y que solo al anadir un termino de alineacion se superan los baselines CLIP y SigLIP de 196,5 M de parametros en la mayoria de las metricas reportadas.

Es relevante ahora porque ofrece una receta reproducible y un conjunto de ablaciones sobre el peso lambda, con codigo publico, para quien investigue alternativas a los objetivos contrastivos clasicos en vision-lenguaje. No es un modelo generativo ni un asistente conversacional: es un encoder dual para retrieval y evaluacion de representaciones multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de doble torre (vision-lenguaje) con predictor latente estilo JEPA y termino de alineacion |
| Parametros totales | 398,9 M (X-JEPA [P] y [P,A]); 400,1 M (X-JEPA [TC]); 196,5 M (baselines CLIP y SigLIP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-NC 4.0 (uso no comercial con atribucion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

X-JEPA se construye sobre un esquema de doble torre para imagen y texto, en el que la rama visual incorpora un predictor que opera en el espacio latente: en lugar de predecir pixeles o tokens, predice embeddings objetivo. El estudio compara tres variantes de objetivo: prediccion pura ([P]), prediccion con contraste sobre el objetivo ([TC]) y prediccion mas un termino de alineacion ([P,A]) con un coeficiente lambda que se barre en 0,03, 0,10, 0,30 y 1,00. Los checkpoints CLIP y SigLIP de 196,5 M se incluyen como baselines entrenados en el mismo marco experimental, lo que permite una comparacion controlada.

El hallazgo central es que la prediccion latente sin alineacion produce colapso de representaciones: X-JEPA [P] obtiene 0,10 % en retrieval zero-shot de COCO, frente a 67,89 % de CLIP. La variante [TC] recupera parte del rendimiento (44,60 % en COCO) pero queda por debajo de los baselines. Solo la combinacion [P,A] con lambda bajo (0,10-0,30) supera a CLIP y SigLIP en todas las metricas principales. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no procede en un encoder de retrieval).

## Capacidades

- Generacion de embeddings conjuntos imagen-texto para retrieval zero-shot en ambas direcciones (imagen a texto y texto a imagen).
- Evaluacion de composicionalidad semantica: el modelo se evalua en SugarCrepe++ y SVO-Probes, que miden sensibilidad a orden de sujeto, verbo y objeto.
- Razonamiento visual basico mediante probing lineal sobre las representaciones (NLVR2 en modalidad token y global).
- Deteccion de relaciones espaciales y atributos a traves de VSR (Visual Spatial Reasoning), reportado como AUROC.
- Capacidades multilingues: no disponibles; el modelo se entrena y evalua solo en ingles.
- Tool calling / function calling: no disponible; el modelo no es generativo ni soporta interfaz de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision generativa o audio: no disponible.

## Casos de uso

- Busqueda multimodal en catalogos: indexar un corpus de imagenes de producto con los embeddings visuales y recuperar por consulta textual en ingles; el modelo supera a CLIP y SigLIP en COCO ZS MR (69,39 % frente a 67,89 % y 67,67 %), lo que se traduce en mejor recall en la primera posicion.
- Moderacion y deduplicacion de contenido visual: calcular similitud entre pares imagen-texto para detectar descripciones incoherentes o imagenes duplicadas con metadatos distintos, aprovechando la robustez en SugarCrepe++ (73,30 %).
- Investigacion en representaciones: usar los checkpoints como ablacion controlada para estudiar el efecto del coeficiente lambda y del termino de alineacion en el colapso de representaciones; el repositorio permite lanzar la suite completa con `scripts/quantitative_eval.py`.
- Evaluacion de sesgos en retrieval: emplear SVO-Probes (85,13 %) para medir si el encoder distingue correctamente quien realiza la accion sobre quien, util en auditorias de sistemas de busqueda.
- Filtrado de datasets multimodales: puntuar pares imagen-caption por similitud para descartar pares mal alineados antes de entrenar modelos generativos, con un coste de inferencia bajo (398,9 M de parametros).
- Prototipado de asistentes de accesibilidad: dado un texto en ingles, recuperar imagenes relevantes para describir escenas; la ventana de contexto no aplica porque el modelo no es autoregresivo.
- Baseline academico en articulos de vision-lenguaje: comparar nuevos objetivos de entrenamiento contra esta familia en las mismas seis metricas reportadas, con pesos publicos y licencia de investigacion.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del articulo. Todos los valores en porcentaje; VSR es AUROC.

| Modelo | COCO ZS MR | Flickr30k ZS MR | SugarCrepe++ | SVO-Probes | VSR | NLVR2 token | NLVR2 global |
|---|---:|---:|---:|---:|---:|---:|---:|
| CLIP (196,5 M) | 67,89 | 79,87 | 71,68 | 84,43 | 63,75 | 54,93 | 57,05 |
| SigLIP (196,5 M) | 67,67 | 80,32 | 69,79 | 84,30 | 62,77 | 55,00 | 57,43 |
| X-JEPA [P] (398,9 M) | 0,10 | 0,21 | 37,06 | 50,36 | 48,52 | 53,05 | 52,22 |
| X-JEPA [TC] (400,1 M) | 44,60 | 48,30 | 44,17 | 80,73 | 57,26 | 56,42 | 51,08 |
| X-JEPA [P,A] lambda=0,10 (principal) | 69,39 | 81,53 | 73,30 | 85,13 | 63,91 | 60,11 | 58,38 |
| X-JEPA [P,A] lambda=0,30 | 69,47 | 81,66 | 72,59 | 85,19 | 64,58 | 59,67 | 58,32 |
| X-JEPA [P,A] lambda=1,00 | 69,05 | 81,35 | 72,21 | 84,75 | 63,86 | 57,84 | 57,64 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,6 GB en precision de entrenamiento (fp32/fp16 segun configuracion) para el checkpoint de 398,9 M; los baselines de 196,5 M ocupan aproximadamente 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en lote pequeno; para evaluacion a escala de COCO o Flickr30k se recomienda A100, H100 o RTX 4090 por throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 y superiores; tambien en GPUs integradas con suficiente memoria compartida para lotes de una imagen.
- Opciones de despliegue: el repositorio oficial usa PyTorch e Hydra (`src/eval.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un encoder de doble torre.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COCO ZS MR | Flickr30k ZS MR | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| X-JEPA [P,A] lambda=0,10 | 398,9 M | no disponible | 69,39 | 81,53 | CC BY-NC 4.0 | Hugging Face y GitHub |
| CLIP (baseline del paper) | 196,5 M | no disponible | 67,89 | 79,87 | no disponible en la ficha | checkpoint incluido en el repo |
| SigLIP (baseline del paper) | 196,5 M | no disponible | 67,67 | 80,32 | no disponible en la ficha | checkpoint incluido en el repo |
| X-JEPA [TC] | 400,1 M | no disponible | 44,60 | 48,30 | CC BY-NC 4.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin acuerdo adicional con los autores; partes del codigo derivan de I-JEPA, con la misma licencia.
- Solo ingles: no hay soporte multilingue ni evaluacion en otros idiomas.
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales; su uso esta limitado a embeddings y retrieval.
- Riesgo de colapso si se usa la variante [P] sin termino de alineacion: el retrieval zero-shot cae a 0,10 % en COCO, por lo que solo deben desplegarse los checkpoints [P,A].
- Sensibilidad al hiperparametro lambda: el rendimiento varia entre las configuraciones (69,05-69,47 % en COCO); conviene validar en el dominio objetivo antes de produccion.
- Sesgos: no se documentan analisis de sesgo demografico, geografico o cultural en la informacion disponible; al entrenar sobre datasets tipo COCO y Flickr30k, es probable que herede sus sesgos de representacion.
- Alucinacion: no aplica en sentido generativo, pero el modelo puede asignar alta similitud a pares imagen-texto incorrectos, especialmente en escenas complejas con multiples objetos.
- Sin pipeline declarado en Hugging Face ni integracion con frameworks de serving estandar; requiere cargar los pesos con el codigo del repositorio y los ficheros de configuracion YAML.
- Fecha de publicacion futura (2026) y cero descargas en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/mohkoh/x-jepa
- Repositorio de codigo: https://github.com/mohkoh19/x-jepa
- Articulo: "Latent Prediction Needs Alignment: A Controlled Study of Joint-Embedding Predictive Vision-Language Learning", AACL-IJCNLP 2026 (to appear); sin DOI ni enlace directo en la informacion disponible.
- Descarga directa del checkpoint principal: https://huggingface.co/mohkoh/x-jepa/resolve/main/xjepa_pa_lam01.safetensors
- I-JEPA (codigo base del entrenamiento): no disponible en la informacion proporcionada.
