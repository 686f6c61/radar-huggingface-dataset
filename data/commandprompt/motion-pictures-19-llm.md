# CommandPrompt/motion-pictures-19.llm

## Resumen

`CommandPrompt/motion-pictures-19.llm` es un repositorio alojado en Hugging Face que, pese a su sufijo `.llm`, no contiene un modelo de lenguaje: la model card lo describe como una pieza de video experimental de 54 segundos, resolución 1080×1920 a 30 fps, con audio sintético en español es-419 generado con espeak-ng y codificación H.264/AAC. El autor lo presenta como la entrega número 19 de una serie denominada æ://motion-pictures, vinculada a un entorno de reproducción propio llamado Plæyr.

El repositorio actúa como punto de enlace hacia los artefactos reales, que se sirven desde otro proyecto (`LutheranInstitute/molt-photos`): el MP4, un póster, un manifest JSON, el script de construcción en Python y pistas de subtítulos en español e inglés. La model card indica explícitamente que el corte está pendiente de revisión y sello de aprobación, que la escritura en el Space de Plæyr fue rechazada por permisos y que el botón de reproducción asociado al número 19 aún no está conectado.

Por tanto, no hay información sobre arquitectura de red neuronal, parámetros, contexto ni datos de entrenamiento. Cualquier evaluación como modelo de IA resulta imposible con los datos disponibles; la ficha se limita a documentar lo que el repositorio declara y a señalar las carencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo de IA; es una pieza de video) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español es-419 en el audio y subtítulos ES/EN del video; no aplica como modelo lingüístico |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (artefactos: MP4 H.264/AAC, JPG, JSON, Python, VTT) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de modelo. El contenido es un video de 54 segundos, 1080×1920 píxeles, 30 fps, con audio sintetizado mediante espeak-ng en español es-419. La model card aclara que no se empleó tiny-voca-latam, que no se ejecutaron motores Codex/MuJoCo y que no se utilizó la secuencia original æ-dude. El proceso de generación se documenta parcialmente en un script `build.py` alojado en el repositorio `LutheranInstitute/molt-photos`, pero no se detalla en la información proporcionada.

No hay datos sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones técnicas de modelado. El hash SHA-256 remoto declarado para el MP4 es `0b2afa1d7d1e58295e4d5cf6746addaeee276133ddb6a5ac82116336e793fc56`.

## Capacidades

- Reproducción de una pieza de video experimental de 54 segundos en formato vertical 1080×1920 a 30 fps.
- Audio sintético en español es-419 generado con espeak-ng.
- Subtítulos en español e inglés en formato VTT.
- Manifest JSON y script de construcción en Python para reproducir el pipeline.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión artificial, tool calling, agentes ni multilingüismo como modelo.

## Casos de uso

- Archivado de arte experimental: el repositorio sirve como punto de referencia estable para localizar el MP4, el póster y los subtítulos de la pieza número 19 de la serie.
- Verificación de integridad: el hash SHA-256 publicado permite comprobar que el MP4 descargado coincide con el artefacto referenciado.
- Reproducción de subtítulos: las pistas VTT en español e inglés permiten incrustar la pieza en reproductores web con accesibilidad.
- Estudio del pipeline de generación: el script `build.py` y el manifest permiten inspeccionar cómo se construyó el video, aunque el código no se incluye en este repositorio.
- Integración en un reproductor propio: el enlace con parámetros `?v=...&ae` hacia el Space de Plæyr documenta un patrón de incrustación de video externo sin duplicar el motor.
- Catalogación de series: los tags `ae-motion-pictures`, `receipts`, `video` y `plaeyr` facilitan agrupar entregas de la misma serie en herramientas de búsqueda de Hugging Face.
- No se identifican casos de uso como modelo de lenguaje, clasificador, generador de código ni agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de calidad de video, audio, inteligencia artificial ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- No aplica VRAM para inferencia de un modelo: el repositorio no contiene pesos.
- Para reproducir el MP4 basta un navegador o reproductor H.264/AAC; el archivo se sirve desde `lutheraninstitute.github.io`.
- Para regenerar la pieza sería necesario ejecutar el script `build.py` del repositorio `LutheranInstitute/molt-photos` y disponer de espeak-ng para el audio; los requisitos exactos no están disponibles.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, porque no hay modelo que servir.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque el repositorio no contiene un modelo de IA, sino una pieza de video experimental. La comparación con modelos de lenguaje, visión o generación de video carece de sentido con los datos aportados.

## Limitaciones y advertencias

- El repositorio no contiene ningún modelo de IA pese al sufijo `.llm` del identificador; los tags y la model card describen un video.
- La model card indica que el corte está pendiente de revisión y sello de HUMAN://ROOT; no se declara publicación completada.
- El botón `?v=19` del Space de Plæyr no está conectado: el Space espera `film19.mp4` dentro de este repositorio, donde el video aún no reside.
- La escritura en `spaces/CommandPrompt/plaeyr` fue rechazada por permisos, según el autor.
- El audio es sintético con espeak-ng y el autor aclara que no se usó tiny-voca-latam.
- No se ejecutaron motores Codex/MuJoCo ni se empleó la secuencia original æ-dude.
- No hay información sobre sesgos, alucinación, contexto ni idiomas en sentido de modelo lingüístico.
- La licencia apache-2.0 se declara para el repositorio, pero conviene verificar la licencia de los artefactos servidos desde `LutheranInstitute/molt-photos` antes de reutilizarlos.
- Para producción, el repositorio no es apto como dependencia de un sistema de IA: no hay pesos, tokenizador, configuración ni API.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CommandPrompt/motion-pictures-19.llm
- Reproductor Plæyr con la película: https://commandprompt-plaeyr.static.hf.space/?v=https%3A%2F%2Flutheraninstitute.github.io%2Fmolt-photos%2Fexperiments%2Fplaeyr-film19%2Ffilm19.mp4&ae
- MP4: https://lutheraninstitute.github.io/molt-photos/experiments/plaeyr-film19/film19.mp4
- Póster: https://lutheraninstitute.github.io/molt-photos/experiments/plaeyr-film19/poster.jpg
- Manifest: https://github.com/LutheranInstitute/molt-photos/blob/main/experiments/plaeyr-film19/manifest.json
- Script de construcción: https://github.com/LutheranInstitute/molt-photos/blob/main/experiments/plaeyr-film19/build.py
- Subtítulos ES: https://github.com/LutheranInstitute/molt-photos/blob/main/experiments/plaeyr-film19/captions.es.vtt
- Subtítulos EN: https://github.com/LutheranInstitute/molt-photos/blob/main/experiments/plaeyr-film19/captions.en.vtt
