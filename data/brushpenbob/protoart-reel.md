# brushpenbob/protoart-reel

## Resumen

ProtoArt Reel 1.9.1 es una aplicación de escritorio para macOS dedicada a la grabación de pantalla y la edición de vídeo, distribuida a través de Hugging Face como una imagen de disco (`.dmg`) y no como pesos de un modelo de aprendizaje automático. La desarrolla el autor identificado como brushpenbob (repositorio en GitHub bajo la organización theprotoart) y su propuesta es un editor tipo ScreenFlow que ejecuta todo el procesamiento en local, sin cuentas de usuario ni telemetría.

El repositorio ocupa 1,7 GB y contiene el binario firmado con licencia Apache 2.0. La aplicación incorpora funciones asistidas por modelos que corren en el propio Mac, como la detección y el corte de muletillas ("ums" y "uh"), el aislamiento o eliminación de sonidos descritos en lenguaje natural (SAM-Audio), la síntesis de voz y clonación con KittenTTS, y la extensión musical sin cortes (REMIX). Estas capacidades se apoyan en componentes nativos escritos en Rust y en un runtime Electron 44.11.2.

Es relevante ahora porque ejemplifica el patrón de aplicaciones de escritorio que empaquetan modelos pequeños de audio y vídeo para uso offline, sin depender de APIs en la nube, y porque su versión 1.9.1 migra parte del procesamiento (detección de ums, formas de onda y exportación de audio) a un helper nativo en Rust con una mejora declarada de 2 a 3 veces en velocidad. No se trata, por tanto, de un modelo de lenguaje ni de un modelo multimodal publicable como checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación de escritorio Electron 44.11.2 con helper nativo en Rust; no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible; la síntesis de voz KittenTTS es en inglés por defecto |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; se distribuye como `ProtoArt-Reel-1.9.1.dmg` |
| Plataforma | macOS 14.2 o superior, Apple silicon (M1 o posterior) |
| Tamano del repositorio | 1,7 GB |
| Firma | Build de prueba no notarizado (requiere "Open Anyway" en Ajustes del sistema) |
| Checksum SHA-256 | `555376a390202d4eab0931306542a3e6d4b5ad07931f9af52bfc74f6477e3d74` |

## Arquitectura y entrenamiento

No hay información sobre entrenamiento de un modelo base: el artefacto publicado es una aplicación, no un checkpoint. La arquitectura del producto combina una interfaz Electron 44.11.2 (con las correcciones de seguridad de navegador más recientes) y un helper nativo en Rust que asume las tareas de detección de ums, generación de formas de onda y medición de sonoridad de la línea de tiempo, y exportación de audio (WAV o AAC mediante el codificador de Apple). Según la model card, esta migración parcial mantiene los mismos resultados con una mejora de rendimiento de 2 a 3 veces y evita que el editor se bloquee.

Las funciones inteligentes se apoyan en componentes locales: un entrenador de voz que aprende cómo suenan las muletillas del usuario a partir de varias grabaciones de "umm" y "uh", SAM-Audio para aislar o eliminar un sonido descrito en lenguaje natural, KittenTTS para voces sintéticas y clonación, y REMIX para extender música sin cortes. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, y no se indica qué modelos concretos de SAM-Audio o KittenTTS se empaquetan ni con qué versiones.

## Capacidades

- Grabación de pantalla en macOS con reanudación automática tras bloqueo o suspensión del Mac.
- Edición multipista con pistas de vídeo y audio autodenominadas (Video 1, Video 2, Audio 1, Audio 2), eliminación de pistas vacías y panel de herramientas modular.
- Detección y corte de muletillas ("ums", "uh" y rellenos) con entrenamiento personalizado de la voz del usuario y reentrenamiento a partir de fragmentos marcados manualmente.
- Detección de rellenos ampliables: respiración, estornudo, tos y sonidos propios enseñados por el usuario.
- Aislamiento o eliminación de un sonido descrito en lenguaje natural mediante SAM-Audio, ejecutado en local.
- Síntesis de voz y clonación de voz con KittenTTS, en inglés por defecto.
- Extensión musical sin cortes (REMIX) y curvas de fundido arrastrables.
- Zoom dinámico por clip con puntos de entrada y salida y suavizado (ease in/ease out), con carril de keyframes por pista (Zoom, Volume, Pan).
- Transiciones, incluidos Iris y Letterbox, fundidos cruzados al solapar clips, cortes de película (L-cut, J-cut, smash cut) y paquetes de estilo (documental de naturaleza, anuncio, tráiler, VHS, deportes, videoblog de viajes, última hora).
- Fundido mínimo en cada borde de clip para evitar clics en reproducción y exportación.
- Exportación de vídeo y de audio solo (WAV o AAC).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, por no tratarse de un modelo de lenguaje.

## Casos de uso

- Edición de screencasts y tutoriales técnicos: la detección de ums y rellenos permite limpiar una grabación larga de forma semiautomática, marcando o cortando cada muletilla y conservando el resto del audio intacto.
- Producción de vídeos formativos con voz propia: el entrenador de voz aprende cómo suenan las muletillas del presentador y las localiza por ear en las funciones Ums y Auto Edit, útil para grabaciones recurrentes de un mismo docente.
- Entrevistas y pódcasts con invitados: el flujo FILLER permite arrastrar sobre cada um en la pista de voz, escucharlo y enviarlo al entrenador, de modo que un invitado que no lee guiones también queda cubierto por el modelo aprendido.
- Limpieza de audio en postproducción: SAM-Audio permite aislar o eliminar un sonido concreto descrito en lenguaje natural (por ejemplo, un ruido de fondo) sin salir del Mac.
- Creación de contenido para redes: los paquetes de estilo y las transiciones (Iris, Letterbox, VHS, tráiler) permiten aplicar una estética coherente a clips cortos sin herramientas externas.
- Locución y doblaje de pruebas: KittenTTS con clonación de voz en inglés permite generar narraciones provisionales para maquetas antes de grabar la voz definitiva.
- Documentales y vídeos de viaje con música continua: REMIX extiende una pista musical sin cortes y las curvas de fundido arrastrables ajustan la mezcla con precisión.
- Automatización de la exportación de audio: el helper en Rust exporta WAV o AAC con el codificador de Apple de forma más rápida, adecuado para pipelines que necesiten separar la pista de voz para transcripción posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta una cifra de rendimiento interna: las tareas migradas a Rust (detección de ums, formas de onda y sonoridad, exportación de audio) son "aproximadamente 2 a 3 veces más rápidas" que en la versión anterior, sin cifras absolutas de latencia ni de throughput.

## Requisitos de hardware

- Plataforma obligatoria: Mac con Apple silicon (M1 o posterior) y macOS 14.2 o superior. No hay versión para Intel ni para Windows o Linux.
- VRAM: no aplica; el procesamiento usa la memoria unificada del SoC Apple. No se publica un mínimo de memoria RAM.
- GPU recomendadas: no disponible; se ejecuta sobre la GPU integrada del chip Apple silicon.
- Cabe en GPU de consumo: sí, en cualquier Mac con M1 o posterior, al no requerir GPU dedicada.
- Despliegue: instalación mediante el `.dmg` desde la pestaña Files del repositorio; build no notarizado, por lo que el primer arranque exige "Abrir de todos modos" en Ajustes del sistema > Privacidad y seguridad.
- Verificación de integridad: `shasum -a 256 ProtoArt-Reel-1.9.1.dmg` debe devolver `555376a390202d4eab0931306542a3e6d4b5ad07931f9af52bfc74f6477e3d74`.
- Latencia y throughput: no disponible; solo se declara la mejora relativa de 2 a 3 veces en las tareas migradas a Rust.
- Almacenamiento: el repositorio ocupa 1,7 GB; el espacio necesario tras la instalación no se detalla.

## Comparativa con modelos similares

| Producto | Tipo | Plataforma | Precio y licencia | Funciones destacadas |
|---|---|---|---|---|
| ProtoArt Reel 1.9.1 | Editor y grabador de pantalla | macOS 14.2+, Apple silicon | Apache 2.0, build de prueba no notarizado | Ums aprendidos, SAM-Audio local, KittenTTS, REMIX |
| ScreenFlow | Editor y grabador de pantalla | macOS | Comercial, propietario | Edición multipista consolidada, sin modelos locales documentados |
| DaVinci Resolve | Editor y etalonaje | macOS, Windows, Linux | Versión gratuita y Studio de pago, propietario | Zoom dinámico, keyframes, efectos; mucho más pesado |
| OBS Studio | Grabación y emisión | macOS, Windows, Linux | GPL, gratuito | Grabación y streaming; edición muy limitada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de ProtoArt Reel con estas alternativas; la comparación es funcional y de plataforma.

## Limitaciones y advertencias

- No es un modelo de IA publicable: no incluye pesos, tokenizador ni configuración de inferencia; quien busque un checkpoint para integrar en su propio pipeline no lo encontrará aquí.
- Exclusivo de macOS 14.2 o superior y Apple silicon (M1 o posterior); sin soporte para Intel, Windows ni Linux.
- Build de prueba no notarizado: requiere abrir desde Ajustes del sistema > Privacidad y seguridad y aceptar el aviso, lo que añade fricción y riesgos de seguridad en entornos corporativos.
- El repositorio no incluye una política de privacidad ni un análisis de terceros; la afirmación de que "nada se sube" procede únicamente de la model card del autor.
- KittenTTS está en inglés por defecto; no se documentan otros idiomas para la síntesis ni para la clonación de voz.
- La detección de ums depende de un entrenamiento previo con la voz del usuario; su precisión en voces distintas o en idiomas no ingleses no está cuantificada.
- No se especifican las versiones ni las licencias de los modelos empaquetados (SAM-Audio, KittenTTS); conviene revisar el repositorio de GitHub antes de un uso comercial.
- Riesgo de falsos positivos y negativos en el corte automático de rellenos; la model card no publica métricas de precisión o recall.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de calidad; al no ser un modelo generativo de texto, estos conceptos no aplican del mismo modo, pero tampoco hay auditoría disponible.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brushpenbob/protoart-reel
- Código fuente en GitHub: https://github.com/theprotoart/protoart-reel
