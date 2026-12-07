# AUXOUT-TEAM/whisper-large-v3-turbo-ggml

## Resumen

AUXOUT-TEAM/whisper-large-v3-turbo-ggml es un espejo (mirror) del fichero `ggml-large-v3-turbo-q8_0.bin` publicado originalmente en el repositorio de whisper.cpp de Georgi Gerganov. No se trata de un modelo nuevo ni de un fine-tuning: es una copia sin modificaciones del binario GGML que convierte los pesos de openai/whisper-large-v3-turbo al formato GGML, cuantizado en q8_0. El autor lo replica para que la aplicacion Biny pueda descargar un fichero fijo y verificado por SHA-256 y ejecutarlo con CrispASR.

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un sistema de reconocimiento automatico del habla (ASR) basado en la arquitectura encoder-decoder transformer de Whisper, con la variante turbo que reduce el numero de capas del decoder para disminuir la latencia de inferencia. Resuelve la transcripcion de audio a texto en multiples idiomas y tareas (transcripcion y traduccion al ingles).

Su relevancia practica es acotada: el interes esta en el binario cuantizado q8_0, que ocupa aproximadamente 0,9 GB y permite ejecutar un modelo Whisper grande en CPU o en GPUs modestas mediante whisper.cpp o CrispASR, sin depender de los pesos originales en safetensors ni de frameworks como PyTorch. El repositorio no aporta datos propios de rendimiento, idiomas ni entrenamiento mas alla de la referencia al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), variante large-v3-turbo |
| Parametros totales | no disponible (el modelo base Whisper large-v3-turbo tiene aproximadamente 809 M parametros, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper trabaja con ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | q8_0 (unico fichero incluido) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGML (binario `.bin`), fichero `ggml-large-v3-turbo-q8_0.bin` |

## Arquitectura y entrenamiento

El modelo subyacente, Whisper large-v3-turbo, es un transformer encoder-decoder disenado para ASR. La variante turbo reduce el decoder a 4 capas frente a las 32 del large-v3 estandar, lo que rebaja el coste computacional de la generacion manteniendo el encoder. El audio se procesa como espectrograma log-Mel en ventanas de 30 segundos, y el decoder genera tokens de texto condicionados por tokens especiales de idioma y tarea.

Este repositorio concreto no contiene informacion sobre el entrenamiento: no se detallan volumen de datos, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La unica transformacion aplicada respecto al modelo original es la conversion a GGML y la cuantizacion q8_0, realizada por el proyecto whisper.cpp. El autor del repositorio no ha realizado ningun ajuste adicional; se limita a replicar un binario ya existente y a documentar su hash SHA-256 (`317eb69c11673c9de1e1f0d459b253999804ec71ac4c23c17ecf5fbe24e259a1`) para verificacion de integridad.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante la pipeline `automatic-speech-recognition`.
- Traduccion de audio a texto en ingles, capacidad heredada de Whisper (no confirmada de forma explicita en la model card de este repositorio).
- Procesamiento de audio en ventanas de 30 segundos, con la posibilidad de encadenar ventanas para audios mas largos segun la implementacion (whisper.cpp o CrispASR).
- Ejecucion en formato GGML cuantizado q8_0, orientada a entornos con recursos limitados y sin dependencia de PyTorch.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.
- El soporte multilingue depende del modelo base; la model card de este repositorio no enumera idiomas.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el binario q8_0 de aproximadamente 0,9 GB puede ejecutarse con whisper.cpp o CrispASR en un portatil sin GPU dedicada, transcribiendo audio en ventanas de 30 segundos.
- Subtitulado de video en pipelines offline: al ser un fichero fijo con hash verificado, encaja en flujos automatizados que necesitan una dependencia reproducible y sin descargas variables.
- Integracion en aplicaciones de escritorio o moviles: el formato GGML y la licencia MIT facilitan su empaquetado dentro de apps como Biny, que ya lo usa como dependencia fija.
- Procesamiento por lotes de archivos de audio en servidores CPU: la cuantizacion q8_0 reduce el uso de memoria frente a pesos en punto flotante, permitiendo varias instancias en un mismo nodo.
- Prototipado rapido de funcionalidades de voz: permite validar un pipeline ASR completo sin instalar CUDA ni PyTorch, usando unicamente el runtime de whisper.cpp.
- Verificacion de integridad en entornos regulados: el SHA-256 publicado permite comprobar que el binario desplegado coincide exactamente con el esperado, util en auditorias de cadena de suministro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero q8_0 ocupa aproximadamente 0,9 GB en disco; la memoria en ejecucion es del mismo orden, por lo que cabe en sistemas con 2 GB de RAM libres o mas (estimacion basada en el tamano del fichero, no confirmada por el autor).
- GPU recomendadas: no disponible. Al ser un binario GGML, esta pensado para ejecucion en CPU; puede acelerarse con backends de whisper.cpp en GPU, pero no se documentan modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, aunque no hay datos oficiales.
- Opciones de despliegue: whisper.cpp y CrispASR (mencionados en la model card); otros runtimes compatibles con GGML no se detallan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AUXOUT-TEAM/whisper-large-v3-turbo-ggml | no disponible (base turbo) | ventanas de 30 s | GGML q8_0 | MIT | Espejo de whisper.cpp |
| openai/whisper-large-v3-turbo | no disponible en la informacion | ventanas de 30 s | safetensors | MIT | Modelo base original |
| ggerganov/whisper.cpp (ggml-large-v3-turbo-q8_0.bin) | identico | ventanas de 30 s | GGML q8_0 | MIT | Origen del binario replicado |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion de Whisper large-v3-turbo (alucinaciones en silencios o ruido, errores en audio de baja calidad, sesgos derivados de los datos de entrenamiento de OpenAI) se hereda integramente.
- La model card no documenta idiomas soportados, sesgos conocidos ni tasas de alucinacion; hay que consultar la documentacion del modelo base de OpenAI.
- Solo se ofrece una cuantizacion (q8_0); no hay variantes q4, q5 ni f16 en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay historial de uso que respalde su fiabilidad mas alla del hash publicado.
- Aunque la licencia es MIT, conviene revisar el fichero `LICENSE` del repositorio, que recoge las notices de OpenAI y de los autores de ggml.
- Para produccion, verificar el SHA-256 antes de desplegar y fijar la revision del repositorio, dado que se trata de un espejo de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AUXOUT-TEAM/whisper-large-v3-turbo-ggml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Origen del binario (whisper.cpp): https://huggingface.co/ggerganov/whisper.cpp
- Repositorio whisper.cpp en GitHub: https://github.com/ggerganov/whisper.cpp
- CrispASR: https://github.com/CrispStrobe/CrispASR
