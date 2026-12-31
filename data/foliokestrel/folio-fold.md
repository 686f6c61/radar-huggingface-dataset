# foliokestrel/folio-fold

## Resumen

Folio Fold es un modelo de visión por computador desarrollado por foliokestrel (cuenta de Hugging Face) que estima la línea de plegado de una fotografía o escaneo de un libro abierto, devolviendo dos extremos que permiten dividir la imagen en las dos páginas enfrentadas. Su objetivo es automatizar la digitalización de libros y documentos históricos, un cuello de botella habitual en proyectos de patrimonio bibliográfico, donde el corte manual de cada pliegue no es viable a escala.

El modelo es extremadamente compacto: 174.770 parámetros (703 KB en pesos ONNX), lo que permite ejecución en CPU sin conexión y con requisitos de memoria mínimos. Se distribuye como paquete Python con rueda versionada, interfaz de revisión offline en navegador y herramientas de procesamiento por lotes, además de una demo estática en Hugging Face Spaces.

Su relevancia actual radica en que combina un modelo mínimo con un flujo de revisión humano asistido: el modelo propone la línea, un revisor la valida o corrige y se exportan las páginas a resolución completa. El repositorio incluye además el conjunto de evaluación `folio-spread-bench`, lo que facilita la comparación reproducible frente a heurísticas simples como el corte central.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 174.770 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería onnxruntime), con safetensors referenciado en los tags del Hub |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de red, bloques, resolución de entrada ni esquema de pérdida). La librería declarada es `onnxruntime` y el repositorio pesa 0,1 GB, con un modelo CPU de 703 KB que se ejecuta sin conexión. La salida es una línea recta continua definida por dos coordenadas horizontales fraccionarias, `top_x` y `bottom_x`, sobre el ancho de la imagen orientada según EXIF; en una altura fraccional `y`, la línea cruza en `(1-y)*top_x + y*bottom_x`. El resultado incluye also `row_support`, una medida no calibrada de acuerdo entre filas de la imagen.

No se dispone de información sobre número de tokens, composición del dataset de entrenamiento, uso de RLHF o DPO, ni innovaciones técnicas. El dataset asociado en los tags es `foliokestrel/folio-spread-bench`, que sirve como banco de evaluación más que como corpus de entrenamiento documentado. El procesamiento admite imágenes PNG y TIFF de 16 bits sin signo en gris en la versión 0.5.1, usando los ocho bits superiores de cada muestra para predicción y superposición; existe un importador TIFF de profundidad completa para conservar la profundidad original.

## Capacidades

- Estimación de la línea de plegado en fotografías y escaneos de un libro abierto, incluyendo encuadernaciones inclinadas o sesgadas.
- Salida estructurada con `top_x` y `bottom_x` como fracciones del ancho de la imagen orientada según EXIF, más ancho y alto mostrados en píxeles y `row_support`.
- Generación de una superposición (overlay) sobre la imagen para revisión visual del corte propuesto.
- Soporte de inferencia por lotes reutilizando una única sesión de onnxruntime.
- Flujo de revisión offline en navegador local con la herramienta `folio-fold-batch`: preparar sugerencias, ordenar por evidencia más débil, editar porcentajes superior e inferior, marcar dos puntos, aprobar corte, conservar página completa, saltar escáner y exportar páginas a resolución completa.
- Exportación de páginas divididas en `left.png` y `right.png`, o como `whole.png` cuando se conserva una página completa; guardado y carga de `fold-decisions.json` para reanudar revisiones parciales.
- Soporte de PDF mediante el extra `'.[pdf]'` del checkout del repositorio.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, audio, tool calling ni agentes.

## Casos de uso

- Digitalización masiva de libros históricos: en fondos como el de una biblioteca con miles de escaneos, el modelo propone el pliegue en each imagen y un revisor valida solo los casos marcados como evidencia débil, reduciendo el tiempo manual frente a revisar cada pliegue.
- Exportación de páginas desde fotos de exposiciones o vitrinas: el modelo detecta si el pliegue está desplazado respecto al centro, como el ejemplo de la vitrina con 28,55 % de error, y permite al revisor corregir marcando dos puntos sobre la encuadernación visible.
- Integración en pipelines de digitalización a resolución completa: usando el importador TIFF de 16 bits, se pueden dividir TIFF sin perder la profundidad original, manteniendo la calidad de archivo para fondos patrimoniales.
- Revisión asistida de lotes con priorización: la opción "Weakest fold evidence first" ordena los escaneos por menor `row_support`, de modo que los primeros 12 revisados detectaron 11 de los 18 cortes que superaban un error del 2 % del ancho en 48 fotografías de libros japoneses del Metropolitan Museum of Art.
- Herramienta de escritorio sin instalación de Python: la demo en línea permite abrir una muestra y pulsar "Suggest fold", útil para demostraciones, docencia o triaje rápido antes de configurar el entorno.
- Procesamiento local con privacidad: el modelo, las previsualizaciones y las decisiones permanecen en el equipo del usuario, lo que permite trabajar con material restringido o no publicable sin enviar imágenes a un servicio externo.
- Generación de PDF divididos: mediante `pdf_review.py` o el extra de PDF, se puede procesar un PDF de escaneos y exportar las páginas resultantes en el mismo flujo de revisión.

## Benchmarks y rendimiento

La model card reporta dos ejemplos cualitativos y una evaluación agregada sobre renders del banco `folio-spread-bench`, pero no publica métricas sistemáticas como MMLU, HumanEval o GSM8K, por no tratarse de una tarea de texto.

| Prueba | Resultado |
|---|---|
| Libro de himnos del siglo XVI (ejemplo publicado) | 0,19 % de error (distancia horizontal máxima de un punto de referencia a la línea, dividida por el ancho de la imagen) |
| Vitrina de exposición (ejemplo publicado) | 28,55 % de error |
| 48 fotografías de libros japoneses del Metropolitan Museum of Art, corte central | 45 de 48 dentro de la tolerancia frente a 30 de 48 de Folio Fold |
| 48 fotografías de libros japoneses del Metropolitan Museum of Art, revisión priorizada | Los 12 primeros escaneos inspeccionados detectaron 11 de los 18 cortes que superaban el 2 % de error; quedaron 7 aciertos en los otros 36 |

Los benchmarks de tareas de lenguaje (MMLU, HumanEval, GSM8K) no son aplicables a este modelo. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo CPU pesa 703 KB y el repositorio completo 0,1 GB.
- GPU recomendadas: no aplica; ejecución en CPU por indicación del autor.
- Cabe en cualquier equipo consumer: el modelo, las previsualizaciones y el revisor de carpetas se ejecutan en un navegador local y en CPU convencional.
- Opciones de despliegue: paquete Python con onnxruntime, rueda versionada con verificación SHA-256, scripts `locate.py`, `batch_review.py` y `pdf_review.py` del checkout, y demo estática en Hugging Face Spaces.
- Latencia y throughput: no disponibles. La model card recomienda reutilizar una única sesión de onnxruntime para lotes, pero no publica cifras de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Fold | 174.770 | no disponible | 0,19 % en libro de himnos, 28,55 % en vitrina; 30/48 en libros japoneses frente a 45/48 del corte central | Apache 2.0 | Hugging Face (326 descargas, 0 likes) |
| Corte central heurístico | 0 | no aplica | 45/48 dentro de tolerancia en renderizado uniforme de libros japoneses | no aplica | disponible en el flujo de revisión |
| Otros modelos de detección de pliegue | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información disponible modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo siempre propone una línea, incluso en páginas sueltas, fondos sin libro o encuadernaciones muy curvadas, por lo que la superposición debe revisarse antes de exportar.
- El rendimiento depende del encuadre: en 48 fotografías uniformes del Metropolitan Museum of Art, un simple corte central superó a Folio Fold (45/48 frente a 30/48 dentro de la tolerancia), así que el modelo no es universalmente superior a heurísticas triviales.
- La salida es una línea recta: no modela pliegues curvos ni encuadernaciones con deformación, y la precisión cae en casos como el ejemplo de la vitrina con 28,55 % de error.
- `row_support` es una medida no calibrada de acuerdo entre filas; no debe interpretarse como probabilidad ni como confianza absoluta.
- Las coordenadas se expresan como fracciones del ancho de la imagen orientada según EXIF, de modo que la orientación y el recorte afectan al resultado.
- La inferencia de imagen única en la versión 0.5.1 acepta solo PNG y TIFF de 16 bits sin signo en gris; para otros formatos hay que convertir previamente.
- Los ejemplos de la model card usan imágenes de Wikimedia Commons bajo CC BY-SA 4.0, con un ejemplo descrito como error del 28,55 %, lo que advierte de que la superposición puede ser incorrecta aunque parezca plausible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de incluir aviso de licencia y copia; las imágenes de ejemplo están bajo CC BY-SA 4.0 con obligación de atribución.
- No hay información de sesgos, limitaciones idiomáticas ni del proceso de entrenamiento, por lo que la generalización a dominios distintos (fotografías de usuarios, escaneos de baja calidad, libros con lomo muy dañado) no está documentada.
- Riesgo de alucinación entendido para esta tarea: producir una línea convincente sobre regiones sin pliegue. La revisión visual es obligatoria en el flujo recomendado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-fold
- Dataset de evaluación: https://huggingface.co/datasets/foliokestrel/folio-spread-bench
- Rueda versionada (revisión fija): https://huggingface.co/foliokestrel/folio-fold/resolve/e419a829e202c38261c522ca8005f467d8c10ef3/wheels/folio_fold-0.5.1-py3-none-any.whl
- Demo del editor de pliegues: https://foliokestrel-folio-straighten.static.hf.space/spread.html
- Imagen de ejemplo, libro de himnos (Wikimedia Commons): https://commons.wikimedia.org/wiki/File:PM_098270_E_Pastrana.jpg
- Imagen de ejemplo, vitrina (Wikimedia Commons): https://commons.wikimedia.org/wiki/File:Bibel_og_Kalk_K%C3%A5fjord.jpg
- Licencia de las imágenes de ejemplo: https://creativecommons.org/licenses/by-sa/4.0/
