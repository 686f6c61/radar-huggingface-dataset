# myyinyue/yinyue-models

## Resumen

Yinyue es un repositorio de Hugging Face creado por el usuario myyinyue que no contiene un modelo propio, sino un pipeline de produccion de video generativo con IA construido sobre modelos open-weight ejecutados en ComfyUI. El objetivo declarado es la generacion de "comic dramas" y vlogs con IA de forma reproducible, con una regla de diseno central: mantener la consistencia del personaje entre planos mediante keyframes de referencia en lugar de confiar solo en el prompt de texto.

El flujo se organiza en cuatro etapas: guion asistido por LLM, generacion de keyframes con FLUX.1-schnell, generacion de video por plano con modelos clase Wan 2.2 o MiniMax H3, y postproduccion en un editor no lineal convencional. El repositorio incluye un workflow congelado de FLUX.1-schnell en formato API de ComfyUI y dos artefactos verificados (una imagen fija y un clip de video) con hashes SHA256 documentados.

En el momento de la consulta el repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB, lo que indica que los checkpoints grandes aun no se han subido y que el proyecto se encuentra en fase de validacion del pipeline. Es relevante como referencia practica de orquestacion de modelos generativos en ComfyUI, no como modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de workflows y pipeline, no un modelo unico. Usa FLUX.1-schnell (texto a imagen) y Wan 2.2 TI2V-5B (imagen a video) |
| Parametros totales | No disponible (depende del modelo subyacente; Wan 2.2 TI2V-5B tiene 5B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 (FLUX.1-schnell en ComfyUI), fp16 (Wan 2.2 TI2V-5B) |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | Workflows JSON en formato API de ComfyUI; checkpoints de los modelos subyacentes no incluidos en el repo |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por el autor, sino de un pipeline que compone modelos preentrenados de terceros. La etapa de keyframes emplea FLUX.1-schnell, un modelo de difusion texto a imagen, con assets de referencia de personaje para fijar rostro y vestuario. La etapa de video usa modelos de imagen a video de la clase Wan 2.2 (se cita TI2V-5B) y MiniMax H3. La etapa de guion se apoya en un LLM no especificado en la informacion disponible.

No hay datos de entrenamiento, numero de tokens, composicion de dataset ni procesos de RLHF o DPO, porque el repositorio no entrena modelos. La innovacion tecnica declarada es metodologica: la consistencia de personaje entre planos mediante keyframes de referencia, y la congelacion de workflows en formato API de ComfyUI para garantizar reproducibilidad. Los artefactos verificados documentan parametros concretos: la imagen FLUX.1-schnell fp8 se genero a 832x1216 con seed 1125001 en una Kaggle T4, y el clip Wan 2.2 TI2V-5B fp16 a 480x832, 49 frames, 24 fps y seed 1125002, tambien en Kaggle T4.

## Capacidades

- Generacion de imagenes fijas (keyframes y storyboard) mediante FLUX.1-schnell en ComfyUI.
- Generacion de video imagen a video por plano con Wan 2.2 TI2V-5B y modelos clase MiniMax H3.
- Consistencia de personaje entre planos mediante assets de referencia y keyframes.
- Borrador de guion y lista de planos asistido por LLM.
- Flujo reproducible: workflows congelados en formato API de ComfyUI con seeds y hashes documentados.
- Soporte de idiomas zh y en en la documentacion y los prompts del pipeline.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Produccion de comic dramas con IA: el pipeline encadena guion, keyframes con rostro y vestuario fijos y video por plano, de modo que un equipo pequeno puede generar episodios cortos manteniendo coherencia visual entre escenas.
- Vlogs generativos: la etapa de video imagen a video permite animar retratos o escenas fijas generadas con FLUX y montarlas con voz en off en un editor convencional.
- Prototipado rapido de storyboards: el workflow de FLUX.1-schnell congelado permite generar stills a 832x1216 en una GPU T4 de Kaggle, util para validar direccion de arte antes de producir video.
- Reproduccion de experimentos en entornos limitados: al estar validado en Kaggle T4 con fp8 y fp16, sirve como receta para equipos sin acceso a GPUs de datacenter.
- Integracion en ComfyUI como base de automatizacion: los workflows en formato API pueden invocarse por script para generar lotes de planos de forma desatendida.
- Evaluacion de consistencia de personaje: el roadmap contempla publicar resultados de un benchmark de consistencia, lo que convierte el repo en punto de partida para medir esta metrica en pipelines propios.
- Base para kits de reproduccion: el proyecto hermano yinyue-repro-kit permite reconstruir el entorno completo en una maquina nueva con un solo comando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los artefactos verificados se generaron en una Kaggle T4 (16 GB de VRAM) con FLUX.1-schnell en fp8 y Wan 2.2 TI2V-5B en fp16, lo que sugiere que ambos caben en 16 GB en esas configuraciones.
- GPU recomendadas: Kaggle T4 verificada; no se documentan otras GPU.
- Cabe en GPU consumer: si, segun la evidencia de la T4, que es una GPU de gama media de datacenter con 16 GB; no se detallan pruebas en RTX 4090 u otras consumer.
- Opciones de despliegue: ComfyUI (formato API de workflows); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conocen solo las especificaciones de salida: imagen 832x1216 y video 480x832, 49 frames a 24 fps.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelos incluidos | Licencia | Estado |
|---|---|---|---|---|
| myyinyue/yinyue-models | Pipeline y workflows ComfyUI | No incluye checkpoints; usa FLUX.1-schnell y Wan 2.2 | MIT | Validacion, 0 descargas |
| myyinyue/wan22-comfyui-workflows | Pack de workflows ComfyUI para Wan 2.2 | Workflows, no checkpoints | No disponible | Proyecto hermano |
| myyinyue/yinyue-repro-kit | Kit de reproduccion en un comando | Entorno y scripts | No disponible | Proyecto hermano |

No se dispone de datos para comparar rendimiento con otros pipelines equivalentes.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: su utilidad depende de descargar FLUX.1-schnell, Wan 2.2 y los modelos de guion por separado, con sus propias licencias.
- El tamano del repo es de 0.0 GB y las descargas son 0, por lo que los checkpoints prometidos en el roadmap aun no estan publicados.
- La consistencia de personaje es el punto critico declarado por el autor; no hay benchmark publicado que la cuantifique todavia.
- Los resultados verificados son dos artefactos (una imagen y un clip de 49 frames), insuficientes para evaluar calidad en produccion.
- Solo se documentan pruebas en Kaggle T4; no hay datos de rendimiento en otras GPU ni de latencia.
- Idiomas limitados a zh y en segun los metadatos; no se documenta soporte para castellano.
- La licencia MIT cubre el contenido del repositorio, pero no necesariamente los modelos de terceros que el pipeline invoca.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible, al no tratarse de un modelo de lenguaje propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/myyinyue/yinyue-models
- Proyecto hermano de workflows Wan 2.2: https://huggingface.co/myyinyue/wan22-comfyui-workflows
- Kit de reproduccion: https://huggingface.co/myyinyue/yinyue-repro-kit
