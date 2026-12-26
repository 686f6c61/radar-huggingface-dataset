# JasonYANG170/Qwen3-VL-4B-EDA-Footprint

## Resumen

Qwen3-VL-4B-EDA-Footprint es un adaptador LoRA (entrenado con QLoRA) sobre el modelo multimodal Qwen/Qwen3-VL-4B-Instruct, orientado a la lectura de dibujos de huellas (land patterns) de hojas de datos de componentes electronicos y a la generacion automatica de footprints de PCB para JLCEDA (EasyEDA). El autor es el usuario de Hugging Face JasonYANG170. El problema que resuelve es concreto: a partir de una imagen de la seccion "Recommended Land Pattern" de un datasheet, el modelo extrae cinco medidas (numero total de pads en las dos filas, pitch, distancia entre filas, anchura y longitud del pad) y un script las convierte en un borrador de footprint estandar, sin necesitar el simbolo de pines, el numero de patas ni la referencia del componente.

El modelo base es Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de 4.000 millones de parametros con arquitectura Qwen3-VL; el adaptador es ligero (6.553.600 parametros entrenables) y se carga con PEFT. La relevancia practica esta en un nicho muy especifico de la cadena de herramientas de diseno electronico: automatizar la creacion de librerias de componentes a partir de PDFs tecnicos, tarea tradicionalmente manual. El repositorio incluye scripts de inferencia offline (predict.py), contadores de imagenes en el dibujo, conversion de unidades y validacion geometrica.

La evaluacion publicada por el autor sobre 29 recortes reales de hojas de datos reporta 16/29 aciertos exactos en los cinco campos con una sola lectura y 21/29 tras combinar multiples lecturas de la misma imagen con conversion de dimensiones y comprobaciones geometricas. El adaptador esta entrenado exclusivamente sobre datos en chino, aunque las etiquetas de un dibujo de footprint son valores numericos y, por tanto, poco dependientes del idioma. No se publica licencia en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | 6.553.600 parametros entrenables en el adaptador (base: modelo de 4B, valor exacto de parametros totales de la base no disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen3-VL-4B-Instruct) |
| Tipos de cuantizacion | Adaptador en QLoRA con cuantizacion NF4 de doble cuantizacion y computo en BF16 (pesos del adaptador en safetensors) |
| Idiomas soportados | zh (chino) |
| Licencia | no disponible |
| Formato de pesos | PEFT/safetensors (adaptador LoRA); se sirve sobre el checkpoint base Qwen/Qwen3-VL-4B-Instruct en la revision ebb281ec70b05090aa6165b016eac8ec08e71b17 |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen3-VL-4B-Instruct con rango LoRA 16 y alpha 32. Durante el entrenamiento se congelo el codificador visual y solo se actualizaron las proyecciones de atencion de las ultimas 20 capas del modelo de lenguaje. El entrenamiento uso QLoRA con doble cuantizacion NF4 y calculo en BF16.

La version V5 se entreno a partir del adaptador V3 de la misma familia y consta de dos fases: la primera enfocada en transcribir las anotaciones impresas en el dibujo y la segunda en el entrenamiento mixto de transcripcion y lectura directa de dimensiones. En total se emplearon 4.775 registros de entrenamiento, que tras combinar variantes de escalado y relleno corresponden a 3.963 imagenes fuente; 143 proceden de recortes reales de hojas de datos (manuales originales, LCSC y el conjunto ICGeo8K) y el resto son imagenes sinteticas o redibujadas. El proceso de inferencia incluye lectura de la misma imagen en varias pasadas, cambio de escala, conversion de unidades y comprobaciones geometricas con el modelo base como codificador vision-lenguaje.

## Capacidades

- Entrada de imagen y texto; salida de valores estructurados con las cinco medidas del footprint: numero total de pads en dos filas (`n`), pitch (`pitch`), distancia entre filas (`rows`), anchura (`w`) y longitud (`l`).
- Lectura de anotaciones numericas en imagenes de hojas tecnicas, incluyendo recuadros ampliados y tablas de dimensiones adjuntas.
- Recuento de pads en la imagen mediante procesamiento de la imagen combinado con la lectura del modelo (segun las imagenes, el repositorio incluye un "contador de imagenes").
- Generacion de un borrador de footprint de PCB compatible con JLCEDA (EasyEDA) en formato JSON, con validacion estructural: anchura de pad no mayor que longitud y separacion minima entre bordes de cobre de 0,08 mm.
- Validacion geometrica y generacion de estados de revision (`validation.json` con estado `DRAFT_REVIEW_REQUIRED`).
- Capacidades derivadas del modelo base Qwen3-VL-4B-Instruct: descripcion de imagen, razonamiento multimodal y generacion de texto, aunque el adaptador ha sido afinado para la tarea de lectura de footprints.
- No se documentan capacidades de tool calling, agentes, vision de video, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Creacion automatizada de librerias de componentes para PCB en JLCEDA: se recorta la seccion "Recommended Land Pattern" del paquete de un componente (por ejemplo, un encapsulado TSSOP-8) y el modelo devuelve los cinco parametros con los que un script genera el borrador de footprint, reduciendo el trabajo manual de introducir dimensiones.
- Pre-carga de footprints personalizados para componentes fuera de libreria: dado un componente descatalogado cuya hoja de datos solo existe en PDF, el flujo lee el dibujo de pads y produce un borrador estándar listo para revisión en el editor EDA.
- Control de calidad y revision de librerias: comparar el footprint generado por el modelo con el ya existente en la biblioteca de la empresa para detectar discrepancias de pitch o anchura de pad antes de fabricar la placa.
- Generacion de borradores en modo revision con `--require-agreement`: en una fabrica o empresa con libreria interna, se ejecuta el modo de concordancia entre multiples lecturas para que solo pasen a revision los disenos con dimensiones coherentes, evitando errores de pitch.
- Lectura de tablas de dimensiones y anotaciones impresas: el adaptador esta específicamente entrenado para transcribir textos numericos de recuadros ampliados del datasheet, lo que sirve para reconciliar valores de la tabla con los del dibujo en casos de baja resolucion.
- Scripts de importacion masiva: procesar un lote de PDFs de fabricante y producir un borrador de footprint por componente (`footprint.json` + `review.json`) para luego validarlos con DRC en el EDA.
- Formacion y documentacion interna: crear un conjunto de ejemplos de land patterns que sirvan de referencia visual en manuales de la empresa.

## Benchmarks y rendimiento

La model card publica una evaluacion propia sobre 29 recortes reales de hojas de datos (22 del conjunto original y 7 de un test ciego). El criterio es exacto: los cinco campos deben coincidir para contar como acierto. Las columnas de lectura simple usan el mismo prompt por imagen; la columna "V5 completa" combina lectura en la imagen original y normalizada, transcripcion de anotaciones y contraste con el recuento de pads y proporciones geometricas.

| Conjunto de prueba | V3 lectura simple | V4 lectura simple | V5 lectura simple | V5 completa |
|---|---:|---:|---:|---:|
| 22 imagenes originales | 11/22 | 8/22 | 14/22 | 18/22 |
| 7 imagenes de test ciego | 3/7 | 1/7 | 2/7 | 3/7 |
| **Total** | **14/29** | **9/29** | **16/29** | **21/29** |

En el modo `--require-agreement` (concordancia entre multiples lecturas), 12 de las 29 imagenes pasan el filtro con los cinco campos exactos y 17 quedan sin exportar. El autor senala que en 7 de las 29 imagenes la distancia entre filas sigue siendo incorrecta. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- La model card indica un entorno de prueba con Python 3.13, PyTorch 2.8, CUDA 12.8 y una NVIDIA RTX 5080 Laptop GPU con 16 GB de VRAM; la inferencia requiere una GPU NVIDIA con soporte BF16.
- El modelo base Qwen3-VL-4B-Instruct con el adaptador debe caber en el entorno de prueba en 16 GB de VRAM con pesos en BF16; no se detallan cifras de VRAM por cuantizacion.
- Opciones de despliegue documentadas: script de inferencia offline `predict.py` con carga PEFT y descarga local del checkpoint base mediante `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput no disponibles en la informacion proporcionada. Por la naturaleza del flujo (varias lecturas de la misma imagen y verificacion) la latencia efectiva es mayor que la de una unica pasada del modelo base.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de la misma categoria. Los unicos puntos de referencia documentados son la propia progresion de versiones del adaptador:

| Variante | Parametros | Contexto | Mejora documentada | Licencia |
|---|---|---|---|---|
| V3 (adaptador footprint) | no disponible | no disponible | base de partida; 14/29 aciertos en lectura simple | no disponible |
| V4 | no disponible | no disponible | 9/29 aciertos en lectura simple | no disponible |
| V5 (este repositorio) | 6,55 M clave (adaptador entrenable) | no disponible | 16/29 simple; 21/29 completa; 12/29 con concordancia | no disponible |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible |

El autor menciona tambien el adaptador hermano `Qwen3-VL-4B-EDA-Symbol`, que comparte la misma version de modelo base; no se dispone de sus metricas.

## Limitaciones y advertencias

- Cobertura limitada: el flujo solo admite footprints de dos filas regulares con 5 patas (3+2) y 6, 8, 10, 12, 14 o 16 patas, rectangular SMD; quedan fuera pads pasantes, pads de forma irregular, pads termicos expuestos y disposiciones mixtas.
- La propia model card recomienda comprobar manualmente orientacion, correspondencia de pines, chaflanes, mascara de soldadura y pasta de soldar, y ejecutar DRC en el EDA; los borradores se marcan `DRAFT_REVIEW_REQUIRED` y no deben usarse sin revision.
- La posicion del pin 1 se asume en la esquina inferior izquierda en vista superior con numeracion antihoraria; es una suposicion del script, no un resultado confirmado por el modelo.
- En el test ciego de 7 imagenes, el resultado completo (3/7) no supera a la lectura simple de V3 (3/7); el autor admite que la mejora se concentra en el conjunto original (18/22 frente a 11/22).
- En 7 de las 29 imagenes evaluadas el error de distancia entre filas persiste.
- El reprocesamiento con concordancia reduce la cobertura: solo 12 de 29 imagenes pasan el filtro.
- El modelo esta etiquetado como chino (`zh`); el idioma de salida y la robustez en caso de anotaciones en otros idiomas no estan documentados.
- No se especifica licencia, por lo que no puede asumirse uso comercial; el estado legal del adaptador depende en ultima instancia de la licencia de Qwen3-VL-4B-Instruct, que no se detalla aqui.
- Riesgo de alucinacion en la lectura de dimensiones: la evaluacion muestra 8 errores de 29 en lectura simple en V5, con casos de valores de pitch, anchura o longitud incorrectos; la generacion de borradores debe ir siempre acompanada de validacion geometrica y revision humana.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repositorio aparece como 0.0 GB; no hay evidencia de comunidad ni de mantenimiento continuado.
- Requiere un checkpoint base concreto (`ebb281ec70b05090aa6165b016eac8ec08e71b17`) para reproducir los resultados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Footprint
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Conjunto de datos citado en la model card (ICGeo8K): https://github.com/IC-LMM/LMM4-IC4K
