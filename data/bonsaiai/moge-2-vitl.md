# bonsaiai/moge-2-vitl

## Resumen

MoGe-2 ViT-L es un modelo de estimacion de profundidad metrica y reconstruccion geometrica a partir de una sola imagen. Desarrollado originalmente por Ruicheng (Microsoft Research Asia), predice mapas de profundidad con escala metrica real sin necesidad de conocer la distancia focal de la camara, ademas de nubes de puntos 3D, normales de superficie y una mascara de validez. La version aqui descrita, `bonsaiai/moge-2-vitl`, es una conversion cuantizada del checkpoint original `Ruicheng/moge-2-vitl-normal` realizada por el proyecto bonsaiai para ejecutarse sobre NPUs de consumo.

El interes de esta ficha reside en que no se trata de un modelo de lenguaje, sino de un modelo de vision puro empaquetado para aceleradores de hardware especificos: AMD XDNA2 (Ryzen AI), Apple Neural Engine (Core AI) y Qualcomm Hexagon (Snapdragon X y X2). Esto lo hace relevante para desarrolladores que quieran ejecutar estimacion de profundidad en local, sin GPU dedicada, sobre portatiles con NPU integrada.

La arquitectura subyacente es un Vision Transformer de tamano L (ViT-L) adaptado a la tarea de profundidad; el repositorio no incluye pesos en formato safetensors ni GGUF, sino artefactos compilados por plataforma. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L) para estimacion de profundidad metrica |
| Parametros totales | no disponible (el modelo base es ViT-L; el repo no declara el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; procesa una imagen por inferencia) |
| Tipos de cuantizacion | pesos cuantizados para NPU (sin detalle de bits; artefactos compilados por plataforma) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | artefactos compilados para NPU: IRON (amd-xdna2), Core AI (coreai), QNN contexts (qnn-v73, qnn-v81); no safetensors ni GGUF |
| Modelo base | Ruicheng/moge-2-vitl-normal (commit cb0e8bbd6b1e243589717c78e750b1ba4c093acf) |
| Tamano del repositorio | 31.7 GB |
| Pipeline | depth-estimation |

## Arquitectura y entrenamiento

El modelo original MoGe-2 emplea un backbone ViT-L que procesa una imagen de entrada y produce, en una sola pasada, un mapa de profundidad metrica, una nube de puntos 3D, normales de superficie y una mascara de regiones validas. La innovacion principal del modelo base es resolver la ambiguedad de escala de la profundidad monocular sin requerir la distancia focal de la camara como entrada, lo que permite obtener metricas absolutas a partir de una unica imagen.

Esta version concreta no aporta cambios arquitectonicos: es una conversion cuantizada del checkpoint `moge-2-vitl-normal` para ejecutarse sobre NPUs. El repositorio incluye exportaciones compiladas por plataforma (IRON para AMD, Core AI para Apple, contextos QNN para Qualcomm) junto con los ficheros de configuracion y tokenizer necesarios. Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF) no se incluyen en la informacion disponible y deben consultarse en la model card del modelo base.

## Capacidades

- Estimacion de profundidad metrica a partir de una sola imagen, con escala absoluta en metros.
- Generacion de nubes de puntos 3D densas por pixel.
- Prediccion de normales de superficie.
- Mascara de validez que identifica regiones con prediccion fiable.
- Ejecucion sobre NPU sin conversion previa por parte del usuario.
- Soporte de multiples resoluciones de entrada en la exportacion Core AI (desde 532x938 hasta 938x532, pasando por 700x700).
- No soporta tool calling, agentes, texto ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Reconstruccion 3D en local sobre portatiles: usar la NPU integrada (Ryzen AI o Snapdragon X) para generar nubes de puntos de una escena a partir de fotos, sin GPU dedicada ni conexion a la nube.
- Realidad aumentada en movil o portatil: obtener profundidad metrica por fotograma para anclar objetos virtuales con escala correcta, aprovechando que el modelo no requiere la distancia focal de la camara.
- Digitalizacion de interiores: procesar fotografias de habitaciones para estimar dimensiones reales y generar modelos 3D preliminares en un Mac con Neural Engine.
- Robotica de bajo coste: dotar a un robot con computadora Snapdragon de perception de profundidad monocular para navegacion basica, con un consumo de memoria de 2.6 GB en Hexagon.
- Postproduccion y VFX: extraer mapas de profundidad y normales de material filmado para aplicar desenfoque de campo, relighting o composicion, ejecutando el modelo en una workstation con NPU AMD.
- Escaneo de documentos y objetos: usar la mascara de validez y las normales para separar primer plano de fondo en pipelines de captura automatizada en macOS.
- Prototipado rapido en investigacion: al estar bajo licencia MIT y empaquetado para NPU, permite desplegar un baseline de profundidad metrica en entornos de laboratorio con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion remite a la del modelo base (`Ruicheng/moge-2-vitl-normal`) para datos de calidad y evaluacion.

## Requisitos de hardware

- Memoria en ejecucion: 2.6 GB en AMD XDNA2 y Qualcomm Hexagon; 1.4 GB en Apple Neural Engine.
- Memoria minima de maquina: 16 GB en las tres plataformas.
- Descarga por plataforma: 8.21 GB en AMD XDNA2, 6.73 GB en Apple Core AI, 8.21 GB en Qualcomm qnn-v73 y 8.64 GB en qnn-v81.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux verificado, Windows via XRT sin verificar.
- Apple: cualquier Mac con Core AI (macOS 27 o posterior); carpetas especificas por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).
- Qualcomm: Hexagon NPU qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2), sobre Windows on Arm.
- No se ejecuta en GPU convencionales ni en CPU mediante llama.cpp, transformers u ONNX; requiere el runtime bonsaiai.
- Despliegue: comando `bonsaiai-image depth -m moge-2-vitl`, que descarga automaticamente solo los artefactos de la NPU detectada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/moge-2-vitl | ViT-L (no detallado) | una imagen, multiples resoluciones | profundidad metrica, puntos, normales, mascara | MIT | NPU AMD, Apple, Qualcomm via bonsaiai |
| Ruicheng/moge-2-vitl-normal | ViT-L | una imagen | profundidad metrica, puntos, normales, mascara | MIT | GPU/CPU via PyTorch |
| Otros estimadores de profundidad monocular (p. ej. Depth Anything, MiDaS) | no disponible en esta informacion | una imagen | profundidad relativa (no metrica en muchos casos) | variable | GPU/CPU |

La diferencia clave frente al checkpoint original es el formato: esta version solo funciona con el runtime bonsaiai y esta optimizada para NPU, mientras que el original se ejecuta en GPU con PyTorch. Frente a estimadores de profundidad relativa, MoGe-2 aporta escala metrica sin distancia focal conocida.

## Limitaciones y advertencias

- No es un modelo de transformers, llama.cpp ni ONNX: solo funciona con la libreria bonsaiai; el `config.json` del repo no es un config de transformers.
- Dependencia de hardware muy especifica: sin NPU AMD XDNA2, Apple Neural Engine o Qualcomm Hexagon compatible, el modelo no se puede ejecutar.
- Cobertura de plataformas incompleta: Windows en AMD via XRT no esta verificado; Apple requiere macOS 27 o superior.
- Es un modelo de vision: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de predicciones imprecisas en escenas con superficies reflectantes, transparentes o sin textura, comun en estimacion de profundidad monocular; la mascara de validez debe usarse para filtrar.
- No se detallan sesgos del dataset de entrenamiento original en la informacion disponible.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base y de los artefactos compilados por plataforma.
- El tamano del repositorio (31.7 GB) implica descargas grandes si se clonan todas las plataformas en lugar de dejar que bonsaiai seleccione la adecuada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/moge-2-vitl
- Modelo base: https://huggingface.co/Ruicheng/moge-2-vitl-normal
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia del modelo original (Microsoft MoGe): https://github.com/microsoft/MoGe/blob/main/LICENSE
