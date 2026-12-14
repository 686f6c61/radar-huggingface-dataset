# fastforks/grounding-dino

## Resumen

Grounding DINO es un modelo de detección de objetos de vocabulario abierto (open-set) desarrollado por IDEA Research en 2023. Combina un backbone de imagen Swin con un codificador de texto BERT dentro de un transformer deformable estilo DINO, lo que permite localizar objetos a partir de descripciones en lenguaje natural en lugar de depender de un conjunto cerrado de clases predefinidas. Cada una de las 900 queries del decoder puntúa todos los tokens de la caption de entrada, de modo que una clase se detecta calculando la puntuación media de los tokens de su nombre.

El repositorio `fastforks/grounding-dino` no contiene pesos propios: es una model card de distribución que agrupa varias variantes (Grounding DINO original, MM-Grounding-DINO de OpenMMLab y LLMDet de SYSU) y descarga los pesos de los repositorios de los autores originales, verificándolos contra hashes SHA-256. Está pensado para el ecosistema de la librería `fastforks`, con backends `portable` y `kernels`, y se marca explícitamente como tier experimental.

El modelo es relevante para tareas de detección guiada por texto, anotación automática de datasets y pipelines de visión por computador donde las categorías no se conocen de antemano. Las variantes disponibles cubren tres tamaños de backbone Swin (Tiny, Base y Large) bajo licencia Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector open-set: backbone de imagen Swin + codificador de texto BERT + transformer deformable estilo DINO con 900 queries |
| Parametros totales | no disponible (depende de la variante: Swin-T, Swin-B o Swin-L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de una imagen RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codificador de texto es BERT uncased, orientado a inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos de los autores, no alojados en este repo) |

## Arquitectura y entrenamiento

La red fusiona un backbone de imagen Swin con un codificador de texto BERT en un transformer deformable de tipo DINO. Las 900 queries del decoder se puntúan contra cada token de la caption de texto, lo que permite el planteamiento open-vocabulary: el usuario pasa `text=[...]` en tiempo de llamada (por defecto, las 80 clases de COCO) y las etiquetas se unen en una única caption; la puntuación de una clase es la media de las puntuaciones de sus tokens. Las imágenes se redimensionan a 800 px en el lado corto (máximo 1333 en el lado largo).

Las variantes incluidas difieren en entrenamiento: Grounding DINO original (Liu et al. 2023); MM-Grounding-DINO (Zhao et al. 2024, OpenMMLab), que añade una cabeza de clase contrastiva escalada y sesgada con cabezas de decoder no compartidas y reentrena sobre Objects365, GoldG y V3Det (la variante `large` también sobre GRIT); y LLMDet (Fu et al. 2025, SYSU), que parte de la red MM-Grounding-DINO y la afina usando captions de región e imagen generadas por un modelo de lenguaje como supervisión adicional. Los checkpoints contienen únicamente el detector. Los detalles de número de tokens de entrenamiento y composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Detección de objetos open-vocabulary guiada por texto: localiza objetos descritos mediante nombres o frases en lenguaje natural.
- Salidas de cajas delimitadoras (`boxes`), puntuaciones (`scores`) y etiquetas (`labels`).
- Capacidad de instancia-segmentation según los tags del repositorio (máscaras de instancia en la salida).
- Selección de clases en tiempo de inferencia mediante el argumento `text=[...]`.
- Backend `portable` (lado imagen con las características de texto de la caption COCO como constantes) y backend `kernels` (kernels publicados en `fastforks/kernels`).
- No dispone de tool calling, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de detección.
- Capacidades multilingües: no disponibles; el codificador de texto es BERT uncased orientado a inglés.

## Casos de uso

- Anotación automática de datasets: pre-etiquetar imágenes con categorías definidas por el usuario pasando `text=[...]`, reduciendo el trabajo manual en pipelines de etiquetado.
- Detección de clases personalizadas en producción: al ser open-vocabulary, permite detectar categorías que no formaban parte de un conjunto cerrado sin reentrenar, simplemente cambiando la caption de texto.
- Búsqueda visual por descripción: localizar objetos en un catálogo de imágenes a partir de consultas textuales, útil en comercio electrónico o archivos multimedia.
- Preprocesado en sistemas de robótica o conducción asistida: detección guiada por instrucciones textuales para localizar objetos concretos en la escena antes de etapas posteriores de planificación.
- Moderación y análisis de contenido visual: identificar elementos específicos definidos dinámicamente mediante texto sobre imágenes subidas por usuarios.
- Segmentación de instancias en pipelines de visión: combinada con la salida de máscaras, para tareas de recorte y separación de objetos en flujos de edición de imagen.
- Integración en herramientas de accesibilidad: descripción y localización de objetos solicitados por el usuario mediante lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende de la variante (Swin-T, Swin-B o Swin-L) y del backend.
- GPU recomendadas: no disponible. El repositorio incluye el tag `cuda`, lo que indica soporte de aceleración por GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels`; el código original se basa en `transformers` (commit `c4c4605f9618`), por lo que puede desplegarse también mediante esa librería.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/grounding-dino (este repo) | Swin + BERT + DINO deformable, open-set | Imagen RGB, 800 px lado corto | Apache-2.0 | Pesos en repos de los autores; card en HF |
| IDEA-Research/grounding-dino-base | Swin-B + BERT + DINO deformable | Imagen RGB | Apache-2.0 | Pesos en HF |
| openmmlab-community/mm_grounding_dino_large_all | Swin-L + BERT + DINO deformable, cabeza contrastiva | Imagen RGB | Apache-2.0 | Pesos en HF |
| iSEE-Laboratory/llmdet_large | MM-Grounding-DINO afinado con supervisión de LLM | Imagen RGB | Apache-2.0 | Pesos en HF |

Los datos de rendimiento comparativo (mAP y métricas de detección) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de los repositorios de los autores originales y de la verificación de hashes SHA-256.
- Marcado como tier experimental por el propio autor de la card; no se recomienda como componente crítico sin validación previa.
- El codificador de texto es BERT uncased orientado a inglés, por lo que el rendimiento con captions en otros idiomas no está garantizado.
- El rendimiento en clases poco representadas o descritas con términos ambiguos puede degradarse; las puntuaciones dependen de la formulación exacta del texto de la clase.
- Riesgo de falsos positivos y de alucinación de cajas en escenas con objetos similares o texto ambiguo.
- No se dispone de información sobre sesgos del dataset de entrenamiento (Objects365, GoldG, V3Det, GRIT) ni sobre su composición demográfica.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar la licencia de los pesos de cada variante en su repositorio de origen antes de desplegar en producción.
- Las imágenes se redimensionan a 800 px en el lado corto (máximo 1333), lo que limita la detección de objetos muy pequeños.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/grounding-dino
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Pesos Grounding DINO base: https://huggingface.co/IDEA-Research/grounding-dino-base
- Pesos Grounding DINO tiny: https://huggingface.co/IDEA-Research/grounding-dino-tiny
- Pesos LLMDet base: https://huggingface.co/iSEE-Laboratory/llmdet_base
- Pesos LLMDet large: https://huggingface.co/iSEE-Laboratory/llmdet_large
- Pesos LLMDet tiny: https://huggingface.co/iSEE-Laboratory/llmdet_tiny
- Pesos MM-Grounding-DINO base: https://huggingface.co/openmmlab-community/mm_grounding_dino_base_o365v1_goldg_v3det
- Pesos MM-Grounding-DINO large: https://huggingface.co/openmmlab-community/mm_grounding_dino_large_all
- Pesos MM-Grounding-DINO tiny: https://huggingface.co/openmmlab-community/mm_grounding_dino_tiny_o365v1_goldg_v3det
- Código original (transformers): https://github.com/huggingface/transformers
- Paper Grounding DINO (arXiv:2303.05499): https://arxiv.org/abs/2303.05499
