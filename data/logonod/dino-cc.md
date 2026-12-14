# logonod/DINO-CC

## Resumen

DINO-CC es un sistema de generacion de descripciones de cambios (change captioning) en imagenes de teledeteccion, desarrollado por el autor logonod (repositorio `thirteen7/DINO-CC`). Resuelve el problema de describir en lenguaje natural que ha cambiado entre dos imagenes aereas o satelitales de la misma zona tomadas en momentos distintos (entrada bi-temporal). Combina un backbone visual DINOv3-ViT-L/16 preentrenado en datos satelitales (SAT493M) con un modelo de lenguaje y un modulo de seleccion multimodal CLIP ViT-B/32, bajo un esquema de entrenamiento en tres etapas que el autor denomina "Verify → Reward → Adapt".

El repositorio de Hugging Face no contiene un modelo completo listo para inferencia, sino un conjunto de checkpoints PyTorch compactos (sin estado del optimizador) para tres benchmarks: LEVIR-CC, WHU-CDC y Dubai-CC. El peso total del repo es de 0,2 GB y los checkpoints de verificador y adaptador pesan 2,98 M de parametros cada uno. La generacion se apoya en backbones congelados que no se redistribuyen en este repositorio.

Es relevante para investigadores en teledeteccion y vision-lenguaje porque publica pesos de verificador, generador y adaptador junto con una suite de evaluacion reproducible, ademas de resultados de test en CIDEr-D, BLEU-4 y METEOR (S_m) sobre tres conjuntos de datos publicos. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone visual DINOv3-ViT-L/16 (SAT493M) + modulo de seleccion CLIP ViT-B/32 + generador de lenguaje con verificador y adaptador (esquema SCST con reranking) |
| Parametros totales | No disponible (solo se publican tamanos parciales: verificador y adaptador de 2,98 M cada uno; backbones congelados no redistribuidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en `.pt` de PyTorch, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (las descripciones de los datasets de referencia estan en ingles) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), 9 checkpoints de pesos + 3 calibraciones de entrenamiento |

## Arquitectura y entrenamiento

DINO-CC emplea una arquitectura bi-temporal: dos imagenes de la misma region se procesan con un backbone visual DINOv3-ViT-L/16 preentrenado en imagenes satelitales (SAT493M), y las representaciones resultantes alimentan un generador de lenguaje que produce la descripcion del cambio. Un modulo de seleccion multimodal basado en CLIP ViT-B/32 interviene en el proceso de reranking de candidatos. El entrenamiento se estructura en tres etapas: Stage 1 entrena un verificador (`stage1_verifier.pt`), Stage 2 entrena el generador (`generator.pt`) con self-critical sequence training (SCST), y Stage 3 aplica una adaptacion con validacion selectiva (`stage3_adapted.pt`) que solo se conserva si mejora la metrica de validacion. La fusion de senales se controla con los hiperparametros `(α, γ)` y un factor `β = 0.15` uniforme.

La seleccion de epochs y pesos se realiza estrictamente sobre el split de validacion oficial antes de una evaluacion unica en test. En WHU-CDC, la etapa 3 no supera la validacion (ΔJ_val = -0.06) y se conserva el checkpoint de Stage 1 (`e = 0`, marcado como `adapted: false`). El autor reporta un 0,00 % de repeticion de palabras adyacentes en los tres benchmarks. Los backbones fundacionales (DINOv3, CLIP y los checkpoints visuales de RSCaMa) deben obtenerse de sus fuentes oficiales; el repositorio incluye un script `verify_archive.py` que valida las sumas SHA256 de los pesos descargados.

## Capacidades

- Generacion de descripciones en lenguaje natural de cambios entre dos imagenes de teledeteccion (change captioning bi-temporal).
- Reranking de candidatos generados mediante seleccion multimodal con CLIP.
- Verificacion de coherencia entre la descripcion generada y el par de imagenes.
- Entrenamiento con self-critical sequence training (SCST) para optimizar metricas de secuencia.
- Adaptacion con validacion selectiva por conjunto de datos.
- Soporte para tres benchmarks de referencia: LEVIR-CC, WHU-CDC y Dubai-CC.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Monitorizacion de cambios urbanos: el sistema compara pares de imagenes satelitales de la misma zona y genera una frase que describe que se ha construido o modificado, util para planificacion municipal y catastros.
- Deteccion de deforestacion y cambios de cobertura vegetal: a partir de dos imagenes multitemporales, el modelo produce descripciones textuales que pueden indexarse y filtrarse en sistemas de alerta temprana.
- Evaluacion de danos tras catastrofes: comparar imagenes antes y despues de un evento (inundacion, incendio) para generar informes textuales automaticos que prioricen la revision humana.
- Analisis de expansion agricola: describir cambios en parcelas y usos del suelo entre campanas, integrable en cuadros de mando de organismos agrarios.
- Generacion de metadatos para archivos de imagenes satelitales: enriquecer catalogos con descripciones textuales del cambio para busqueda semantica y recuperacion.
- Investigacion y replicacion en change captioning: los checkpoints y la suite de evaluacion permiten reproducir los resultados publicados y servir de linea base para nuevos metodos.
- Control de calidad de series temporales: detectar pares de imagenes con cambios anomalos mediante las descripciones generadas y el verificador entrenado.

## Benchmarks y rendimiento

Resultados de test reportados por el autor en la model card:

| Dataset | Test CIDEr-D | BLEU-4 | S_m (METEOR) | (α, γ) |
|---|---|---|---|---|
| LEVIR-CC (1.929 muestras) | 148,29 | 67,47 | 83,80 | (5,0; 0,10) |
| WHU-CDC (744 muestras) | 163,29 | 77,85 | 93,67 | (3,0; 0,00) |
| Dubai-CC (150 muestras) | 124,69 | 45,63 | 67,41 | (3,0; 0,00) |

No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los checkpoints publicados son ligeros (2,98 M de parametros el verificador y el adaptador), pero la inferencia requiere cargar los backbones congelados DINOv3-ViT-L/16 y CLIP ViT-B/32, que dominan el consumo de memoria.
- GPU recomendadas: no disponible. Por el tamano de los backbones (ViT-L/16), se requiere una GPU con memoria suficiente para cargar dos codificadores visuales; no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: el repositorio oficial proporciona una CLI y una suite de evaluacion en PyTorch (`verify_archive.py`, `requirements.txt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia de categoria, el modelo se situa en la linea de trabajos de change captioning en teledeteccion evaluados sobre LEVIR-CC, WHU-CDC y Dubai-CC (por ejemplo, RSCaMa, cuyos checkpoints visuales se citan como dependencia), pero no se dispone de sus metricas en esta ficha para establecer una comparacion numerica fiable.

## Limitaciones y advertencias

- El repositorio no incluye un modelo completo: faltan los backbones DINOv3, CLIP y RSCaMa, que deben descargarse por separado de sus fuentes oficiales.
- Los pesos estan en formato `.pt` de PyTorch y no hay versiones cuantizadas ni GGUF, lo que limita el despliegue en entornos ligeros.
- El modelo esta especializado exclusivamente en change captioning de imagenes de teledeteccion; no es un modelo de proposito general.
- No se documentan sesgos conocidos, pero los datasets de entrenamiento (LEVIR-CC, WHU-CDC, Dubai-CC) condicionan el dominio y el idioma de las descripciones generadas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de descripcion de imagenes el modelo puede generar cambios inexistentes.
- El numero de descargas y likes es cero y el repositorio se creo en diciembre de 2026, por lo que no hay evidencia de uso comunitario ni validacion independiente.
- La licencia MIT permite uso comercial, pero las licencias de los backbones fundacionales deben verificarse por separado.
- No se especifican limitaciones de longitud de contexto ni de idioma.

## Enlaces

- Hugging Face: https://huggingface.co/logonod/DINO-CC
- Codigo y suite de evaluacion: https://github.com/thirteen7/DINO-CC
- Pagina del proyecto: https://thirteen7.github.io/DINO-CC/
