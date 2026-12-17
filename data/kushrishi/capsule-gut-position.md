# Kushrishi/capsule-gut-position

## Resumen

Capsule gut position es un modelo de clasificación de imágenes médicas desarrollado por Kushrishi que identifica la posición anatómica de una imagen de cápsula endoscópica. Clasifica cada fotograma en tres regiones del tracto digestivo: tracto superior (de la boca al estómago), intestino delgado y colon. Combinado con una regla de ordenación implementada en el proyecto Capsule Review, el modelo sugiere dónde la cápsula abandona el estómago y dónde entra en el colon.

El modelo se basa en ConvNeXt-Tiny (preentrenado en ImageNet-22k y ajustado en ImageNet-1k por timm) y fue afinado sobre las exploraciones 1 a 60 del conjunto de datos Galar v2. Con 3.000 pasos de entrenamiento sobre lotes de 66 imágenes, AdamW y tasa de aprendizaje 1e-4, el resultado es un clasificador ligero (repo de 0,1 GB) orientado a investigación.

Su relevancia radica en que ofrece una alternativa ligera y reproducible para la localización automática de posiciones en cápsula endoscópica, con resultados publicados y protocolos de evaluación abiertos, aunque explícitamente marcado como no apto para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN con bloques ConvNeXt, base timm/convnext_tiny.fb_in22k_ft_in1k) |
| Parametros totales | No disponible (ConvNeXt-Tiny tiene del orden de 28 M de parámetros en su configuración estándar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imagen; sin procesamiento de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch checkpoint (final60.pt) |

## Arquitectura y entrenamiento

El modelo es un ConvNeXt-Tiny adaptado a clasificación de imágenes de cápsula endoscópica. Se parte del checkpoint `timm/convnext_tiny.fb_in22k_ft_in1k` (preentrenado en ImageNet-22k y afinado en ImageNet-1k) y se sustituye la capa de salida por una nueva cabeza de tres clases (tracto superior, intestino delgado, colon).

El ajuste fino se realizó sobre las exploraciones 1 a 60 del conjunto de datos Galar v2 (Le Floch et al., CC BY 4.0), durante 3.000 pasos con lotes de 66 imágenes, optimizador AdamW, tasa de aprendizaje 1e-4 y semilla 17. No se emplearon imágenes de pacientes en el repositorio. La innovación principal no está en la arquitectura, sino en el protocolo de evaluación y en la regla de ordenación que, a partir de las puntuaciones por fotograma, infiere los puntos de cruce entre regiones anatómicas.

## Capacidades

- Clasificación de imágenes de cápsula endoscópica en tres regiones: tracto superior, intestino delgado y colon.
- Puntuación por fotograma que, combinada con una regla de ordenación, permite estimar los puntos de transición estómago-intestino y intestino-colon.
- Generación de avisos de incertidumbre cuando el modelo no está seguro de la posición de un cruce.
- Procesamiento de imágenes individuales o secuencias de vídeo de cápsula endoscópica (mediante el proyecto Capsule Review).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un clasificador de imagen puro.

## Casos de uso

- Revisión asistida de estudios de cápsula endoscópica: el modelo puntúa cada fotograma y, con la regla de ordenación de Capsule Review, propone dónde se produce el cruce estómago-intestino y intestino-colon, acelerando la revisión manual por parte del especialista.
- Investigación en localización anatómica automática: sirve como línea base reproducible (con protocolo de evaluación publicado) para comparar nuevos métodos de clasificación de posición en cápsula endoscópica.
- Detección de estudios problemáticos: el mecanismo de aviso de incertidumbre permite marcar automáticamente exploraciones donde la localización es dudosa para revisión prioritaria.
- Análisis retrospectivo de cohortes: al ser un modelo ligero (0,1 GB) y con licencia CC BY 4.0, puede desplegarse en pipelines de investigación para procesar grandes volúmenes de estudios de forma económica.
- Docencia y formación: permite ilustrar de forma automática la segmentación anatómica de un vídeo de cápsula para formación de residentes.
- Integración en herramientas de etiquetado: como clasificador por fotograma, puede usarse para preanotar estudios antes de la revisión humana en proyectos de anotación de datos.

## Benchmarks y rendimiento

| Test | Colocación correcta | Mejor conjetura fija | Mal clasificados graves |
|---|---:|---:|---:|
| 100 exploraciones, dos hospitales de Rhode Island (EE. UU.) | 97,7 % (IC 95 %: 96,5-98,7) | 84,4 % | 10 con un cruce desviado más del 5 % de la grabación |
| 321 exploraciones adicionales, mismos dos hospitales de EE. UU. | 97,3 % (96,3-98,2) | No medido | 35 con un cruce desviado más del 5 % de la grabación |
| 20 exploraciones, Galar 61-80 (Alemania) | 92,9 % (85,0-99,1) | 72,7 % | 3 alcanzaron solo 41 %, 61 % y 69 % |

Comparación con trabajos publicados:

- En las mismas exploraciones de test (Galar 61-80): por delante de la línea base ResNet-50 de los autores del conjunto de datos. F1 de 0,96 frente a 0,93 en intestino delgado y 0,90 frente a 0,75 en colon. Los setups difieren: ellos separan cinco secciones y este modelo usa cada quinta imagen y una regla de ordenación.
- En la misma colección con exploraciones de test distintas (Rhode Island): ligeramente por detrás de la mejor cifra publicada encontrada. Precisión global del 97,9 % en las primeras 100 exploraciones, frente al 98,04 % de una red con decodificación ordenada y el 97,1 % de los autores de la colección. Ambos se entrenaron sobre esa colección y este modelo no, por lo que no es una comparación estricta.

Mecanismo de aviso: probado una vez sobre las 321 exploraciones, el aviso detectó 27 de los 35 errores graves (77 %, IC 95 %: 61-88) y marcó el 26 % de los restantes. De las exploraciones sin aviso, el 3,6 % seguían siendo gravemente erróneas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de 1-2 GB para un ConvNeXt-Tiny en precisión completa; menos de 1 GB en cuantización o con lotes pequeños.
- GPU recomendadas: cualquier GPU moderna; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4090 o incluso en CPU para procesamiento por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer actual y en CPU.
- Opciones de despliegue: PyTorch (checkpoint final60.pt), timm; el proyecto Capsule Review incluye un script `scripts/gut_position.py` para sugerencias. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento (Galar 61-80) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Capsule gut position (este modelo) | ConvNeXt-Tiny | No disponible (orden de 28 M) | No aplica | 92,9 % colocación correcta; F1 0,96 intestino delgado, 0,90 colon | CC BY 4.0 | Hugging Face (Kushrishi) |
| ResNet-50 de los autores de Galar v2 | ResNet-50 | No disponible | No aplica | F1 0,93 intestino delgado, 0,75 colon (separación en 5 secciones) | CC BY 4.0 (datos) | Paper y datos publicados |
| Red con decodificación ordenada (arXiv:2310.07895) | No disponible | No disponible | No aplica | 98,04 % precisión global (Rhode Island, entrenada en esa colección) | No disponible | Paper |
| Autores de la colección (Rhode Island) | No disponible | No disponible | No aplica | 97,1 % precisión global | No disponible | Paper |

## Limitaciones y advertencias

- Modelo de investigación: no es un dispositivo médico, no ha sido validado clínicamente y no debe usarse en práctica clínica. Puede equivocarse gravemente y su aviso de incertidumbre no detecta todos los casos.
- Entrenado con imágenes de dos centros de Sajonia (Alemania) y probado en un solo modelo de cápsula (PillCam SB3); imágenes de otros modelos de cápsula pueden puntuarse mal.
- Las exploraciones no están verificadas como pacientes distintos.
- En validación cruzada sobre las exploraciones 1-60, 15 de 60 tenían un cruce desviado más del 5 % de la grabación respecto a su etiqueta; algunas etiquetas podrían estar mal colocadas y no han sido revisadas por un clínico.
- Parte de los datos de desarrollo provienen de los mismos dos hospitales que los de test, por lo que el funcionamiento del aviso en otros entornos no está demostrado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de clasificación errónea de fotogramas y de cruces mal localizados.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el aviso de "solo investigación, no para uso clínico" debe respetarse.
- Un ResNet-18 más pequeño obtuvo resultados casi tan buenos, lo que sugiere que la arquitectura no es el factor determinante.

## Enlaces

- Hugging Face: https://huggingface.co/Kushrishi/capsule-gut-position
- Repositorio Capsule Review: https://github.com/Kushrishi/capsule-review-public
- Resultados Rhode Island: https://github.com/Kushrishi/capsule-review-public/blob/main/research/docs/RHODE_ISLAND_POSITION_RESULTS.md
- Resultados del aviso (321 exploraciones): https://github.com/Kushrishi/capsule-review-public/blob/main/research/docs/GUT_POSITION_WARNING_2_RESULTS.md
- Resultados Galar 61-80: https://github.com/Kushrishi/capsule-review-public/blob/main/research/docs/GUT_POSITION_RESULTS.md
- Comparación completa: https://github.com/Kushrishi/capsule-review-public/blob/main/docs/RESULTS.md
- Paper Galar v2 (Le Floch et al.): https://doi.org/10.1038/s41597-025-05112-7
- Datos Galar v2: https://doi.org/10.25452/figshare.plus.25304616.v2
- Paper con decodificación ordenada: https://arxiv.org/abs/2310.07895
- Paper de la colección Rhode Island: https://doi.org/10.1038/s41597-022-01726-3
- Modelo base ConvNeXt-Tiny: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
