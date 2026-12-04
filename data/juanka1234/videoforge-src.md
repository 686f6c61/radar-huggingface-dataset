# JuanKa1234/videoforge-src

## Resumen

VideoForge IA es una aplicación de generación automática de vídeo narrado distribuida a través de un repositorio de Hugging Face bajo el identificador `JuanKa1234/videoforge-src`. No se trata de un modelo de pesos entrenados, sino de un proyecto de software (código fuente de una aplicación) que orquesta varios servicios externos de IA para producir vídeos MP4 a partir de un tema textual. El repositorio tiene un tamaño de 0.0 GB, lo que confirma que no contiene pesos de modelo ni artefactos binarios de gran tamaño.

La aplicación combina cuatro componentes: generación de guion mediante Pollinations Text, generación de imágenes por escena mediante Pollinations / Flux, síntesis de voz con Edge-TTS y montaje final con FFmpeg (efecto Ken Burns, fundidos y concatenación de capítulos). El resultado es un MP4 narrado de entre 1 y 120 minutos según el plan de uso.

Es relevante ahora como ejemplo de patrón de "aplicación orquestadora" sobre infraestructura de IA ajena: no requiere API keys del usuario, delega la inferencia en servicios gratuitos y añade capas de tolerancia a fallos (respaldo procedural de imágenes, dos motores de respaldo de voz). La información pública disponible es escasa: no hay model card técnica, no hay pipeline declarado, no hay licencia especificada y el repositorio no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicación orquestadora de servicios externos (Pollinations Text, Pollinations/Flux, Edge-TTS, FFmpeg); no es un modelo de pesos |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (depende del servicio de texto externo Pollinations) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Narración en español (variantes de Colombia, México, España y Argentina), inglés, portugués y francés según las voces de Edge-TTS citadas en la model card |
| Licencia | No disponible |
| Formato de pesos | No aplica: repositorio de código fuente (0.0 GB); salidas en MP4 |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal propia ni proceso de entrenamiento asociado a este repositorio. VideoForge IA es un pipeline de software que encadena servicios: (1) un generador de texto externo (Pollinations Text) produce el guion dividido por capítulos con continuidad entre ellos; (2) un generador de imágenes (Pollinations / Flux) crea una imagen por escena según el estilo seleccionado (documental, anime, cyberpunk, pixel art o estilo propio), con respaldo procedural si el servicio falla y regeneración individual por escena; (3) Edge-TTS sintetiza la narración con velocidad ajustable y dos motores de respaldo; (4) FFmpeg realiza el montaje con efecto Ken Burns (zoom/pan alternado), fundidos, sincronización de audio y concatenación de capítulos en un `final.mp4`.

El proyecto incorpora mecanismos de robustez operativa: pausa y reanudación que sobreviven a reinicios del servidor, limpieza de clips intermedios, eliminación de proyectos y uso automático del binario de FFmpeg empaquetado en `imageio-ffmpeg` cuando el sistema no lo tiene. La gestión de estado se realiza en disco, en `/home/user/videoforge_data/projects/<id>/`, con estado, escenas, audios, capítulos y vídeo final. No se documenta ningún proceso de RLHF, DPO ni dataset de entrenamiento, porque no hay modelo entrenado.

## Capacidades

- Generación de guion textual a partir de un tema, con continuidad entre capítulos para vídeos de 1 a 120 minutos.
- Tres modos de guion: IA completa (Pollinations Text), plantilla rápida (narración estructurada sin dependencia del servicio de texto) y manual (cada párrafo equivale a una escena).
- Generación de imágenes por escena con estilos predefinidos (documental, anime, cyberpunk, pixel art) o estilo personalizado.
- Respaldo procedural de imagen ante fallos del servicio y regeneración individual de cualquier escena con re-renderizado automático de lo dependiente.
- Síntesis de voz con Edge-TTS en varias variantes de español (Colombia, México, España, Argentina), inglés, portugués y francés, con velocidades ajustables y dos motores de respaldo.
- Montaje automático con FFmpeg: efecto Ken Burns, fundidos, sincronización de audio, un MP4 por capítulo y concatenación del vídeo final.
- Control de ejecución: pausar/reanudar con persistencia entre reinicios del servidor, limpieza de clips intermedios y eliminación de proyectos.
- Descarga del MP4 final desde la interfaz web servida en `http://localhost:8080`.
- No se documentan tool calling, function calling, razonamiento multi-paso propio ni modo thinking: esas capacidades pertenecen a los servicios externos invocados, no al repositorio.

## Casos de uso

- Creación de vídeos documentales cortos para canales de YouTube o redes: el modo IA completa genera guion, imágenes y narración de forma desatendida, adecuado para piezas de 5 minutos en el plan gratuito.
- Producción de contenido educativo narrado en español: las voces de Colombia, México, España y Argentina permiten adaptar el registro al público objetivo sin grabar audio.
- Prototipado rápido de vídeos explicativos de producto: el modo manual permite pegar un guion ya redactado y obtener un MP4 con imágenes generadas y voz sintética en una sola pasada.
- Generación de vídeos largos por capítulos (hasta 120 minutos): la división en capítulos con continuidad y la pausa/reanudación persistente permiten trabajos de varias horas sin perder progreso.
- Contenido multilingüe: el soporte de inglés, portugués y francés en la narración permite reutilizar el mismo flujo para audiencias internacionales.
- Experimentación con estilos visuales: la selección de estilo (anime, cyberpunk, pixel art, documental) y la regeneración por escena facilitan iterar sobre la dirección de arte sin rehacer el proyecto completo.
- Demostración de pipelines de IA sin API keys: útil en talleres y entornos formativos donde no se pueden distribuir credenciales de servicios comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica para inferencia local de un modelo; la generación de texto e imágenes se delega en servicios externos (Pollinations / Flux). El consumo local es de CPU y disco.
- GPU recomendadas: no se requiere GPU para el pipeline; FFmpeg puede aprovechar aceleración por hardware si está disponible, pero la model card no lo documenta.
- GPU de consumo: irrelevante para el funcionamiento del pipeline; cualquier máquina capaz de ejecutar Python y FFmpeg es suficiente.
- Almacenamiento: los proyectos se guardan en `/home/user/videoforge_data/projects/<id>/`; vídeos de 1 a 2 horas requieren espacio considerable para escenas, audios, capítulos y `final.mp4`.
- Despliegue: ejecución local mediante `bash run.sh`, que instala dependencias y sirve la interfaz en `http://localhost:8080`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, porque no hay modelo que servir.
- Latencia y throughput: no disponibles; la model card advierte que los servicios gratuitos de imagen son limitados, se generan en serie con reintentos y que vídeos de 1 a 2 horas pueden tardar horas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada proyectos comparables con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de IA: es una aplicación que depende de servicios externos gratuitos; su calidad y disponibilidad están acotadas por Pollinations Text, Pollinations / Flux y Edge-TTS.
- Licencia no especificada: no se indica licencia en el repositorio, lo que impide determinar si el uso comercial es admisible. Verificar antes de cualquier despliegue en producción.
- Dependencia de servicios de terceros sin contrato: los servicios gratuitos de imagen son limitados, se ejecutan en serie con reintentos y pueden fallar o cambiar sin aviso.
- Riesgo de alucinación en el guion: el texto lo produce un servicio externo; la model card no documenta verificación factual ni moderación de contenido.
- Modelo de negocio basado en honorabilidad: los códigos `FUNDA-PLUS-2026`, `FUNDA-FULL-2026` y `VIDEOFORGE-DUENO-2026` son públicos y editables en `PUBLIC_CODES` dentro de `app.py`, por lo que los límites de plan no son técnicamente exigibles.
- Idiomas: la interfaz y la documentación están en español; la cobertura de idiomas de la narración se limita a los indicados (español en cuatro variantes, inglés, portugués y francés).
- Sin métricas de calidad publicadas: no hay benchmarks, evaluaciones subjetivas ni datos de latencia medidos.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; sin señales de mantenimiento comunitario.
- Advertencia de seguridad: la aplicación se sirve en localhost sin que la model card documente autenticación ni aislamiento; revisar antes de exponerla en red.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JuanKa1234/videoforge-src
- Pollinations (servicio de texto e imágenes citado): https://pollinations.ai
- Edge-TTS (síntesis de voz citada): https://github.com/rany2/edge-tts
- FFmpeg: https://ffmpeg.org
- imageio-ffmpeg: https://github.com/imageio/imageio-ffmpeg
