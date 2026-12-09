# Lucasgitguy-co/Photo-Layer-2

## Resumen

Photo-Layer-2 es un modelo de segmentación de imágenes orientado al *matting* (extracción de canal alfa) y a la descomposición de fotografías en capas editables. Lo desarrolla el usuario independiente Lucasgitguy-co y parte del checkpoint de profundidad `depth-anything/DA3-SMALL` como modelo base, sobre el que se añade una rama específica para estimar transparencia en rótulos, line art y formas sobre fondos casi uniformes. Su función es separar una imagen RGB en PNGs de primer plano, un PNG de fondo y un documento OpenRaster listo para editar en Krita o GIMP.

El modelo se distribuye con pesos en `safetensors` y variantes `onnx`, con licencia Apache-2.0 y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en la categoría de modelos ligeros ejecutables en CPU. La model card reporta que la rama adicional se entrena sobre composiciones RGB de 8 bits con objetivos de alfa recto conocidos, y que el checkpoint local seleccionado (paso 360 de 400) reduce el MAE de alfa de 0,03377 a 0,00928 frente al checkpoint COCO original en 64 gráficos de 224 píxeles.

Su relevancia actual es práctica: cubre un caso de uso de edición fotográfica (extracción de sujetos y gráficos con alfa limpio) que normalmente requiere pipelines complejos, y lo hace con un modelo pequeño que cabe en un repositorio de 0,1 GB y se puede ejecutar sin GPU dedicada. No es un modelo de lenguaje ni un modelo fundacional generalista: es una herramienta de visión especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación/matting derivada de `depth-anything/DA3-SMALL` con rama adicional de estimación de alfa (generador RGBA antialiased inspirado en Layars-1 y red de refinamiento en espacio de imagen) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224 píxeles para la ruta fotográfica) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos `safetensors` y `onnx`; no se detallan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; procesa imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` y `onnx` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint fotográfico COCO del proyecto original, que aporta detección de sujetos y compleción de fondo, y añade una rama de matting que reutiliza el generador RGBA antialiased de Layars-1 junto con su formulación de pérdida. La proyección del decodificador Ming de Layars-1 depende de las características latentes de Ming, por lo que Photo-Layer-2 emplea el generador y la pérdida, pero con su propia red de refinamiento en espacio de imagen. La ruta fotográfica opera a 224 píxeles y puede separar varios sujetos; la ruta de gráficos calcula el matte por teselas a resolución de origen.

El entrenamiento local documentado usó 400 pasos de optimizador, seis gráficos nuevos por paso y 20 gráficos de validación separados para seleccionar checkpoint, quedándose con el paso 360. La pérdida combina error de alfa, error de alfa ponderado por bordes y error de color visible sobre negro y blanco. Existe además un entrenamiento en Modal con una GPU L4 durante hasta una hora, 800 pasos a 168 píxeles, con estado comprometido cada 40 pasos y verificación del SHA-256 del checkpoint devuelto.

## Capacidades

- Separación de una imagen RGB en capas de primer plano editables (PNG), un fondo (PNG) y un documento OpenRaster.
- Extracción de múltiples sujetos en la ruta fotográfica mediante el modelo COCO de 224 píxeles.
- Estimación de transparencia (alfa) para rótulos, line art y formas sobre fondos casi uniformes.
- Cálculo del matte gráfico por teselas a la resolución de origen de la imagen.
- Compleción del hueco dejado por el sujeto extraído, con dos modos: relleno desde la estimación de fondo a 224 píxeles (`--fill model`) o repintado con LaMa (`--fill lama`).
- Exportación a formato OpenRaster compatible con Krita y GIMP.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una herramienta de visión especializada.

## Casos de uso

- Edición fotográfica profesional: separar un sujeto del fondo para recolocarlo o retocarlo en Krita o GIMP, aprovechando la exportación directa a OpenRaster y el alfa estimado en los bordes.
- Diseño gráfico con rótulos y line art: extraer texto o formas dibujadas sobre fondos uniformes con un alfa limpio, gracias a la rama específica entrenada sobre composiciones con alfa recto conocido.
- Creación de assets para web o apps: generar PNGs de primer plano con transparencia a partir de imágenes de producto sobre fondo plano, usando la ruta de fondo uniforme que estima el color del perímetro.
- Restauración de composiciones: al extraer un sujeto, rellenar el hueco con LaMa para obtener un fondo coherente y evitar el efecto borroso del relleno a 224 píxeles.
- Automatización por lotes en CPU: el modelo es ligero (repositorio de 0,1 GB) y la model card reporta 0,03 s por foto con el relleno del modelo y 1,4 s con LaMa en CPU de un M4 MacBook Air, lo que permite procesar lotes sin GPU.
- Preparación de datasets de segmentación: usar las capas exportadas y las métricas de `fill_eval.py` como referencia para generar pares imagen/máscara en experimentos de matting.
- Prototipado de herramientas de edición: integrar el CLI `separate.py` en un pipeline propio que consuma los PNGs y el `.ora` generados.

## Benchmarks y rendimiento

Relleno del hueco (12 fotos de COCO val2017, fotos de unos 640 px de ancho; menor MAE y mayor PSNR es mejor):

| Hueco | Relleno | MAE | PSNR (dB) | Tiempo por foto |
| --- | --- | ---: | ---: | ---: |
| Detectado por el modelo (IoU 0,54) | model | 0,230 | 11,1 | 0,03 s |
| Detectado por el modelo (IoU 0,54) | LaMa | 0,201 | 12,2 | 1,4 s |
| Contorno real | model | 0,228 | 11,2 | no disponible |
| Contorno real | LaMa | 0,155 | 13,9 | no disponible |

Calidad de alfa (64 gráficos adicionales de 224 píxeles; menor es mejor):

| Error | Checkpoint COCO original | Photo-Layer-2 |
| --- | ---: | ---: |
| MAE de alfa | 0,03377 | 0,00928 |
| MAE de alfa ponderado por bordes | 0,27684 | 0,06284 |
| MAE de compuesto sobre negro y blanco | 0,01709 | 0,00464 |

Comprobación a través del exportador (32 gráficos nuevos y cuatro fotos de darktable; menor es mejor):

| Métrica | Original | Photo-Layer-2 |
| --- | ---: | ---: |
| Exportaciones de primer plano (gráficos) | 29 | 32 |
| MAE de alfa exportado | 0,03211 | 0,00672 |
| IoU medio de máscara (4 fotos) | 0,53380 | 0,53380 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y la model card documenta ejecución en CPU, por lo que la huella es muy reducida.
- GPU recomendadas: no se especifican; el entrenamiento documentado usa una GPU L4 en Modal durante hasta una hora, pero la inferencia se ha validado en CPU.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del modelo; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: CLI `separate.py` con pesos `safetensors` u `onnx`; el relleno opcional con LaMa descarga `lama_fp32.onnx` (208 MB) desde `Carve/LaMa-ONNX` en una revisión fijada. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,03 s por foto con relleno del modelo y 1,4 s por foto con LaMa, medidos en CPU de un M4 MacBook Air sobre fotos de unos 640 px.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Photo-Layer-2 | Matting y descomposición en capas | no disponible | 224 px (ruta foto), resolución de origen (matte gráfico) | Apache-2.0 | Hugging Face y GitHub |
| `depth-anything/DA3-SMALL` (modelo base) | Estimación de profundidad | no disponible | no disponible | no disponible | Hugging Face |
| Layars-1 (referencia de generador y pérdida) | Generación RGBA / matting | no disponible | no disponible | no disponible | no disponible |
| LaMa (`Carve/LaMa-ONNX`) | Inpainting | no disponible | 512 × 512 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre Photo-Layer-2 y estos modelos en la información proporcionada; la comparación se limita a función, licencia y disponibilidad.

## Limitaciones y advertencias

- Un gráfico incrustado en una foto con fondo cargado puede agruparse con otros sujetos y no separarse correctamente.
- Colores de primer plano y fondo parecidos pueden producir estimaciones de alfa ambiguas.
- El relleno del modelo a 224 píxeles deja el hueco borroso a tamaño completo; LaMa trabaja siempre a 512 px, por lo que un sujeto grande en una foto grande (1500 px o más) vuelve más suave que el resto de la imagen.
- La evaluación de gráficos usa fondos uniformes y la misma familia de generador que el entrenamiento, lo que puede sobreestimar el rendimiento en imágenes reales.
- En la comprobación con matte detectado, LaMa solo fue mejor en 9 de 12 fotos; con el contorno real fue mejor en las 12.
- La IoU media de máscara en las cuatro fotos de darktable es 0,53380, idéntica en ambos checkpoints, lo que indica un margen de mejora claro en la detección de sujetos en fotos reales.
- No se documentan sesgos demográficos ni de otro tipo; al ser un modelo de visión, el riesgo principal es de segmentación incorrecta, no de alucinación textual.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de las dependencias (LaMa es Apache-2.0; el modelo base y Layars-1 no detallan licencia en la información disponible).
- El modelo no procesa texto ni lenguaje; no debe evaluarse con métricas de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2
- Repositorio GitHub: https://github.com/Gitguy268/photo-layer-2
- LaMa ONNX (dependencia opcional): https://huggingface.co/Carve/LaMa-ONNX
- Repositorio LaMa: https://github.com/advimman/lama
- Modelo base: https://huggingface.co/depth-anything/DA3-SMALL
