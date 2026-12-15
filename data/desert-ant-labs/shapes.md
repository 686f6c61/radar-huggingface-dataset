# desert-ant-labs/shapes

## Resumen

Shapes es un modelo de clasificación de imágenes desarrollado por Desert Ant Labs, especializado en el reconocimiento de formas dibujadas a mano alzada a partir de trazos de lápiz, táctiles o de ratón. El modelo convierte un garabato aproximado (un círculo torcido, un rectángulo irregular) en una forma geométrica limpia y devuelve sus coordenadas en el lienzo, listas para ser dibujadas. Está diseñado para ejecutarse en el dispositivo (on-device), sin necesidad de conexión a servidor, y forma parte del ecosistema Desert Ant Core, disponible para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

El modelo reconoce formas geométricas como círculos, rectángulos, rombos, estrellas, corazones, nubes, flechas y conectores, además de seis marcas adicionales (check, cruz, más, corchete, zigzag y garabato). Según la model card, reconoce un trazo en 0,92 ms en un iPhone 16 Pro, lo que lo hace adecuado para interfaces de dibujo en tiempo real con respuesta prácticamente instantánea.

Su relevancia radica en que resuelve un problema clásico de las aplicaciones de tinta digital (PencilKit, lienzos de dibujo, pizarras colaborativas) sin depender de la nube y con latencia sub-milisegundo. La librería de inferencia es LiteRT, y el modelo se distribuye a través de SDKs en Swift, Kotlin y JavaScript/TypeScript.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de trazos, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | desert-ant-labs-source-available (source-available, enlace en https://license.desertant.com/) |
| Formato de pesos | no disponible (librería litert; pesos en el repo v2.3.0) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo en la información disponible. La librería declarada es LiteRT (el runtime de Google para modelos en dispositivo, anteriormente TensorFlow Lite), lo que sugiere un modelo compacto optimizado para inferencia en dispositivos móviles y de escritorio. La model card menciona el uso de "Ant Kernels" en WebAssembly para la build de navegador, lo que indica que el modelo se ejecuta sobre un runtime propio de Desert Ant Labs en el cliente web, y con builds nativos precompilados para linux-x64, linux-arm64 y darwin-arm64 en Node.

No se dispone de información sobre el número de parámetros, los datos de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Tampoco se detalla el mecanismo de inferencia concreto (si procesa secuencias de puntos como series temporales, si rasteriza el trazo o si usa otra representación). El modelo acepta opcionalmente las marcas de tiempo de cada punto en milisegundos, lo que sugiere que la velocidad del trazo puede ser una señal de entrada relevante.

## Capacidades

- Reconocimiento de formas geométricas dibujadas a mano: círculos, rectángulos, rombos, estrellas, corazones, nubes, flechas y conectores, dibujadas en uno o varios trazos.
- Reconocimiento de seis marcas: check, cruz, más, corchete, zigzag y garabato.
- Devolución de coordenadas en el lienzo: puntos y tamaños necesarios para dibujar la forma (por ejemplo, las cuatro esquinas de un rectángulo), no solo la etiqueta de clase.
- Ajuste de rotación configurable: `.snapped` (redondeo a pasos de 15° y alineación de líneas a ejes), `.upright` (elimina rotación) y `.free` (mantiene la forma tal cual se dibujó).
- Ajuste de formas casi regulares: un rectángulo casi cuadrado se ajusta a cuadrado, una elipse casi circular a círculo, y un polígono casi regular a regular.
- Filtrado por tipos de forma (`kinds`) y umbral de confianza mínimo (`minimumConfidence`).
- Modo de previsualización en tiempo real (`isFinished: false`) mientras el lápiz sigue en movimiento, y modo finalizado (`isFinished: true`) al levantar el lápiz.
- Integración con PencilKit en iOS y visionOS mediante `enableShapeSnapping()`, con previsualización al pausar el trazo, reemplazo del trazo al levantar el lápiz y borrado de trazos dentro del casco convexo de un garabato.
- Soporte de deshacer y rehacer: el SDK registra cada cambio en el gestor de undo del lienzo.
- Entrada con lápiz, dedo, ratón o trackpad.
- Soporte de tiempos por punto (milisegundos) de forma opcional, siempre para todos los trazos o para ninguno.
- Reconocimiento de un solo trazo mediante `recognize(points:)`.
- Agrupación de trazos por pausa: los trazos dibujados sin una pausa superior a `strokeGap` (1 s por defecto) se leen juntos, de modo que un más dibujado en dos trazos se reconoce como más.

## Casos de uso

- Aplicaciones de notas y pizarras digitales: el modelo permite que un usuario dibuje un círculo aproximado y la aplicación lo sustituya por un círculo limpio al levantar el lápiz. Es adecuado porque la latencia de 0,92 ms en iPhone 16 Pro permite que el ajuste ocurra sin perceptible retardo tras el trazo.
- Edición de diagramas en lienzos colaborativos: los conectores, flechas y rectángulos se reconocen y se devuelven como coordenadas y polilíneas, lo que permite construir diagramas de flujo o mapas mentales sin herramientas de forma dedicadas.
- Borrado por gesto de garabato: el modelo devuelve el casco convexo (`hull`) de un garabato, y la aplicación borra los trazos contenidos en él. Es un patrón de interacción habitual en apps de tinta y no requiere un modelo adicional.
- Anotación con marcas semánticas: un check puede marcar un ítem de una lista y una cruz rechazar un paso. El modelo solo devuelve la marca; la aplicación decide la acción, lo que permite reutilizar el mismo modelo en flujos de tareas, formularios o revisiones.
- Integración con PencilKit en iOS y visionOS: mediante `enableShapeSnapping()` se activa el ajuste en vivo en un lienzo PencilKit existente, con previsualización durante la pausa y reemplazo del trazo al levantar el lápiz, lo que reduce el trabajo de integración en apps nativas de Apple.
- Aplicaciones web de dibujo o educación: la build de navegador sobre WebAssembly permite ejecutar el reconocimiento en el cliente sin servidor, útil para pizarras escolares, herramientas de brainstorming o demos interactivas.
- Procesamiento en servidor Node: la build nativa para linux-x64, linux-arm64 y darwin-arm64 permite reconocer trazos en backend, por ejemplo para normalizar dibujos enviados desde clientes o para generar versiones limpias de bocetos en un pipeline de documentos.
- Reconocimiento en Android con Kotlin: el SDK permite integrar el ajuste de formas en apps de notas o dibujo en Android con la misma API conceptual que en Swift.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la latencia de reconocimiento de un trazo: 0,92 ms en un iPhone 16 Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está diseñado para ejecutarse en dispositivo (on-device), no en GPU de servidor.
- GPU recomendadas: no aplica; el modelo corre en CPU/NPU de dispositivos móviles y de escritorio a través de LiteRT y de los Ant Kernels en WebAssembly.
- Cabe en consumer GPU: no disponible; el despliegue objetivo es en dispositivo, no en GPU dedicada.
- Opciones de despliegue: SDKs oficiales en Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript/TypeScript (navegador con WebAssembly y Node con builds nativos para linux-x64, linux-arm64 y darwin-arm64). Librería de inferencia: LiteRT.
- Latencia y throughput estimados: 0,92 ms por trazo en iPhone 16 Pro según la model card. No se proporcionan datos de throughput ni de latencia en otras plataformas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a una categoría específica (reconocimiento de formas dibujadas a mano en dispositivo) para la que no se ofrecen alternativas ni datos comparativos. No disponible.

## Limitaciones y advertencias

- Licencia source-available: la licencia `desert-ant-labs-source-available` no es una licencia open source estándar; las condiciones de uso comercial deben consultarse en https://license.desertant.com/ antes de integrar el modelo en producción.
- No es un modelo de lenguaje: no procesa texto ni mantiene contexto conversacional; su ámbito es exclusivamente el reconocimiento de trazos y formas.
- Sin información sobre sesgos: no se han publicado análisis de sesgos ni de robustez frente a estilos de dibujo diversos (zurdo, trazos temblorosos, entradas de baja precisión).
- Riesgo de clasificación errónea: el modelo puede devolver `nil` cuando un trazo no se ajusta a ninguna forma reconocida (por ejemplo, un rectángulo al que le falta un lado en modo finalizado), y la aplicación debe gestionar ese caso conservando la tinta original.
- Dependencia de la agrupación de trazos: el resultado depende de cómo la aplicación agrupe los trazos (normalmente por pausa del usuario); una agrupación incorrecta puede producir reconocimientos inesperados.
- Limitaciones de plataforma: la integración con PencilKit y `enableShapeSnapping()` solo está disponible en iOS y visionOS; en otras plataformas la integración debe hacerse manualmente con la API de reconocimiento.
- Sin datos de entrenamiento ni de arquitectura: la ausencia de información sobre el dataset y la arquitectura impide evaluar la cobertura de estilos de dibujo y la generalización a dominios no vistos.
- Sin datos de benchmarks públicos: no hay métricas de precisión o recall publicadas que permitan comparar el modelo con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/shapes
- Pesos v2.3.0: https://huggingface.co/desert-ant-labs/shapes/tree/v2.3.0
- Demo: https://desertant.com/models/shapes/
- Licencia: https://license.desertant.com/
- Repositorio Desert Ant Core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Documentación de requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentación de requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
