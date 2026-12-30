# Muapi/Seedance-API

## Resumen

Muapi/Seedance-API no es un modelo con pesos publicados, sino una guia de integracion para acceder a los modelos de generacion de video de ByteDance (familia Seedance) a traves de la API REST alojada de MuAPI. El repositorio de Hugging Face no contiene ningun archivo de pesos: su licencia MIT cubre unicamente el codigo de ejemplo y la documentacion de uso. MuAPI es un servicio independiente y no la API oficial de ByteDance.

La familia Seedance cubre generacion de video a partir de texto (text-to-video) y de imagen (image-to-video), en variantes Pro y Lite, ademas de versiones "fast" de menor duracion y precio. Las salidas son clips cortos de entre 2 y 12 segundos segun el endpoint, con resoluciones de 480p, 720p y 1080p y multiples relaciones de aspecto (16:9, 9:16, 1:1, 4:3, 3:4, 21:9). El precio por peticion oscila entre 0,04 USD y 1,00 USD, con datos leidos del endpoint `estimate-cost` el 30 de diciembre de 2026.

El interes practico de esta ficha radica en que documenta un acceso gestionado a los modelos de video de ByteDance sin necesidad de infraestructura GPU propia, con endpoint REST y soporte declarado de MCP. Sin embargo, los detalles de arquitectura, numero de parametros y datos de entrenamiento no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (API alojada, sin pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |
| Pipeline | text-to-video |
| Endpoints disponibles | 6 (`seedance-pro-t2v`, `seedance-lite-t2v`, `seedance-pro-t2v-fast`, `seedance-pro-i2v`, `seedance-lite-i2v`, `seedance-pro-i2v-fast`) |
| Resoluciones | 480p, 720p, 1080p |
| Duracion | 2-12 segundos segun endpoint |
| Relaciones de aspecto | 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 (Lite admite 9:21) |
| Precio por peticion | 0,04-1,00 USD segun modelo, resolucion y duracion |
| URL base de la API | `https://api.muapi.ai/api/v1` |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna de los modelos Seedance en la documentacion disponible: no se especifica si emplean difusion, transformers de video, arquitecturas hibridas ni el numero de parametros. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

Lo unico documentado tecnicamente es la interfaz de inferencia: una API REST con endpoints especificos por variante y parametros de entrada (`prompt`, `aspect_ratio`, `resolution`, `duration`). Se menciona soporte de MCP en las etiquetas del repositorio, pero no se detalla su implementacion ni las herramientas expuestas. Las variantes "fast" se describen como versiones de alta velocidad orientadas a clips de 3-12 segundos con resoluciones de hasta 1080p, lo que sugiere optimizaciones de inferencia no documentadas.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en tres variantes: Pro, Lite y Pro Fast.
- Generacion de video a partir de una imagen de referencia (image-to-video), animando imagenes fijas con prompt textual.
- Control de resolucion de salida (480p, 720p, 1080p) y de duracion (entre 2 y 12 segundos segun endpoint).
- Multiples relaciones de aspecto: 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9, con 9:21 adicional en el endpoint Lite T2V.
- Preservacion de detalle visual y movimiento de camara en las variantes Pro I2V, segun la descripcion del autor.
- Integracion mediante REST API con una unica clave de acceso.
- Soporte declarado de MCP en las etiquetas del repositorio.
- Idiomas: unicamente ingles (`en`) segun el metadato del repositorio.
- No se documentan capacidades de generacion de audio, subtitulos, control de camara por trayectoria ni edicion de video.

## Casos de uso

- **Prototipado rapido de anuncios para redes sociales**: con `seedance-pro-t2v-fast` en 480p y 2 segundos, cada generacion cuesta 0,04 USD, lo que permite iterar sobre decenas de variantes de prompt antes de elegir una para produccion en 1080p.
- **Contenido vertical para plataformas de video corto**: el endpoint `seedance-pro-t2v` admite la relacion 9:16 y duraciones de hasta 12 segundos, adecuado para generar clips de formato movil directamente en el aspect ratio final sin recortes.
- **Animacion de fotos de producto para comercio electronico**: el endpoint `seedance-pro-i2v` anima una imagen estatica conservando el detalle del producto, con un prompt que describe el movimiento de camara y el gesto deseado.
- **Generacion de clips de apertura para demos tecnicas**: `seedance-pro-i2v-fast` produce clips de 3 a 12 segundos en 1080p con coste de 0,12-0,30 USD, util para intros de presentaciones o videos de lanzamiento.
- **Prototipado de storyboards**: `seedance-lite-t2v` en 480p y 5 segundos (0,10 USD) permite generar planos de prueba para validar una secuencia narrativa antes de grabarla o animarla en mayor calidad.
- **Integracion en pipelines creativos automatizados**: la API REST con clave unica permite invocar los endpoints desde scripts o agentes con soporte MCP, generando clips a partir de prompts almacenados en una base de datos o CMS.
- **Generacion bajo demanda para aplicaciones web**: el calculo de coste mediante `estimate-cost` antes de cada peticion permite al backend presupuestar por usuario y evitar sobrescrituras de saldo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **Inferencia local**: no es posible; el repositorio no contiene pesos y la inferencia se realiza en los servidores de MuAPI (`inference: false` en el metadato).
- **VRAM estimada**: no aplica para el cliente. El consumo de recursos es del lado del proveedor.
- **GPU recomendadas**: no disponibles, ya que la arquitectura y el tamano del modelo no estan publicados.
- **Cabe en GPU de consumo**: no aplica, al no existir distribucion de pesos en este repositorio.
- **Despliegue**: no aplica vLLM, llama.cpp, Ollama ni TGI. El despliegue es mediante llamadas HTTP a `https://api.muapi.ai/api/v1` con una clave de acceso.
- **Latencia y throughput**: no documentados en la informacion disponible. Las variantes "fast" se describen como de alta velocidad, pero sin cifras concretas.

## Comparativa con modelos similares

Pese a que los modelos Seedance compiten con otros generadores de video como Sora, Veo o Kling, la informacion disponible no permite construir una comparativa con datos verificables de parametros, contexto, rendimiento ni licencias de esas alternativas. Por tanto, la comparativa se limita a las variantes internas de la propia familia Seedance.

| Variante | Ultima duracion | Resolucion maxima | Precio minimo | Precio maximo | Relaciones de aspecto | Uso previsto segun autor |
|---|---|---|---|---|---|---|
| `seedance-pro-t2v` | 12 s | 1080p | 0,18 USD | 0,62 USD | 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 | Alta fidelidad, narrativa y produccion visual |
| `seedance-lite-t2v` | 10 s | 1080p | 0,10 USD | 1,00 USD | 16:9, 9:16, 1:1, 4:3, 3:4, 9:21 | Previsualizaciones y prototipado rapido |
| `seedance-pro-t2v-fast` | 5 s | 1080p | 0,04 USD | 0,30 USD | no disponible | Clips cortos de alta velocidad |
| `seedance-pro-i2v` | 12 s | 1080p | 0,18 USD | 0,62 USD | no disponible | Animacion de imagen de alta gama |
| `seedance-lite-i2v` | 10 s | 1080p | 0,10 USD | 1,00 USD | no disponible | Animacion de imagen rapida y ligera |
| `seedance-pro-i2v-fast` | 5 s | 1080p | 0,04 USD | 0,30 USD | no disponible | Clips I2V de 3-12 s con camara cinematografica |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar los modelos en local ni verificarlos, auditar su arquitectura o medir su rendimiento de forma independiente.
- Los modelos son de pago por peticion y los precios pueden cambiar. El propio autor advierte de que conviene consultar el endpoint `estimate-cost` antes de ejecuciones grandes, ya que los insumos como medios de referencia pueden incrementar el coste.
- MuAPI es un servicio independiente, no la API oficial de ByteDance. Las condiciones de servicio, disponibilidad y SLA dependen del proveedor.
- La licencia MIT del repositorio cubre exclusivamente el codigo de ejemplo; no implica una licencia abierta sobre los modelos Seedance subyacentes.
- Idioma soportado declarado: unicamente ingles. Los prompts en otros idiomas no estan garantizados.
- Las descripciones de calidad visual, movimiento de camara y fidelidad las proporciona el autor de la integracion y no se acompanan de metricas objetivas ni evaluaciones independientes.
- No se documentan sesgos conocidos, tasas de alucinacion visual, politicas de moderacion de contenido ni restricciones de uso comercial mas alla de lo indicado.
- El endpoint `seedance-pro-t2v-fast` no especifica relaciones de aspecto admitidas en la informacion disponible, lo que limita su uso en formatos no estandar.
- No se describen mecanismos de reproducibilidad por semilla, ni control fino de movimiento, camara o composicion.
- Para el endpoint `seedance-pro-t2v`, la duracion admitida es 3-12 segundos; el precio publicado para 480p y 720p no varia entre 5 y 12 segundos, lo que puede indicar tarifacion por tramos no detallada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-API
- Pagina de Seedance en MuAPI: https://muapi.ai/seedance
- Playground de Seedance Pro T2V: https://muapi.ai/playground/seedance-pro-t2v
- Obtener clave de API: https://muapi.ai/access-keys
