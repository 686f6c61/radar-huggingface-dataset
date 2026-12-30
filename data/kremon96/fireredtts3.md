# Kremon96/FireRedTTS3

## Resumen

FireRedTTS3 es un sistema unificado de generacion y edicion de voz desarrollado por el equipo FireRed (FireRedTeam), publicado bajo licencia Apache 2.0. Se construye sobre representaciones continuas de voz semanticamente enriquecidas y se distribuye en dos variantes: FireRedTTS3-Base, orientada a clonacion de voz zero-shot en 24 idiomas y 21 dialectos chinos, y FireRedTTS3-Instruct, que anade diseno de voz mediante lenguaje natural y edicion de voz libre (semantica y acustica) dentro de un unico modelo.

El modelo resuelve dos problemas habituales en sintesis de voz: la clonacion multilingue de alta fidelidad con un solo audio de referencia y la edicion controlada de audio ya generado o existente sin necesidad de reentrenamiento. Su relevancia actual radica en que unifica generacion y edicion en la misma arquitectura, con soporte explicito de instrucciones en texto y una planificacion textual previa a la sintesis en la variante Instruct.

Los datos disponibles en la model card no especifican el numero de parametros, la arquitectura interna detallada ni la longitud de contexto; el repositorio ocupa 20,8 GB e incluye pesos en formato safetensors, lo que sugiere un modelo de gran tamano, pero no se confirma en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema de sintesis de voz sobre representaciones continuas de voz semanticamente enriquecidas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 24 idiomas: arabe, cantonés, chino, checo, neerlandés, ingles, finlandés, francés, aleman, griego, hindi, indonesio, italiano, japones, coreano, polaco, portugues, rumano, ruso, español, tailandes, turco, ucraniano y vietnamita; mas 21 dialectos chinos: Anhui, Fujian, Gansu, Guizhou, Hebei, Henan, Hubei, Hunan, Jiangxi, Liaoning, Minnan, Ningxia, Shaanxi, Shandong, Shanghai, Shanxi, Sichuan, Tianjin, Wenzhou, Wu y Yunnan |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FireRedTTS3 trabaja sobre representaciones continuas de voz semanticamente enriquecidas, un enfoque que combina informacion semantica (contenido linguistico) y acustica (timbre, prosodia) en un mismo espacio de representacion. La variante Instruct incorpora un paso explicito de planificacion textual antes de la sintesis, que traduce la instruccion del usuario en una descripcion estructurada de la voz o de la edicion a aplicar. El codigo oficial esta en PyTorch y se distribuye con scripts de instalacion mediante `requirements.txt`.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card menciona un informe tecnico en arXiv (2608.17492) que probablemente detalla estos aspectos, pero su contenido no aparece en los datos facilitados. El frontend de texto admite dos modos de normalizacion: `wetext` (local, solo chino e ingles) y normalizacion basada en LLM (todos los idiomas, requiere credenciales de un endpoint compatible con OpenAI). Para deteccion automatica de idioma se recomienda el modelo `lid.176.ftz` de FastText.

## Capacidades

- Sintesis de voz multilingue en 24 idiomas con clonacion zero-shot a partir de un audio de referencia.
- Clonacion zero-shot en 21 dialectos chinos.
- Diseno de voz controlado por instrucciones en lenguaje natural (genero, edad, timbre, emocion, ritmo, acento) sin audio de referencia.
- Edicion de voz libre: edicion semantica (insercion, borrado y sustitucion) y edicion acustica (velocidad, tono y volumen) mediante instrucciones libres.
- Planificacion textual explicita previa a la sintesis en la variante Instruct.
- Deteccion automatica de idioma opcional mediante FastText.
- Normalizacion de texto (numeros, fechas, unidades, monedas, siglas) con `wetext` (zh/en) o mediante LLM (todos los idiomas).
- La model card no menciona soporte de tool calling, function calling, agentes ni capacidades de vision o audio de entrada mas alla del prompt de referencia.

## Casos de uso

- Doblaje y localizacion de contenidos: el modelo puede generar voz en los 24 idiomas soportados manteniendo la similitud de hablante con el audio de referencia, lo que permite reutilizar la voz de un actor original en versiones localizadas sin regrabar.
- Audiolibros y narracion automatica: con FireRedTTS3-Instruct se puede describir la voz deseada (edad, timbre, ritmo) y generar narraciones completas sin disponer de muestras de un locutor concreto.
- Edicion de podcasts y locuciones: la edicion semantica y acustica permite corregir palabras insertadas, eliminar muletillas o ajustar velocidad y tono sobre audio ya generado o existente sin regenerar la pista completa.
- Atencion al cliente y asistencia por voz: la clonacion zero-shot permite desplegar una voz corporativa consistente a partir de una unica grabacion de referencia, con soporte multilingue para usuarios de distintos mercados.
- Aplicaciones de accesibilidad: la generacion de voz a partir de una muestra corta del usuario permite crear una voz personalizada para sistemas de lectura de pantalla o comunicacion aumentativa.
- Contenido para redes y videojuegos: la creacion de voces nuevas mediante descripciones en lenguaje natural facilita generar personajes con voces diferenciadas sin contratar locutores ni disponer de muestras previas.
- Investigacion en dialectos chinos: el soporte de 21 dialectos permite construir datasets sinteticos y sistemas de evaluacion para variedades con pocos recursos.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados agregados de evaluacion:

| Benchmark | Metrica | Resultado |
|---|---|---|
| MiniMax-MLS-Test | WER/CER medio | 3,754 % |
| MiniMax-MLS-Test | Similitud de hablante media | 84,8 % |
| Seed-TTS-eval | WER/CER de clonacion | 3,04 % |
| Seed-TTS-eval | Similitud de hablante media | 78,8 % |

La model card afirma que estos valores corresponden al mejor resultado medio entre los modelos comparados en dichos benchmarks; no se incluyen en la informacion proporcionada las tablas comparativas con los modelos de referencia ni resultados por idioma.

## Requisitos de hardware

- No se dispone de estimaciones oficiales de VRAM en la informacion proporcionada. El tamano del repositorio (20,8 GB) indica que los pesos completos superan ampliamente la memoria de una GPU de consumo en precision nativa.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) en la model card.
- La presencia de pesos safetensors de 20,8 GB sugiere que la inferencia en precision nativa requiere una GPU con al menos 24 GB de VRAM si los pesos se cargan completos, pero este dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: el flujo oficial usa Python con PyTorch y la API `FireRedTTS3`, incluyendo la normalizacion basada en LLM que puede apuntar a cualquier endpoint compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se publican latencias ni throughput estimados.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos concretos en la informacion proporcionada. La model card menciona que FireRedTTS3 obtiene el mejor resultado medio en MiniMax-MLS-Test y Seed-TTS-eval, pero no identifica los modelos frente a los que se compara ni sus cifras. Por tanto, la comparativa con alternativas como otros sistemas TTS zero-shot no esta disponible.

## Limitaciones y advertencias

- La model card incluye una seccion de "Usage Disclaimer" cuya redaccion completa no aparece en la informacion proporcionada; debe consultarse antes de uso en produccion.
- Riesgo de suplantacion de identidad: la clonacion zero-shot de alta similitud de hablante exige controles de consentimiento y verificacion de la voz de referencia.
- La clonacion de calidad depende de que el prompt de referencia este en el idioma o dialecto objetivo; la model card recomienda explicitamente proporcionar prompts del idioma deseado.
- El rendimiento puede degradarse en idiomas con normalizacion de texto limitada: `wetext` solo cubre chino e ingles, y el resto requiere la normalizacion basada en LLM con credenciales externas.
- No se especifican sesgos conocidos ni tasas de alucinacion o artefactos en la informacion disponible.
- No se dispone de datos sobre el comportamiento con textos muy largos ni sobre los limites de longitud de contexto del modelo.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones y restricciones adicionales del aviso de uso de la model card deben revisarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kremon96/FireRedTTS3
- Modelo de referencia en Hugging Face: https://huggingface.co/FireRedTeam/FireRedTTS3
- Pagina en ModelScope: https://www.modelscope.cn/models/FireRedTeam/FireRedTTS3
- Repositorio de codigo: https://github.com/FireRedTeam/FireRedTTS3
- Informe tecnico en arXiv: https://arxiv.org/abs/2608.17492
- Pagina de demos: https://fireredteam.github.io/demos/firered_tts_3/
- Modelo de deteccion de idioma FastText: https://dl.fbaipublicfiles.com/fasttext/supervised-models/lid.176.ftz
