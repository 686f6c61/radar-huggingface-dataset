# desert-ant-labs/shapes

## Resumen

Shapes es un modelo de clasificacion de trazos (strokes) disenado para reconocer y ajustar formas dibujadas a mano alzada sobre pantallas tactiles, con lapiz digital, raton o trackpad. Lo desarrolla Desert Ant Labs y se distribuye a traves de su SDK multiplataforma (desert-ant-core), con soporte para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. El modelo no es un LLM ni un modelo de vision generalista: es un clasificador compacto de entrada de lápiz que convierte trazos ruidosos en geometria limpia (circulos, rectangulos, rombos, estrellas, corazones, nubes, flechas, conectores y marcas como checks, cruces, signos mas, corchetes, zigzags y garabatos).

La relevancia practica esta en su latencia: segun la model card, reconoce un trazo en 0,92 ms en un iPhone 16 Pro, lo que permite snapping en tiempo real mientras el usuario dibuja. Ademas, el modelo devuelve coordenadas de lienzo (puntos y tamanos) listos para renderizar, no solo una etiqueta de clase. La libreria declarada en Hugging Face es `litert`, y el pipeline es `image-classification`, aunque la entrada real son secuencias de puntos de trazo.

El modelo se publica bajo una licencia propia denominada `desert-ant-labs-source-available`, distinta de las licencias open source estandar, por lo que su uso comercial requiere revisar los terminos enlazados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de trazos; no se detalla si es red neuronal, arbol o modelo hibrido) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada basada en trazos, no en tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es independiente del idioma) |
| Licencia | desert-ant-labs-source-available (license_link: https://license.desertant.com/) |
| Formato de pesos | no disponible (repo de 0.0 GB; se distribuye via SDK y paquetes Swift, Kotlin y npm) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. La model card describe el comportamiento funcional (reconocimiento de formas y marcas a partir de secuencias de puntos con marcas de tiempo opcionales en milisegundos), pero no especifica si se trata de una red neuronal convolucional, un transformer ligero, un modelo basado en geometria o un hibrido.

Tampoco se detallan el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO, que por otra parte no encajan con una tarea de clasificacion de trazos. Lo que si se documenta es el pipeline de inferencia: el modelo recibe uno o varios trazos (con puntos y, opcionalmente, tiempos), aplica opciones de rotacion (`snapped`, `upright`, `free`), filtrado por tipos (`kinds`), umbral de confianza minimo (`minimumConfidence`) y estado de finalizacion (`isFinished`), y devuelve una forma tipada con sus puntos, tamanos y polilineas asociadas. En navegador se ejecuta sobre los denominados Ant Kernels en WebAssembly; en Node se ofrece un subpath nativo con binarios precompilados para linux-x64, linux-arm64 y darwin-arm64.

## Capacidades

- Reconocimiento de formas geometricas dibujadas a mano: circulos, elipses, rectangulos, cuadrados, rombos, estrellas, corazones, nubes, flechas y conectores.
- Reconocimiento de marcas: check, cruz, signo mas, corchete, zigzag y garabato (scribble), este ultimo util para gestos de borrado.
- Ajuste geometrico (snapping): redondeo de rotacion a pasos de 15 grados y alineacion de lineas y bordes a ejes cuando estan a menos de 5 grados de la horizontal o vertical.
- Normalizacion de formas cercanas a regulares: un rectangulo casi cuadrado se ajusta a cuadrado, una elipse casi circular a circulo y un poligono casi regular a regular.
- Soporte de dibujo en uno o varios trazos (por ejemplo, un signo mas dibujado en dos trazos se reconoce como tal).
- Entrada con lapiz, dedo, raton o trackpad; opcionalmente con marcas de tiempo por punto.
- Salida en coordenadas de lienzo con puntos, tamanos y polilineas (`Shape.paths`, `Shape.arrowheads`, `Shape.path` como `CGPath` en Apple).
- Integracion con PencilKit en iOS y visionOS mediante `enableShapeSnapping()`, con vista previa en pausa, reemplazo del trazo al levantar el lapiz y soporte de undo/redo.
- Ejecucion en dispositivo (on-device) en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

## Casos de uso

- Aplicaciones de notas manuscritas: al dibujar un diagrama con lapiz o dedo, el SDK ajusta circulos, cajas y flechas a formas limpias en el momento de levantar el trazo, lo que mejora la legibilidad de las notas sin postprocesado manual.
- Pizarras colaborativas y herramientas de brainstorming: los conectores y flechas se reconocen y snapping en tiempo real, de modo que los diagramas de flujo dibujados a mano mantienen una apariencia consistente entre usuarios y sesiones.
- Herramientas de diseno de interfaces (wireframing): un rectangulo dibujado a mano se convierte en un rectangulo alineado a ejes, util para bocetos rapidos de pantallas y componentes antes de pasar a una herramienta vectorial.
- Gestion de tareas con gestos: el reconocimiento de check y cruz permite implementar interacciones como marcar un elemento como completado o rechazar un paso directamente sobre la lista, sin botones adicionales.
- Borrado por garabato: el modelo devuelve el hull del garabato, lo que permite eliminar los trazos contenidos en esa region como gesto de borrado natural en apps de dibujo.
- Anotacion sobre documentos o PDF: subrayados, corchetes y marcas (check, cruz, mas) dibujados sobre un documento se clasifican y se convierten en anotaciones estructuradas con coordenadas, utiles en apps de revision y correccion.
- Educacion y ejercicios interactivos: en apps de matematicas o geometria, el alumno dibuja una figura y el modelo la ajusta a la forma canonica, lo que facilita la correccion automatica y la comparacion con la solucion esperada.
- Integracion en pipelines de servidor (Node): el subpath `/native` permite procesar trazos enviados desde clientes en linux-x64, linux-arm64 o darwin-arm64, por ejemplo para normalizar bocetos antes de almacenarlos o renderizarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado por el autor es la latencia de reconocimiento de un trazo: 0,92 ms en un iPhone 16 Pro. No se detallan tasas de acierto, matrices de confusion ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecucion en dispositivo y el tamano del repo en Hugging Face es de 0.0 GB, lo que sugiere un artefacto muy pequeno, pero no se publican cifras de memoria.
- GPU recomendadas: no aplica en el sentido habitual; el despliegue objetivo son dispositivos moviles y de escritorio con CPU/NPU, no GPUs de centro de datos.
- Cabe en hardware consumer: si, por diseno (on-device en iPhone, Android, macOS, Windows, Linux y navegador). No se especifican modelos concretos de dispositivo mas alla del iPhone 16 Pro citado para la latencia.
- Opciones de despliegue: SDK nativo Swift (Swift Package Manager), Kotlin (Android, via BOM `ai.desertant:bom:7.0.1`), JavaScript/TypeScript en navegador (WebAssembly sobre Ant Kernels) y Node (`@desert-ant-labs/shapes/native` con binarios para linux-x64, linux-arm64 y darwin-arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 0,92 ms por trazo en iPhone 16 Pro segun el autor; no se publican datos de throughput ni latencias en otras plataformas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El autor no publica comparativas con alternativas de reconocimiento de formas (por ejemplo, bibliotecas de reconocimiento de gestos o clasificadores de sketches), ni se aportan metricas que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| desert-ant-labs/shapes | no disponible | no aplica | 0,92 ms/trazo en iPhone 16 Pro (unico dato) | desert-ant-labs-source-available | Hugging Face, SDK Swift/Kotlin/npm |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican datos sobre sesgos; al tratarse de un clasificador de trazos, el riesgo de sesgo depende de la distribucion de estilos de dibujo del dataset de entrenamiento, que no se documenta.
- Riesgo de clasificacion erronea: el modelo puede devolver `nil` (no es una forma) o una forma distinta a la pretendida; el autor expone un parametro `minimumConfidence` para filtrar, pero no se publican tasas de error.
- Dependencia de la configuracion: el comportamiento cambia con las opciones `rotation`, `kinds` e `isFinished`; por ejemplo, con `isFinished: true` un contorno incompleto (una caja sin un lado) devuelve `nil`, lo que puede sorprender en integraciones.
- Limitaciones de contexto e idioma: no aplica en el sentido de ventana de texto, pero el modelo no procesa texto ni imagenes raster; solo secuencias de puntos de trazo.
- Restricciones de licencia: la licencia `desert-ant-labs-source-available` no es una licencia open source estandar; el uso comercial y la redistribucion deben verificarse en https://license.desertant.com/ antes de integrar el modelo en produccion.
- Caveat de produccion: la model card indica que el README se genera desde `docs/models/shapes.md` en el repositorio `Desert-Ant-Labs/desert-ant-core`, por lo que los cambios en Hugging Face pueden sobrescribirse; conviene fijar una version concreta de pesos (por ejemplo, la etiqueta `v2.3.0`) y del SDK.
- Plataformas de servidor limitadas: el subpath nativo de Node solo cubre linux-x64, linux-arm64 y darwin-arm64; no se mencionan binarios para Windows en ese modo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/shapes
- Pesos version v2.3.0: https://huggingface.co/desert-ant-labs/shapes/tree/v2.3.0
- Demo: https://desertant.com/models/shapes/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Documentacion de origen de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core (ruta `docs/models/shapes.md`)
