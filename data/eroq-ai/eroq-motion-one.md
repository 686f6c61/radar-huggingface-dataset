# eroq-ai/eroq-motion-one

## Resumen

eroq Motion One es un generador de video por inteligencia artificial desarrollado por eroq-ai, presentado como el motor propio de la plataforma eroq para generación de video sin censura dentro de su politica de uso aceptable. El modelo convierte un prompt de texto, una imagen de referencia o un clip de video en secuencias de 5 a 15 segundos con audio nativo integrado, y esta disponible exclusivamente a traves de la plataforma eroq (studio web y API), sin publicacion de pesos.

La relevancia de este modelo radica en su posicionamiento como alternativa a los motores de video moderados: segun la model card, esta disenado para renderizar ficcion oscura, violenta o intensa que otros motores rechazan, manteniendo la privacidad del usuario (no entrena con prompts ni renders y ofrece un modo privado que no retiene nada). El acceso es asincrono mediante API con jobs y polling, y el mismo modelo esta expuesto a traves de un servidor MCP remoto para agentes como Claude o Cursor.

No se dispone de informacion publica sobre arquitectura interna, numero de parametros, composicion del dataset de entrenamiento ni resultados de benchmarks. La model card se limita a describir capacidades funcionales, formatos de salida y el flujo de uso via API, sin detallar la tecnologia subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | no disponible |
| Licencia | eroq-terms (licencia personalizada, enlace a https://eroq.ai/legal/terms) |
| Formato de pesos | no disponible (el modelo solo se ejecuta en la plataforma eroq; no se publican pesos) |
| Duracion de salida | 5 a 15 segundos, en pasos de 1 segundo |
| Resolucion | 480p o 768p; 1080p y 2K mediante upscaling |
| Relacion de aspecto | 16:9, 9:16, 1:1, 4:3, 3:4 |
| Audio | audio nativo integrado en cada clip, siempre activo |
| Modalidades de entrada | texto, fotograma inicial, fotograma final, clip de referencia (copia el movimiento) o clip a extender |
| Modos de calidad | Turbo (por defecto) o Refined (modelo base completo, mas pasos, desde 768p con tarifa superior por segundo) |
| Inferencia local | no (inference: false) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer de difusion, modelo hibrido u otra variante), el numero de parametros, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de ajuste como RLHF o DPO. La model card unicamente indica que se trata del motor propio de eroq, que se ejecuta en su infraestructura y que no se publican pesos.

Los detalles tecnicos disponibles se limitan al pipeline de inferencia: generacion de video text-to-video e image-to-video con audio nativo, soporte de referencia de movimiento (copia coreografia y movimiento de camara de un clip de entrada) y extension de video (renderiza los segundos posteriores a un clip dado, devolviendo solo los nuevos segundos). Tambien se menciona un "director's rack" que incorpora automaticamente al prompt vocabulario tecnico de 24 movimientos de camara, lentes, iluminacion, paletas, estilos filmicos, epocas y ritmo.

## Capacidades

- Generacion de video a partir de texto: clips de 5 a 15 segundos con audio nativo integrado.
- Generacion de video a partir de imagen: uso de un fotograma inicial o final como condicionamiento.
- Referencia de movimiento: a partir de un clip de entrada, genera uno nuevo que copia el movimiento, la coreografia y el movimiento de camara, restageando la escena segun el prompt.
- Extension de video: renderiza los segundos posteriores al ultimo fotograma de un clip, con audio incluido, devolviendo solo los nuevos segundos.
- Audio nativo: cada clip incorpora sonido generado, siempre activo.
- Multiples relaciones de aspecto: 16:9, 9:16, 1:1, 4:3 y 3:4.
- Upscaling: salida hasta 1080p y 2K desde resoluciones base de 480p o 768p.
- Modos de calidad: Turbo (por defecto) y Refined (modelo base completo con mas pasos).
- Generacion sin censura dentro de la politica de uso aceptable (AUP), orientada a ficcion oscura, violenta o intensa.
- Acceso via API asincrona con jobs y polling, y a traves de servidor MCP remoto para agentes (Claude, Cursor y otros).
- Privacidad: no entrena con prompts ni renders; modo privado sin retencion de archivos ni entradas de biblioteca.

## Casos de uso

- Produccion de ficcion oscura o violenta: el modelo esta disenado para renderizar escenas que los motores moderados rechazan, lo que lo hace adecuado para cortometrajes de terror, thriller o accion donde se requiere contenido intenso dentro de la AUP.
- Previsualizacion de planos cinematograficos: a partir de un prompt con indicaciones de camara, lente e iluminacion (o usando el director's rack), se pueden generar clips de 5 a 15 segundos para validar encuadres y ritmo antes del rodaje.
- Animacion de fotografias o ilustraciones: usando un fotograma inicial como start frame y describiendo solo el movimiento, se animan retratos o disenos de personajes manteniendo la identidad visual de la imagen original.
- Restaging de movimiento: dado un clip de referencia (una coreografia, una acrobacia o un movimiento de camara), se genera una nueva escena con otros personajes o localizaciones que replica ese movimiento, util para storyboards o pruebas de concepto.
- Extension de clips existentes: continuar un clip rodado o generado previamente renderizando los segundos posteriores desde su ultimo fotograma, con audio, para alargar tomas sin rehacer el trabajo anterior.
- Generacion de contenido para redes sociales en formato vertical: con relacion de aspecto 9:16 y clips cortos con audio nativo, se producen piezas para TikTok, Reels o Shorts de forma automatizada.
- Integracion en agentes y pipelines automatizados: mediante la API asincrona o el servidor MCP remoto, un agente puede solicitar clips, hacer polling del job y recuperar la URL del MP4, integrándose en flujos de generacion de contenido bajo demanda.
- Prototipado de anuncios o videoclips: generacion rapida de multiples variaciones de una misma escena cambiando prompt, formato o modo de calidad para comparar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo no se distribuye; se ejecuta en la infraestructura de eroq).
- GPU recomendadas: no disponible.
- Ejecucion en GPU de consumo: no es posible, ya que no se publican pesos ni se ofrece inferencia local (inference: false).
- Opciones de despliegue: exclusivamente a traves de la plataforma eroq, mediante el studio web (https://eroq.ai/studio/video) o la API (https://eroq.ai/v1/videos/generations). Tambien accesible via servidor MCP remoto (https://eroq.ai/mcp).
- Latencia y throughput: no disponibles. La API es asincrona: la llamada devuelve un codigo 202 con un identificador de job y el cliente debe hacer polling (gratuito) hasta que el estado sea succeeded o failed; los renders fallidos se reembolsan.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones tecnicas que permitan una comparacion cuantitativa con otros modelos de generacion de video.

## Limitaciones y advertencias

- No se publican pesos: el modelo solo puede usarse a traves de la plataforma eroq, lo que impide auditoria tecnica, despliegue propio o ajuste fino.
- Licencia personalizada (eroq-terms): es necesario revisar los terminos en https://eroq.ai/legal/terms para conocer las restricciones de uso comercial.
- Contenido sin censura: el modelo esta orientado a generar material que otros motores rechazan; su uso esta sujeto a la politica de uso aceptable (AUP) de eroq, que puede limitar ciertos tipos de contenido.
- Riesgo de alucinacion visual y artefactos: la propia model card advierte que incluir dos acciones en un clip de cinco segundos produce un efecto de glitch, lo que indica limitaciones en la coherencia temporal de acciones multiples.
- Duracion maxima limitada a 15 segundos por clip; para secuencias mas largas es necesario encadenar extensiones.
- Idiomas soportados no documentados; el comportamiento multilingue de los prompts no esta especificado.
- Sin datos publicos de arquitectura, parametros ni entrenamiento, lo que dificulta evaluar sesgos, calidad o reproducibilidad.
- El contenido generado puede presentar sesgos desconocidos al no haberse documentado la composicion del dataset de entrenamiento.
- La model card esta marcada como not-for-all-audiences y uncensored, lo que implica que los renders pueden contener material sensible.
- La disponibilidad depende de la plataforma eroq; no hay garantia de continuidad del servicio ni de versiones futuras del modelo.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/eroq-ai/eroq-motion-one
- Studio web (prueba gratuita): https://eroq.ai/studio/video
- Pagina del modelo: https://eroq.ai/models/eroq-motion-one
- Documentacion de la API: https://eroq.ai/docs
- Referencia de la Video API: https://eroq.ai/docs/video
- Servidor MCP remoto: https://eroq.ai/mcp
- Terminos de licencia: https://eroq.ai/legal/terms
- Panel de desarrolladores (creacion de API key): https://eroq.ai/dashboard/developers
