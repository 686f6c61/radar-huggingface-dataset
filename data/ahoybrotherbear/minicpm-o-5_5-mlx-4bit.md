# ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit

## Resumen

MiniCPM-o 5.5 MLX 4-bit es una cuantización en formato MLX del modelo omni-modal MiniCPM-o 5.5 de OpenBMB, preparada por el usuario ahoybrotherbear para su ejecución en Apple silicon mediante la librería mlx-vlm. El modelo original es un mixture of experts (MoE) de 35 000 millones de parámetros totales y 3 000 millones activos, capaz de procesar entradas de texto, imagen y audio y de generar respuestas tanto en texto como en voz, todo en una única arquitectura orientada a interacción any-to-any.

Esta versión cuantizada reduce el peso en disco a 23,1 GB mediante una mezcla de precisión: 4 bits para expertos, atención y expertos compartidos, 8 bits para routers, atención lineal, embeddings y cabeza de salida, y 16 bits para los módulos de visión, audición y habla. Con ello se busca hacer viable la inferencia local en equipos Mac con memoria unificada, incluyendo conversación de voz en tiempo real en un M3 Ultra.

Su relevancia radica en que permite ejecutar un modelo omni-modal de gran tamaño con licencia Apache-2.0 en hardware de consumo Apple, sin necesidad de GPU dedicada ni de infraestructura en la nube. No obstante, la propia model card advierte de que la subida de pesos estaba en curso en el momento de la publicación y de que se requiere una rama específica de mlx-vlm para cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) omni-modal con atención lineal, encoder de visión, encoder de audio y decodificador de voz |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (expertos, atención, expertos compartidos), 8 bits (routers, atención lineal, embeddings, cabeza de salida), 16 bits (visión, audición, habla) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base, openbmb/MiniCPM-o-5_5, es un transformer de tipo mixture of experts con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional por inferencia a pesar del tamaño del checkpoint. Incorpora módulos especializados de percepción omni-modal: encoder de visión, encoder de audición y decodificador de habla, además de atención lineal en parte de sus capas. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si se empleó RLHF o DPO; por tanto, esos datos se consideran no disponibles. Tampoco se describen innovaciones como decodificación especulativa o modos de pensamiento.

El proceso de cuantización para MLX es la aportación específica de esta ficha: se aplica una cuantización con group size 64, manteniendo los módulos de voz y visión en 16 bits originales por su sensibilidad, mientras que las rutas de atención lineal, embeddings y salida se reducen a 8 bits en lugar de los 16 que mlx-vlm usa por defecto para estas familias, lo que ahorra aproximadamente 2 GB de disco. El resultado son 23,1 GB en disco. En las pruebas manuales del autor sobre un M3 Ultra se observó un consumo en torno a 26 GB de memoria incluyendo el decodificador de voz y una velocidad cercana a 100 tokens por segundo, sin que se ejecutara ningún benchmark formal.

## Capacidades

- Entrada multimodal any-to-any: texto, imagen y audio, con salida en texto o voz.
- Transcripción de audio a texto con alta fidelidad, incluyendo la reproducción literal de respuestas habladas generadas por el propio modelo.
- Generación de voz a partir de un audio de referencia (`ref_audio_path`) para condicionar el timbre en la respuesta hablada.
- Comprensión de imágenes con documentos, carteles, textos en escena y similares.
- Conversación de voz multiturno en tiempo real en fase de pruebas, con escucha simultánea e interrupciones, implementada en una rama específica del repositorio mlx-vlm.
- Razonamiento y generación de texto multilingüe en inglés y chino.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Modo de pensamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Pipeline declarado en Hugging Face: any-to-any.

## Casos de uso

- Asistencia por voz en local en un Mac: el modelo procesa preguntas grabadas y responde con audio condicionado por un fichero de referencia, lo que permite construir asistentes de voz privados sin enviar datos a la nube.
- Transcripción de audio y actas: dado un archivo WAV, el modelo devuelve el texto hablado literal, útil para transcribir entrevistas, reuniones o notas de voz en entornos donde no se permite subir contenido a servidores externos.
- Accesibilidad para personas con discapacidad auditiva o visual: transcripción automática de audio a texto y descripción verbal de imágenes mediante salida de voz, combinando ambos módulos en un mismo pipeline.
- Análisis de imágenes con texto en escena: la cuantización mantiene los módulos de visión en 16 bits, lo que conserva la lectura de carteles, facturas y etiquetas en aplicaciones de verificación documental o control de inventario en dispositivos locales.
- Prototipado de agentes omni-modales de investigación: el pipeline any-to-any permite experimentar con interacción texto-imagen-audio en un entorno Apple silicon sin depender de APIs de terceros.
- Demostraciones de conversación en tiempo real: en pruebas preliminares sobre M3 Ultra, una llamada de más de dos minutos con micrófono mantuvo el ritmo en tiempo real, lo que abre la puerta a prototipos de interfaz conversacional con interrupciones.
- Evaluación comparativa de cuantizaciones: el autor indica que no se han ejecutado benchmarks, pero el modelo sirve como base para medir el impacto de cuantizar a 4/8/16 bits en tareas de percepción multimodal frente al modelo original.
- Generación de respuestas habladas personalizadas: usando un audio de referencia del usuario, se puede generar voz sintética con un timbre concreto (siempre que se tenga derecho a usar dicha voz) para locuciones o avisos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que en las pruebas manuales solo se probaron preguntas cortas de texto, una imagen con un cartel, una pregunta hablada, dos grabaciones con imagen y una respuesta hablada transcrita, y añade: "No benchmark was run". Los únicos datos observados son aproximadamente 100 tokens por segundo y unos 26 GB de memoria en un M3 Ultra con habla activada, sin que se especifiquen latencias ni métricas comparativas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23,1 GB en disco; en ejecución con decodificador de voz, alrededor de 26 GB de memoria unificada probados por el autor en un M3 Ultra.
- GPU recomendadas: Apple silicon de gama alta, con un M3 Ultra confirmado por el autor. El modelo usará el máximo de GPU unificada disponible en el chip.
- Compatibilidad con GPU de consumo en PC: el formato MLX está diseñado para Apple silicon; no se ha probado ni documentado funcionamiento en GPUs NVIDIA o AMD con esta build.
- Opciones de despliegue: mlx-vlm (rama específica de BurntToastGPT, PR 3087 en Neywa-Labs/mlx-vlm, aún no en release), con mlx-audio 0.4.8 o superior; para conversación en vivo se menciona la rama `minicpm-o-5.5-live`. Alternativa oficial para Mac: los GGUF de openbmb/MiniCPM-o-5_5-gguf con llama.cpp-omni.
- Latencia y throughput: aproximadamente 100 tokens por segundo en M3 Ultra según pruebas manuales; sin métricas de latencia inicial, TTFT ni uso de CPU documentadas.
- Otros recursos: el primer uso de voz requiere descargar el decodificador de voz (unos 0,8 GB); el modo live necesita un fichero adicional de unos 83 MB más un archivo de referencia de voz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit | 35B total / 3B activos (cuantizado 4/8/16 bits) | no disponible | Texto, imagen, audio (texto y voz) | Apache-2.0 | MLX, requiere rama específica |
| openbmb/MiniCPM-o-5_5 (original) | 35B total / 3B activos | no disponible | Texto, imagen, audio (texto y voz) | Apache-2.0 | Pesos completos en Hugging Face |
| openbmb/MiniCPM-o-5_5-gguf | 35B total / 3B activos (cuantizado) | no disponible | Texto, imagen, audio (texto y voz) | Apache-2.0 | GGUF, soporte en llama.cpp-omni |
| Alternativas omni-modales de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de que la subida de pesos estaba en curso al publicarse y de que una descarga prematura no cargará: "Some of the weight files are not here yet, so a download made now will not load". Conviene verificar que el repositorio está completo antes de usarlo.
- Requiere una rama no publicada de mlx-vlm (PR 3087 en Neywa-Labs/mlx-vlm) y mlx-audio 0.4.8 o superior; no funciona con la versión estándar de la librería.
- La cuantización difiere del estándar de mlx-vlm: atención lineal, embeddings y cabeza de salida están a 8 bits en lugar de 16, lo que puede degradar ligeramente la calidad en tareas sensibles; no se documentan mediciones de este efecto.
- Idiomas limitados a inglés y chino según la metadata; el rendimiento en castellano u otros idiomas no está documentado y no hay garantías.
- No hay benchmarks públicos de esta cuantización ni comparaciones formales con el original; la evaluación se reduce a pruebas manuales anecdóticas.
- El modo de conversación en vivo está "en pruebas" y el código correspondiente aún no está publicado con todos los archivos auxiliares necesarios.
- La generación de voz requiere un audio de referencia del que el usuario debe poseer derechos de uso; la model card insiste en usar solo voces que se puedan utilizar legalmente.
- Licencia Apache-2.0 heredada del original, sin restricciones adicionales aparentes para uso comercial, pero conviene revisar la licencia original de openbmb/MiniCPM-o-5_5 y el cumplimiento de las licencias de las librerías mlx-vlm y mlx-audio, que pueden tener avisos propios.
- El repositorio tiene 0 descargas y 0 likes al momento de redactar la ficha, y no consta validación comunitaria del funcionamiento más allá de las pruebas del autor.
- Riesgo de alucinación y sesgos: no disponible información específica sobre sesgos del modelo base en esta cuantización; al ser un modelo de 3B activos, la calidad general está acotada por ese presupuesto de cómputo por token.
- Restricción de formato: el pipeline MLX solo está orientado a Apple silicon; para despliegues en GPU NVIDIA/servidor hay que acudir al modelo original o a los GGUF oficiales.

## Enlaces

- Repositorio de Hugging Face de esta cuantización: https://huggingface.co/ahoybrotherbear/MiniCPM-o-5_5-MLX-4bit
- Modelo base original: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GGUF oficial del modelo: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Repositorio mlx-vlm (fork utilizado): https://github.com/Neywa-Labs/mlx-vlm
- Pull request de soporte, número 3087: https://github.com/Neywa-Labs/mlx-vlm/pull/3087
- Rama de cuantización usada para instalar: https://github.com/BurntToastGPT/mlx-vlm/tree/minicpm-o-5.5
- Rama de conversación en vivo: https://github.com/BurntToastGPT/mlx-vlm/tree/minicpm-o-5.5-live
- Implementación llama.cpp-omni de OpenBMB: https://github.com/OpenBMB/llama.cpp-omni
