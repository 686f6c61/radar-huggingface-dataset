# kingcanglong/Novel2Drama-AMD

## Resumen

Novel2Drama V2 (AMD) es un pipeline de generacion de video a partir de texto y novelas, empaquetado como repositorio para ComfyUI y orientado a GPU AMD Radeon con ROCm. Lo desarrolla el usuario kingcanglong y se distribuye bajo licencia MIT. No es un modelo de pesos en el sentido habitual: es una aplicacion de escritorio local para Windows que automatiza ComfyUI para convertir novelas en cortos dramaticos, con importacion de imagenes de referencia de personajes, troceado de textos largos, integracion con endpoints locales de LM Studio u Ollama, generacion por lotes en ComfyUI, quemado de subtitulos, doblaje TTS automatico y ensamblaje final del video.

Su relevancia actual es practica: cubre un flujo completo de novela a video sin depender de servicios en la nube, usando modelos locales de lenguaje y de difusion de video a traves de ComfyUI. La verificacion del autor se limita a una AMD Radeon RX 7900 XT de 20 GB; el resto de la serie Radeon 7000 no esta verificado. El repositorio de NVIDIA se describe como infraestructura generica sin compromiso de rendimiento.

Al no tratarse de un modelo con pesos publicados, la mayoria de especificaciones de arquitectura, parametros y contexto no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de automatizacion sobre ComfyUI, no un modelo con pesos propios) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (documentacion en ingles y chino en el repositorio) |
| Licencia | MIT |
| Formato de pesos | no disponible (distribucion como codigo fuente y zip de release, no pesos) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un pipeline de orquestacion. Segun la model card, es una interfaz grafica local para Windows construida alrededor de la automatizacion de ComfyUI, con integracion de endpoints locales de LM Studio y Ollama para la parte de lenguaje. El flujo incluye troceado de texto largo antes de la conversion a JSON, importacion de multiples imagenes de referencia de personajes, generacion de video por lotes en ComfyUI, quemado de subtitulos, doblaje TTS automatico y ensamblaje del video final.

La model card menciona descripciones de ingenieria y configuracion de maquina como "SLA sparse acceleration", "RDNA3 Flash Attention" y "Motion Context", pero aclara explicitamente que no se hacen afirmaciones de benchmarks de terceros sobre ellas. No hay datos de entrenamiento, dataset, RLHF ni DPO porque no hay un modelo entrenado por el autor en este repositorio.

## Capacidades

- Conversion de novelas y textos largos en videos cortos tipo drama, con troceado previo del texto y conversion a JSON intermedio.
- Importacion de multiples imagenes de referencia de personajes para mantener consistencia visual.
- Integracion con endpoints locales de LM Studio y Ollama para la generacion de guiones y prompts.
- Generacion de video por lotes mediante automatizacion de ComfyUI.
- Quemado de subtitulos y doblaje TTS automatico.
- Ensamblaje final del video a partir de los clips generados.
- Escalado de interfaz y visualizacion opcional de guarda de temperatura.
- Ejecucion local en Windows sin navegador; el codigo fuente se descarga desde GitHub.

## Casos de uso

- Produccion de cortos dramaticos a partir de novelas: el pipeline trocea el texto, lo convierte a JSON y genera clips por lotes en ComfyUI, ensamblando el video con subtitulos y doblaje.
- Prototipado de series cortas para redes sociales: permite iterar rapidamente sobre guiones y personajes con imagenes de referencia multiples, sin salir del entorno local.
- Automatizacion de contenido editorial: integrado con Ollama o LM Studio, se puede generar el guion y los prompts de forma local y luego pasar directamente a la generacion de video.
- Doblaje y subtitulado automatico de material ya generado: el quemado de subtitulos y el TTS integrados cubren la postproduccion basica.
- Flujos de trabajo reproducibles en investigacion: al estar empaquetado como release con hash SHA256 y commit fijado, permite reproducir un pipeline concreto en una maquina AMD Radeon.
- Entornos con requisitos de privacidad: al ejecutarse en local con modelos locales, evita enviar novelas o guiones a servicios en la nube.
- Evaluacion de infraestructura ROCm: sirve como banco de pruebas para medir el comportamiento de ComfyUI y modelos de video en GPU AMD de la serie 7000.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se hacen afirmaciones de benchmarks de terceros sobre SLA sparse acceleration, RDNA3 Flash Attention ni Motion Context.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; el autor verifico el pipeline en una AMD Radeon RX 7900 XT de 20 GB.
- GPU recomendadas: AMD Radeon RX 7900 XT 20 GB (verificada). Otras Radeon 7000 no estan verificadas.
- Compatibilidad con GPU consumer: si, al menos en la RX 7900 XT; no hay datos para el resto de la gama.
- Opciones de despliegue: aplicacion local de Windows con ComfyUI, ROCm y endpoints locales de LM Studio u Ollama. El repositorio de NVIDIA se ofrece como infraestructura generica, sin compromiso de rendimiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion recibida. Como referencia de categoria, el pipeline se situa en la familia de herramientas de novela a video sobre ComfyUI, pero no hay datos de parametros, contexto ni rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo esta verificado en una AMD Radeon RX 7900 XT de 20 GB; el resto de Radeon 7000 no esta verificado.
- El repositorio de NVIDIA es infraestructura generica y no incluye compromiso de rendimiento.
- No es una aplicacion de navegador: requiere descargar el codigo fuente desde GitHub y ejecutarlo en local en Windows.
- Las rutas locales que aparecen en las capturas son ejemplos; hay que actualizar `config.json` antes de usarlo.
- La monitorizacion de temperatura esta desactivada por defecto (`guard.enabled=false` y `probe=""`); requiere configurar `guard.probe` y activar `guard.enabled`.
- No se hacen afirmaciones de benchmarks sobre SLA sparse acceleration, RDNA3 Flash Attention ni Motion Context.
- Al ser un pipeline que depende de modelos externos (LLM local y modelos de video en ComfyUI), las limitaciones de contexto, idioma, sesgos y alucinacion dependen de esos modelos y no estan documentadas en esta ficha.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los modelos de terceros que el pipeline invoque.

## Enlaces

- Hugging Face: https://huggingface.co/kingcanglong/Novel2Drama-AMD
- Repositorio AMD en GitHub: https://github.com/canglongfei/Novel2Drama-AMD
- Release AMD v2.0.0: https://github.com/canglongfei/Novel2Drama-AMD/releases/tag/v2.0.0
- Repositorio NVIDIA (infraestructura generica): https://github.com/canglongfei/Novel2Drama-NVIDIA-Infra
- Release NVIDIA v2.0.0: https://github.com/canglongfei/Novel2Drama-NVIDIA-Infra/releases/tag/v2.0.0
- Documentacion en chino: `README_zh.md` en el repositorio de GitHub
