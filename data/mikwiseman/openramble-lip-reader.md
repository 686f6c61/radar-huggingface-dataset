# mikwiseman/openramble-lip-reader

## Resumen

FLARE es un modelo de lectura de labios (reconocimiento visual del habla) desarrollado por Jing-Xuan Zhang, Genshun Wan, Jianqing Gao, Jia Pan, Yumei Zhang y Lichen Zhang, con afiliaciones en la Shaanxi Normal University, iFLYTEK Research y el Key Laboratory of Intelligent Computing and Service Technology for Folk Song. Esta ficha corresponde al empaquetado que mikwiseman ha preparado para OpenRamble: los pesos originales de `Anony94/FLARE-checkpoints` convertidos a una única copia de 8 bits en formato GGUF (`lips.gguf`) que solo lee el motor de OpenRamble. No se ha reentrenado ningún peso.

El modelo resuelve la transcripción de habla en inglés a partir del movimiento labial de una única persona frente a la cámara, sin audio. En OpenRamble se usa para susurros, en paralelo a lo que captan los micrófonos, con todo el procesamiento en local en el Mac del usuario y sin guardar ni enviar imágenes. Con 400.589.952 parámetros y un repositorio de 0,4 GB, es un modelo compacto pensado para inferencia en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base FLARE no detalla arquitectura en la informacion proporcionada) |
| Parametros totales | 400.589.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | copia de 8 bits en un unico archivo GGUF (`lips.gguf`) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de FLARE (tipo de encoder visual, backbone o mecanismo de fusion audiovisual). El modelo base es `Anony94/FLARE-checkpoints`, revision `4274a85d71186eda7ac425e13e0de27596b3265a`, y el paper asociado es arXiv 2610.19559.

Segun la model card, el entrenamiento utilizo 4966 horas de datos, de las cuales aproximadamente un tercio procede de dos colecciones restringidas a investigacion academica no comercial: LRS2 (BBC) y AVYT-talking. El resto proviene de LRS3, AVSpeech (CC BY 4.0), VoxCeleb2 (CC BY-SA 4.0) y ruidos de MUSAN (CC BY 4.0). No se mencionan detalles sobre RLHF, DPO ni innovaciones tecnicas concretas. La unica transformacion aplicada en este repositorio es la conversion de los pesos a media precision redondeada a 8 bits y empaquetada en `lips.gguf` (429.905.088 bytes, SHA-256 `5f5d13986d2175a6d869bb90d6fe9ac8bd08a7ddcbdb2fd598feb9f208aa61c2`).

## Capacidades

- Lectura de labios en ingles para una unica persona frente a la camara.
- Reconocimiento visual del habla (visual speech recognition) a partir de video, sin pista de audio.
- Pipeline `video-text-to-text`: entrada de video, salida de texto.
- Uso en modo susurro combinado con captura de microfono en OpenRamble.
- Procesamiento completamente local en el dispositivo del usuario (Mac), sin guardar ni enviar imagenes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo de pensamiento (etiquetas think), vision general, audio: no disponible.

## Casos de uso

- Transcripcion de susurros en local: OpenRamble combina la salida de FLARE con lo que captan los microfonos para recuperar habla susurrada que el audio no capta bien, manteniendo todo el proceso en el Mac del usuario.
- Accesibilidad para personas con perdida auditiva o en entornos donde no se puede hablar en voz alta: el modelo permite transcribir lo que una persona articula silenciosamente frente a la camara.
- Comunicacion en entornos ruidosos: cuando el audio es ininteligible, la lectura labial aporta una segunda senal textual que complementa la transcripcion acustica.
- Asistentes personales con privacidad por diseno: al no guardar ni enviar imagenes, el modelo encaja en aplicaciones donde el video no puede salir del dispositivo.
- Investigacion en reconocimiento visual del habla: el checkpoint GGUF de 8 bits sirve como punto de partida reproducible para experimentos con el codigo MIT de `jxzhanggg/FLARE`.
- Prototipos de interfaces manos libres: integracion en herramientas de escritorio que aceptan comandos articulados sin sonido, siempre que el usuario haya dado su consentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 429.905.088 bytes (aproximadamente 0,4 GB) en cuantizacion de 8 bits, por lo que la huella de pesos es inferior a 0,5 GB; la memoria adicional para activaciones y buffers de video no esta disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: si, dado el tamano de 0,4 GB del archivo, aunque no se especifican modelos concretos.
- Opciones de despliegue: el archivo `lips.gguf` solo lo lee el motor de OpenRamble; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia cercana es el checkpoint original `Anony94/FLARE-checkpoints`, del que este repositorio es una conversion a 8 bits en GGUF.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mikwiseman/openramble-lip-reader (FLARE 8-bit GGUF) | 400.589.952 | no disponible | no disponible | MIT | Hugging Face, solo motor OpenRamble |
| Anony94/FLARE-checkpoints | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Alternativas de lectura de labios | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo funciona con una unica persona frente a la camara y en ingles.
- El archivo GGUF solo lo lee el motor de OpenRamble; no es un GGUF generico compatible con llama.cpp u otros runners.
- La licencia del codigo y los pesos es MIT, pero el paper indica que cerca de un tercio de las 4966 horas de entrenamiento provienen de LRS2 (BBC) y AVYT-talking, restringidas a investigacion academica no comercial; conviene revisar el uso comercial a la luz de esa restriccion.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones en la informacion disponible.
- Privacidad: la model card advierte de leer solo los labios de personas que hayan dado su consentimiento.
- Los autores originales de FLARE no participan en OpenRamble ni lo respaldan.
- No se dispone de datos sobre longitud de contexto, latencia ni requisitos de GPU concretos.

## Enlaces

- Hugging Face: https://huggingface.co/mikwiseman/openramble-lip-reader
- Modelo base: https://huggingface.co/Anony94/FLARE-checkpoints
- Paper: https://arxiv.org/abs/2610.19559
- Codigo: https://github.com/jxzhanggg/FLARE
- OpenRamble: https://github.com/mikwiseman/openramble
- Speechless: https://github.com/andytyler/speechless
