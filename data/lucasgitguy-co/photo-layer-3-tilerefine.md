# Lucasgitguy-co/Photo-Layer-3-TileRefine

## Resumen

Photo-Layer-3-TileRefine es un modelo de segmentación de imagen y matting alfa desarrollado por Lucasgitguy-co. Su función es convertir una fotografía RGB en un documento OpenRaster editable, con un fondo opaco y primeros planos con alfa recto, de modo que el resultado pueda abrirse y editarse por capas en herramientas como Krita o GIMP. El modelo parte de un Photo-Layer-2 congelado que localiza los sujetos y añade un refinador aprendido de 512 × 512 píxeles que revisa los bordes a la escala de píxel original.

La arquitectura es una red neuronal convolucional encoder-decoder de pequeño tamaño: el modelo completo tiene 8.180.334 parámetros, de los cuales solo 185.317 corresponden al nuevo refinador entrenado. El refinador conserva como guía la ruta de fotografía COCO de Photo-Layer-2 a 224 píxeles, incluyendo el patch embedding de DA3 Small y sus cuatro primeros bloques transformer. El repositorio ocupa 0,1 GB y distribuye los pesos en tres exportaciones FP32 sin pérdida de unos 31 MiB cada una.

El modelo es relevante por su enfoque práctico: en lugar de generar una máscara global de baja resolución, ejecuta el refinador únicamente en los mosaicos que intersectan la banda de incertidumbre del contorno, descartando un margen de 80 píxeles en las fronteras internas y protegiendo los interiores con alta confianza. Está pensado para ejecutarse en local, incluso en un Apple M4 con 16 GB de memoria unificada, y su licencia Apache 2.0 facilita la integración en flujos de edición fotográfica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder convolucional con guía basada en DA3 Small (patch embedding y cuatro bloques transformer congelados) |
| Parametros totales | 8.180.334 |
| Parametros activos | No aplica (no es MoE); 185.317 parámetros entrenados en el refinador |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP32 sin pérdida |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch CPU y MLX channels last) y GGUF con arquitectura personalizada `photo-layer-3` |

## Arquitectura y entrenamiento

El modelo combina un Photo-Layer-2 congelado que actúa como guía de 224 píxeles con un refinador encoder-decoder aprendido que opera sobre mosaicos de 512 × 512. El refinador recibe RGB, opacidad y relleno gruesos, colores locales de primer plano y fondo, y distancias de color; corrige la opacidad y predice una mezcla de fondo y un residuo RGB. Solo se procesan los mosaicos que intersectan la banda de incertidumbre expandida, con un margen descartado de 80 píxeles en los bordes internos y una transición gradual hacia la predicción gruesa. Los interiores con alta confianza quedan protegidos salvo que el color observado coincida con el fondo predicho.

El entrenamiento se realizó en un único Apple M4 con 16 GB de memoria unificada, usando PyTorch 2.15 sobre MPS y el optimizador AdamW con dos ejemplos por paso: 600 pasos sobre recortes de 256 píxeles de lado y 600 pasos sobre parches de 512 píxeles. Dos quintas partes de las guías fueron simuladas. El pipeline incluye un relleno multiescala que propaga color visible hacia los huecos y toma textura de alta frecuencia cercana cuando los colores coinciden, además de un paso final de composición que restringe primer plano y fondo para reproducir la entrada. Los fondos casi uniformes usan el estimador gráfico nativo de Photo-Layer-2 en mosaicos a resolución original.

## Capacidades

- Segmentación de sujetos en fotografías RGB y generación de máscaras alfa con alfa recto.
- Matting alfa de bordes finos, con refinamiento a escala de píxel original en cabello, hilos y lettering.
- Generación de documentos OpenRaster por capas, con fondo opaco y primeros planos separados, más PNG individuales y una vista previa combinada.
- Inpainting y relleno multiescala del fondo oculto tras el sujeto, con predicción de mezcla de fondo y residuo RGB.
- Procesamiento por mosaicos con protección de interiores confiables y transición gradual en los bordes.
- Hasta dos pasadas de separación: la segunda analiza el fondo expuesto tras la primera.
- Ejecución local en CPU con PyTorch, en Apple MLX con canales al final y mediante un lector MLX propio para GGUF.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Edición fotográfica por capas: el modelo genera un archivo `.ora` que se abre directamente en Krita o GIMP, de modo que el fotógrafo puede recolocar, escalar o recolorear el sujeto sin volver a recortar manualmente.
- Sustitución de fondos en retrato y producto: la predicción de mezcla de fondo y residuo RGB permite componer el sujeto sobre un fondo nuevo conservando bordes finos como cabello o pelusa.
- Preparación de assets para diseño gráfico: la separación de lettering y elementos tipográficos con bordes finos facilita extraer textos de carteles o capturas para reutilizarlos en maquetas.
- Automatización de catálogos de e-commerce: un script puede procesar lotes de fotos de producto, generar capas separadas y dejar el fondo opaco listo para aplicar plantillas de marca.
- Restauración y limpieza de imágenes: el relleno multiescala propaga color y textura hacia los huecos que deja el sujeto extraído, útil para reconstruir zonas ocultas del fondo.
- Flujos de anotación y datasets: las máscaras alfa y los fondos estimados sirven como punto de partida para etiquetado semiautomático en proyectos de visión por computador.
- Prototipado en local sin GPU dedicada: al ejecutarse en CPU o en Apple MLX sobre un M4 con 16 GB, permite iterar en un portátil sin depender de servicios en la nube.

## Benchmarks y rendimiento

Error absoluto medio sobre 60 composiciones nuevas de 512 píxeles con alfa conocido y fondo oculto, una pasada de primer plano por modelo. Escala de 0 a 1; menor es mejor.

| Medida | Photo-Layer-1, 168px | Photo-Layer-2, 224px | TileRefine |
|---|---:|---:|---:|
| Alfa de imagen completa | 0,1930 | 0,0930 | **0,0625** |
| Alfa de contorno | 0,3747 | 0,3886 | **0,1506** |
| Detalle fino en escenas de hilos | 0,3413 | 0,4430 | **0,1579** |
| Detalle fino en escenas de lettering | 0,2587 | 0,4524 | **0,1527** |
| RGB del fondo oculto | 0,1775 | 0,0877 | **0,0798** |

El benchmark usa semillas 150000–150059, fuentes de textura nuevas respecto al entrenamiento y la misma familia de generadores. Los píxeles de contorno abarcan un rango de alfa superior a 0,1 en un vecindario de 7 × 7; el detalle fino usa el residuo positivo de una apertura morfológica de 9 × 9 por encima de 0,2 con un margen de dos píxeles; el RGB oculto se mide donde el alfa real supera 0,95. En el lemur de ejemplo de PyMatting, el error de contorno frente a su matte de referencia bajó de 0,2055 a 0,1386.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos FP32 ocupan unos 31 MiB por archivo y el consumo dominante es la memoria proporcional al área de la imagen para los arrays RGB, alfa y relleno a tamaño completo.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento se validó en un Apple M4 con 16 GB de memoria unificada mediante MPS.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño reducido de los pesos; cualquier GPU con unos pocos GB libres puede alojar la red.
- Opciones de despliegue: script `separate.py` del repositorio de GitHub con PyTorch en CPU, runtime MLX en Apple con canales al final, y lector MLX propio para el archivo GGUF. llama.cpp no puede ejecutar la arquitectura personalizada `photo-layer-3`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Photo-Layer-3-TileRefine | 8.180.334 (185.317 entrenados) | Refinador de matting por mosaicos sobre guía congelada | Apache 2.0 | Hugging Face y GitHub |
| Photo-Layer-2 | No disponible | Guía de 224 píxeles, estimador gráfico para fondos uniformes | Apache 2.0 (según modelo base) | Hugging Face |
| Photo-Layer-1 | No disponible | Checkpoint local con borde largo de 168 píxeles | No disponible | Checkpoint local |

No se dispone de datos de benchmarks de otros modelos de matting alfa comparables en la información proporcionada.

## Limitaciones y advertencias

- Puede perder sujetos completos, fusionar objetos adyacentes o inventar textura poco plausible detrás de ellos; conviene revisar cada capa individualmente.
- En el grupo de lettering mejoró en bordes finos pero empeoró ligeramente en alfa global (de 0,1100 a 0,1106) y en RGB oculto (de 0,1089 a 0,1155) frente a Photo-Layer-2.
- Los hilos simulados aportan evidencia limitada para cabello humano real; el único caso de pelaje real que guio el desarrollo fue una foto de lemur.
- El uso de memoria crece de forma proporcional al área de la imagen para los arrays RGB, alfa y relleno a tamaño completo.
- El archivo GGUF usa una arquitectura personalizada y solo funciona con el runtime incluido; no es compatible con llama.cpp.
- Es un modelo exclusivamente visual: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- No se han publicado datos sobre sesgos demográficos ni sobre comportamiento en dominios alejados de la distribución de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte del autor.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Lucasgitguy-co/Photo-Layer-3-TileRefine)
- [Pesos en Hugging Face](https://huggingface.co/Lucasgitguy-co/Photo-Layer-3-TileRefine/tree/main)
- [Repositorio GitHub](https://github.com/Gitguy268/Photo-Layer-3-TileRefine)
- [Release v1.0.0 en GitHub](https://github.com/Gitguy268/Photo-Layer-3-TileRefine/releases/tag/v1.0.0)
- [Pesos PyTorch CPU (model.safetensors)](https://huggingface.co/Lucasgitguy-co/Photo-Layer-3-TileRefine/resolve/main/model.safetensors)
- [Pesos MLX (mlx.safetensors)](https://huggingface.co/Lucasgitguy-co/Photo-Layer-3-TileRefine/resolve/main/mlx.safetensors)
- [Pesos GGUF (tile-refine.gguf)](https://huggingface.co/Lucasgitguy-co/Photo-Layer-3-TileRefine/resolve/main/tile-refine.gguf)
- [Modelo base Photo-Layer-2](https://huggingface.co/Lucasgitguy-co/Photo-Layer-2)
- [Datos de ejemplo de PyMatting (lemur)](https://github.com/pymatting/pymatting/tree/6d5c4a6bed0e5672abac0bad078e594423ffe4fd/data/lemur)
