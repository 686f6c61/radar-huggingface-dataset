# Muapi/Seedance-2.5-Uncensored-API

## Resumen

Seedance 2.5 Uncensored API es una guía de integración para un servicio alojado de generación de vídeo por API, no un modelo con pesos descargables. El repositorio de Muapi describe el acceso al nivel "Spicy" de Seedance 2.5, una variante con moderación de contenido relajada que se invoca mediante una REST API con una única clave. "Uncensored" es la denominación comercial de ese nivel y no un producto oficial de ByteDance ni una ausencia total de moderación.

El servicio cubre siete endpoints: texto a vídeo, imagen a vídeo, edición de vídeo, extensión de vídeo, control de movimiento, referencia ómnibus y transición entre primer y último fotograma. Las salidas admiten resoluciones de 480p, 720p, 1080p y 4K, con duraciones de hasta 30 segundos y síntesis de audio nativa en las rutas de generación. Los precios publicados van de 0,935 USD por petición en 480p/5 s hasta 56,1 USD en 4K/30 s.

Su relevancia es acotada: solo interesa a equipos que necesiten integrar generación de vídeo cinematográfica por API sin gestionar infraestructura propia. El repositorio no contiene pesos, el modelo no es ejecutable en local y la licencia MIT cubre únicamente el código de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado; no se publica arquitectura del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de clip: hasta 30 s en varias rutas) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; no hay pesos) |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso via REST API) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo subyacente: ni tipo de red, ni número de parámetros, ni datos de entrenamiento, ni si hubo ajuste con RLHF o DPO. La model card únicamente indica que el servicio es una integración sobre las rutas de Seedance 2.5 de ByteDance, operadas por Muapi como servicio independiente, y que el nivel Spicy aplica una moderación de contenido más laxa con movimiento de mayor contraste y dramatismo que el nivel estándar.

Los rasgos técnicos documentados son de interfaz, no de modelo: base URL `https://api.muapi.ai/api/v1`, autenticación por clave, siete endpoints POST, resolución de salida seleccionable entre 480p, 720p, 1080p y 4K, duraciones de 5 a 30 segundos, síntesis de audio nativa en las rutas de texto a vídeo e imagen a vídeo, control de trayectoria de cámara en imagen a vídeo y soporte de clips de referencia de hasta 30 segundos en las rutas ómnibus y de primer y último fotograma. No se documenta decodificación especulativa ni ninguna otra optimización de inferencia.

## Capacidades

- Generación de vídeo a partir de texto (texto a vídeo) en 480p, 720p, 1080p y 4K, con audio nativo y duraciones de hasta 30 segundos.
- Animación de una imagen fija a vídeo con control preciso de trayectoria de cámara y audio nativo.
- Edición de vídeo existente mediante prompt en lenguaje natural: reescritura de iluminación, estilo, clima, entorno o elementos concretos, conservando identidad del sujeto, composición y movimiento de la referencia.
- Extensión de vídeo: continuación cinematográfica generada desde el último fotograma más un prompt.
- Control de movimiento: recasting de un vídeo de actuación conservando movimiento, coreografía, bloqueo, cámara y localización, con imágenes de personaje e instrucción opcional.
- Referencia ómnibus: combinación de varias imágenes, clips de vídeo y audio en una única generación guiada, con clips de hasta 30 segundos.
- Transición entre primer y último fotograma para interpolar un vídeo suave entre dos imágenes.
- Integración mediante REST API y mención de MCP en las etiquetas del repositorio.
- No se documentan capacidades de razonamiento, código, matemáticas, tool calling conversacional ni agentes multi-paso.

## Casos de uso

- Publicidad y contenido de marca: generación de clips cinematográficos de 5 a 30 segundos a 1080p o 4K con audio nativo a partir de un prompt, sin infraestructura de GPU propia; el coste por pieza es predecible (4,675 USD por 1080p/5 s).
- Prototipado rápido de storyboards: la ruta de imagen a vídeo permite animar bocetos o fotogramas clave con control de trayectoria de cámara para validar planos antes de rodar.
- Postproducción y retoques: la ruta de edición reescribe iluminación, clima o estilo sobre material rodado conservando identidad y movimiento, útil para cambios de ambientación sin nuevo rodaje.
- Continuación de material existente: la ruta de extensión genera una continuación desde el último fotograma, aplicable a trailers, secuencias de apertura o piezas seriadas.
- Recasting de actuaciones: la ruta de control de movimiento permite sustituir el aspecto de un intérprete manteniendo coreografía y cámara, útil en doblaje visual o variantes creativas de un mismo plano.
- Composición multimodal: la ruta de referencia ómnibus combina imágenes, clips y audio en una sola generación, adecuada para piezas donde varios activos deben converger en una escena coherente.
- Interpolación de transiciones: la ruta de primer y último fotograma sirve para generar transiciones suaves entre dos imágenes en piezas cortas o loops.
- Integración en pipelines automatizados: al ser REST con estimación de coste previa (`/estimate-cost`), puede encadenarse en flujos de generación por lotes con control de presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia local: el repositorio no contiene pesos y el servicio se consume por REST API.
- No se requiere VRAM ni GPU en el cliente; basta conectividad HTTPS y una clave de API.
- No hay opciones de despliegue local con vLLM, llama.cpp, Ollama o TGI, porque no existen pesos que cargar.
- Latencia y throughput: no disponibles en la documentación proporcionada; dependen del endpoint, la resolución y la duración solicitadas.
- Control de coste: el endpoint `POST /models/{modelo}/estimate-cost` devuelve el precio antes de ejecutar; los importes publicados escalan con resolución y duración (de 0,935 USD en 480p/5 s a 56,1 USD en 4K/30 s).

## Comparativa con modelos similares

| Aspecto | Seedance 2.5 Uncensored API (Muapi) | Seedance 2.5 nivel estándar | Modelos de vídeo abiertos autoalojados |
|---|---|---|---|
| Distribución | API REST alojada, sin pesos | API de ByteDance / rutas estándar | Pesos descargables |
| Moderación | Relajada (nivel Spicy), sujeta a rechazo | Estándar | Depende del modelo |
| Resolución | 480p, 720p, 1080p, 4K | No disponible en esta ficha | Variable según modelo |
| Duración de clip | Hasta 30 s | No disponible en esta ficha | Variable según modelo |
| Audio nativo | Sí, en texto a vídeo e imagen a vídeo | No disponible en esta ficha | No disponible en esta ficha |
| Coste | Por petición, desde 0,935 USD | No disponible en esta ficha | Coste de GPU propia |
| Licencia | MIT solo para código de ejemplo | No disponible en esta ficha | Variable |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo.
- Muapi es un servicio independiente y no la API oficial de ByteDance; no hay garantía de continuidad, paridad con el modelo original ni estabilidad de precios.
- "Uncensored" no significa sin restricciones: las peticiones pueden ser rechazadas por moderación y el uso debe cumplir los términos de Muapi y la legislación aplicable.
- Contenido solo para adultos (18+). Prohibido cualquier contenido sexual con menores. Prohibido representar a personas reales en contenido sexual o usar su imagen sin consentimiento.
- Los precios publicados se leyeron el 31 de diciembre de 2026 y pueden cambiar; los materiales de referencia pueden incrementar el coste. Conviene consultar `estimate-cost` antes de ejecuciones grandes.
- Idioma declarado únicamente inglés (`en`); el comportamiento con prompts en otros idiomas no está documentado.
- No se publican datos de arquitectura, parámetros, entrenamiento ni benchmarks, lo que impide evaluar calidad, sesgos o riesgo de alucinación con evidencia.
- La licencia MIT cubre únicamente el código de ejemplo, no el servicio ni los resultados generados; las condiciones de uso comercial de las salidas dependen de los términos de Muapi.
- No se documentan límites de tasa, latencias ni acuerdos de nivel de servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2.5-Uncensored-API
- Página del servicio: https://muapi.ai/seedance-2.5-spicy
- Playground: https://muapi.ai/playground/seedance-2.5-spicy-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2.5-Spicy-API
