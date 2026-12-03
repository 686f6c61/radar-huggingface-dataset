# elliotmarsh/magi-2

## Resumen

MAGI-2 es un modelo de generación de vídeo desarrollado por Sand.ai que aborda uno de los problemas clásicos de los pipelines de vídeo generativo: la desincronización entre imagen y sonido cuando ambos se producen con herramientas separadas. El modelo genera en una sola pasada hasta 30 segundos de vídeo a 1080p con audio nativo sincronizado, incluyendo diálogo, efectos físicos, ambiente y banda sonora. Está disponible como modelo insignia dentro del estudio Magi AI.

La arquitectura procesa fotogramas de vídeo y tokens de audio conjuntamente en un único Transformer, lo que permite que la línea temporal de imagen y sonido sea compartida en lugar de alinearse a posteriori. Acepta múltiples modos de entrada: texto a vídeo, primer y último fotograma, y referencia multimodal con hasta 20 elementos (10 imágenes, 5 vídeos y 5 clips de audio) a los que se asigna un rol específico.

El modelo resulta relevante para producción audiovisual de ciclo corto —anuncios, escenas de diálogo, storyboards multi-plano— donde la consistencia de personajes, producto y voz entre planos es crítica. Según la model card, ocupa el primer puesto en la categoría image-to-video del leaderboard público de Artificial Analysis con 1163 Elo sobre 6.060 muestras. La ficha de Hugging Face corresponde a una publicación de terceros (usuario elliotmarsh), no a un repositorio oficial con pesos descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer único que procesa conjuntamente fotogramas de vídeo y tokens de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | no disponible (la model card no publica pesos; inference: false) |

## Arquitectura y entrenamiento

MAGI-2 se describe como un Transformer que procesa en una misma pasada los fotogramas de vídeo y los tokens de audio, de modo que diálogo, efectos, ambiente y música se generan dentro de la misma línea temporal que la imagen. Esta integración sustituye el flujo habitual de generar vídeo mudo y sincronizar después el audio con una herramienta externa. El modelo soporta además planificación autónoma de cámara y edición precisa según la descripción de Sand.ai recogida en la model card.

No se han publicado en la información disponible datos sobre el número de parámetros, el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla la innovación de atención o el esquema de decodificación empleado. Los únicos datos técnicos confirmados son los de capacidad: duración de 4 a 30 segundos, resolución de hasta 1080p, audio opcional sincronizado y hasta 20 referencias multimodales por tarea.

## Capacidades

- Generación de vídeo a partir de texto, con control de acción, cámara y sonido; los timestamps o beats del guion pueden sugerir cortes dentro de una misma generación.
- Condicionamiento por primer y último fotograma: la imagen inicial fija la composición y la relación de aspecto, y el fotograma final permite aterrizar en un producto, una pose o el siguiente plano.
- Referencia multimodal: hasta 20 referencias por tarea (10 imágenes, 5 vídeos y 5 clips de audio) con un rol asignado a cada una, para mantener la identidad de personajes, productos o voces.
- Audio nativo sincronizado opcional: diálogo hablado, efectos físicos, sonido ambiente y banda sonora generados en la misma pasada que la imagen.
- Planificación autónoma de cámara y edición precisa, según la descripción de Sand.ai.
- Soporte multilingüe limitado al inglés (idioma declarado: en).
- No se documenta en la información disponible soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Anuncios de producto con revisión iterativa: se fija una imagen del producto como referencia y se prueban distintos movimientos de cámara, duraciones o líneas de diálogo manteniendo el producto reconocible entre versiones, gracias a las referencias multimodales y al condicionamiento por fotograma.
- Escenas de diálogo con audio sincronizado: el modelo genera la interpretación y la línea hablada en la misma pasada, lo que evita el paso de doblaje y alineación manual en piezas cortas de hasta 30 segundos.
- Storyboards multi-plano: el uso de timestamps o beats para sugerir cortes dentro de una generación permite producir varias transiciones en un único clip, útil para previsualizar secuencias antes de rodaje.
- Transiciones controladas entre planos: el condicionamiento por primer y último fotograma permite encadenar un plano con el siguiente aterrizando en una pose o producto concretos, lo que facilita el montaje posterior.
- Prototipado rápido de campañas: un brief escrito con quién aparece, qué se mueve, dónde está la cámara y qué se oye se traduce directamente en un clip con sonido, reduciendo el ciclo de revisión creativa.
- Consistencia de personaje entre clips: el uso de referencias de imagen y audio permite mantener rasgos faciales, vestuario y voz entre planos relacionados, útil en series cortas o contenido episódico.
- Previsualización de efectos y ambiente: la generación de efectos físicos y ambiente en la misma línea temporal sirve para validar la sonorización de una escena antes de la postproducción final.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Artificial Analysis image-to-video (Elo) | 1163 | 6.060 muestras; primer puesto de la categoría según la model card |
| Dreamina Seedance 2.5 (referencia) | 1158 Elo | Entrada adyacente en el mismo leaderboard |
| Utopai X (referencia) | 1147 Elo | Entrada adyacente en el mismo leaderboard |

No se han publicado en la información disponible resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros); los únicos datos son los del leaderboard público de Artificial Analysis citado en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card no publica pesos ni requisitos de ejecución (inference: false).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible; no se confirma que el modelo sea ejecutable localmente.
- Opciones de despliegue: el acceso documentado es el estudio online Magi AI (https://magiai.org/); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El único dato económico es el precio de API listado en Artificial Analysis, 4,80 USD por minuto de vídeo generado.

## Comparativa con modelos similares

| Modelo | Desarrollador | Duración | Resolución | Audio nativo | Elo I2V (Artificial Analysis) | Licencia |
|---|---|---|---|---|---|---|
| MAGI-2 | Sand.ai | 4–30 s | hasta 1080p | Sí, sincronizado | 1163 | other |
| Dreamina Seedance 2.5 | no disponible en la información | no disponible | no disponible | no disponible | 1158 | no disponible |
| Utopai X | no disponible en la información | no disponible | no disponible | no disponible | 1147 | no disponible |

La comparativa se limita a las entradas adyacentes del leaderboard citado en la model card; no se dispone de especificaciones técnicas de los modelos alternativos para comparar parámetros, contexto o licencia.

## Limitaciones y advertencias

- Las referencias no sustituyen la revisión del fotograma final: caras, marcajes de producto, texto en pantalla y contactos físicos complejos requieren una pasada humana de control de calidad.
- Riesgo de alucinación visual y sonora: la model card no documenta métricas de fidelidad ni de consistencia temporal más allá del leaderboard citado.
- Idioma: solo se declara inglés, lo que limita el diálogo generado en otros idiomas.
- Licencia "other": no se especifican los términos de uso comercial; es necesario consultar las condiciones de Sand.ai antes de un despliegue en producción.
- Los derechos sobre personas reales, productos de marca y medios de origen recaen sobre quien envía la tarea, según advierte la model card.
- La publicación en Hugging Face es de un tercero (elliotmarsh) y no incluye pesos descargables; el acceso real al modelo es a través del estudio Magi AI.
- El dato de 1163 Elo corresponde al leaderboard público y no a una prueba privada dentro de Magi AI, como aclara la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/elliotmarsh/magi-2
- Estudio Magi AI: https://magiai.org/
- Leaderboard image-to-video de Artificial Analysis: https://artificialanalysis.ai/video/leaderboard/image-to-video
