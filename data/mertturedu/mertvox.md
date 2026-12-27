# mertturedu/mertvox

## Resumen

MertVox es un modelo de texto a voz (text-to-speech) publicado por el usuario mertturedu en Hugging Face, construido como adaptador sobre el modelo base openbmb/VoxCPM2. Su propósito declarado es la narración de historias (storytelling) multilingüe, con especial atención al turco, y declara soporte para 31 idiomas, entre ellos español, inglés, portugués, alemán, francés, italiano, ruso, árabe, japonés, chino, coreano, hindi y vietnamita.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 5,1 GB, lo que sugiere pesos en precisión alta derivados del modelo base. La licencia es Apache 2.0, lo que permite uso comercial con atribución, aunque el acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de descargarlo.

Es relevante ahora porque reutiliza un modelo base abierto de TTS (VoxCPM2) mediante ajuste fino para un dominio concreto, la narración, y una comunidad lingüística poco cubierta, el turco. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un lanzamiento reciente y sin validación comunitaria publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador sobre el modelo base openbmb/VoxCPM2; arquitectura del base no detallada en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se indican variantes GGUF, ONNX ni cuantizaciones publicadas) |
| Idiomas soportados | 31 idiomas: turco (tr), ingles (en), espanol (es), portugues (pt), aleman (de), frances (fr), italiano (it), ruso (ru), arabe (ar), japones (ja), chino (zh), indonesio (id), birmano (my), danes (da), neerlandes (nl), fines (fi), griego (el), hebreo (he), hindi (hi), jemer (km), coreano (ko), laosiano (lo), malayo (ms), noruego (no), polaco (pl), suajili (sw), sueco (sv), tagalo (tl), tailandes (th), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna de MertVox en la informacion proporcionada. Los metadatos indican que se trata de un adaptador (adapter) sobre el modelo base openbmb/VoxCPM2, lo que implica que la mayor parte de los pesos y del comportamiento acustico proceden del modelo base y que el ajuste realizado por mertturedu modifica una parte del modelo (tipicamente capas de atencion o modulos de proyeccion, aunque el tipo concreto de adaptador no se especifica).

Tampoco se publican datos sobre el corpus de entrenamiento, el numero de tokens o horas de audio empleadas, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO, algo poco habitual en TTS y no documentado aqui. La unica pista sobre el entrenamiento es la etiqueta "storytelling" y la referencia a VoxCPM2, que sugiere un ajuste orientado a prosodia narrativa y a la cobertura del turco. No hay informacion sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, modelado de prosodia, etc.).

## Capacidades

- Sintesis de voz a partir de texto (pipeline text-to-speech) en 31 idiomas.
- Orientacion especifica a narracion de historias ("storytelling"), con enfasis en turco.
- Cobertura multilingue amplia, incluyendo idiomas de bajos recursos como birmano, jemer, laosiano o suajili.
- Generacion de audio en espanol, con lo que es directamente util para contenidos en castellano.
- Capacidad de tool calling, function calling, agentes, razonamiento, matemáticas o vision: no aplica; es un modelo TTS y no se documenta ninguna de esas funciones.
- Modo de pensamiento (thinking) o capacidades de audio a audio: no disponibles en la informacion proporcionada.
- Clonacion de voz o control de hablante: no se documenta en la informacion disponible.

## Casos de uso

- Audiolibros y narracion literaria en turco: el modelo esta etiquetado como "storytelling" y ajustado sobre VoxCPM2, por lo que encaja en la lectura de ficcion con prosodia narrativa; se usaria generando capitulos completos a partir de texto y revisando la coherencia de entonacion entre fragmentos.
- Contenidos educativos multilingues: con 31 idiomas declarados, permite producir locuciones de cursos o materiales didacticos en espanol, ingles, arabe, hindi, etc., a partir de un mismo guion traducido, reduciendo costes frente a locutores por idioma.
- Accesibilidad web y de aplicaciones: lecturas de resumenes y articulos para usuarios con discapacidad visual; se integraria como servicio TTS detras de una API que recibe texto y devuelve audio, aprovechando el soporte multilingue para detectar el idioma del texto y seleccionar la voz correspondiente.
- Doblaje y localizacion de videos cortos: generacion de pistas de voz para videos de formacion, marketing o informativos en varios idiomas; el modelo sintetiza cada pista por separado y se mezcla en el editor de video.
- Sistemas de atencion al cliente con respuestas habladas: locucion dinamica de mensajes de estado, confirmaciones y avisos en varios idiomas; al ser un TTS ligero en comparacion con modelos generativos multimodales, puede desplegarse como microservicio junto al modelo de lenguaje que redacta la respuesta.
- Aplicaciones moviles de aprendizaje de idiomas: reproduccion de frases y dialogos en lengua meta, incluido el turco, con el modelo ejecutado en servidor o, si se dispusiera de cuantizaciones, en local.
- Creacion de podcasts sinteticos: generacion de guiones narrados con voces consistentes para boletines informativos, usando el mismo modelo para todos los episodios con el fin de mantener timbre homogeneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El repositorio ocupa 5,1 GB en safetensors, lo que da una cota inferior aproximada de 5-6 GB de VRAM para cargar los pesos en precision de almacenamiento, mas el estado de cuantizacion y los buffers de audio. No se indica el tamano real del modelo base VoxCPM2.
- GPU recomendadas: no disponible en la documentacion. Por volumen de pesos, una GPU con 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) deberia ser suficiente para inferencia en precisión nativa, y una RTX 4090 u A100/H100 aportaria margen para procesamiento por lotes, aunque esto es una estimacion, no un dato publicado.
- Cabe en GPU consumer: probablemente sí en tarjetas con 8 GB o más, sujeto a verificacion porque no se publican requisitos oficiales.
- Opciones de despliegue: no disponible. No se documentan scripts de vLLM, TensorRT, Ollama, llama.cpp ni servidores TGI. Al ser un modelo de audio con pesos safetensors, lo esperable es cargarlo con la libreria de referencia del modelo base VoxCPM2, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mertturedu/mertvox | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Gated, 0 descargas |
| openbmb/VoxCPM2 (modelo base) | No disponible | No disponible | No disponible | No especificada en la informacion | Publico en Hugging Face como base declarado |
| Otros TTS open source multilingues | No disponible | No disponible | No disponible | No disponible | No disponible |

Los unicos datos comparables disponibles son los del modelo base VoxCPM2, sobre el que MertVox aplica un adaptador. No hay informacion suficiente para comparar con alternativas como XTTS, Bark, MMS-TTS o Piper sin recurrir a fuentes externas no incluidas en esta ficha.

## Limitaciones y advertencias

- Perfil de riesgo de alucinacion: en TTS no existe alucinacion de contenido en sentido estricto, pero si es posible que el modelo produzca artefactos, repeticiones, omisiones de texto o pronunciaciones incorrectas, especialmente en idiomas fuera del turco y de datos escasos.
- Cobertura real de los 31 idiomas: los 31 idiomas estan declarados en metadatos como herencia del modelo base; no se documenta la calidad por idioma ni si el ajuste fino ha degradado alguno.
- Sesgos: no se documentan sesgos conocidos. En TTS suelen aparecer sesgos de hablante y de prosodia dependientes de los datos de ajuste, no descritos aqui.
- Licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene verificar que el modelo base VoxCPM2 tenga licencia compatible, ya que no se especifica en la informacion proporcionada.
- Acceso restringido (gated): es necesario iniciar sesion en Hugging Face y aceptar condiciones antes de descargar el modelo, lo que puede complicar la automatizacion de descargas en CI.
- Larga ligada a la documentacion inexistente. La ausencia de datos de rendimiento, requisitos y limitaciones impide validar el modelo para producción sin una evaluacion propia.
- Estado de la publicacion: 0 descargas y 0 likes en la fecha consultada, lo que indica ausencia de validacion comunitaria.
- Tamaño del repositorio de 5,1 GB, que puede resultar excesivo en entornos con almacenamiento limitado o flujos de despliegue en edge.

## Enlaces

- Hugging Face: https://huggingface.co/mertturedu/mertvox
- Modelo base declarado: openbmb/VoxCPM2 (referencia en los metadatos)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
