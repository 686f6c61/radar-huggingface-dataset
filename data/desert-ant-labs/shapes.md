# desert-ant-labs/shapes

## Resumen

Shapes es un modelo de reconocimiento de formas dibujadas a mano alzada, desarrollado por Desert Ant Labs dentro de su SDK `desert-ant-core`. No es un modelo generativo, sino un clasificador ligero que convierte trazos imperfectos de lápiz, dedo, ratón o trackpad en geometrías limpias: círculos, rectángulos, rombos, estrellas, corazones, nubes, flechas y conectores, además de seis marcas (check, cruz, más, corchete, zigzag y garabato). El modelo está pensado para ejecutarse completamente en el dispositivo, sin red.

La relevancia de Shapes no viene de sus parámetros (no se publican ni el tamaño ni la arquitectura interna), sino de su despliegue: la model card indica una latencia de reconocimiento de 0,66 ms por trazo en un iPhone 17 Pro y distribución multiplataforma vía Swift, Kotlin y JavaScript/WebAssembly/Node. Está integrado con PencilKit en iOS y visionOS y con gestores de undo nativos.

El modelo se distribuye bajo licencia `desert-ant-labs-source-available` (no open source clásica), con pesos versionados (v2.3.0) y una librería propia `desert-ant`, lo que condiciona su uso comercial y su integración fuera del ecosistema del SDK.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo real que hay tras el SDK no se documenta en la información proporcionada) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se especifica si es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación por trazo, no secuencial) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de entrada visual/gestual, no textual) |
| Licencia | `desert-ant-labs-source-available` (license link: https://license.desertant.com/) |
| Formato de pesos | No disponible (el repositorio de Hugging Face registra tamaño 0.0 GB; los binarios se distribuyen vía paquetes Swift, Kotlin BOM y npm) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de red, número de capas, tamaño de las representaciones ni proceso de entrenamiento). Lo único documentado a nivel técnico es el contrato de inferencia: el reconocedor recibe uno o varios `Stroke` (secuencias ordenadas de `Point`, opcionalmente con marcas temporales en milisegundos) y devuelve una de las formas reconocidas con geometría en coordenadas de canvas, o `null` si el trazo no corresponde a ninguna forma.

Sí se detalla el postprocesado geométrico que aplica el SDK, que no es parte de la red pero condiciona la salida: `rotation: .snapped` redondea la rotación a pasos de 15° y ajusta a horizontal/vertical las líneas a ±5°; `.upright` fuerza la alineación a ejes; `.free` preserva la rotación original. El SDK además normaliza cajas casi cuadradas a cuadrados, elipses casi circulares a círculos y polígonos casi regulares a regulares, alinea los brazos de un más o una cruz a 90° con longitudes igualadas si son próximas, y endereza la espina de un corchete. En iOS y visionOS, `enableShapeSnapping()` activa el snapping en vivo en un canvas de PencilKit con agrupación de trazos por lapsos inferiores a `strokeGap` (1 s por defecto) y registra cada cambio en el undo manager.

No hay información sobre dataset de entrenamiento, número de tokens (no aplica en sentido estricto), procesos de RLHF/DPO ni innovaciones como decodificación especulativa.

## Capacidades

- Reconocimiento de formas planas: círculo, rectángulo, rombo, estrella, corazón, nube, flecha y conector.
- Reconocimiento de seis marcas: check, cruz, más, corchete, zigzag y garabato.
- Entrada multimodal de gesto: pluma (Apple Pencil), dedo, ratón y trackpad.
- Dibujo en uno o varios trazos; agrupación automática por pausas del usuario.
- Salida con coordenadas: puntos y medidas para dibujar la forma resultante (por ejemplo, las cuatro esquinas de una caja), `paths()` como polilíneas y `arrowheads(length:)` para las puntas de flecha; en plataformas Apple, `CGPath` vía `Shape.path`.
- Modos de rotación: `.snapped`, `.upright` y `.free`.
- Filtrado por `minimumConfidence` y por conjunto de `kinds` habilitados (se puede desactivar `.scribble` o `.arrow`).
- Modo de finalización: `isFinished: true` (por defecto, para el momento en que se levanta la pluma) o `false` (vista previa durante el trazo).
- Interpretación de gesto de borrado: `scribble` devuelve la envolvente (`hull`) de la zona a eliminar.
- Ejecución on-device: el build de navegador corre sobre Ant Kernels en WebAssembly; Node usa un subpath `/native` con binarios precompilados para linux-x64, linux-arm64 y darwin-arm64.
- Plataformas declaradas: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- No soporta tool calling, agentes ni generación de texto: es un clasificador.

## Casos de uso

- Aplicaciones de notas y pizarras: integración directa en canvas PencilKit con `enableShapeSnapping()` para que el usuario dibuje y el SDK sustituya el trazo por la forma limpia al levantar la pluma. Es adecuado porque el snapping se registra en el undo manager nativo y no requiere red.
- Herramientas de diagramación en navegador: usando el build de WebAssembly de `@desert-ant-labs/shapes`, un editor web convierte cajas, rombos, flechas y conectores dibujados con ratón o trackpad en elementos vectoriales con `paths()`.
- Reconocimiento de marcas en formularios o checklists: las seis marcas permitidas (check, cruz, más, corchete, zigzag, garabato) se mapean a acciones de la app, por ejemplo marcar un ítem como hecho o rechazar un paso, algo útil en apps de inspección o tareas que se manejan con pluma.
- Edición y borrado por gesto: el SDK devuelve la envolvente de un garabato para eliminar todo lo que queda dentro, simplificando interfaces de edición sin cubos de borrado explícitos.
- Streaming a baja latencia y previsualización: llama al SDK en cada paso de la pluma para ver la forma inferida antes de soltar. La latencia declarada de 0,66 ms por trazo en un iPhone 17 Pro hace viable refrescar la previsualización a velocidad de dibujo.
- Apps de escritura manual con inferencia local: bibliotecas que necesitan usar el reconocedor sin depender de un servicio. Funciona con la instalación por paquetes nativos o WebAssembly.
- Pipelines de Node o backend ligero para validación de sketches: el subpath `/native` permite correr el mismo reconocedor en linux-x64, linux-arm64 o darwin-arm64 para procesar trazos ya digitalizados.
- Integración en un editor de documentos técnicos: transformar bocetos de esquemas o flujos en figuras vectoriales editables dentro del propio editor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la latencia de reconocimiento de 0,66 ms por trazo en un iPhone 17 Pro, reportada por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni formato de pesos).
- Ejecución en dispositivo: el objetivo declarado es on-device; la latencia de referencia (0,66 ms/trazo en iPhone 17 Pro) indica un modelo muy ligero, ejecutable en CPU/móvil.
- GPU dedicada: no disponible; no se documentan requisitos de GPU.
- ¿Cabe en GPU de consumo? No disponible por la ausencia de especificación de parámetros.
- Backends de despliegue:
  - Swift Package Manager (`desert-ant-core` desde 7.1.1, producto `Shapes`).
  - Kotlin/Android (BOM `ai.desertant:bom:7.1.1`, artefacto `ai.desertant:shapes`).
  - npm (`@desert-ant-labs/shapes`), con build de navegador en WebAssembly y subpath `/native` para Node precompilado en linux-x64, linux-arm64 y darwin-arm64.
- Servidores de inferencia tipo vLLM, llama.cpp, Ollama o TGI: no aplican ni están documentados.
- Throughput: no disponible; solo latencia por trazo en el dispositivo de referencia.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Se trata de un reconocedor de formas on-device integrado en un SDK propietario, sin benchmarks públicos comparativos, por lo que no es posible contrastarlo con alternativas por número de parámetros, contexto ni mediciones.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| desert-ant-labs/shapes | No disponible | No aplica | 0,66 ms por trazo en iPhone 17 Pro (dato del autor); sin benchmarks | `desert-ant-labs-source-available` | HF + paquetes Swift, Kotlin y npm |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay información pública sobre sesgos; al ser un clasificador geométrico sobre trazos, el modo de fallo relevante es la clasificación errónea de formas ambiguas, no el sesgo de contenido.
- Riesgo de falsos positivos/negativos en la clasificación: la model card contempla `minimumConfidence` y la comprobación geométrica propia del SDK para mitigarlos, pero no documenta tasas de acierto.
- Sin `isFinished: true`, un contorno incompleto (por ejemplo, una caja a la que le falta un lado) devuelve `null`; el modo de vista previa requiere pasar `false` explícitamente.
- Limitaciones de rotación: con `.snapped` o `.upright` el resultado no coincide con lo dibujado, y con `.free` no se aplican las normalizaciones geométricas (cuadrado, círculo, polígono regular, brazos iguales).
- El agrupado de trazos depende de `strokeGap` (1 s por defecto); dibujos con pausas más largas se interpretan como formas separadas.
- Restricciones de licencia: la licencia `desert-ant-labs-source-available` no es open source estándar; cualquier uso comercial debe revisarse en https://license.desertant.com/. No se documentan derechos de redistribución ni de uso en producción en la información disponible.
- El repositorio de HF tiene un tamaño de 0.0 GB, por lo que los pesos no están disponibles como ficheros sueltos en ese espacio: el acceso a la inferencia se articula a través de los paquetes del SDK.
- La documentación de la model card se genera automáticamente desde `docs/models/shapes.md` del repositorio `desert-ant-core`, por lo que puede cambiar sin versionado semántico visible en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/shapes
- Pesos v2.3.0: https://huggingface.co/desert-ant-labs/shapes/tree/v2.3.0
- Demo: https://desertant.com/models/shapes/
- Licencia: https://license.desertant.com/
- Repositorio del SDK (`desert-ant-core`): https://github.com/Desert-Ant-Labs/desert-ant-core
- Instalación Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Instalación Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Instalación JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
