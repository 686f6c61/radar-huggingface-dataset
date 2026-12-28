# experimentalmachines/LFM2.5-2.6B-heretic-q8kv-ExecuTorch

## Resumen

LFM2.5-2.6B-heretic-q8kv-ExecuTorch es una distribucion cuantizada y empaquetada para ejecucion en dispositivo (on-device) del modelo LFM2.5-2.6B-heretic, publicada por experimentalmachines. El paquete contiene ficheros `.pte` de ExecuTorch con pesos cuantizados a 4 bits (esquema 8da4w-GPTQ) y una cache KV almacenada en 8 bits en lugar de 32, con el objetivo de reducir el consumo de memoria y acelerar la decodificacion en CPU mediante el backend XNNPACK.

El modelo base es LFM2.5-2.6B, un transformer de 2,6 mil millones de parametros de LiquidAI, en su variante "heretic" de alpharomercoma. Esta publicacion no aporta un modelo nuevo, sino un artefacto de despliegue orientado a Android y a equipos x86 sin GPU, con ventanas de contexto seleccionables de 2k, 4k, 8k, 16k y 32k tokens dentro de ficheros de entre 1,78 y 1,81 GB.

Su relevancia radica en que demuestra que es posible mantener ventanas de contexto largas (hasta 32.768 tokens) en un dispositivo movil con un modelo de 2,6B, gracias a la cache KV de 8 bits, con una degradacion de calidad medida y acotada frente a la cache de 32 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2.5, modelo base de LiquidAI); no se detalla en la informacion disponible si es denso o MoE |
| Parametros totales | 2,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens, segun el fichero `.pte` elegido |
| Tipos de cuantizacion | Pesos a 4 bits (8da4w-GPTQ); cache KV a 8 bits (q8kv); revision original en fp32 para comparacion |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | `.pte` de ExecuTorch (XNNPACK), un fichero por ventana de contexto |
| Libreria | executorch |
| Version minima de ExecuTorch | 1.5.1 (probado tambien en 1.6.0 y 1.7.0 en x86 con otros modelos de la misma familia de artefactos) |
| Tamano del repositorio | 9,0 GB |
| Backend | CPU via XNNPACK |
| Modelo base | alpharomercoma/LFM2.5-2.6B-heretic (revision `b389c6aa79a6`) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del modelo LFM2.5-2.6B-heretic, que a su vez deriva de LFM2.5-2.6B de LiquidAI. La model card no describe la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones ocultas ni si emplea mezcla de expertos), por lo que esos datos deben consultarse en la ficha del modelo original. Lo que si se documenta es el proceso de cuantizacion: los pesos se cuantizan a 4 bits con el esquema 8da4w-GPTQ, identico al de la publicacion previa con cache de 32 bits, y la cache KV se almacena en 8 bits. El ancho de la cache queda fijado dentro de cada fichero `.pte`.

No se proporcionan datos sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se detalla el procedimiento de calibracion de GPTQ ni el metodo concreto de cuantizacion de la cache KV (por ejemplo, escala por cabeza o por bloque). La innovacion tecnica destacable de esta publicacion es precisamente la combinacion de pesos de 4 bits con cache KV de 8 bits en un runtime de ExecuTorch para CPU, lo que permite ventanas de hasta 32k tokens en ficheros de menos de 1,9 GB.

## Capacidades

- Generacion de texto en modo autoregresivo mediante ExecuTorch.
- Ejecucion en dispositivo (on-device) en Android y en CPU x86 con XNNPACK, sin necesidad de GPU.
- Ventanas de contexto configurables por fichero: 2k, 4k, 8k, 16k y 32k tokens.
- Cache KV de 8 bits, que reduce la memoria ocupada durante la generacion y acelera la escritura de tokens cuando la ventana esta casi llena.
- Compatibilidad con las aplicaciones openweights y ExecuServe para Android (en ExecuServe el nombre corto del modelo termina en `-q8kv`).
- Requiere ExecuTorch 1.5.1 o superior, con los custom ops de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio, modo de razonamiento ni multilingueismo en la informacion disponible.

## Casos de uso

- Asistentes locales en Android sin conexion: el modelo puede integrarse en una aplicacion movil mediante ExecuServe u openweights y generar respuestas de forma completamente local, sin enviar datos a la nube, con un fichero de 1,8 GB y ventana de hasta 32k tokens.
- Procesamiento de documentos largos en el dispositivo: con el fichero de 32k tokens es posible resumir o extraer informacion de articulos, contratos o hilos de correo que no caben en ventanas de 2k o 4k, manteniendo el coste de memoria contenido gracias a la cache KV de 8 bits.
- Chat multi-turno en movil: la cache de 8 bits reduce el tiempo de escritura de respuestas entre 1,2 y 3,4 veces frente a la cache de 32 bits cuando la ventana esta casi llena, lo que mejora la fluidez percibida en conversaciones largas.
- Clasificacion y etiquetado de texto en el borde: para tareas de moderacion, enrutado de intenciones o extraccion de campos en un dispositivo sin GPU, el modelo de 2,6B cuantizado a 4 bits ofrece un equilibrio razonable entre calidad y huella de memoria.
- Prototipado de aplicaciones de IA generativa en x86: los ficheros `.pte` pueden ejecutarse en un portatil o servidor x86 con ExecuTorch 1.5.1 o superior para validar prompts y flujos antes de desplegar en Android.
- Evaluacion de cuantizacion en pipelines de investigacion: el artefacto sirve como referencia para medir el impacto de la cache KV de 8 bits frente a 32 bits usando las metricas publicadas (KL y tasa de coincidencia del primer token).
- Generacion de texto en entornos con restricciones de memoria: al ocupar menos de 1,9 GB por fichero, encaja en dispositivos con 4 GB de RAM o menos, donde un modelo de 2,6B en fp16 no cabria con cache de 32 bits.

## Benchmarks y rendimiento

La model card publica mediciones de calidad del fichero de 2k tokens frente al modelo original en fp32, ejecutadas en x86 con ExecuTorch 1.5.1 sobre 141 prompts reservados (primer token) y 1301 tokens a lo largo de las respuestas del original. Un KL mas bajo indica mayor cercania al original.

| Metrica | Cache de 8 bits | Cache de 32 bits |
|---|---|---|
| Prompts reservados: primer token del original conservado | 58,9 % | 63,8 % |
| Prompts reservados: KL medio | 0,207 | 0,202 |
| A lo largo de las respuestas: token del original conservado | 91,7 % | 92,1 % |
| A lo largo de las respuestas: KL medio | 0,071 | 0,069 |

El autor advierte de que se trata de un conjunto pequeno de mediciones de primera eleccion y de distribucion, no de precision en tareas. Las ventanas mas largas comparten los mismos pesos y solo se comprobo que conservaran los 12 de 12 primeros tokens del original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

En cuanto a velocidad, los ficheros no se han cronometrado en telefono. En un estudio previo del autor con otros cuatro modelos, la cache de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena, con mayores ganancias en ventanas largas y menor uso de memoria; la lectura del prompt tardo aproximadamente lo mismo o algo menos.

## Requisitos de hardware

- VRAM estimada: no aplica, el backend es CPU (XNNPACK); el fichero `.pte` ocupa entre 1,78 y 1,81 GB segun la ventana, a lo que se suma la cache KV de 8 bits y el estado del runtime.
- GPU recomendadas: no se requiere GPU; no se documenta soporte de GPU en esta publicacion.
- Cabe en GPU consumer: no aplica; el objetivo es CPU movil y x86.
- Opciones de despliegue: ExecuTorch 1.5.1 o superior con los custom ops de LLM (`llama::custom_quantized_sdpa`) y kernels cuantizados; aplicaciones openweights y ExecuServe para Android.
- Latencia y throughput: no disponibles en telefono; en el estudio previo del autor, la escritura con cache de 8 bits fue entre 1,2 y 3,4 veces mas rapida que con cache de 32 bits con la ventana casi llena.
- Memoria: el autor indica que la cache de 8 bits usa menos memoria que la de 32 bits, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| experimentalmachines/LFM2.5-2.6B-heretic-q8kv-ExecuTorch | 2,6B | 2k a 32k segun fichero | `.pte` (ExecuTorch, XNNPACK) | lfm1.0 | Pesos 4 bits, cache KV 8 bits |
| experimentalmachines/LFM2.5-2.6B-heretic-ExecuTorch | 2,6B | no disponible | `.pte` (ExecuTorch, XNNPACK) | lfm1.0 | Mismos pesos 4 bits, cache KV de 32 bits |
| alpharomercoma/LFM2.5-2.6B-heretic | 2,6B | no disponible | no disponible | lfm1.0 | Modelo base del que derivan ambos artefactos |
| LiquidAI/LFM2.5-2.6B | 2,6B | no disponible | no disponible | lfm1.0 | Modelo original de LiquidAI |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: en el fichero de 2k, el primer token del original se conserva en el 58,9 % de los prompts reservados frente al 63,8 % con cache de 32 bits, y el KL medio sube de 0,202 a 0,207.
- Las mediciones de calidad son limitadas (141 prompts y 1301 tokens) y no miden precision en tareas; no deben extrapolarse a dominios concretos.
- Las ventanas de 4k a 32k no se validaron en calidad, solo en conservacion del primer token del original.
- No hay datos de idiomas soportados; no se puede asumir un buen rendimiento multilingue sin evaluacion previa.
- No se documentan sesgos conocidos, pero al ser un derivado de un modelo base sin ficha de sesgos en esta publicacion, deben evaluarse antes de uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia lfm1.0 es "other" y puede imponer restricciones al uso comercial; debe revisarse el texto en el enlace de licencia antes de desplegar.
- Requiere ExecuTorch 1.5.1 o superior; versiones anteriores no son compatibles.
- El ancho de la cache KV esta fijado dentro de cada fichero `.pte`: no se puede cambiar en tiempo de ejecucion sin usar otro fichero.
- El artefacto esta pensado para CPU; no se documenta soporte de GPU, lo que limita el throughput en comparacion con despliegues acelerados.
- No se han cronometrado los ficheros en telefono; las cifras de velocidad provienen de un estudio con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-heretic-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/alpharomercoma/LFM2.5-2.6B-heretic
- Publicacion previa con cache de 32 bits: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-heretic-ExecuTorch
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Estudio de cache KV: https://experimentalmachines.org/experiments/kv-cache-apps/
- Repositorio openweights: https://github.com/alpharomercoma/openweights
