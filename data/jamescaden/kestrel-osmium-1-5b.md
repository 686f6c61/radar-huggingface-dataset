# jamescaden/Kestrel-Osmium-1.5B

## Resumen

Kestrel Osmium 1.5B es un modelo de generacion de texto fruto de una mezcla (merge) 50/50 entre DeepSeek-R1-Distill-Qwen-1.5B y Qwen2.5-Math-1.5B-Instruct, publicado por el autor independiente jamescaden (DudZ). El objetivo declarado no es tanto competir en capacidad bruta como ofrecer una via para ejecutar localmente en Windows un modelo pequeno de razonamiento y matematicas, empaquetado en un formato propietario de compresion sin perdida (DudZ Osmium, extension `.dosm`) que reduce el peso en disco y en memoria de GPU respecto al GGUF fusionado original.

El checkpoint fusionado almacena 1.777.088.000 parametros (la etiqueta "1.5B" sigue a la familia de los modelos padre), usa la plantilla de chat de Qwen y una ventana de contexto de 4.096 tokens. La distribucion incluye un runtime propio para Windows x64 con kernels CUDA orientados a SM120 (probados en una RTX 5090 con driver compatible con CUDA 13.5), un servidor local de chat en `127.0.0.1:8080` y utilidades de verificacion de descargas con firmas y hashes SHA-256.

Su relevancia es acotada y muy especifica: demuestra una tecnica de compresion de pesos sin perdida aplicada a un merge de modelos, con metricas medidas (reduccion del 35,27% del fichero, 2.339,45 MiB de buffer de pesos en GPU en la variante Compact frente a 2.944,68 MiB del GGUF original) y una validacion de preservacion de tensores (339 hashes) y de respuestas (72 respuestas reproducidas). El modelo no esta pensado para inferencia estandar en frameworks convencionales: la model card marca `inference: false` y el formato requiere el decodificador suministrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (merge de dos modelos Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible; se distribuyen pesos empaquetados en formato DudZ Osmium (`.dosm`), no cuantizaciones GGUF/AWQ estandar |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | DudZ Osmium (`.dosm`, variantes Quick y Compact); el merge de referencia se genero como GGUF |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Se promedian al 50/50 los checkpoints de DeepSeek-R1-Distill-Qwen-1.5B (destilado de razonamiento sobre base Qwen2) y Qwen2.5-Math-1.5B-Instruct (especializado en matematicas), con excepciones aplicadas a las filas de vocabulario incompatibles entre ambos padres. Ambos padres comparten la arquitectura Qwen2, lo que hace viable la fusion directa de tensores. El checkpoint resultante conserva la plantilla de chat de Qwen y un contexto de 4.096 tokens.

La innovacion tecnica principal no esta en el entrenamiento sino en el empaquetado: el runtime decodifica 196 matrices de proyeccion en la GPU al arrancar y mantiene los pesos empaquetados durante la generacion, mientras la CPU gestiona el directorio del archivo y otros datos. El procesamiento de prompts puede expandir temporalmente las matrices. La compresion se describe como sin perdida respecto al GGUF fusionado: se preservaron los 339 hashes de tensores y se reprodujeron las 72 respuestas y motivos de parada del modelo original. No se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO propias, ya que el autor no entrena el modelo.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredado de DeepSeek-R1-Distill-Qwen-1.5B (el modelo padre emplea etiquetas think para el razonamiento explicito).
- Resolucion de problemas matematicos, heredado de Qwen2.5-Math-1.5B-Instruct.
- Generacion de codigo basica, propia de la familia Qwen2.5 de 1.5B.
- Conversacion multi-turno mediante la plantilla de chat de Qwen.
- Ejecucion local en Windows x64 con GPU NVIDIA mediante el runtime DudZ y un servidor HTTP de chat en loopback.
- Verificacion criptografica de descargas (SHA-256 y firma con `DudZ.cer`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues explicitas.

## Casos de uso

- Experimentacion con compresion de pesos: el modelo sirve como banco de pruebas reproducible para evaluar la tecnica DudZ Osmium comparando Quick y Compact frente al GGUF fusionado original con las metricas publicadas.
- Razonamiento matematico local sin conexion: útil para resolver problemas de nivel escolar o universitario basico en una maquina Windows con GPU NVIDIA, manteniendo los datos en local.
- Asistente de estudio offline: el servidor de chat en `127.0.0.1:8080` permite conversaciones multi-turno dentro de los 4.096 tokens de contexto para explicar pasos de calculo o depurar codigo sencillo.
- Evaluacion de merges de modelos: investigadores pueden usar este checkpoint para estudiar como se comporta un promedio 50/50 entre un modelo de razonamiento y uno de matematicas, incluida la gestion de vocabularios incompatibles.
- Prototipado de pipelines de inferencia con pesos empaquetados: util para medir el coste de decodificar 196 matrices en GPU al arrancar y el impacto en tiempo hasta el primer token.
- Docencia y demos de despliegue local en Windows: el paquete con lanzadores `.cmd`, verificacion de hashes y servidor integrado simplifica montar una demo de inferencia en un aula o laboratorio con RTX 5090.
- Pruebas de regresion de runtimes: los 339 hashes de tensores y las 72 respuestas de referencia permiten validar que un decodificador alternativo reproduce el comportamiento del original.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime en una RTX 5090 con una sola peticion, medianas de tres lanzamientos con ficheros en cache (sin descargas iniciales, arranque de Python ni renderizado del navegador):

| Metrica (RTX 5090, 1 peticion) | GGUF fusionado original | Quick | Compact |
|---|---:|---:|---:|
| Fichero de pesos (GB decimales) | 3,560416 | 2,317794 | 2,304645 |
| Buffer de pesos en GPU (MiB) | 2.944,68 | 2.398,02 | 2.339,45 |
| Tiempo hasta el primer texto (s) | 1,338 | 1,515 | 1,860 |
| Tokens de prompt por segundo | 36.971 | 37.452 | 36.601 |
| Tokens generados por segundo | 379,19 | 398,72 | 391,82 |

En calidad, el autor reporta una evaluacion manual de 72 respuestas: el merge obtuvo 59/72 en revision de contenido, pero ninguna de las 72 respuestas completas coincidio literalmente con las claves de respuesta corta tras recortar y ignorar mayusculas, y el modelo a menudo explica la respuesta pese a instrucciones de dar solo un numero o una palabra. El propio autor advierte que esta prueba local pequena no establece capacidad general ni ranking global. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,3-2,4 GiB solo para el buffer de pesos (Quick 2.398,02 MiB; Compact 2.339,45 MiB), mas VRAM adicional para contexto, buffers temporales y CUDA.
- GPU probada: NVIDIA RTX 5090. Los kernels experimentales apuntan a SM120 y requieren un driver compatible con CUDA 13.5; otras GPU no estan verificadas.
- GPU consumer: cabe en GPUs consumer con suficiente VRAM libre (el buffer de pesos ronda los 2,4 GiB), pero solo la RTX 5090 esta validada oficialmente.
- Sistema operativo: Windows x64 exclusivamente para este paquete; existe un Kestrel separado basado en Qwen4 con paquetes para Windows, Linux y Docker cuyo loader no puede abrir estos ficheros.
- Despliegue: runtime propio DudZ con decodificador incluido y lanzadores `Run-Quick.cmd` / `Run-Combined.cmd`; no compatible con vLLM, llama.cpp, Ollama o TGI de forma directa, ya que el formato `.dosm` requiere el decodificador suministrado. El primer arranque descarga bibliotecas CUDA fijadas por checksum desde una release de llama.cpp en GitHub.
- Latencia y throughput: segun la tabla anterior, 1,515-1,860 s hasta el primer texto, 36.601-37.452 tokens/s de prompt y 391,82-398,72 tokens/s de generacion en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Kestrel Osmium 1.5B | 1.777.088.000 | 4.096 | `.dosm` con runtime DudZ, solo Windows x64 | Apache 2.0 | Merge 50/50; compresion sin perdida; validado en RTX 5090 |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | 32.768 (tipico en la familia Qwen2.5) | safetensors, GGUF; vLLM, llama.cpp, Ollama | MIT (modelo padre) | Razonamiento destilado; ecosistema estandar |
| Qwen2.5-Math-1.5B-Instruct | ~1,5B | 4.096 | safetensors, GGUF; vLLM, llama.cpp | Apache 2.0 | Especializado en matematicas |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 | safetensors, GGUF; amplio soporte | Apache 2.0 | Base generalista de la familia |

La ventaja diferencial de Kestrel Osmium es el tamano en disco y memoria (2,30 GB frente a 3,56 GB del GGUF fusionado) y su paquete de despliegue Windows llave en mano; la desventaja es la ausencia de soporte en frameworks estandar, un contexto menor (4.096) y una validacion de calidad muy limitada.

## Limitaciones y advertencias

- El merge promedia ambos padres, por lo que degrada las capacidades especificas de cada uno respecto a los originales; el autor lo reconoce explicitamente ("the averaging step changes both parents").
- Calidad no demostrada: la unica evaluacion es una prueba manual de 72 respuestas (59/72 correctas en contenido) que el propio autor califica de insuficiente para establecer capacidad general.
- El modelo tiende a explicar las respuestas aunque se le pida solo un numero o una palabra, lo que complica su uso en pipelines que esperan salidas cortas y parseables.
- Riesgo de alucinacion inherente a modelos de 1,5B; el autor recomienda verificar independientemente respuestas importantes y codigo generado.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no declarados; no hay garantia de calidad fuera del ingles y el chino habituales en la familia Qwen.
- Compatibilidad de hardware restringida: kernels para SM120, probados solo en RTX 5090 con CUDA 13.5; otras GPU no verificadas.
- Formato propietario: requiere el decodificador suministrado, el codificador privado no se incluye y el loader de otros Kestrel no puede abrir estos ficheros.
- El servidor local no tiene autenticacion; debe mantenerse en loopback y usarse solo con ficheros de confianza.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar `NOTICE`, `DeepSeek-LICENSE.txt` y `PROVENANCE.md` por las condiciones heredadas de los modelos padre (DeepSeek-R1-Distill se distribuye bajo licencia MIT).
- Modelo con muy poca traccion (25 descargas, 0 likes en el momento de la consulta) y creado en diciembre de 2026; no hay comunidad ni soporte consolidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B
- Hilo de feedback: https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B/discussions/1
- Runtime Windows x64 (ZIP): https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B/resolve/main/Kestrel-Osmium-Windows-x64.zip
- Variante Quick (`.dosm`): https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B/resolve/main/Kestrel-Quick.dosm
- Variante Compact (`.dosm`): https://huggingface.co/jamescaden/Kestrel-Osmium-1.5B/resolve/main/Kestrel-Compact.dosm
- Proyecto Kestrel (basado en Qwen4, Windows/Linux/Docker): https://huggingface.co/jamescaden/Kestrel
- Modelo padre: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo padre: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
