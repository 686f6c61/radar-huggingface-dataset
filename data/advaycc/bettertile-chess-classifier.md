# advaycc/bettertile-chess-classifier

## Resumen

BetterTile 0.5.1 es un clasificador de imágenes especializado en reconocimiento de posiciones de ajedrez. Lo desarrolla advaycc y su función es leer una posición de ajedrez a partir de una captura de pantalla digital o de una fotografía de un tablero físico, devolviendo el campo de colocación de piezas en notación FEN (Forsyth-Edgeworth). Está pensado para ejecutarse localmente en navegador o en Node.js mediante ONNX Runtime y WebAssembly, sin enviar imágenes a servidores externos.

El sistema combina dos redes: una específica para tableros digitales planos (2,07 MB) y otra para tableros físicos con perspectiva (1,57 MB), más dos redes adicionales entrenadas para desenfoque y compresión añadidas en la versión 0.5.1. El lector localiza la cuadrícula, clasifica cada casilla y verifica la orientación usando piezas y coordenadas impresas.

Es relevante porque resuelve un problema concreto de la práctica ajedrecística: convertir capturas o fotos en posiciones editables para análisis con motor (Stockfish 19 en la aplicación web), sin dependencias de servidor y con un tamaño de pesos muy reducido (menos de 4 MB en total).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN clasificadora de casillas (no disponible el detalle arquitectónico exacto) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplicable (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (etiquetado) |
| Licencia | other (bettertile-weight-notes) |
| Formato de pesos | ONNX |
| Tamaño de pesos | 2,07 MB (screenshot 0.4) + 1,57 MB (photo 0.5.1) |
| Entrada | imagen de tablero (reescalada a 512 x 512 en modo foto) |
| Salida | 64 casillas clasificadas → campo de colocación FEN |
| Runtime | ONNX Runtime Web 1.27.0, Node.js 22.12+ |

## Arquitectura y entrenamiento

BetterTile está diseñado como una red neuronal convolucional (CNN) de clasificación de imagen que opera a nivel de casilla, no sobre el tablero completo. El lector JavaScript ayuda a localizar la cuadrícula en la página o en la foto, corrige la perspectiva y expone cada casilla a la red para su clasificación. El modelo devuelve únicamente el campo de colocación de piezas del FEN.

La versión 0.5.1 mantiene los pesos de la versión 0.4 para capturas de pantalla y añade dos redes entrenadas expresamente para desenfoque y compresión a la red de fotos original. El lector admite fotos en ángulo, alineación manual de esquinas, tableros parciales y segundas opciones para casillas ambiguas. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF/DPO; el modelo es de visión pura, no generativo lingüístico.

## Capacidades

- Reconocimiento de posiciones de ajedrez en tableros digitales planos y en fotografías de tableros físicos.
- Clasificación por casilla con salida en notación FEN (solo campo de colocación).
- Detección y corrección de orientación usando piezas y coordenadas impresas.
- Corrección de perspectiva en fotos inclinadas (remapeo de la cuadrícula a 512 x 512).
- Manejo de tableros parciales: marca con interrogantes las casillas no visibles.
- Segundas opciones para casillas ambiguas y puntuaciones de confianza.
- Alineación manual de esquinas (a8, h8, h1, a1) cuando la detección falla.
- Ejecución local en navegador y Node.js vía ONNX Runtime Web / WebAssembly.
- Acepta fotos con desenfoque o compresión gracias a las redes añadidas en 0.5.1.

## Casos de uso

- Conversión de capturas de partidas en línea a posiciones editables: el lector de capturas localiza la cuadrícula y clasifica cada casilla para devolver el FEN, permitiendo reanalizar partidas con Stockfish 19.
- Análisis de partidas sobre tablero físico: fotografiar un tablero con todas las esquinas visibles y obtener el FEN tras corrección de perspectiva.
- Integración en aplicaciones educativas de ajedrez: los alumnos fotografía posiciones de libros o apuntes y la app convierte la imagen en una posición interactiva.
- Digitalización de diagramas de libros o periódicos: el modo captura gestiona tableros planos impresos en páginas.
- Herramientas de accesibilidad o automatización en Node.js: el ejemplo `read.mjs` procesa imágenes en lote desde línea de comandos sin dependencia de servidor.
- Verificación manual en interfaces web: el modo "Align corners" permite corregir detecciones dudosas y revisar la confianza por casilla antes de aceptar el posición.
- Edición de posiciones en un editor web: tras obtener el FEN, el usuario corrige piezas y consulta evaluaciones del motor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados).

| Tarea | Dataset | Métrica | Resultado |
|---|---|---|---|
| Screenshot reader | BetterTile paired screenshots (6.144 páginas sintéticas en escala de grises) | Exact placements in screen order | 6.136 / 6.144 |
| Screenshot reader | BetterTile paired screenshots (6.144 páginas sintéticas) | Exact placements with orientation | 6.085 / 6.144 |
| Photo reader | Chess Board Dataset (88 vistas originales usadas en desarrollo) | Exact placements with orientation | 73 / 88 |

Fuentes declaradas: github.com/advayc/chess-classifier/tree/main/docs/vision/v4 y .../docs/vision/photo/v51.

## Requisitos de hardware

- Pesos muy reducidos: 2,07 MB (captura) y 1,57 MB (foto); en total menos de 4 MB.
- Inferencia posible en CPU de navegador mediante ONNX Runtime Web y WebAssembly; no requiere GPU dedicada.
- Funciona en Node.js 22.12 o superior con `onnxruntime-web@1.27.0` y `sharp@0.35.5`.
- VRAM estimada: no disponible (no requiere GPU; el cómputo es muy ligero).
- GPU recomendadas: no aplica; el modelo está optimizado para ejecución en cliente, no para servidores con acelerador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de reconocimiento de posiciones de ajedrez con las mismas características. No disponible.

## Limitaciones y advertencias

- Una imagen de tablero no establece de quién es el turno, los derechos de enroque, la casilla de captura al paso ni los contadores de jugadas; el FEN devuelto solo cubre la colocación de piezas.
- En ángulos muy inclinados las piezas reales pueden ocultarse entre sí.
- Tableros parciales: las casillas no visibles se marcan con interrogantes y el ejemplo de línea de comandos rechaza posiciones incompletas.
- La licencia es "other" con nombre "bettertile-weight-notes"; es necesario consultar WEIGHTS.md para conocer las condiciones de uso comercial.
- Datos de entrenamiento y composición del dataset no disponibles.
- Métricas declaradas como no verificadas por el autor.
- No se dispone de datos sobre sesgos del clasificador ni sobre su comportamiento en tableros con temas o estilos poco comunes.
- Repositorio de tamaño declarado 0.0 GB, con 0 descargas y 1 like en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advaycc/bettertile-chess-classifier
- Licencia de pesos: https://huggingface.co/advaycc/bettertile-chess-classifier/blob/main/WEIGHTS.md
- Guía de API: https://huggingface.co/advaycc/bettertile-chess-classifier/blob/main/API.md
- Ejemplo de lectura: https://huggingface.co/advaycc/bettertile-chess-classifier/blob/main/examples/read.mjs
- Pesos de captura (screenshot 0.4): https://huggingface.co/advaycc/bettertile-chess-classifier/resolve/main/model/chess-tile-cnn-v4.onnx
- Pesos de foto (photo 0.5.1): https://huggingface.co/advaycc/bettertile-chess-classifier/resolve/main/model/photo-v5-1.onnx
- Repositorio de código y entrenamiento: https://github.com/advayc/chess-classifier/tree/main/packages/bettertile
- Documentación de benchmarks de captura: https://github.com/advayc/chess-classifier/tree/main/docs/vision/v4
- Documentación de benchmarks de foto: https://github.com/advayc/chess-classifier/tree/main/docs/vision/photo/v51
- Informe técnico: https://chess.advay.ca/docs/bettertile-report.pdf
- Aplicación web: https://chess.advay.ca/ y ejemplos https://chess.advay.ca/position?example=photo, ?example=bishop, ?example=tilted, ?example=cropped, ?mode=photo
