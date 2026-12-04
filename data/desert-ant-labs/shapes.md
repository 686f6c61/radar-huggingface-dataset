# desert-ant-labs/shapes

## Resumen

Shapes es un modelo de clasificación de imágenes especializado en el reconocimiento de formas dibujadas a mano alzada con lápiz, dedo, ratón o trackpad. Lo desarrolla Desert Ant Labs y se distribuye como un modelo LiteRT/TFLite optimizado para inferencia en el dispositivo (on-device), con integraciones nativas para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Su función principal es la de "snapping": tomar un trazo aproximado de un círculo, cuadrado, rombo, estrella, corazón, nube, flecha o conector y devolver la forma geométrica limpia correspondiente, en coordenadas de lienzo listas para dibujar.

A diferencia de un modelo de lenguaje, Shapes es un clasificador compacto de trazos (pen-input) pensado para aplicaciones de dibujo y toma de notas. Reconoce también seis marcas gestuales (check, cruz, más, corchete, zigzag y garabato) que la aplicación puede asociar a acciones como tachar un elemento o borrar lo que cubre el garabato. La latencia declarada es de 0,92 ms por trazo en un iPhone 16 Pro, lo que lo hace apto para previsualización en vivo mientras el usuario dibuja.

El modelo se publica bajo licencia propietaria "source-available" de Desert Ant Labs, con pesos en formato LiteRT/TFLite y versiones etiquetadas (v2.2.0). Su relevancia actual reside en que cubre una necesidad muy concreta de las apps de tinta digital (PencilKit, stylus, canvas web) con un modelo muy ligero y multiplataforma, aunque no es un modelo de propósito general ni compite con los grandes modelos multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de trazos, empaquetada en LiteRT/TFLite (detalles internos de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación, no secuencial generativo) |
| Tipos de cuantizacion | no disponible (pesos distribuidos como LiteRT/TFLite, presumiblemente optimizados para on-device; no se detallan variantes) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | desert-ant-labs-source-available (propietaria, enlace en license.desertant.com) |
| Formato de pesos | LiteRT / TFLite (repo de 0,0 GB, pesos en la rama v2.2.0) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (número de capas, tipo de encoder, mecanismo de atención o entrenamiento). Lo que sí se documenta es el formato de despliegue: el modelo se distribuye como artefacto LiteRT/TFLite y se ejecuta mediante Core ML en Apple y LiteRT en el resto de plataformas, con bindings nativos en Swift, Kotlin y JavaScript. La entrada es una secuencia de trazos (puntos con coordenadas y, opcionalmente, marcas de tiempo en milisegundos) y la salida es una forma tipada: rectángulo con cuatro esquinas, flecha con extremos y cabezas, más con dos segmentos, garabato con envolvente convexa (hull), o `nil` si no se reconoce ninguna forma.

El modelo incorpora lógica geométrica de post-proceso más allá de la clasificación pura: redondeo de rotación a pasos de 15°, alineación de líneas y bordes a los ejes cuando están a menos de 5° de la horizontal o vertical, ajuste de cuadrados casi cuadrados a cuadrados exactos, elipses casi circulares a círculos y polígonos casi regulares a regulares. También admite un modo de previsualización (`isFinished = false`) para reconocer mientras el trazo sigue en curso, y un umbral de confianza mínimo (`minimumConfidence`) configurable. No se han publicado datos sobre el corpus de entrenamiento, número de muestras ni si hubo ajuste fino con RLHF u otras técnicas.

## Capacidades

- Reconocimiento y snapping de formas dibujadas a mano: círculo, cuadrado/rectángulo, rombo, estrella, corazón, nube, flecha y conector.
- Reconocimiento de formas dibujadas en uno o varios trazos (por ejemplo, un más trazado con dos trazos).
- Detección de seis marcas gestuales: check, cruz, más, corchete, zigzag y garabato.
- Devolución de geometría limpia en coordenadas de lienzo: puntos, tamaños, esquinas, extremos y cabezas de flecha.
- Generación de polilíneas (`Shape.paths`) y, en Apple, `CGPath` para dibujar la forma resultante.
- Control de rotación: modos `snapped` (por defecto), `upright` y `free`.
- Filtrado por tipos de forma (`kinds`) para desactivar garabato o flecha según la app.
- Umbral de confianza configurable para aceptar o rechazar un reconocimiento.
- Modo de previsualización en vivo durante el trazo (`isFinished = false`).
- Integración con PencilKit mediante `enableShapeSnapping()`, con previsualización al pausar y sustitución del trazo al levantar el lápiz, incluyendo gestión de undo/redo.
- Entrada con lápiz, dedo, ratón o trackpad; entrada con marcas de tiempo por punto o sin ellas.
- Ejecución on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

## Casos de uso

- Aplicaciones de dibujo y sketching: el modelo permite que el usuario dibuje un círculo aproximado y la app lo sustituya por un círculo limpio, con latencia de 0,92 ms por trazo, lo que hace viable la previsualización en vivo mientras el lápiz se mueve.
- Toma de notas con stylus: al dibujar un diagrama de flujo, las cajas, rombos y flechas se convierten en formas geométricas precisas, lo que mejora la legibilidad de las notas y permite exportarlas a formatos vectoriales.
- Pizarras colaborativas y whiteboards web: integración vía `@desert-ant-labs/shapes` en el navegador para snapping de formas dibujadas con ratón o trackpad, sin enviar los trazos al servidor.
- Gestión de tareas en apps de productividad: el reconocimiento de check y cruz permite que el usuario tache o marque elementos dibujando un gesto sobre ellos, y el garabato sirve como gesto de borrado sobre la envolvente que cubre.
- Anotación sobre documentos y PDF: los corchetes y llaves reconocidos pueden asociarse a comentarios o resaltados, y las flechas y conectores a relaciones entre elementos anotados.
- Editores de diagramas y herramientas educativas: el reconocimiento de conectores y flechas en varios trazos facilita la creación rápida de esquemas en clases o sesiones de brainstorming, con corrección automática de alineación a los ejes.
- Apps de accesibilidad: al admitir entrada por dedo, ratón y trackpad además de lápiz, el snapping de formas reduce la precisión motora necesaria para dibujar figuras geométricas reconocibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es la latencia de reconocimiento: 0,92 ms por trazo en un iPhone 16 Pro.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para ejecución on-device y el repositorio ocupa 0,0 GB, por lo que el consumo de memoria es muy reducido.
- GPU recomendadas: no aplica en el sentido habitual; se ejecuta en CPU/GPU/NPU del dispositivo mediante LiteRT y Core ML.
- Cabe en dispositivos consumer: sí, por diseño; el autor cita un iPhone 16 Pro como referencia de latencia, y las plataformas soportadas incluyen móvil, escritorio y navegador.
- Opciones de despliegue: SDK nativo de Desert Ant Labs (Swift Package para Apple, artefacto Maven `ai.desertant:shapes` para Android, paquete npm `@desert-ant-labs/shapes` para navegador y Node), con LiteRT como runtime subyacente y Core ML en Apple.
- Latencia y throughput: 0,92 ms por trazo en iPhone 16 Pro según el autor; no se han publicado cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Shapes (Desert Ant Labs) | Clasificador de trazos on-device | no disponible | no aplica | source-available propietaria | LiteRT/TFLite, Core ML, SDK multiplataforma |
| Modelos de reconocimiento de formas geométricas basados en reglas (p. ej. recognizers de $1/$N) | Algorítmico, no neuronal | no aplica | no aplica | variable (a menudo MIT) | Librerías ligeras en cualquier lenguaje |
| Clasificadores de sketch tipo QuickDraw | Red neuronal de clasificación | no disponible | no aplica | variable | TensorFlow Lite / JS |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación anterior es cualitativa y se basa en la categoría funcional, no en resultados medidos.

## Limitaciones y advertencias

- Modelo especializado: solo reconoce las formas y marcas documentadas; no es un modelo de propósito general ni procesa lenguaje, audio o imágenes naturales.
- Sesgos: no se han publicado análisis de sesgos; al depender de trazos humanos, el rendimiento puede variar según el estilo de dibujo, la velocidad y el dispositivo de entrada.
- Alucinación: el modelo puede devolver una forma con alta confianza cuando el trazo es ambiguo; el parámetro `minimumConfidence` y la comprobación de `isFinished` mitigan parcialmente este riesgo, pero no lo eliminan.
- Comportamiento dependiente de la configuración: el snapping de rotación, la alineación a ejes y los ajustes geométricos alteran la forma dibujada; con `rotation = .free` se conserva el trazo original, pero se pierden las correcciones.
- Limitaciones de idioma: no aplica, pero el modelo no ofrece soporte lingüístico de ningún tipo.
- Licencia: la licencia "desert-ant-labs-source-available" es propietaria y no equivale a una licencia de código abierto; es necesario revisar los términos en license.desertant.com antes de un uso comercial o de redistribución.
- Producción: el modelo se distribuye a través del SDK de Desert Ant Labs, lo que introduce una dependencia de proveedor; la versión de pesos debe fijarse explícitamente (v2.2.0) para evitar cambios de comportamiento.
- Compatibilidad: las integraciones nativas cubren las plataformas listadas, pero el rendimiento fuera de Apple no está cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/shapes
- Pesos v2.2.0: https://huggingface.co/desert-ant-labs/shapes/tree/v2.2.0
- Demo: https://desertant.com/models/shapes/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
