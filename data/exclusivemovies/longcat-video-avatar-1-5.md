# ExclusiveMovies/LongCat-Video-Avatar-1.5

## Resumen

LongCat-Video-Avatar-1.5 es un modelo de generacion de video de avatares humanos guiado por audio, publicado por el usuario ExclusiveMovies como version cuantizada y empaquetada del modelo base `meituan-longcat/LongCat-Video-Avatar-1.5`, desarrollado originalmente por Meituan LongCat. Resuelve el problema de sintetizar videos de personas (o personajes estilizados) con sincronizacion labial precisa a partir de una pista de audio, una imagen de referencia y, opcionalmente, texto descriptivo.

La version 1.5 sustituye el codificador de audio Wav2Vec2 por Whisper-Large, lo que mejora la dinamica labial, e incorpora destilacion de pasos basada en DMD2 que reduce la inferencia a 8 NFE (evaluaciones de funcion). El modelo soporta tres tareas nativas: Audio-Text-to-Video (AT2V), Audio-Text-Image-to-Video (ATI2V) y continuacion de video guiada por audio, tanto con audio de flujo unico como multi-flujo.

El repositorio ocupa 74,9 GB e incluye pesos en safetensors y ONNX, con integracion para `diffusers` y `transformers`. La licencia es MIT, lo que facilita su uso comercial, y el modelo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion de video construido sobre LongCat-Video; destilacion DMD2 de 8 pasos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion de video; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors y ONNX; el tag indica `base_model:quantized`) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Tamano del repositorio | 74,9 GB |
| Modelo base | meituan-longcat/LongCat-Video |
| Tareas soportadas | audio-text-to-video, audio-image-text-to-video, audio-driven-video-continuation |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de la base LongCat-Video y anade un modulo de conduccion por audio para generar video de avatares humanos. El cambio principal de la version 1.5 es el codificador de audio: se sustituye Wav2Vec2 por Whisper-Large, lo que segun la model card produce dinamicas labiales mas suaves y naturales. La inferencia se acelera mediante destilacion de pasos DMD2 hasta 8 NFE, equilibrando coste de servicio y fidelidad visual.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un informe tecnico (Tech Report) enlazado en el repositorio de GitHub que probablemente contenga esos detalles, pero su contenido no esta incluido en la informacion proporcionada. Tampoco se detalla la arquitectura interna del difusor (tipo de backbone, atencion, resolucion nativa) mas alla de su dependencia de LongCat-Video.

## Capacidades

- Generacion de video de avatares humanos guiada por audio (sincronizacion labial).
- Tarea Audio-Text-to-Video (AT2V): generar video a partir de audio y texto.
- Tarea Audio-Text-Image-to-Video (ATI2V): generar video a partir de audio, texto e imagen de referencia.
- Continuacion de video guiada por audio (audio-driven video continuation).
- Soporte de audio de flujo unico y multi-flujo (multi-stream), segun la model card.
- Generalizacion a dominios estilizados: anime, animales y escenas complejas con multiples personas e interaccion con objetos.
- Estabilidad temporal de cuerpo completo y consistencia de identidad en videos largos.
- Inferencia eficiente en 8 pasos (8 NFE) mediante destilacion DMD2.
- Idiomas: ingles y chino.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento (etiquetas think); no aplica a un modelo de generacion de video.

## Casos de uso

- Locucion y presentacion de noticias: generar un presentador virtual a partir de una imagen fija y una locucion en audio, con sincronizacion labial y estabilidad temporal para clips largos.
- Marketing de comercio electronico: producir videos promocionales de producto con un avatar hablando en chino o ingles a partir de guiones de texto y audio grabado.
- Personajes animados y anime: crear videos de personajes estilizados (anime o animales) con labios sincronizados para contenido de entretenimiento o videojuegos.
- Educacion y formacion: sintetizar videos explicativos con un instructor virtual a partir de material de audio y una imagen de referencia, aprovechando la tarea ATI2V.
- Continuacion de video: extender grabaciones existentes de un avatar manteniendo la identidad y la coherencia temporal mediante la tarea de audio-driven video continuation.
- Conversaciones multipersona: generar escenas con varias personas hablando, soportadas por la entrada de audio multi-flujo y la generalizacion a interacciones complejas.
- Doblaje y localizacion: re-sincronizar el movimiento labial de un video existente con una nueva pista de audio en otro idioma (ingles o chino).
- Actuacion y canto: producir clips de avatares cantando o actuando a partir de pistas de audio, un escenario citado explicitamente en la model card.

## Benchmarks y rendimiento

La model card describe una evaluacion humana propia con 508 pares imagen-audio, 6 escenarios de aplicacion (News Broadcasting, Knowledge Education, Daily Life, Entertainment, Singing, Commercial Promotion), 2 idiomas (chino/ingles) y 2 estilos visuales (realista/animado). Se realizaron 13.240 juicios subjetivos por 770 evaluadores en una escala de 1 a 5 de human-likeness, y una evaluacion objetiva por 10 expertos en cuatro dimensiones: Physical Rationality, Harmony, Temporal Stability e Identity Consistency.

Los resultados numericos de esa evaluacion se presentan en una figura (`assets/fig.png`) que no esta incluida en la informacion proporcionada, por lo que no se dispone de cifras concretas. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros); no aplican a un modelo de generacion de video.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 74,9 GB, lo que da una idea del orden de magnitud del almacenamiento necesario, pero no de la VRAM en ejecucion.
- GPU recomendadas: no disponible. Por el tamano del modelo y la generacion de video, se espera que requiera GPU de datacenter (A100, H100) o GPUs de gama alta con suficiente VRAM, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye con integracion para `diffusers` y `transformers`, e incluye pesos ONNX, lo que sugiere soporte de inferencia via ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a generacion de video).
- Latencia y throughput: la model card indica inferencia en 8 NFE mediante destilacion DMD2, pero no se proporcionan tiempos de reloj ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongCat-Video-Avatar-1.5 (ExclusiveMovies) | no disponible | no aplica | evaluacion humana propia (cifras no disponibles) | MIT | Hugging Face |
| meituan-longcat/LongCat-Video-Avatar-1.5 | no disponible | no aplica | modelo base del anterior | MIT | Hugging Face |
| meituan-longcat/LongCat-Video | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables de generacion de video de avatares guiada por audio (parametros, contexto o benchmarks), por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de generacion de rostros y cuerpos humanos, es previsible que herede sesgos de representacion de sus datos de entrenamiento, pero no hay evidencia publicada aqui.
- Riesgo de alucinacion: no aplica en el sentido textual; en generacion de video el riesgo equivalente es la aparicion de artefactos, identidad inconsistente o movimientos fisicamente irreales, aunque la model card afirma estabilidad y consistencia mejoradas.
- Limitaciones de idioma: solo se declaran ingles y chino.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion habitual de incluir el aviso de copyright y la licencia.
- El repositorio esta publicado por un usuario tercero (ExclusiveMovies) y no por el desarrollador original (Meituan LongCat); conviene verificar la integridad de los pesos frente al repositorio oficial `meituan-longcat/LongCat-Video-Avatar-1.5`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.
- No se dispone de datos de parametros, arquitectura interna ni requisitos de hardware, lo que dificulta planificar el despliegue en produccion.
- La fecha de creacion indicada (2026-12-13) y el campo `pipeline: no disponible` deben verificarse antes de integrar el modelo en un flujo productivo.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/ExclusiveMovies/LongCat-Video-Avatar-1.5
- Hugging Face (modelo base oficial): https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5
- Pagina del proyecto: https://meigen-ai.github.io/LongCat-Video-Avatar-1.5-Page/
- Informe tecnico (PDF): https://github.com/meituan-longcat/LongCat-Video/blob/main/assets/LongCat-Video-Avatar-1.5-Tech-Report.pdf
- Repositorio GitHub: https://github.com/meituan-longcat/LongCat-Video
- ModelScope (videos de ejemplo): https://www.modelscope.cn/models/meituan-longcat/LongCat-Video-Avatar-1.5
- Twitter/X de LongCat: https://x.com/Meituan_LongCat
