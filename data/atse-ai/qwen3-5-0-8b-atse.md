# atse-ai/qwen3.5-0.8b-atse

## Resumen

`atse-ai/qwen3.5-0.8b-atse` es la conversion al formato ATSE del modelo Qwen3.5-0.8B de Alibaba Qwen, publicada por el usuario atse-ai el 30 de diciembre de 2026. El objetivo es ejecutar un modelo conversacional de 0,8 mil millones de parametros en tarjetas graficas NVIDIA desde 2 GB de VRAM, mediante el motor ATSE 0.1.10 o superior (Windows y Linux, driver NVIDIA 580 o posterior).

La relevancia de esta publicacion radica en la combinacion de un peso de solo 0,73 GB con una capa de borrador incluida en el propio fichero, que habilita decodificacion especulativa: segun las mediciones del autor, el modelo coincide en el 92 % de los siguientes tokens con la version sin cuantizar y consume aproximadamente 1,0 GB de VRAM con una ventana de 4096 tokens. El repo pesa 0,7 GB e incluye copias sin modificar de los ficheros originales (tokenizer, configuracion, plantilla de chat y licencia).

Se distribuye bajo Apache-2.0, la misma licencia del modelo base, y solo cubre la parte de texto: la model card indica explicitamente que ATSE ejecuta el modelo de texto y no los ajustes de imagen y video. El proyecto no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.5-0.8B; la model card no detalla la arquitectura interna) |
| Parametros totales | 0,8 mil millones (segun el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens medidos por el autor con unos 1,0 GB de VRAM; el maximo oficial no disponible |
| Tipos de cuantizacion | cuantizacion propietaria del formato ATSE; no se especifica el esquema (bits, grupos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.atse` (fichero `qwen3.5-0.8b-atomus.atse`, 0,73 GB), con capa de borrador incluida; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversion *quantized* de Qwen/Qwen3.5-0.8B al formato ATSE, propietario del motor homonimo. La model card no describe la arquitectura del transformer subyacente, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos deberian consultarse en la model card del modelo base. Lo que si documenta es el proceso de conversion: se conservan sin modificar `config.json`, `tokenizer.json`, `vocab.json`, `merges.txt`, `chat_template.jinja` y la licencia, con hashes SHA-256 identicos a los originales, y se excluyen los ajustes de imagen y video.

La innovacion tecnica destacable es la inclusion de una capa de borrador (*draft layer*) dentro del propio fichero de pesos, que permite decodificacion especulativa. El autor reporta que el modelo produce el mismo siguiente token que la version sin perdida en el 92 % de los casos y una divergencia KL de 0,023 sobre 400 posiciones. En una prueba rapida de 30 tareas cortas de Python resueltas contra un test, el modelo cuantizado resuelve 21 frente a 22 de la version sin perdida; el propio autor aclara que se trata de una comprobacion rapida y no de un benchmark.

## Capacidades

- Generacion de texto conversacional y multi-turno con plantilla de chat Jinja incluida.
- Razonamiento de contexto corto y tareas de codigo sencillas: 21 de 30 funciones cortas de Python resueltas en la prueba del autor.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8080/v1` mediante `atse serve`, lo que facilita la integracion con clientes existentes.
- Modo chat interactivo en terminal con `atse run`.
- Decodificacion especulativa con borradores integrados.
- Capacidades multimodales: no disponibles en este paquete; la model card indica que ATSE ejecuta solo el modelo de texto y omite los ajustes de imagen y video.
- Soporte de tool calling, agentes y multilingueismo: no documentado en la informacion disponible.

## Casos de uso

- Asistente de terminal local: `atse run qwen3.5-0.8b-atomus.atse` levanta un chat interactivo con 4096 tokens de contexto y unos 1,0 GB de VRAM, util para equipos con tarjetas de 2 GB o para tareas de redaccion y resumen sin conexion.
- Servicio de inferencia compatible con OpenAI: `atse serve` expone el modelo en `/v1`, de modo que scripts, IDE o herramientas que ya hablan el protocolo de OpenAI pueden apuntar a localhost sin cambios de codigo.
- Generacion asistida de funciones cortas: los 21 de 30 tests superados en la prueba del autor sugieren utilidad para autocompletar utilidades pequenas, expresiones regulares o scripts de un solo archivo, siempre con revision humana.
- Procesamiento por lotes de prompts en GPU humilde: el autor mide unos 33 000 tokens/s de procesamiento de prompts, lo que permite preprocesar lotes de documentos cortos en tarjetas pequenas.
- Generacion de texto en tiempo real: los 662 tokens/s de generacion sin borradores (519 con borradores en la medicion del autor) permiten streaming fluido en aplicaciones de escritorio.
- Prototipado de pipelines de IA generativa antes de escalar a modelos mayores: el paquete expone el mismo tokenizer, plantilla de chat y API que el modelo base, lo que permite validar prompts y flujos con un coste de memoria de 1 GB.

## Benchmarks y rendimiento

El autor publica unicamente mediciones propias de fidelidad y velocidad, no benchmarks estandar:

| Metrica | Valor |
|---|---|
| Tamano del fichero | 0,73 GB |
| VRAM a 4096 tokens de contexto | aproximadamente 1,0 GB |
| Divergencia KL respecto al modelo sin perdida (400 posiciones) | 0,023 |
| Coincidencia en el siguiente token | 92 % |
| Tareas cortas de Python resueltas | 21 de 30 (sin perdida: 22 de 30) |
| Generacion | 662 tokens/s sin borradores; 519 tokens/s con borradores |
| Procesamiento de prompts | aproximadamente 33 000 tokens/s |

Las mediciones se tomaron en un unico equipo (RTX 5070 Ti, Ryzen 9 7900, 32 GB de RAM), simulando una tarjeta pequena mediante la limitacion de memoria permitida al motor. El autor advierte que una tarjeta real de 2 GB tiene un chip mas lento y ofrecera velocidades inferiores. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: aproximadamente 1,0 GB con contexto de 4096 tokens; el motor ATSE requiere una GPU NVIDIA de 2 GB o mas.
- GPU recomendadas: cualquier NVIDIA con 2 GB o mas de VRAM y driver 580 o superior; la medicion de referencia se hizo en una RTX 5070 Ti.
- Compatibilidad con GPU de consumo: si, el requisito minimo de 2 GB cubre tarjetas de gama de entrada.
- Sistemas operativos: Windows y Linux, con scripts de instalacion oficiales (`install.ps1` e `install.sh`).
- Despliegue: motor ATSE 0.1.10 o superior, en modo terminal o servidor con API compatible con OpenAI; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.atse` es propietario.
- Latencia y throughput: medidos por el autor en la GPU de referencia, 662 tokens/s de generacion y unos 33 000 tokens/s de prompt; en GPU de 2 GB el autor anticipa cifras menores.
- Descarga: el comando `atse pull atse-ai/qwen3.5-0.8b-atse` no funciona con ATSE 0.1.10; debe descargarse el fichero manualmente con `curl` (en Windows, `curl.exe`). El autor indica que estara disponible en la siguiente version.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atse-ai/qwen3.5-0.8b-atse | 0,8B | 4096 tokens medidos por el autor | Coincidencia del 92 % con el modelo sin perdida; 662 tokens/s en RTX 5070 Ti | Apache-2.0 | Fichero `.atse` en Hugging Face; requiere motor ATSE 0.1.10+ |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | Supera al cuantizado en 1 de 30 tareas de Python segun el autor | Apache-2.0 | Disponible en Hugging Face, formato original |
| Qwen/Qwen3-0.6B | no disponible | 32 768 tokens | no disponible en la informacion proporcionada | Apache-2.0 | Disponible en Hugging Face, amplio ecosistema (llama.cpp, vLLM, Ollama) |

La ventaja concreta del paquete ATSE frente a las alternativas es el minimo de 2 GB de VRAM y el rendimiento de 662 tokens/s que reporta el autor; su principal desventaja es la dependencia de un motor propietario y de un fabricante de GPU, mientras que el modelo base y otros modelos Qwen pequenos pueden ejecutarse con multiples backends.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; deben asumirse los sesgos derivados del corpus de entrenamiento del modelo base.
- Alucinacion: no se publican evaluaciones de veracidad; en un modelo de 0,8B el riesgo es elevado en tareas factuales y de conocimiento abierto.
- Fidelidad: aunque la coincidencia de siguiente token es del 92 %, la cuantizacion introduce una divergencia de 0,023 en KL, visible en la perdida de una tarea de Python frente a la version sin perdida.
- Contexto: las mediciones se hicieron a 4096 tokens; el limite real del modelo base no aparece en la informacion disponible y no se documenta comportamiento fuera de ese rango.
- Idiomas: no se indica la lista de idiomas soportados; no asumir cobertura multilingue sin verificar la model card del modelo base.
- Licencia: Apache-2.0, permitida para uso comercial, con obligacion de conservar `LICENSE` y `NOTICE` (seccion 4 de Apache-2.0).
- Dependencia de plataforma: solo funcionan GPU NVIDIA con driver 580 o posterior y el motor ATSE 0.1.10+; el comando `atse pull` esta roto en esa version.
- Peso no estandar: no hay exportacion a GGUF ni safetensors en el repo, lo que impide usar llama.cpp, Ollama o vLLM.
- Proyecto recien publicado: 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa del modelo.
- Limitacion multimodal: el paquete no incluye imagen ni video, pese a lo que pueda ofrecer el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atse-ai/qwen3.5-0.8b-atse
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del motor ATSE: https://github.com/atse-ai/ATSE
- Instalador Windows: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.ps1
- Instalador Linux: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.sh
- Fichero de pesos: https://huggingface.co/atse-ai/qwen3.5-0.8b-atse/resolve/main/qwen3.5-0.8b-atomus.atse
