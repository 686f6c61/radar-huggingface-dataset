# desert-ant-labs/shapes

## Resumen

Shapes es un modelo de clasificacion de trazos (strokes) desarrollado por desert-ant-labs, disenado para reconocer formas dibujadas a mano alzada con lapiz, dedo, raton o trackpad y ajustarlas a formas geometricas limpias. A diferencia de los modelos de vision por computador convencionales, Shapes opera directamente sobre las coordenadas del trazo (pen-input) en lugar de sobre imagenes rasterizadas, lo que le permite funcionar en dispositivo con latencias muy bajas: segun la model card, reconoce un trazo en 0,66 ms en un iPhone 17 Pro.

El modelo reconoce formas como circulos, cajas, rombos, estrellas, corazones, nubes, flechas y conectores, dibujadas en uno o varios trazos, ademas de seis marcas (check, cruz, mas, corchete, zigzag y garabato). Devuelve cada forma en coordenadas de lienzo, con los puntos y tamanos necesarios para redibujarla. Se distribuye como SDK multiplataforma (iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node) a traves de la libreria `desert-ant`, con builds nativos y en WebAssembly.

Su relevancia actual radica en que resuelve un problema de interaccion en aplicaciones de tinta digital y dibujo (PencilKit, canvas web, apps de notas) sin depender de la nube ni de modelos de vision pesados, con integracion directa en el gestor de undo/redo y soporte de snapping en vivo durante el trazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion de trazos; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera sobre secuencias de puntos de trazo, no sobre texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada basada en trazos, no en texto) |
| Licencia | desert-ant-labs-source-available (source-available, enlace: https://license.desertant.com/) |
| Formato de pesos | no disponible (pesos versionados en el repo, tag v2.3.0; tamano del repo 0,0 GB) |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Pipeline | image-classification |
| Libreria | desert-ant |
| Version de pesos | v2.3.0 |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo (tipo de red, numero de capas o parametros) ni sobre el proceso de entrenamiento (datos, numero de ejemplos, tecnicas de aumento o ajuste fino). Lo que si se documenta es la interfaz de inferencia: el modelo recibe una o varias secuencias de puntos (`Stroke`) en orden de dibujo, opcionalmente con marcas de tiempo en milisegundos, y devuelve una forma categorizada con sus puntos y tamanos en coordenadas de lienzo.

El sistema incorpora logica geometrica determinista adicional sobre la salida del modelo: redondeo de rotacion a pasos de 15 grados, ajuste de lineas y bordes a los ejes cuando estan a menos de 5 grados de horizontal o vertical, conversion de cajas casi cuadradas en cuadrados, elipses casi circulares en circulos y poligonos casi regulares en regulares. Tambien impone restricciones geometricas en marcas compuestas (las dos lineas de un mas o una cruz se encuentran en angulo recto con brazos iguales si son similares en longitud; la espina de un corchete es recta y sus extremos cuadrados; la esquina de un check es recta). En plataformas Apple, `Shape.path` devuelve un `CGPath`; `Shape.paths(samples:)` devuelve polilineas para cualquier forma.

## Capacidades

- Reconocimiento de formas dibujadas a mano alzada: circulos, cajas, rombos, estrellas, corazones, nubes, flechas y conectores, en uno o varios trazos.
- Reconocimiento de seis marcas: check, cruz, mas, corchete, zigzag y garabato.
- Entrada mediante lapiz, dedo, raton o trackpad, con puntos opcionalmente temporizados.
- Salida en coordenadas de lienzo: puntos, tamanos y polilineas listas para dibujar; `CGPath` en Apple.
- Opciones de control: `rotation` (`.snapped`, `.upright`, `.free`), `kinds` (filtrar tipos reconocidos), `minimumConfidence` (umbral de confianza) e `isFinished` (modo preview durante el trazo).
- Snapping en vivo en PencilKit (iOS y visionOS) mediante `enableShapeSnapping()`, con preview al pausar el trazo y reemplazo del trazo al levantar el lapiz.
- Integracion con el gestor de undo/redo del canvas.
- Borrado por garabato: el SDK elimina los trazos contenidos en el hull del garabato.
- Agrupacion automatica de trazos: los trazos dibujados sin pausa mayor que `strokeGap` (1 s por defecto) se leen como una unidad.
- Ejecucion en dispositivo: nativo en Apple/Android/escritorio y mediante Ant Kernels en WebAssembly para navegador; build nativo precompilado para Node (linux-x64, linux-arm64, darwin-arm64).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Aplicaciones de notas y dibujo en iPad: con `enableShapeSnapping()` en un canvas PencilKit, el usuario dibuja una caja o un circulo aproximado y el SDK lo sustituye por la forma limpia al levantar el lapiz, registrando el cambio en el undo manager. Es adecuado porque la latencia de 0,66 ms por trazo permite preview en vivo sin degradar la sensacion de escritura.
- Pizarras colaborativas en navegador: el build WebAssembly (Ant Kernels) permite reconocer y ajustar formas en el cliente sin envio de datos al servidor, usando la misma API que en nativo.
- Diagramacion rapida en apps de productividad: reconocimiento de conectores y flechas con `Shape.arrowheads(length:)` para generar uniones entre nodos dibujados a mano, con opcion `.upright` para alinear cajas y elipses a los ejes.
- Gestion de tareas en apps de lista: las marcas check y cruz se reconocen como gestos independientes y la app decide su efecto (marcar un item o rechazar un paso), lo que permite interaccion gestual sobre listas sin botones.
- Borrado gestual en editores de tinta: el garabato devuelve un hull que el SDK usa para eliminar los trazos cubiertos, integrandose en el flujo de undo/redo del canvas.
- Herramientas de anotacion en escritorio (Linux, Windows, macOS): el SDK nativo permite snapping de formas en apps de captura de pantalla o edicion de imagenes con raton o trackpad, sin dependencias de red.
- Procesado por lotes en servidor Node: el subpath `/native` permite clasificar trazos almacenados (por ejemplo, para normalizar diagramas dibujados en formularios o encuestas) con builds precompilados para linux-x64, linux-arm64 y darwin-arm64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la latencia de reconocimiento de un trazo: 0,66 ms en un iPhone 17 Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo esta disenado para ejecucion en dispositivo (on-device) y la model card no publica el tamano de los pesos ni el consumo de memoria; el tamano del repositorio en Hugging Face es de 0,0 GB, lo que sugiere pesos muy pequenos, pero no se confirma.
- GPU recomendadas: no aplica segun la documentacion; la inferencia es en CPU/NPU del dispositivo. En Apple se menciona Core ML en las etiquetas del repositorio.
- Cabe en GPU de consumo: no disponible; el modelo no se presenta como modelo para GPU de escritorio sino como SDK embebido.
- Opciones de despliegue: Swift Package Manager (producto `Shapes`), Kotlin via BOM `ai.desertant:bom:7.0.3`, npm `@desert-ant-labs/shapes` (navegador, WebAssembly) y `@desert-ant-labs/shapes/native` (Node, linux-x64, linux-arm64, darwin-arm64). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0,66 ms por trazo en iPhone 17 Pro; no se publican cifras para otras plataformas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de reconocimiento de formas basado en trazos ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de error ni riesgos de alucinacion; al ser un clasificador de formas, el fallo tipico seria devolver `nil` o una forma incorrecta cuando el trazo no se parece a ninguna categoria.
- Con `isFinished` en `true` (valor por defecto), un contorno incompleto (por ejemplo, una caja sin un lado) devuelve `nil`; para previews durante el trazo hay que pasar `false`.
- El reconocimiento de formas compuestas depende de la agrupacion de trazos: los trazos separados por pausas mayores que `strokeGap` (1 s por defecto) se tratan como dibujos distintos, lo que puede afectar a un mas o una cruz dibujados en dos trazos con pausa.
- Las opciones `rotation` distintas de `.free` modifican la forma dibujada (redondeo a 15 grados, alineacion a ejes, regularizacion de cuadrados, circulos y poligonos); si la app necesita preservar el trazo original debe usarse `.free`.
- La licencia es `desert-ant-labs-source-available`, no una licencia open source estandar; las condiciones de uso comercial deben consultarse en https://license.desertant.com/ antes de integrar el SDK en produccion.
- El repositorio de Hugging Face no incluye idiomas soportados ni documentacion de arquitectura; la documentacion tecnica completa esta en el repositorio `Desert-Ant-Labs/desert-ant-core` de GitHub, y la model card advierte de que se genera desde alli y puede sobrescribirse.
- La API mostrada en la model card esta truncada al final (ejemplo de JavaScript incompleto), por lo que los detalles exactos de esa llamada deben verificarse en la documentacion oficial.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/shapes
- Pesos v2.3.0: https://huggingface.co/desert-ant-labs/shapes/tree/v2.3.0
- Demo: https://desertant.com/models/shapes/
- Licencia: https://license.desertant.com/
- Repositorio core (Swift/Kotlin/JS): https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
