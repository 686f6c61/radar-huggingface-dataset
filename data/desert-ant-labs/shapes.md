# desert-ant-labs/shapes

## Resumen

Shapes es un modelo de clasificación de imágenes especializado en el reconocimiento de formas dibujadas a mano alzada, desarrollado por Desert Ant Labs. A diferencia de los modelos de lenguaje o de visión general, Shapes resuelve un problema muy concreto y acotado: tomar los trazos de un usuario (con lápiz, dedo, ratón o trackpad) y convertirlos en formas geométricas limpias (círculos, cuadrados, rombos, estrellas, corazones, nubes, flechas, conectores) o en marcas semánticas (check, cruz, más, corchete, zigzag, garabato). El modelo devuelve la forma reconocida en coordenadas de lienzo, lista para ser dibujada o interpretada por la aplicación anfitriona.

La relevancia de Shapes radica en su enfoque on-device y multiplataforma: se distribuye como artefacto LiteRT/TFLite (con soporte para Core ML en Apple) y está pensado para ejecutarse localmente en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Según la model card, reconoce un trazo en 0,92 ms en un iPhone 16 Pro, lo que lo hace apto para interacción en tiempo real durante el dibujo (previsualización al pausar el trazo y snapping al levantar el lápiz).

No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto, ya que no es un modelo generativo de texto sino un clasificador de trazos. La ficha se limita a los datos publicados en la model card y en los enlaces oficiales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de trazos; artefacto LiteRT/TFLite, con soporte Core ML en Apple) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de trazos, no generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural; reconoce formas y marcas) |
| Licencia | desert-ant-labs-source-available (licencia propia, enlace: https://license.desertant.com/) |
| Formato de pesos | LiteRT/TFLite; Core ML en plataformas Apple; pesos versionados v2.2.0 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de red, capas, mecanismos de atención o convoluciones) ni sobre el dataset de entrenamiento, el número de muestras, la composición de los trazos o si se emplearon técnicas de aumento de datos. La model card solo indica que se trata de un modelo de clasificación de imágenes (pipeline `image-classification`) empaquetado como artefacto LiteRT/TFLite, con integración nativa en Core ML para plataformas Apple y soporte para PencilKit en iOS y visionOS.

La innovación técnica destacable, según la documentación, es la integración de snapping en tiempo real: el SDK puede previsualizar la forma reconocida cuando el usuario pausa a mitad de trazo y sustituir el trazo por la forma limpia al levantar el lápiz, registrando cada cambio en el gestor de deshacer del lienzo. También se documenta el parámetro `strokeGap` (1 s por defecto) para agrupar trazos dibujados sin pausa, de modo que un «más» dibujado en dos trazos se reconozca como una sola forma. No se detalla si hubo RLHF, DPO ni ningún proceso de ajuste por refuerzo, lo cual es esperable en un clasificador de este tipo.

## Capacidades

- Reconocimiento de formas geométricas dibujadas a mano: círculo, cuadrado, rectángulo, rombo, estrella, corazón, nube, flecha y conectores, tanto en un solo trazo como en varios.
- Reconocimiento de seis marcas semánticas: check, cruz, más, corchete, zigzag y garabato (scribble).
- Devolución de la forma en coordenadas de lienzo: puntos y tamaños para dibujarla (por ejemplo, las cuatro esquinas de un rectángulo), así como polilíneas (`Shape.paths(samples:)`) y cabezas de flecha (`Shape.arrowheads(length:)`).
- Snapping configurable mediante `Options`: rotación `.snapped` (redondeo a pasos de 15° y ajuste de líneas a ejes si están a menos de 5°), `.upright` (alineación con ejes) o `.free` (mantener la forma tal cual se dibujó).
- Ajuste de formas casi regulares: un cuadrado casi cuadrado se convierte en cuadrado, una elipse casi circular en círculo y un polígono casi regular en regular.
- Filtrado por tipos (`kinds`): se puede omitir `.scribble` si la app no tiene gesto de borrado, o `.arrow` si la app añade puntas de flecha por su cuenta.
- Umbral de confianza mínimo (`minimumConfidence`) para aceptar o rechazar un reconocimiento.
- Modo `isFinished`: reconocimiento solo al completar el contorno (por defecto) o previsualización mientras el lápiz sigue en movimiento.
- Integración con PencilKit en iOS y visionOS mediante `enableShapeSnapping()`, con previsualización al pausar y sustitución del trazo al levantar el lápiz.
- Soporte de entrada con lápiz, dedo, ratón o trackpad.
- Multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Soporte de marcas de tiempo por punto (`Stroke` con tiempos en milisegundos) para trazos dependientes del tiempo.

## Casos de uso

- Aplicaciones de dibujo y pizarra digital: al dibujar un círculo aproximado, Shapes lo sustituye por un círculo limpio, lo que mejora la legibilidad de diagramas y bocetos en apps de notas o brainstorming.
- Diagramación rápida en herramientas de productividad: un usuario dibuja un rectángulo, un rombo y flechas para crear un diagrama de flujo; Shapes devuelve las esquinas y las puntas de flecha en coordenadas de lienzo, listas para renderizar como objetos vectoriales editables.
- Anotación y revisión de documentos: las marcas check, cruz y corchete se interpretan como acciones semánticas (marcar un ítem como hecho, rechazar un paso, agrupar una sección), lo que permite construir interfaces de revisión basadas en gestos.
- Gestos de borrado: el garabato (scribble) devuelve un casco (`hull`) que la app usa para eliminar los trazos que cubre, integrándose con el gestor de deshacer del lienzo.
- Educación y tutoría interactiva: en apps de aprendizaje, el estudiante dibuja formas geométricas y el modelo las reconoce y normaliza, lo que permite evaluar si la forma dibujada se aproxima a la esperada.
- Herramientas de diseño en navegador o Node: mediante el paquete `@desert-ant-labs/shapes` y `@litertjs/core`, se puede integrar el reconocimiento en aplicaciones web o en servicios del lado del servidor sin depender de la nube.
- Accesibilidad: entrada por trazo con dedo o trackpad en dispositivos sin lápiz, útil para usuarios que prefieren gestos de dibujo a menús convencionales.
- Automatización de flujos con conectores: el reconocimiento de conectores y flechas permite construir editores de diagramas donde el usuario une cajas dibujando líneas, y la app las convierte en conectores lógicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento aportado por la model card es la latencia de reconocimiento de un trazo: 0,92 ms en un iPhone 16 Pro. No se especifican métricas de precisión, recall, F1 ni comparaciones con otros modelos.

## Requisitos de hardware

- El modelo está diseñado para ejecución on-device; la model card reporta 0,92 ms por trazo en un iPhone 16 Pro, lo que indica que cabe holgadamente en hardware móvil de gama alta.
- No se dispone de cifras de VRAM ni de requisitos mínimos de memoria, ya que no se publican detalles del tamaño del artefacto (el repositorio ocupa 0,0 GB según Hugging Face, lo que sugiere un modelo muy pequeño).
- GPU recomendadas: no disponible. Al ser un artefacto LiteRT/TFLite con soporte Core ML, se espera ejecución en CPU, GPU integrada o Neural Engine en plataformas Apple, pero no se documentan modelos concretos.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el enfoque es móvil y multiplataforma, no de servidor con GPU dedicada.
- Opciones de despliegue: SDK oficial para Swift (Swift Package Manager), Kotlin (Maven/Android) y JavaScript (`@desert-ant-labs/shapes` para navegador y Node con núcleo nativo precompilado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: solo se conoce la latencia de 0,92 ms por trazo en iPhone 16 Pro; no hay datos de throughput ni de latencia en otras plataformas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de reconocimiento de formas dibujadas a mano con distribución on-device y licencia source-available. La model card no incluye comparaciones con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede clasificar erróneamente un trazo ambiguo como una forma u otra; el parámetro `minimumConfidence` y las comprobaciones propias del SDK mitigan este riesgo.
- Limitaciones de contexto o idioma: no procesa lenguaje natural; los idiomas no son un parámetro relevante. El reconocimiento se limita a las formas y marcas documentadas (círculo, cuadrado, rectángulo, rombo, estrella, corazón, nube, flecha, conectores, check, cruz, más, corchete, zigzag y garabato).
- Restricciones de licencia: la licencia es `desert-ant-labs-source-available`, una licencia propia distinta de las licencias open source habituales. Es imprescindible revisar el enlace https://license.desertant.com/ antes de usar el modelo en producción o en productos comerciales, ya que las condiciones pueden restringir el uso comercial, la redistribución o la modificación.
- El reconocimiento de un contorno completo solo se produce cuando el trazo está terminado (`isFinished: true` por defecto); un contorno incompleto devuelve `nil`, lo que puede sorprender en integraciones que esperan resultados parciales.
- La agrupación de trazos depende de pausas (`strokeGap`, 1 s por defecto); trazos dibujados con pausas mayores pueden interpretarse como formas separadas.
- La integración con PencilKit y `enableShapeSnapping()` está limitada a iOS y visionOS; en otras plataformas la integración debe hacerse manualmente con el SDK correspondiente.
- No se documentan garantías de precisión ni métricas de error; para producción conviene validar el modelo con datos propios y ajustar `minimumConfidence`.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/shapes
- Pesos v2.2.0: https://huggingface.co/desert-ant-labs/shapes/tree/v2.2.0
- Demo: https://desertant.com/models/shapes/
- Licencia: https://license.desertant.com/
- Repositorio del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Documentación de requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentación de requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
