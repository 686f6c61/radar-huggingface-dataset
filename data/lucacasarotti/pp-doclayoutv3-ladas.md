# lucacasarotti/pp-doclayoutv3-ladas

## Resumen

PP-DocLayoutV3 fine-tuned on LADaS 2.0 es un modelo de deteccion de layout de documentos desarrollado por el usuario de Hugging Face lucacasarotti. Parte del modelo base PP-DocLayoutV3 de PaddlePaddle y se ha reentrenado sobre el conjunto de datos LADaS (Layout Analysis Dataset with SegmOnto) para mejorar la deteccion de encabezados, titulos de pagina, numeros de pagina y entradas de indice en libros impresos, manteniendo una region independiente por cada nota al pie. Es el modelo de layout de FluxOCR, una suite GPL-3.0 que convierte libros escaneados (principalmente de humanidades e historia juridica, siglos XVII a XXI) en HTML accesible, EPUB, PDF etiquetado y DAISY.

El modelo conserva la misma arquitectura, las mismas 25 clases y el mismo procesador que el modelo base, por lo que se carga y ejecuta exactamente igual en `transformers`. Con 33.288.957 parametros y un repositorio de 0,1 GB, es un modelo compacto de deteccion de objetos orientado a una tarea muy especifica: el analisis de layout de documentos historicos impresos. Su relevancia actual radica en que resuelve un problema concreto de los pipelines de digitalizacion: la separacion correcta de notas al pie para poder enlazarlas con sus llamadas en el texto.

La licencia es Apache-2.0, igual que el modelo base, lo que facilita su integracion en proyectos comerciales y academicos. El entrenamiento se realizo sobre una unica GPU RTX 5070 Laptop de 8 GB, lo que demuestra que el ajuste fino de este tipo de modelos es accesible con hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion de objetos (RT-DETR, derivada de PP-DocLayoutV3) |
| Parametros totales | 33.288.957 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado principalmente con impresos franceses y europeos; probado con italianos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un detector de objetos basado en RT-DETR, la misma arquitectura que PP-DocLayoutV3. Cuenta con una cabeza de deteccion entrenada con perdida RT-DETR, mientras que las cabezas de mascara y de orden de lectura, asi como las capas BatchNorm, se mantuvieron congeladas durante el ajuste fino. El modelo base se entreno originalmente para detectar 25 clases de layout de documentos, y este ajuste conserva exactamente esa taxonomia.

El entrenamiento se realizo sobre el conjunto LADaS tal como se publica en el Hub: 4.937 paginas de entrenamiento, 749 de validacion y 373 de test. Las clases SegmOnto de LADaS se mapearon a las 25 clases de PP-DocLayoutV3 (`MainZone-Head` a `paragraph_title`, `MainZone-Entry` a `reference_content`, `RunningTitleZone` a `header`, `NumberingZone` a `number`, parrafos, listas, verso y discurso a `text`, portadas de indice a `content`). Para las notas al pie, LADaS dibuja una unica caja alrededor de todas las notas de una pagina; dentro de esa caja se usaron las regiones del propio modelo base como objetivos, todas relabeladas como `footnote`, de modo que el modelo ajustado mantiene una region por nota (943 cajas de nota divididas en 1.292 notas; 236 se mantuvieron enteras donde el modelo base cubria menos del 40% de la caja). Los sellos, capitulares, decoraciones y portadas se etiquetaron con pseudo-etiquetas del modelo base.

Los hiperparametros fueron: learning rate 2e-5 (backbone multiplicado por 0,1), batch de 4, 8 epocas (mejor epoca la 8), con un tiempo de aproximadamente 18 minutos por epoca en una RTX 5070 Laptop de 8 GB.

## Capacidades

- Deteccion de layout de documentos con 25 clases (texto, titulos de parrafo, notas al pie, encabezados, numeros, contenido de referencia, tablas, figuras, etc.).
- Deteccion mejorada de encabezados, titulos de pagina, numeros de pagina y entradas de indice en libros impresos.
- Separacion de notas al pie en regiones individuales (una por nota), lo que permite enlazarlas con sus llamadas en el texto.
- Deteccion de sellos, capitulares, decoraciones y portadas mediante pseudo-etiquetas.
- Integracion con pipelines de OCR (el autor lo usa junto a Marker/Surya, donde Marker lee el texto y este modelo identifica los bloques de notas al pie).
- Capacidad de orden de lectura (heredada del modelo base, aunque con limitaciones tras el ajuste fino).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de modelos de lenguaje; es exclusivamente un modelo de vision para layout.

## Casos de uso

- Digitalizacion de libros historicos: el modelo identifica las regiones de layout de paginas escaneadas de libros de los siglos XVII a XXI, permitiendo segmentar el contenido antes de aplicar OCR. Es adecuado porque se entreno especificamente sobre impresos historicos europeos.

- Enlace de notas al pie con sus llamadas: al mantener una region independiente por cada nota, el modelo permite asociar cada nota con su marca de llamada en el texto, algo que el modelo base no hacia correctamente (dibujaba una sola caja para todas las notas de la pagina).

- Generacion de EPUB y HTML accesible: integrado en FluxOCR, el modelo proporciona la estructura de bloques necesaria para producir EPUB, HTML accesible, PDF etiquetado y DAISY a partir de libros escaneados, mejorando la accesibilidad de obras de humanidades y historia juridica.

- Deteccion de encabezados y titulos de pagina en libros impresos: con una puntuacion F1 de 0,92 en `header` y 0,84 en `paragraph_title` sobre el test de LADaS, es adecuado para reconstruir la jerarquia de titulos de una obra.

- Procesamiento de indices y numeracion de paginas: el modelo detecta numeros de pagina (`number`, F1 0,91) y entradas de indice (`reference_content`, F1 0,91), lo que facilita la generacion de indices y la navegacion en documentos digitalizados.

- Pipeline de OCR con separacion de notas: combinado con Marker/Surya, el modelo permite que el OCR lea el texto y que este detector identifique que bloques son notas al pie, habilitando un post-procesado que enlaza notas y llamadas en el texto extraido.

- Analisis de layout en proyectos de humanidades digitales: investigadores que trabajan con corpus de impresos historicos pueden usar el modelo para segmentar paginas y estudiar la estructura de los documentos (presencia de notas, encabezados, indices) de forma automatizada.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de LADaS (373 paginas; F1 con IoU >= 0,5 y score >= 0,5):

| Clase | Modelo base | Este modelo |
|---|---|---|
| text | 0,64 | 0,83 |
| paragraph_title | 0,60 | 0,84 |
| footnote | 0,81 | 0,81 |
| header | 0,66 | 0,92 |
| number | 0,33 | 0,91 |
| reference_content | 0,39 | 0,91 |
| **media** | **0,574** | **0,871** |

La puntuacion de notas al pie no mejora porque los objetivos de `footnote` provienen en gran medida del modelo base.

Evaluacion sobre libros fuera de LADaS (32 paginas verificadas manualmente de cuatro libros italianos, desde tipografia de plomo del siglo XIX hasta impresion reciente; se evalua el rol de cada linea de texto):
- Notas al pie: las 84 notas aparecen cada una en su propia region, sin fusionarse entre si.
- Encabezados (19 de estas paginas, 37 encabezados): recall de 0,84 frente a 0,62 del modelo base, con precision de 0,78 frente a 0,85. Los falsos positivos son mayoritariamente lineas de indices.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,3 millones de parametros, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor lo entreno en una RTX 5070 Laptop de 8 GB, por lo que cualquier GPU consumer con 8 GB o mas es suficiente para inferencia. Tambien puede ejecutarse en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 5070, etc.).
- Opciones de despliegue: `transformers` con `AutoImageProcessor` y `AutoModelForObjectDetection`; al ser un modelo de vision, no aplican vLLM, llama.cpp u Ollama. Puede servirse con TorchServe o con un endpoint de inferencia de Hugging Face (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 medio (LADaS test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (pp-doclayoutv3-ladas) | 33,3 M | no aplica | 0,871 | Apache-2.0 | Hugging Face |
| PP-DocLayoutV3 (base) | no disponible | no aplica | 0,574 | Apache-2.0 | Hugging Face (PaddlePaddle) |
| Marker/Surya (layout) | no disponible | no aplica | no disponible | GPL-3.0 (segun el autor) | Hugging Face / repositorio |

No se dispone de datos de benchmarks de otros modelos de layout comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la referencia de Marker/Surya mencionada en la model card.

## Limitaciones y advertencias

- Orden de lectura: aunque la cabeza de orden de lectura se congelo, el modelo ajustado ya no enmarca las listas a dos columnas (indices) como columnas, y su orden intercala las dos columnas fila a fila. Se recomienda tomar el orden del modelo base o del OCR.
- Paginas de indice: las paginas de indice completas suelen detectarse como una unica region `table`/`reference_content` en lugar de una region por entrada; los indices con guiones pueden leerse como `text`.
- Idiomas: entrenado principalmente con impresos franceses y europeos; probado con italianos. No soporta escritura manuscrita.
- Sin supresion de no maximos entre clases: ocasionalmente la misma caja aparece dos veces con dos etiquetas (por ejemplo, `footnote` y `reference_content`). Se debe descartar una region cuya IoU con otra de mayor puntuacion supere 0,8.
- La puntuacion de notas al pie no mejora respecto al modelo base porque los objetivos de entrenamiento de esa clase provienen en gran medida del propio modelo base.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento (LADaS) son CC-BY-4.0, por lo que se debe atribuir adecuadamente.
- Al ser un modelo de vision especializado, no ofrece generacion de texto, razonamiento, codigo ni capacidades de agente; su uso esta acotado al analisis de layout.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucacasarotti/pp-doclayoutv3-ladas
- Modelo base PP-DocLayoutV3: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
- Dataset LADaS: https://huggingface.co/datasets/almanach/LADaS
- Repositorio LADaS (GitHub): https://github.com/DEFI-COLaF/LADaS
