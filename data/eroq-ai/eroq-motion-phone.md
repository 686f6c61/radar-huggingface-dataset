# eroq-ai/eroq-motion-phone

## Resumen

eroq Motion Phone es un modelo propietario de generación de vídeo texto-a-vídeo e imagen-a-vídeo desarrollado por eroq-ai, especializado en producir clips verticales en formato 9:16 que imitan el aspecto de un vídeo grabado con un teléfono móvil. El modelo no publica pesos: el repositorio de Hugging Face actúa únicamente como model card y el acceso real se realiza a través de la plataforma eroq (studio web o API). Está construido sobre el motor de vídeo propio de eroq, denominado eroq Motion One, ajustado específicamente para el estilo de grabación con teléfono.

La propuesta diferencial es el realismo de "metraje cotidiano": luz doméstica, ligero balanceo de mano, encuadre vertical y audio nativo grabado como lo captaría el micrófono de un móvil. Admite prompts de texto y una imagen de inicio, con duraciones de 5 a 15 segundos en pasos de un segundo y resoluciones de 768p, 1080p y 2K con reescalado. El modelo se posiciona como "sin censura" dentro de su política de uso aceptable y con garantías de privacidad (no entrena con los prompts ni con los renders).

La relevancia actual reside en la demanda de contenido vertical de estilo orgánico para redes sociales, donde el aspecto "de trailer" de muchos generadores no encaja con el formato nativo de las plataformas. La información pública disponible es escasa en cuanto a arquitectura interna, parámetros y datos de entrenamiento, por lo que varios apartados técnicos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (motor propio eroq Motion One, ajustado para vídeo con estética de teléfono) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (inferencia solo en servidores de eroq; no se distribuyen pesos) |
| Idiomas soportados | no disponible (el audio y las voces se generan a partir del prompt; la model card no detalla cobertura lingüística) |
| Licencia | eroq-terms (licencia propia, enlazada a https://eroq.ai/legal/terms) |
| Formato de pesos | no disponible (no se publican pesos; salida en MP4 vía API) |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna del modelo. La model card indica que eroq Motion Phone es "eroq Motion One, el motor de vídeo propio de eroq, ajustado para metraje de teléfono", lo que sugiere un modelo base de generación de vídeo con un ajuste fino orientado a un estilo concreto (vertical 9:16, cámara en mano, luz cotidiana, audio ambiente). No se especifican el número de parámetros, el tipo de arquitectura (difusión, transformer de vídeo u otra), ni la composición del dataset de entrenamiento.

Tampoco se documentan el número de tokens o clips de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Sí se menciona un componente relevante: un "prompt writer" propio que reescribe la entrada del usuario para convertirla en una descripción de clip de teléfono (quién sostiene el móvil, dónde, con qué luz), lo que actúa como capa de preprocesamiento entre el prompt del usuario y el modelo generador. La generación de audio es nativa y se produce de forma conjunta con la imagen, incluyendo voces cuando la línea de diálogo se escribe entre comillas.

## Capacidades

- Generación de vídeo texto-a-vídeo: crea clips verticales 9:16 a partir de una descripción en lenguaje natural.
- Generación de vídeo imagen-a-vídeo: acepta una imagen de inicio como primer fotograma.
- Duración configurable de 5 a 15 segundos en incrementos de un segundo.
- Resoluciones de 768p, con opciones de 1080p y 2K mediante reescalado.
- Audio nativo en cada clip, con sonido ambiente y voces generadas cuando se incluye diálogo entre comillas en el prompt.
- Estética de teléfono: cámara en mano con ligero balanceo, luz cotidiana, encuadres de selfi, espejo o grabación por un amigo.
- Prompt writer integrado que reescribe la petición del usuario en términos de grabación con móvil.
- Control de la fuente de grabación en el prompt (cámara frontal, espejo, amigo filmando, móvil apoyado).
- Contenido sin censura dentro de la política de uso aceptable (AUP).
- Privacidad: modo privado que no conserva archivos ni entradas de biblioteca y no entrena con prompts ni renders.
- Integración vía API asíncrona (empleo con job id y sondeo) y servidor MCP remoto para agentes como Claude o Cursor.

## Casos de uso

- Creación de contenido para redes sociales verticales: el modelo genera clips 9:16 con estética de móvil y audio ambiente, adecuados para publicaciones orgánicas en plataformas de vídeo corto sin necesidad de rodaje.
- Publicidad de producto en formato "unboxing" o "muestra lo que llevo": un prompt como "un chico muestra sus zapatillas nuevas en un selfi de espejo" produce un clip con encuadre y movimiento realistas de teléfono, útil para campañas de marcas de moda o calzado.
- Vídeos de creador hablando a cámara: al escribir la línea entre comillas, el modelo genera la voz sincronizada con la imagen, lo que permite producir piezas de "talking head" para canales de contenido o testimonios ficticios.
- Prototipado rápido de guiones y storyboards: los equipos de producción pueden convertir descripciones de escenas en clips de 5 a 15 segundos para validar encuadres, iluminación y ritmo antes de un rodaje real.
- Automatización de contenido vía API: la naturaleza asíncrona de la API (202 con job id, sondeo gratuito y reembolso en caso de fallo) permite integrar la generación en pipelines de publicación programada o herramientas internas de marketing.
- Integración en agentes conversacionales: el servidor MCP remoto posibilita que asistentes como Claude o Cursor soliciten clips de vídeo como parte de flujos multi-paso, por ejemplo para ilustrar una respuesta con un vídeo generado.
- Generación de material audiovisual privado: el modo privado, que no conserva archivos ni entradas de biblioteca, encaja en escenarios donde la confidencialidad del contenido generado es un requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo no se distribuye en pesos y solo se ejecuta en la infraestructura de eroq.
- GPU recomendadas: no disponible; el usuario no gestiona el hardware de inferencia.
- Ejecución en GPU de consumo: no aplicable, ya que no existen pesos descargables ni opciones de despliegue local.
- Opciones de despliegue: únicamente a través del studio web de eroq (https://eroq.ai/studio/video) o de la API REST (https://eroq.ai/v1/videos/generations), además del servidor MCP remoto (https://eroq.ai/mcp). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la API es asíncrona y el tiempo de render no se documenta en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos publicados | Contexto/duración | Licencia | Acceso |
|---|---|---|---|---|---|
| eroq Motion Phone | Texto/imagen a vídeo vertical con audio | No | 5-15 s, 768p/1080p/2K | eroq-terms (propietaria) | Studio y API de eroq |
| Alternativas de texto a vídeo de código abierto | Texto a vídeo | Sí (en muchos casos) | Variable según modelo | Variables (Apache, MIT, otras) | Descarga local o servicios |
| Alternativas de texto a vídeo comerciales | Texto a vídeo | No | Variable | Propietarias | API de cada proveedor |

No se dispone de datos concretos de modelos comparables en la información proporcionada; la comparación cuantitativa de parámetros, contexto y rendimiento se marca como no disponible.

## Limitaciones y advertencias

- No se publican pesos ni detalles de arquitectura, parámetros o entrenamiento, lo que impide auditar el modelo o replicarlo.
- El acceso está atado a la plataforma eroq: no hay despliegue local ni inferencia offline.
- La licencia es propietaria (eroq-terms) y puede imponer restricciones para uso comercial; es necesario revisar los términos en https://eroq.ai/legal/terms.
- El modelo está etiquetado como "not-for-all-audiences" y "uncensored": el contenido generado puede ser sensible y su uso está limitado por la política de uso aceptable (solo ficción, nada con menores, nada con personas reales identificables sin consentimiento, nada ilegal, solo para mayores de 18 años).
- Riesgo de alucinación visual y de artefactos propios de la generación de vídeo (inconsistencias temporales, deformaciones en manos o rostros), aunque no se documentan tasas concretas.
- No se especifican los idiomas soportados para el prompt ni para las voces generadas.
- La duración máxima de 15 segundos limita su uso para piezas de mayor metraje sin concatenación externa.
- No hay datos publicados de benchmarks, latencia ni throughput que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/eroq-ai/eroq-motion-phone
- Studio: https://eroq.ai/studio/video
- Página del modelo: https://eroq.ai/models/eroq-motion-phone
- Documentación de la API: https://eroq.ai/docs
- Referencia de la API de vídeo: https://eroq.ai/docs/video
- Servidor MCP remoto: https://eroq.ai/mcp
- Términos de licencia: https://eroq.ai/legal/terms
- Política de uso aceptable: https://eroq.ai/legal/aup
- Panel de desarrolladores (API key): https://eroq.ai/dashboard/developers
