# BeileiCui/CARE3R

## Resumen

CARE3R es un modelo feed-forward de reconstruccion 3D monocular con conciencia de contacto, desarrollado por BeileiCui, orientado especificamente a endoscopia quirurgica. A partir de secuencias RGB monoculares de endoscopio, predice profundidad metrica, mapas de puntos, poses de camara y mascaras de instrumentos quirurgicos en una sola pasada, sin optimizacion por escena.

El modelo se distribuye como un checkpoint en formato safetensors de aproximadamente 4,9 GB en el repositorio de Hugging Face, con una libreria propia (`care3r`) y una CLI de inferencia (`care3r-infer`). Su relevancia radica en abordar un problema practico de cirugia minimamente invasiva: reconstruir la geometria de la cavidad y detectar el contacto entre instrumentos y tejido a partir de video endoscopico monocular, donde la textura es escasa, la iluminacion es no uniforme y los movimientos de camara son complejos.

La informacion publica disponible es limitada: no se detallan el numero de parametros, la arquitectura interna ni los datos de entrenamiento, y la licencia aparece como "other" con terminos aun en preparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo feed-forward de reconstruccion 3D; depende de VGGT-Omega) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | other (terminos especificos en preparacion; uso de investigacion) |
| Formato de pesos | safetensors (`care3r.safetensors`, ~4,9 GB en el repo) |

## Arquitectura y entrenamiento

CARE3R es un modelo feed-forward para reconstruccion 3D monocular en endoscopia quirurgica. Segun la model card, predice simultaneamente profundidad metrica, mapas de puntos, poses de camara y mascaras de instrumentos a partir de secuencias monoculares de endoscopio. La inferencia se realiza sobre fotogramas ordenados de un unico flujo endoscopico monocular.

El modelo depende de una version fijada de VGGT-Omega, lo que sugiere que reutiliza o extiende el backbone de un modelo de reconstruccion 3D tipo VGGT. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO (poco habituales en modelos de vision). Tampoco se describe ninguna innovacion concreta de decodificacion o atencion mas alla de la naturaleza "contact-aware" del modelo.

## Capacidades

- Estimacion de profundidad metrica monocular a partir de imagenes RGB de endoscopio.
- Prediccion de mapas de puntos (point maps) para reconstruccion 3D de la escena.
- Estimacion de poses de camara a partir de secuencias de fotogramas ordenados.
- Segmentacion de instrumentos quirurgicos mediante mascaras.
- Modelado con conciencia de contacto (contact-aware), orientado a detectar interacciones instrumento-tejido.
- Procesamiento de secuencias monoculares de un unico flujo endoscopico.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Reconstruccion 3D intraoperatoria: a partir del video endoscopico, el modelo genera mapas de puntos y profundidad metrica que permiten construir una representacion tridimensional de la cavidad quirurgica para navegacion y planificacion.
- Deteccion de contacto instrumento-tejido: las capacidades contact-aware y la prediccion de mascaras de instrumentos permiten monitorizar cuando un instrumento toca tejido, util para sistemas de asistencia quirurgica o alertas de seguridad.
- Navegacion y localizacion de camara: la estimacion de poses de camara sobre secuencias ordenadas permite rastrear el movimiento del endoscopio, util en sistemas de realidad aumentada quirurgica.
- Analisis retrospectivo de grabaciones quirurgicas: procesar videos de archivo para extraer geometria, trayectorias de camara y presencia de instrumentos, facilitando estudios y auditorias.
- Evaluacion de tecnicas quirurgicas: el benchmark ESD-Contact mencionado en la model card sugiere su uso para evaluar rendimiento en tareas de diseccion submucosa endoscopica con contacto.
- Investigacion en vision quirurgica: como base para experimentos de reconstruccion monocular en dominios con textura escasa e iluminacion no uniforme.
- Integracion en pipelines de formacion: generar reconstrucciones 3D de escenas quirurgicas para simuladores o material docente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de un benchmark denominado ESD-Contact y documentacion de evaluacion convencional en el repositorio de codigo, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint ocupa ~4,9 GB en safetensors, por lo que la inferencia en precision completa requerira al menos esa cantidad mas la memoria de activaciones y del backbone VGGT-Omega; una estimacion razonable supera los 8-12 GB, pero no esta confirmada.
- GPU recomendadas: no disponible. El entorno de referencia indicado es Python 3.11, PyTorch 2.5.1 y CUDA 12.4.
- Cabe en GPU consumer: no confirmado; por el tamano del checkpoint es probable que requiera GPU con al menos 12-16 GB de VRAM, aunque no hay datos oficiales.
- Opciones de despliegue: CLI propia `care3r-infer` (instalada desde el repositorio de codigo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas que permitan una comparativa cuantitativa fiable. Como referencias conceptuales del mismo ambito (reconstruccion 3D monocular feed-forward) se pueden citar VGGT y DUSt3R, pero no hay cifras en la informacion proporcionada para comparar parametros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CARE3R | no disponible | no disponible | no disponible | other (en preparacion) | Hugging Face + repo GitHub |
| VGGT (referencia) | no disponible | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha |
| DUSt3R (referencia) | no disponible | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha |

## Limitaciones y advertencias

- La licencia figura como "other" y los terminos especificos de CARE3R estan "en preparacion"; el checkpoint se ofrece para uso de investigacion, por lo que el uso comercial no esta garantizado.
- El modelo depende de VGGT-Omega y otros componentes upstream sujetos a sus propias licencias (ver NOTICE.md y LICENSES/ en el repositorio de codigo).
- No se documentan sesgos conocidos, pero al estar entrenado en un dominio muy especifico (endoscopia quirurgica) su generalizacion fuera de ese dominio es incierta.
- Riesgo de alucinacion geometria: como todo modelo de reconstruccion monocular, puede producir profundidades o mapas de puntos inconsistentes en zonas con poca textura, oclusiones o iluminacion deficiente.
- Requiere fotogramas ordenados de un unico flujo endoscopico monocular; no se documenta soporte para multiples vistas o flujos.
- No hay informacion sobre el numero de parametros, lo que dificulta estimar requisitos de hardware y coste de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-23) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/BeileiCui/CARE3R
- Repositorio de codigo: https://github.com/BeileiCui/CARE3R
- Documentacion del benchmark ESD-Contact: referenciada en el repositorio de codigo (no se proporciona URL directa)
- NOTICE.md y LICENSES/: incluidos en el repositorio de codigo
