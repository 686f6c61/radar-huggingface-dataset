# bbljared/BBLClips

## Resumen

BBLClips es un paquete de software de edición automática de vídeo para Windows, distribuido a través de Hugging Face por el usuario bbljared, que convierte VODs de streaming en clips verticales 9:16 listos para publicar. No se trata de un modelo de lenguaje ni de un modelo fundacional al uso: es un bundle autocontenido de 13,4 GB que integra un modelo de IA no especificado, transcripción de voz a texto, herramientas de vídeo y una biblioteca de música libre. Su función es localizar los momentos destacados de un directo, recortarlos, reencuadrarlos, añadir subtítulos palabra por palabra y musicalizarlos.

El producto resuelve el flujo de trabajo de los creadores de contenido que emiten en directo y necesitan generar clips cortos sin subir material a servicios en la nube. Toda la ejecución es local, sin cuenta ni subida de datos, lo que constituye su principal propuesta de valor frente a herramientas SaaS de recorte automático. La distribución se realiza como un único archivo ZIP para Windows 10/11 de 64 bits.

La información disponible es la de la model card del autor y los metadatos de Hugging Face. No se especifican la arquitectura del modelo subyacente, el número de parámetros, la longitud de contexto ni los idiomas soportados, por lo que estos datos se indican como no disponibles a lo largo de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (bundle de aplicación con modelo de IA no especificado) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | bblclips-bundle (licencia propia, enlazada en LICENSES.md) |
| Formato de pesos | No disponible (distribución como ZIP de aplicación Windows de 13,4 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo de IA incluido en el paquete. La model card describe el producto como un contenedor que agrupa "el modelo de IA, speech-to-text, herramientas de vídeo y un pack de música gratuito", pero no detalla qué modelo se emplea, su procedencia, su tamaño ni su método de entrenamiento. Tampoco se indica si hubo ajuste fino, RLHF o DPO, ni la composición del dataset.

A nivel de producto, el sistema encadena varias etapas: análisis del VOD completo para detectar momentos "funny, hype, clutch y story beats" con supresión de repeticiones; recorte y reencuadre a 9:16 con disposición de facecam arriba y gameplay abajo (o pantalla completa); generación de subtítulos palabra por palabra, línea de acción y gancho; y selección musical con ducking bajo la voz y efectos de sonido. Existe además un editor integrado que acepta instrucciones en lenguaje natural ("no music", "full screen"). No se especifica qué componente tecnológico implementa cada etapa.

## Capacidades

- Análisis automático de VODs completos para identificar momentos destacados (graciosos, de hype, clutch y narrativos) con omisión de repeticiones.
- Recorte y reencuadre automático a formato vertical 9:16, con dos disposiciones: facecam arriba y gameplay abajo, o pantalla completa.
- Generación de subtítulos palabra por palabra, línea de acción y gancho por clip.
- Selección de música según el tono del clip, con inserción en el momento álgido, atenuación bajo la voz (ducking) y efectos de sonido.
- Flujo de aprobación o rechazo clip a clip por parte del usuario.
- Edición mediante instrucciones en lenguaje natural a través del editor integrado.
- Transcripción de voz a texto (speech-to-text) incluida en el paquete.
- Importación de pistas de música propias.
- Ejecución totalmente local, sin cuenta ni subida de datos.
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, visión general, audio más allá de la transcripción ni multilingüismo.

## Casos de uso

- Recorte de VODs de directos de gaming: el sistema analiza un VOD de dos horas y extrae clips con los momentos clutch y de reacción, reencuadrados a 9:16 con facecam arriba y gameplay abajo, listos para TikTok, YouTube Shorts o Reels.
- Producción de clips para creadores de habla hispana o de cualquier idioma: al incluir transcripción de voz a texto y subtítulos automáticos, permite generar clips con texto en pantalla sin edición manual, siempre que el idioma del directo esté cubierto por el motor de transcripción (no especificado).
- Canales de clips de terceros: un operador puede procesar VODs ajenos y aprobar o rechazar cada clip antes de publicar, usando el flujo de revisión integrado.
- Automatización de publicación en redes: los clips exportados se suben manualmente a TikTok, YouTube o Instagram, donde se pueden añadir sonidos en tendencia, según indica la propia model card.
- Edición conversacional sin conocimientos técnicos: un creador puede pedir cambios en lenguaje natural ("no music", "full screen") en lugar de usar un editor de vídeo tradicional.
- Flujos con requisitos de privacidad: estudios o creadores que no pueden subir material a servicios cloud pueden procesar VODs íntegramente en local, sin cuenta ni transferencia de datos.
- Equipos con hardware modesto: en equipos sin GPU NVIDIA, el procesamiento por CPU permite generar clips de un VOD de dos horas en aproximadamente 1,5 a 3 horas, suficiente para flujos por lotes no urgentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta estimaciones de rendimiento de procesamiento: en modo rápido con GPU NVIDIA de 8 GB o más de VRAM, unos 10 minutos para un VOD de dos horas en una tarjeta reciente; en modo CPU, entre 1,5 y 3 horas para el mismo VOD.

## Requisitos de hardware

- Sistema operativo: Windows 10 u 11, 64 bits.
- Memoria RAM: 16 GB.
- Disco: unos 30 GB libres (descarga más descompresión).
- Modo rápido: GPU NVIDIA con 8 GB o más de VRAM; aproximadamente 10 minutos para un VOD de dos horas en una tarjeta reciente.
- Modo sin GPU NVIDIA: procesamiento por CPU; aproximadamente 1,5 a 3 horas para un VOD de dos horas.
- El primer arranque pregunta qué modo usar e indica cuál es más rápido en el equipo del usuario.
- Existe un script "Check my PC.bat" que verifica los requisitos en aproximadamente un minuto.
- Opciones de despliegue: aplicación de escritorio Windows empaquetada en ZIP, sin soporte documentado para vLLM, llama.cpp, Ollama, TGI ni servidores de inferencia.
- Latencia y throughput: solo las estimaciones de tiempo total por VOD indicadas arriba; no se publican métricas de latencia por clip ni de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (herramientas locales de recorte automático de clips) ni datos de rendimiento que permitan una comparación rigurosa. Las alternativas habituales del mercado son servicios SaaS en la nube, pero no se dispone de datos verificables en esta ficha para compararlas.

## Limitaciones y advertencias

- La licencia es "other" con nombre "bblclips-bundle" y enlace a LICENSES.md; no se detallan en la información disponible las condiciones de uso comercial, por lo que es imprescindible revisar dicho archivo antes de cualquier uso en producción.
- El paquete no está firmado digitalmente; Windows mostrará el aviso "Windows protected your PC", que el autor atribuye a la ausencia de firma de código.
- Solo funciona en Windows 10/11 de 64 bits; no hay versiones para macOS ni Linux.
- No se especifican los idiomas soportados por el motor de transcripción ni por el modelo de IA, lo que impide garantizar la calidad de subtítulos en castellano u otros idiomas.
- No se documentan sesgos, tasas de alucinación ni límites de contexto del modelo subyacente; al tratarse de una caja cerrada, no es posible auditarlos.
- La música incluida es de Kevin MacLeod bajo CC BY 4.0 y requiere atribución; la aplicación ofrece un botón "Copy music credit" para pegar la línea de crédito en la descripción del vídeo.
- El tamaño de descarga (13,4 GB) y el espacio en disco requerido (unos 30 GB) pueden ser prohibitivos en equipos con almacenamiento limitado.
- El procesamiento por CPU es lento (1,5 a 3 horas por VOD de dos horas), lo que limita su uso en flujos que requieran inmediatez.
- Al no publicarse benchmarks ni detalles del modelo, no es posible evaluar la calidad objetiva de la detección de momentos destacados ni de los subtítulos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bbljared/BBLClips
- Descarga directa (Windows, 13,4 GB): https://huggingface.co/bbljared/BBLClips/resolve/main/BBLClips-1.0-windows.zip?download=true
- Licencia del bundle: https://huggingface.co/bbljared/BBLClips/blob/main/LICENSES.md
- Música incluida (Kevin MacLeod, CC BY 4.0): https://incompetech.com
