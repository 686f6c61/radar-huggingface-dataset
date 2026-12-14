# gwenn-ha-dev/Siliconed

## Resumen

Siliconed 0.35.1 es una aplicacion nativa de macOS para generacion y edicion de imagenes en local sobre Apple silicon, distribuida como binario firmado y notarizado bajo licencia Apache 2.0. No se trata de un modelo de pesos en sentido estricto, sino de una aplicacion en Swift construida sobre Core AI de Apple que actua como frontend de inferencia para varios modelos de difusion de terceros: Krea 2 Turbo, Z-Image Turbo, Qwen-Image-2.1 Turbo, Anima Turbo, MOSS-Image, MiniMax-H3-Image y MiniMax H3. El repositorio de Hugging Face actua como espejo byte a byte de la release de GitHub, con un unico artefacto de 16,5 MB (el DMG), no como alojamiento de pesos.

El problema que resuelve es la ausencia de una via nativa, sin dependencias de Python ni de PyTorch, para ejecutar pipelines de text-to-image e image-editing sobre Metal en equipos Apple. La aplicacion verifica cada etapa del pipeline contra diffusers, lo que permite contrastar la fidelidad de la implementacion en Swift frente a la referencia en Python. Ademas, incorpora generacion de cortometrajes con su banda sonora, lo que amplia el alcance mas alla de la imagen fija.

Es relevante ahora por dos motivos: la madurez de Core AI y Metal en macOS 27 permite inferencia local competitiva en Apple silicon, y el ecosistema de modelos de difusion turbo (destilados para pocos pasos) hace viable la generacion interactiva en hardware de consumo. La version 0.35.1 es una release de mantenimiento centrada en dos correcciones: nombres de archivo con pilas largas de LoRA y el comportamiento del campo de prompt con textos extensos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion nativa en Swift sobre Core AI (Apple) con backend Metal; no es un modelo con arquitectura propia, sino un runtime/frontend para modelos de difusion de terceros |
| Parametros totales | no disponible (depende del modelo de difusion seleccionado por el usuario) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de imagen; el limite practico es la longitud del prompt, sin cifra publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts se procesan con el text encoder del modelo subyacente) |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica al repositorio: contiene un unico binario `Siliconed.dmg` (16,5 MB); los pesos de los modelos se descargan aparte tras aceptar la licencia de cada uno |

## Arquitectura y entrenamiento

Siliconed no entrena modelos. Es una aplicacion de escritorio escrita en Swift que implementa en Core AI los pipelines de generacion y edicion de imagen de varios modelos publicos y los ejecuta sobre Metal en Apple silicon. La model card indica que cada etapa del pipeline se verifica contra diffusers, la libreria de referencia en Python, lo que sugiere una reimplementacion etapa por etapa (text encoding, denoising, VAE decode, y en su caso edicion) con validacion numerica frente a la implementacion canonica. No se detalla en la informacion disponible que variantes exactas de cada modelo se soportan ni que precision numerica se emplea.

El repositorio no contiene datos de entrenamiento, tokens, composicion de dataset ni procesos de RLHF o DPO, porque no hay entrenamiento implicado. La innovacion tecnica destacable es la integracion nativa con Core AI y Metal sin dependencias de Python, junto con el soporte de pilas de LoRA (con nombres de archivo truncados de forma determinista a partir de 200 bytes) y la exportacion con metadatos completos en el PNG. La version 0.35.1 corrige dos defectos concretos: los nombres de archivo con pilas largas de LoRA (issue #27) y el desbordamiento del campo de prompt con textos largos pegados (issue #28).

## Capacidades

- Generacion de imagenes text-to-image en local sobre Apple silicon mediante Metal y Core AI.
- Edicion de imagenes (image-editing) con los modelos compatibles.
- Soporte de varios modelos de difusion: Krea 2 Turbo, Z-Image Turbo, Qwen-Image-2.1 Turbo, Anima Turbo, MOSS-Image, MiniMax-H3-Image y MiniMax H3.
- Generacion de cortometrajes con su banda sonora (audio sincronizado con el video generado).
- Aplicacion de pilas de LoRA, con serializacion completa en el PNG y nombres de archivo deterministas.
- Control de semilla y generacion de variaciones.
- Exportacion flexible: Save, Export, Save Every Image To, y linea de comandos (`silicontrol save`, `add --out`).
- Descarga bajo demanda: la aplicacion no descarga ningun modelo hasta que el usuario lo selecciona y acepta su licencia.
- Distribucion firmada y notarizada, con hash sha256 publicado para verificacion.

## Casos de uso

- Generacion de imagenes de concepto en estudio: un disenador ejecuta prompts sobre Krea 2 Turbo o Z-Image Turbo en su MacBook para iterar rapidamente sin enviar material a servicios en la nube, gracias a la inferencia local sobre Metal.
- Edicion de imagenes en flujo de produccion: se parte de una imagen existente y se aplican ediciones con los modelos de image-editing compatibles, manteniendo el material dentro del equipo y evitando la exposicion de assets a terceros.
- Prototipado de cortometrajes: la funcion de cortometrajes con banda sonora permite generar clips cortos con audio para pruebas de guion o moodboards antes de pasar a produccion.
- Personalizacion con LoRA: un ilustrador entrena un LoRA con su estilo y lo apila junto al modelo base; la version 0.35.1 garantiza que pilas largas de LoRA no impidan guardar la imagen y que el PNG conserve la pila completa para reproducibilidad.
- Automatizacion por linea de comandos: el binario `silicontrol` permite integrar la generacion en scripts y pipelines locales (por ejemplo, generacion por lotes de variaciones con semillas fijas) sin depender de APIs externas.
- Evaluacion comparativa de modelos: al soportar varios modelos turbo bajo la misma interfaz y verificar cada etapa contra diffusers, sirve para comparar calidad y velocidad entre Krea, Z-Image, Qwen-Image, MOSS y MiniMax en el mismo hardware.
- Docencia y experimentacion: al ser una app firmada y notarizada con licencia Apache 2.0, se puede desplegar en aulas o laboratorios de Mac sin gestionar entornos Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de FID, CLIP score, latencia ni throughput para ninguno de los modelos soportados.

## Requisitos de hardware

- Sistema operativo: macOS 27 o posterior, exclusivamente en Apple silicon.
- VRAM: no disponible; al ser memoria unificada, el consumo depende del modelo de difusion seleccionado y de la resolucion. No se publican cifras.
- GPU recomendadas: no se especifican modelos de chip concretos (M1, M2, M3, M4); la unica restriccion documentada es Apple silicon con macOS 27.
- Cabe en consumer GPU: si, en el sentido de que esta disenado para equipos Apple de consumo, pero no se detalla que configuraciones minimas de memoria unificada son suficientes por modelo.
- Opciones de despliegue: aplicacion nativa macOS (DMG) y CLI `silicontrol`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Plataforma | Modelos soportados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Siliconed 0.35.1 | App nativa + CLI | macOS 27, Apple silicon | Krea 2 Turbo, Z-Image Turbo, Qwen-Image-2.1 Turbo, Anima Turbo, MOSS-Image, MiniMax-H3-Image, MiniMax H3 | Apache 2.0 | DMG firmado y notarizado, espejo en Hugging Face y GitHub |
| diffusers | Libreria Python | Multiplataforma (CUDA, CPU, MPS) | Amplio catalogo de pipelines | Apache 2.0 | PyPI |
| ComfyUI | App con interfaz de nodos | Multiplataforma | Amplio catalogo | GPL-3.0 (no confirmado en esta busqueda) | GitHub |
| Automatic1111 / Forge | Interfaz web | Multiplataforma | Principalmente familia Stable Diffusion | AGPL-3.0 (no confirmado en esta busqueda) | GitHub |

La comparativa con alternativas concretas de inferencia nativa en Apple silicon no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de pesos: quien busque un checkpoint para cargar en otro runtime no lo encontrara en este repositorio, solo el binario de la aplicacion.
- Dependencia de macOS 27 o posterior y de Apple silicon; no funciona en Intel ni en otras plataformas.
- Los modelos de difusion subyacentes tienen sus propias licencias, que el usuario debe aceptar antes de la descarga; la licencia Apache 2.0 cubre la aplicacion, no necesariamente los pesos de terceros.
- No se publican datos de sesgos, tasas de alucinacion visual ni evaluaciones de calidad para los modelos soportados.
- No hay informacion sobre idiomas de prompt soportados mas alla de los que admita el text encoder de cada modelo.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica una adopcion temprana y poca validacion externa.
- El repositorio es un espejo de releases: la actividad de desarrollo se concentra en GitHub, por lo que la version en Hugging Face puede quedar desfasada respecto al repositorio principal.
- La generacion de video con audio (cortometrajes) no detalla duracion maxima, resolucion ni consumo de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gwenn-ha-dev/Siliconed
- Descarga directa del DMG: https://huggingface.co/gwenn-ha-dev/Siliconed/resolve/main/Siliconed.dmg?download=true
- Version etiquetada v0.35.1: https://huggingface.co/gwenn-ha-dev/Siliconed/resolve/v0.35.1/Siliconed.dmg?download=true
- Sitio web: https://gwenn-ha-dev.github.io/Siliconed/
- Codigo fuente en GitHub: https://github.com/gwenn-ha-dev/Siliconed
- Release v0.35.1: https://github.com/gwenn-ha-dev/Siliconed/releases/tag/v0.35.1
- Notas de release: https://github.com/gwenn-ha-dev/Siliconed/blob/v0.35.1/docs/RELEASE-NOTES.md
- Guia de verificacion: https://github.com/gwenn-ha-dev/Siliconed/blob/v0.35.1/docs/VERIFY.md
- Issue #27 (nombres de archivo con LoRA): https://github.com/gwenn-ha-dev/Siliconed/issues/27
- Issue #28 (campo de prompt): https://github.com/gwenn-ha-dev/Siliconed/issues/28
