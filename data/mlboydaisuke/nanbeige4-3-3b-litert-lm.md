# mlboydaisuke/Nanbeige4.3-3B-LiteRT-LM

## Resumen

Nanbeige4.3-3B-LiteRT-LM es la conversion al formato LiteRT-LM (`.litertlm`) del modelo Nanbeige/Nanbeige4.3-3B, publicada por el usuario mlboydaisuke. El objetivo es ejecutar un modelo de lenguaje de 3.000 millones de parametros directamente en dispositivos (telefonos Android, Mac con GPU Apple, CPU de Linux) mediante el runtime LiteRT-LM de Google, con pesos cuantizados a int4 por bloques. La relevancia actual reside en que permite inferencia local sin GPU dedicada: en una Galaxy S26 con GPU Snapdragon el archivo obtuvo 46 de 50 aciertos en las primeras 50 preguntas del test GSM8K, el mismo resultado que el modelo original en float32.

La arquitectura del modelo base es un transformer con capas repetidas (looped transformer): cada token atraviesa sus 22 capas dos veces, lo que condiciona la latencia de decodificacion. El archivo se construyo con una ventana de contexto de 4.096 tokens, muy inferior a la que acepta el modelo original. El repositorio ocupa 10,3 GB e incluye variantes para CPU y para GPU de Mac, con 862 descargas y 1 like en el momento de la consulta.

Se distribuye bajo licencia Apache 2.0 y esta pensado para escenarios de IA en el dispositivo (on-device) con requisitos de privacidad o de conectividad estrictos, asi como para prototipado rapido en portatiles y moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetidas (looped transformer, 22 capas recorridas dos veces por token) |
| Parametros totales | 3B (modelo base Nanbeige4.3-3B; el archivo int4 ocupa 2.580.927.042 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (el archivo LiteRT-LM; el modelo original acepta entradas mucho mas largas) |
| Tipos de cuantizacion | int4 por bloques (blockwise int4); no se proporciona variante int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con capas repetidas: los 22 bloques se aplican dos veces a cada token, de modo que el coste de decodificacion es aproximadamente el doble que el de un transformer de 22 capas convencional. La conversion a LiteRT-LM mantiene los pesos cuantizados a int4 por bloques y genera dos variantes: `Nanbeige4.3-3B_int4.litertlm` para CPU y moviles, y `Nanbeige4.3-3B_int4_mac_gpu_v0200.litertlm`, optimizada para GPU de Mac con LiteRT-LM 0.20 o 0.21 y con un grafo de menos pasos por token.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que la model card proporcionada se centra exclusivamente en la conversion y el uso del archivo LiteRT-LM. La unica innovacion tecnica documentada es la propia conversion: cuantizacion int4 por bloques y, en la variante de Mac, reduccion del numero de pasos del grafo por token. La model card indica que el archivo actualiza su KV cache y calcula la atencion con operaciones generales, no con las operaciones dedicadas de cache y atencion que LiteRT-LM ofrece para GPU, lo que limita la velocidad en el telefono.

## Capacidades

- Generacion de texto conversacional en un unico turno y, segun la model card, con soporte de conversaciones multi-turno en el runtime (no probado en multi-turno segun la propia documentacion).
- Razonamiento matematico basico y conversion de unidades: el ejemplo incluido resuelve un problema de velocidad media (60 km en 45 minutos = 80 km/h).
- Modo de pensamiento (thinking): con `enable_thinking=True` el modelo genera una traza de razonamiento que LiteRT-LM devuelve por separado en `reply["reasoning_content"]`; por defecto el pensamiento esta activado.
- Resolucion de problemas aritmeticos tipo GSM8K: 46 de 50 aciertos en la Galaxy S26 con GPU, igualando al modelo en float32.
- Generacion de texto con muestreo configurable (top_k, temperatura) a traves de la API de LiteRT-LM.
- Ejecucion en el dispositivo: CPU de Linux (Python 3.10+), GPU de telefono Android (Galaxy S26, Snapdragon SM8850) y GPU de Mac (Apple M5 Max).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingues especificas; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Asistentes en el dispositivo sin conexion: el archivo corre en CPU de Linux y en GPU de telefono con un contexto de 4.096 tokens, por lo que puede resolver preguntas cortas y tareas de calculo en entornos sin red y sin enviar datos a la nube.
- Aplicaciones moviles de calculo y conversion de unidades: el ejemplo de la model card (velocidad media a partir de distancia y tiempo) ilustra un caso de uso realista para apps de educacion o de viajes que necesitan respuestas deterministas (top_k=1, temperatura=0).
- Prototipado de IA local en portatiles Mac: la variante para GPU de Mac con LiteRT-LM 0.20/0.21 ofrece, en un Apple M5 Max con contexto de 4.096 tokens, respuestas 2,63 veces mas rapidas y lectura de prompts 2,30 veces mas rapida que el archivo base, lo que resulta adecuado para desarrollo y pruebas de prompts.
- Evaluacion de razonamiento en dispositivos restringidos: con las 46/50 respuestas correctas en GSM8K en la Galaxy S26 GPU, es util como referencia para medir la perdida de calidad de la cuantizacion int4 frente a float32.
- Sistemas con requisitos de privacidad: al ejecutarse integramente en el dispositivo y bajo licencia Apache 2.0, encaja en casos donde los datos no pueden salir del terminal (por ejemplo, consultas medicas o financieras de baja complejidad) mientras se gestione el riesgo de alucinacion.
- Generacion de trazas de razonamiento separadas: la API devuelve el reasoning content por separado, lo que permite almacenar o auditar el proceso de pensamiento sin mezclarlo con la respuesta final en aplicaciones de docencia o analisis.

## Benchmarks y rendimiento

| Benchmark | Nanbeige4.3-3B-LiteRT-LM (int4) | Modelo original float32 |
|---|---|---|
| GSM8K (primeras 50 preguntas, Galaxy S26 GPU) | 46/50 | 46/50 |

Ademas, en un Apple M5 Max con LiteRT-LM 0.21.0, contexto de 4.096 tokens, la variante `Nanbeige4.3-3B_int4_mac_gpu_v0200.litertlm` generaba respuestas 2,63 veces mas rapido y leia prompts de 1.024 tokens 2,30 veces mas rapido que `Nanbeige4.3-3B_int4.litertlm`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- El archivo int4 `Nanbeige4.3-3B_int4.litertlm` ocupa 2.580.927.042 bytes (unos 2,58 GB), por lo que necesita al menos esa cantidad de memoria mas el espacio del contexto; no se especifica el consumo exacto de RAM o VRAM.
- CPU de Linux con Python 3.10 o superior: probado (paper-math con `litert-lm-api==0.20.1`).
- GPU de telefono: probado en Galaxy S26 (Snapdragon SM8850) y Pixel 9 Pro con la variante de Mac y LiteRT-LM 0.21.0, con contextos de 2.048 y 4.096 tokens; la variante de Mac "cargaba y respondia dos preguntas cortas con el pensamiento desactivado", pero la velocidad no se midio.
- GPU de Mac: probado en Apple M5 Max con LiteRT-LM 0.20/0.21 usando `Nanbeige4.3-3B_int4_mac_gpu_v0200.litertlm`.
- No probado: CPU de Galaxy S26, NPU, iPhone, otros telefonos, otros Macs, Windows, GPU de PC Linux, LiteRT-LM 0.20.2 y chat multi-turno.
- Despliegue: runtime LiteRT-LM (`litert-lm-api` en Python, `litert-lm run --from-huggingface-repo` en CLI, build de linea de comandos para Android v0.20.2). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se publica la mejora relativa de 2,63x en generacion y 2,30x en lectura de prompts de la variante de Mac frente al archivo base; la decodificacion en la GPU de la Galaxy S26 se describe como lenta, sin cifras.
- La model card advierte de limites del runtime: en LiteRT-LM 0.19.x, si un mensaje no cabe en el contexto restante, las llamadas posteriores de la misma conversacion siguen fallando; y en 0.18.1-0.20.0 una llamada bloqueante `send_message` falla con `DEADLINE_EXCEEDED` a los 10 minutos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables publicados con el mismo formato LiteRT-LM ni de datos de rendimiento frente a otras alternativas de 3B en el dispositivo; por tanto, la comparativa se limita a las dos variantes del propio repositorio.

| Variante | Formato | Cuantizacion | Contexto | Rendimiento relativo | Uso previsto |
|---|---|---|---|---|---|
| Nanbeige4.3-3B_int4.litertlm | LiteRT-LM | int4 por bloques | 4.096 tokens | base | CPU de Linux, moviles |
| Nanbeige4.3-3B_int4_mac_gpu_v0200.litertlm | LiteRT-LM | int4 por bloques | 4.096 tokens | 2,63x en generacion y 2,30x en lectura de prompts (M5 Max) | GPU de Mac (LiteRT-LM 0.20/0.21) |
| Nanbeige/Nanbeige4.3-3B (original) | no disponible | float32 | mucho mayor que 4.096 | 46/50 en GSM8K (igual que la version int4) | referencia de calidad |

## Limitaciones y advertencias

- Contexto reducido a 4.096 tokens en el archivo LiteRT-LM, frente a entradas mucho mas largas admitidas por el modelo original; un mensaje que no quepa debe reenviarse en una conversacion nueva.
- Alucinaciones verificadas: preguntado como dar las gracias en frances, respondio "Merci" pero anadio detalles incorrectos en dos ejecuciones en CPU de Linux ("Veuillez" como forma mas formal en una, "masculine/neuter" en otra); el modelo original en float32 no cometio esos errores.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles; el unico ejemplo multilingue documentado es el anterior, con errores.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- Versionado de archivos: el 29 de diciembre de 2026 se sustituyeron los archivos por versiones corregidas (solo cambio el tokenizer, no los pesos). Los archivos antiguos pueden fallar con `Stable text shrunk compared to released.` si hay un emoji tras una linea en blanco y mostrar `�` en lugar de saltos de linea; sus SHA-256 empiezan por `3ef5006d` o `a1a2f903`. `litert-lm run --from-huggingface-repo` sigue usando copias antiguas en `~/.litert-lm/cache/huggingface/` hasta borrarlas manualmente.
- No existe variante int8: en la primera ejecucion del archivo int8 en la GPU de la Galaxy S26, el servidor de sistema de Android se reinicio (sin reiniciar el telefono).
- La decodificacion en la GPU de la Galaxy S26 es lenta porque el modelo recorre sus 22 capas dos veces por token y porque el archivo usa operaciones generales en lugar de las dedicadas de cache y atencion.
- Ambitos no probados: CPU de Galaxy S26, NPU, iPhone, multi-turno, otros Macs, Windows, GPU de PC Linux, LiteRT-LM 0.20.2 y otros telefonos.
- Limites del runtime: llamadas bloqueantes de mas de 10 minutos fallan con `DEADLINE_EXCEEDED`; los mensajes demasiado largos pueden dejar la conversacion en estado de fallo persistente en versiones 0.19.x.
- Recomendacion de la model card: con versiones de LiteRT-LM posteriores a 0.21 en Mac, medir primero ambos archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-LiteRT-LM
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Paper, blog, repositorio de codigo o demo adicionales: no disponibles en la informacion proporcionada.
