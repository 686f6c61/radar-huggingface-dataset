# litert-community/granite-3.0-1b-a400m-instruct

## Resumen

`litert-community/granite-3.0-1b-a400m-instruct` es la conversion a LiteRT-LM (`.litertlm`) del modelo IBM Granite-3.0-1B-A400M-Instruct, publicada por la comunidad litert-community. El modelo original es un transformer decoder-only de mezcla de expertos dispersa (MoE) con 24 capas, 1.334.628.352 parametros totales en bf16 y 400M activos por token, entrenado por IBM y publicado el 21 de octubre de 2024. Esta version empaqueta los pesos en un unico fichero int8 de 1,37 GB para su ejecucion en dispositivos locales mediante el runtime LiteRT-LM de Google (Android, escritorio, WebGPU/GPU).

La relevancia de esta ficha radica en tres puntos: el modelo esta disenado para inferencia en el borde (on-device), el formato `.litertlm` es el nativo de LiteRT-LM y el autor documenta mediciones reproducibles de rendimiento y calidad (146,5 tok/s en GPU de un Mac Studio M4 Max; 12,3 s para 1024 tokens de prefill mas 256 de decodificacion en una Galaxy S26). Ademas, la conversion introduce un compromiso tecnico relevante: al no poder usar el op `moe` disperso del runtime, se calculan los 32 expertos de cada capa en cada token, por lo que el coste computacional efectivo equivale a los 1,33B parametros totales y no a los 400M activos.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones de redistribucion mas alla de las obligatorias del propio modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos dispersa (MoE), 24 capas |
| Parametros totales | 1.334.628.352 (bf16, conteo del Hub); IBM indica 1.3B |
| Parametros activos | 400M por token en el modelo original; en este fichero se computan los 1,33B por token |
| Longitud de contexto | 4096 tokens en el modelo original; 2048 en este fichero |
| Tipos de cuantizacion | int8 dinamico en capas lineales, activaciones en float; declaracion fp32 para activaciones GPU |
| Idiomas soportados | 12 idiomas segun IBM (de ingles a chino); lista completa no disponible en la ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), fichero unico int8 de 1.372.769.280 bytes |

Detalles adicionales de arquitectura: hidden size 1024, 16 cabezas de atencion con 8 cabezas KV, 32 expertos por capa con expert hidden size 512 (SwiGLU), vocabulario de 49.155 tokens con embeddings atados.

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de mezcla de expertos dispersa con 24 capas. Cada capa contiene 32 expertos (SwiGLU, expert hidden size 512) de los que el modelo original selecciona 8 por token; el enrutamiento asigna peso cero a los 24 expertos restantes. El vocabulario tiene 49.155 tokens con embeddings atados y una ventana de contexto de 4096 tokens en el modelo original.

IBM entrenó Granite-3.0-1B-A400M-Instruct mediante ajuste fino supervisado sobre datasets de instrucciones de licencia permisiva y datos sinteticos generados internamente, seguido de alineamiento por refuerzo (RL) y model merging. El modelo original se publico el 21 de octubre de 2024.

La conversion a LiteRT-LM introduce dos cambios tecnicos destacables. En primer lugar, el export disperso `litert_moe` de litert-torch no se uso porque computa sus expertos con GELU-tanh mientras los expertos reales usan SiLU, y porque la GPU de LiteRT-LM 0.18.0 rechaza el op `moe` que genera (`moe only supports activation='gelu'`). En su lugar se emplea la ruta `litert_moe_sequential`, que calcula los 32 expertos de cada capa para cada token con SiLU; el peso de enrutamiento sigue siendo cero para los 24 expertos fuera del top-8 del token, de modo que los resultados son equivalentes en calidad pero el coste computacional sube al de 1,33B parametros por token. En segundo lugar, los expertos de cada capa se fusionan en dos capas fully connected. La conversion se realizo con litert-torch en el commit 0d3869c y se probo con litert-lm 0.18.0.

## Capacidades

- Generacion de texto autoregressiva en modo instruct, con plantilla propia (sin turno de sistema).
- Razonamiento de tipo cadena de pensamiento: el autor documenta respuestas paso a paso en GSM8K, aunque el modelo no respeta la instruccion de terminar con `#### <numero>` en ninguna de las 100 respuestas evaluadas.
- Capacidad multilingue: IBM enumera 12 idiomas, de ingles a chino (lista completa no disponible).
- Generacion de codigo y matematicas: la evaluacion incluida se limita a GSM8K; no hay datos publicados de HumanEval u otros benchmarks de codigo en esta ficha.
- Ejecucion en dispositivo: el formato `.litertlm` permite inferencia local en Android (Galaxy S26, Pixel 8a), macOS con GPU (WebGPU/Metal) y CPU.
- Decodificacion con muestreo configurable: el fichero no fija sampler, por lo que el runtime aplica su sampler por defecto.
- Tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en movil Android: integrado via LiteRT-LM en una app de Android, el modelo responde en aproximadamente 12,3 segundos a un prefill de 1024 tokens seguido de 256 tokens decodificados en una Galaxy S26 (GPU), lo que permite conversaciones de varios turnos con contexto de hasta 2048 tokens sin salida a red.
- Clasificacion y extraccion de datos en el borde: tareas de extraccion estructurada sobre textos cortos (hasta 2048 tokens) ejecutables en CPU de escritorio a 53 tok/s en un Mac Studio M4 Max, adecuadas para pipelines de procesamiento de documentos donde no se puede enviar contenido a la nube.
- Generacion de respuestas de soporte en tiempo real con privacidad: al ejecutarse localmente con licencia Apache 2.0, permite desplegar respuestas automatizadas en entornos regulados sin exponer datos de usuario a terceros.
- Evaluacion de calidad en entornos de investigacion: el modelo sirve como referencia para comparar tecnicas de cuantizacion y conversion a `.litertlm`, ya que el autor publica los scripts de verificacion (`verify_quality.py`) y los resultados por configuracion.
- Razonamiento matematico basico asistido: con el prompt y la plantilla adecuados puede resolver problemas de aritmetica de varios pasos (GSM8K con 35/100 en este fichero), util como asistente de calculo en apps educativas sin conexion.
- Demo y prototipado rapido en escritorio: ejecutable con `litert-lm run` en un Mac Studio M4 Max a 146,5 tok/s en GPU, permite validar prompts y plantillas antes de portar un modelo a produccion en dispositivos mas limitados.
- Generacion multilingue en dispositivos: sus 12 idiomas (segun IBM) permiten respuestas en varios idiomas en aplicaciones de escritorio o movil sin depender de APIs externas.
- Pruebas de inferencia WebGPU: al ejecutarse los nodos de las tres firmas sobre WebGPU (1365/1365 en prefill y 1266/1266 en decode en el Mac M4 Max), puede servir como caso de prueba para validar backends WebGPU en navegador o Escritorio.

## Benchmarks y rendimiento

Solo hay datos de GSM8K (n=100) y de rendimiento (velocidades y tiempos) en la informacion disponible.

| Configuracion | GSM8K (n=100) |
|---|---|
| bf16 de referencia (transformers, MPS) | 34 |
| Este fichero, GPU de Mac (activaciones fp32 declaradas) | 35 / 35 / 35 |
| Mismos pesos, GPU de Mac con activaciones fp16 por defecto del runtime | 28 / 29 / 29 |
| Mismos pesos, CPU de Mac | 39 / 35 |

Nota metodologica del autor: el modelo no genero la linea `#### <numero>` en ninguna de las 100 respuestas (0/100, incluida la referencia bf16), por lo que la puntuacion se obtiene del ultimo numero tras "answer", "total" o "result" con "is", ":" o "=", o del ultimo numero de la respuesta. Los resultados solo son comparables dentro de esta tabla. IBM publica el modelo-index con una entrada denominada granite-3.0-2b-instruct que lista GSM8K 26,31 sin detallar la configuracion.

Rendimiento medido:

| Metrica | Valor |
|---|---|
| Decodificacion en GPU (Mac Studio M4 Max) | 146,2-146,5 tok/s |
| Decodificacion en CPU (Mac Studio M4 Max) | 53,0-53,1 tok/s |
| Prefill 1024 tok + 256 tok decodificados, Mac M4 Max GPU | 2,06 s y 2,07 s (dos pasadas) |
| Prefill 1024 tok + 256 tok decodificados, Mac M4 Max CPU | 6,48 s y 6,49 s (dos pasadas) |
| Prefill 1024 tok + 256 tok decodificados, Galaxy S26 GPU | 12,25 s, 12,35 s y 12,34 s (tres pasadas con reloj rebajado por calor) |
| Prefill 1024 tok + 256 tok decodificados, Galaxy S26 CPU | 14,12 s y 13,57 s (dos pasadas) |

Correccion 8 preguntas en Mac M4 Max: GPU 8/8, CPU 8/8 (un hilo), bf16 8/8; los ocho primeros tokens coinciden con la respuesta greedy del bf16 en 8/8 en GPU y 7/8 en CPU. En Galaxy S26 y Pixel 8a: 8/8 en GPU y 7/8 en CPU con el sampler por defecto de `litert_lm_advanced_main`.

La declaracion de activaciones fp32 en GPU, anadida para evitar errores de validacion WebGPU, hace que la GPU de Mac sea un 5,4 % mas lenta en decodificacion y un 17,7 % mas lenta en prefill respecto a la misma configuracion sin la declaracion.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero int8 ocupa 1,37 GB (1.372.769.280 bytes). La RAM necesaria para inferencia no se cuantifica en la ficha, pero al cargarse los 32 expertos de cada capa, el consumo de activaciones es mayor que el de un modelo denso de 400M.
- GPU recomendadas: Mac Studio M4 Max (GPU Apple, backend Metal/WebGPU); Galaxy S26 (GPU movil); el CPU de Mac Studio M4 Max alcanza 53 tok/s y el de Galaxy S26 completa prefill + 256 tokens en 13,6-14,1 s.
- Aptitud para GPU consumer: no hay datos publicados sobre RTX 4090, A100 u H100 en la informacion disponible; el autor solo valida Apple M4 Max, Galaxy S26 y Pixel 8a.
- Opciones de despliegue: LiteRT-LM 0.18.0 (`litert-lm run`, `litert_lm_advanced_main`); vLLM, llama.cpp, Ollama y TGI no estan confirmados para `.litertlm` en la informacion disponible.
- Latencia y throughput: 146,5 tok/s en GPU de Mac M4 Max y 53 tok/s en CPU; 12,3 s (GPU) y 13,6-14,1 s (CPU) para prefill de 1024 tokens mas 256 tokens decodificados en Galaxy S26.
- Nota de precision: activaciones fp32 en GPU cuestan un 5,4 % en decodificacion y un 17,7 % en prefill en el Mac M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (n=100) | Licencia | Formato |
|---|---|---|---|---|---|
| `litert-community/granite-3.0-1b-a400m-instruct` (esta ficha) | 1,33B totales / 400M activos (1,33B computados por token) | 2048 | 35 (GPU), 39/35 (CPU) | Apache 2.0 | `.litertlm` int8 |
| `ibm-granite/granite-3.0-1b-a400m-instruct` (bf16 de referencia) | 1,33B totales / 400M activos | 4096 | 34 (MPS) | Apache 2.0 | safetensors bf16 (no confirmado en la informacion) |
| Entrada `granite-3.0-2b-instruct` del model-index de IBM | no disponible | no disponible | 26,31 (sin configuracion detallada) | Apache 2.0 | no disponible |

No hay datos suficientes para comparar con otras familias de modelos en la informacion proporcionada. Las cifras de GSM8K de esta tabla provienen de setups distintos y, segun el propio autor, solo son comparables dentro de la tabla de la seccion de accuracy.

## Limitaciones y advertencias

- El contexto se reduce de 4096 a 2048 tokens en esta conversion, por lo que no sirve para tareas que requieran ventanas mayores.
- Coste computacional elevado respecto al modelo original: computa los 32 expertos por capa en cada token, por lo que gasta el equivalente a 1,33B parametros y no a 400M, lo que reduce el ahorro energetico esperado de una arquitectura MoE en el borde.
- Sensibilidad a la precision de activaciones: con activaciones fp16 por defecto del runtime la precision en GSM8K cae de 35 a 28-29; con activaciones fp32 se recupera pero se pierde un 5,4 % en decodificacion y un 17,7 % en prefill en GPU.
- Riesgo de alucinacion: es un modelo de 400M activos; en GSM8K ninguna de las 100 respuestas respeto el formato pedido y el autor documenta un caso de respuesta incorrecta en CPU (la rima sin la palabra "blue").
- El fichero no fija sampler, por lo que la calidad depende del muestreo por defecto del runtime; las pruebas del autor usan a veces `--top-k 1` para reproducir la respuesta greedy.
- Licencia Apache 2.0 sin restricciones de uso comercial, pero el usuario debe cumplir ademas la licencia del modelo base de IBM, que figura como Apache 2.0 en la informacion disponible.
- No hay informacion disponible sobre sesgos, datos de toxicity, limites de idioma por idioma ni evaluaciones de alineamiento de seguridad.
- El fichero se ha probado en un numero limitado de dispositivos (Mac Studio M4 Max, Galaxy S26, Pixel 8a); en Galaxy S26 la GPU se midio con el reloj rebajado por calor.
- No se han publicado resultados de benchmarks de codigo, vision o tool calling en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/granite-3.0-1b-a400m-instruct
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-1b-a400m-instruct
- Repositorio del runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Scripts de verificacion de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
