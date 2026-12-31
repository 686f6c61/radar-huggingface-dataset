# mikwiseman/openramble-seeing-layers

## Resumen

`openramble-seeing-layers` es un conjunto de capas de fusión multimodal publicado por mikwiseman (WaiWai, LLC) para OpenRamble, un motor de transcripción de voz que se ejecuta localmente en ordenadores personales. Su propósito es inyectar información visual de lectura de labios en el modelo de reconocimiento de voz en inglés de Cohere Transcribe 2.0, de modo que el sistema pueda atribuir correctamente las palabras a un hablante concreto cuando este susurra y hay otras voces hablando cerca.

El artefacto principal, `sees.ormouth`, contiene unos 11,6 millones de parámetros cuantizados a 8 bits (11.611.136 bytes) y no incluye ningún peso de los modelos base: funciona como un adaptador que solo puede interpretarse junto con el modelo de voz de Cohere y el lector de labios FLARE. El repositorio incluye también `TALKS.tsv`, un listado de 1.418 charlas con metadatos de hablante, título, licencia y dirección, de las que se usaron 930 (134 horas) para el entrenamiento.

La relevancia del proyecto reside en su enfoque de privacidad por diseño: todo el procesamiento ocurre en un Mac local, sin guardar ni transmitir vídeo, y la licencia Apache 2.0 facilita su uso e integración. Se trata, sin embargo, de una versión inicial con evaluación limitada a datos sintéticos y alcance restringido al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capas de fusión audio-visual sobre un modelo de reconocimiento de voz (Cohere Transcribe 2.0) con un lector de labios (FLARE); arquitectura interna no disponible |
| Parametros totales | Aproximadamente 11,6 millones en `sees.ormouth` (8 bits); no incluye los pesos de los modelos base |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits en `sees.ormouth`; el formato `ormouth` es propietario de OpenRamble |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (Copyright 2026 WaiWai, LLC); el lector de labios FLARE es MIT |
| Formato de pesos | `sees.ormouth` (propietario, 11.611.136 bytes, SHA-256 `62c2fa32695ac00f93598bed76ce8f396dcc110889197233e6c32dce695362d8`); metadatos en `TALKS.tsv` (275.599 bytes) |

## Arquitectura y entrenamiento

El modelo no es un modelo de speech recognition autónomo, sino un conjunto de capas adaptadoras que combinan dos flujos: el reconocimiento de voz del modelo inglés de OpenRamble (empaquetado a partir de Cohere Transcribe 2.0, Apache 2.0) y la lectura de labios del lector FLARE de Jing-Xuan Zhang y colaboradores (MIT). Las capas `sees.ormouth` transportan la representación visual de los labios hacia el modelo de voz mientras este procesa la señal de audio, de forma que ambos operan sobre la misma frase de manera simultánea. La arquitectura interna de las capas no está documentada en la información disponible.

El entrenamiento se realizó con 930 charlas extraídas de un conjunto de 1.418 seleccionadas de FOSDEM (CC BY 2.0 BE), media.ccc.de del Chaos Computer Club (CC BY 4.0, 3.0, AT y DE) y DebConf (licencia de Debian meetings), totalizando 134 horas. Los vídeos se recortaron a la zona de la boca; el audio se cortó, mezcló, transformó en susurros e incorporó a salas acústicas simuladas computacionalmente. No se menciona uso de RLHF, DPO ni decodificación especulativa. El autor advierte expresamente que el artefacto no contiene imágenes, audio ni palabras, ni ningún peso del lector de labios, y que solo el motor de OpenRamble puede leerlo.

## Capacidades

- Reconocimiento de voz en inglés con apoyo visual de lectura de labios, dirigido a susurros de una única persona frente a cámara y con otras voces presentes en la sala.
- Fusión audio-visual simultánea sobre una misma frase: el modelo de voz y la lectura de labios colaboran para atribuir las palabras al hablante correcto.
- Procesamiento completamente local en Mac, sin almacenamiento ni envío de vídeo.
- Solo idioma inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multietapa ni capacidades de visión o audio generales más allá de la lectura de labios.

## Casos de uso

- Transcripción local de susurros en una oficina o sala compartida: el modelo combina el audio con la lectura de labios para aislar las palabras del hablante objetivo frente a conversaciones de fondo, siempre en inglés y con procesamiento local.
- Accesibilidad en reuniones con habla baja: una persona con voz muy suave puede ser transcrita con apoyo visual de la boca, evitando que quede tapada por voces más fuertes cerca del micrófono.
- Grabación de notas personales en entornos ruidosos: el usuario susurra frente a la cámara del Mac y el sistema transcribe sin que el vídeo salga del dispositivo.
- Captura de entrevistas o declaraciones con hablante en plano cercano: el recorte a la boca y la fusión visual mejoran la atribución de turnos de palabra cuando hay más de un participante.
- Investigación sobre reconocimiento audio-visual de voz en inglés: el repositorio y `TALKS.tsv` ofrecen un punto de partida reproducible para experimentar con mezclas de susurros y salas simuladas.
- Integración en entornos con restricciones de privacidad (sanitarios, jurídicos, educativos): el compromiso de no guardar ni transmitir imagen y la licencia Apache 2.0 permiten su incorporación a pipelines internos que no admiten servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en Mac local: el proyecto está orientado explícitamente a ejecutarse en el propio ordenador del usuario (Mac), sin depender de GPUs de centro de datos ni de servicios externos.
- Tamaño del artefacto: `sees.ormouth` ocupa unos 11,6 MB (8 bits), de modo que el requisito dominante es la memoria del modelo de voz base (Cohere Transcribe 2.0) y del lector de labios FLARE, cuyos requisitos no se detallan.
- GPU recomendadas: no disponibles en la documentación.
- Compatibilidad con GPU de consumo: no disponible; el foco declarado es ejecución en Mac.
- Opciones de despliegue: motor propio de OpenRamble (el formato `.ormouth` solo puede leerlo ese motor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad | Contexto / tamaño |
|---|---|---|---|---|---|
| openramble-seeing-layers | Capas de fusión audio-visual | Inglés | Apache 2.0 | Hugging Face (mikwiseman) | ~11,6 M parámetros en 8 bits |
| CohereLabs/cohere-transcribe-2.0 | Reconocimiento de voz (modelo base) | No disponible | Apache 2.0 | Hugging Face | No disponible |
| Anony94/FLARE-checkpoints | Checkpoints del lector de labios | No disponible | MIT (según la model card) | Hugging Face | No disponible |
| Visual speech recognition audio-visual (familia FLARE y similares) | Reconocimiento audio-visual de voz | No disponible | MIT / licencias de terceros | Investigación | No disponible |

La comparativa cuantitativa con alternativas no está disponible en la información proporcionada; la única comparación posible es estructural y de licencia.

## Limitaciones y advertencias

- Evaluación limitada: se entrenó y probó con salas, voces y susurros mezclados por ordenador; no se ha medido con susurros reales en un escritorio real.
- Voces fuertes cerca del micrófono: una voz muy potente puede seguir imponiéndose a la atribución correcta del hablante.
- Solo inglés.
- Sesgos: no se documentan sesgos específicos, pero el conjunto de entrenamiento procede de un número limitado de charlas técnicas (FOSDEM, media.ccc.de, DebConf), lo que condiciona la distribución de voces, acentos y salas.
- Riesgo de alucinación: no se documenta específicamente; al combinar reconocimiento de voz con lectura de labios, la atribución errónea de palabras es el riesgo principal señalado por el autor.
- Privacidad y consentimiento: el uso previsto requiere leer los labios únicamente de personas que hayan dado su consentimiento.
- Licencias de terceros: el lector de labios FLARE es MIT y su fabricante indica que aproximadamente un tercio de las películas de entrenamiento se cedieron solo para investigación académica no comercial; el artefacto no incluye películas ni pesos de ese lector, pero conviene revisar esas condiciones en usos derivados.
- Sin respaldo de los modelos base: los autores de Cohere Transcribe 2.0 y FLARE no participan en OpenRamble ni lo respaldan.
- Formato propietario: `sees.ormouth` solo es interpretable por el motor de OpenRamble, lo que limita el despliegue con herramientas estándar.
- Grabaciones de origen: se distribuyen tal cual, sin garantías, y cualquier persona participante puede abrir un issue para solicitar el retiro.

## Enlaces

- Hugging Face: https://huggingface.co/mikwiseman/openramble-seeing-layers
- Repositorio del proyecto: https://github.com/mikwiseman/openramble
- Issues del proyecto: https://github.com/mikwiseman/openramble/issues
- Modelo base de voz: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Lector de labios FLARE: https://huggingface.co/mikwiseman/openramble-lip-reader
- Checkpoints de referencia: https://huggingface.co/Anony94/FLARE-checkpoints
- FOSDEM: https://video.fosdem.org/
- media.ccc.de: https://media.ccc.de/
- DebConf (Debian meetings): https://meetings-archive.debian.net/pub/debian-meetings/
- Licencia de DebConf: https://meetings-archive.debian.net/pub/debian-meetings/LICENSE
