# FyrbyAdditive/LFM3-1.7B-MTP-head

## Resumen

LFM3-1.7B-MTP-head es una cabeza de prediccion multi-token (MTP) experimental creada por FyrbyAdditive como complemento del modelo base LiquidAI/LFM3-1.7B-GGUF. Su funcion es predecir los tokens que siguen al siguiente, de modo que un runtime que decodifica de forma voraz pueda enviar esas predicciones al modelo en la misma pasada que el token al que siguen y conservarlas solo si coinciden con lo que el modelo habria elegido. El texto resultante es identico token a token al del modelo base; solo cambia el numero de pasadas necesarias.

La cabeza anade 136.366.080 parametros en dos bloques convolucionales del mismo tipo que usa el modelo base, con una proyeccion previa y una normalizacion posterior. Lee el ultimo estado oculto del modelo y el token recien elegido, y su salida pasa por la capa de salida del propio LFM3, que no esta incluida en el repositorio: sin el modelo base no hace nada. Se distribuye bajo la LFM Open License v1.0 y esta entrenada sobre los estados ocultos y elecciones voraces del fichero LFM3-1.7B-QAD-Q4_0.gguf tal como los calcula llama.cpp en CPU.

Su relevancia es acotada pero tecnica: es una especificacion completa y abierta de una cabeza MTP para LFM3, pensada para trabajo en decodificacion especulativa. El propio autor advierte de que es experimental, de que solo funciona en un motor (llm.asm-pi5, para Raspberry Pi 5) y de que todavia no supone una aceleracion neta. Liquid AI publica borradores propios (DSpark, DFlash2) que, segun su model card, consiguen mas tokens aceptados por pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP aditiva sobre LFM3-1.7B: dos bloques convolucionales cortos (shortconv) con proyeccion de entrada y normalizacion de salida |
| Parametros totales | 136.366.080 (cabeza); el modelo base LFM3-1.7B no se incluye en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | Pesos en float32 (head.safetensors); el modelo base de referencia es QAD-Q4_0 en GGUF |
| Idiomas soportados | en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi, tr |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (24 tensores, float32); el base en GGUF |

## Arquitectura y entrenamiento

La cabeza se compone de dos bloques del mismo tipo convolucional que emplea LFM3, precedidos de una proyeccion (`nextn.eh_proj`, de 2048x4096) que concatena la embedding normalizada del token recien elegido y el estado oculto normalizado del modelo, y seguidos de una normalizacion. Cada bloque incluye `shortconv` con proyeccion de entrada (6144x2048, que produce b, c y g), una convolucion de kernel 7 sobre 2048 canales y una proyeccion de salida (2048x2048), mas una FFN con gate, up y down (7680x2048 y 2048x7680). No hay atencion ni cache propia. La salida de la cabeza se proyecta con la capa de salida del modelo base, ausente del repositorio.

El entrenamiento se realizo sobre los estados ocultos y las elecciones voraces que produce llama.cpp en aritmetica de CPU (activaciones redondeadas a 8 bits antes de cada matriz cuantizada) para el fichero LFM3-1.7B-QAD-Q4_0.gguf, revision cd0c74c575b5c416f3011b5b4c298077f26ca8c2. No se publican los scripts de entrenamiento ni de evaluacion; la model card y `config.json` constituyen la especificacion de la cabeza. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. El autor senala que, con otra cuantizacion del modelo base o con el modelo sin cuantizar, los estados difieren y las cifras de acierto no son trasladables sin medirlas.

## Capacidades

- Prediccion multi-token especulativa: propone los tokens posteriores al siguiente para acelerar la decodificacion voraz del modelo base.
- Verificacion exacta: el runtime conserva cada prediccion solo si coincide con el token que el propio modelo elige, de modo que la salida es identica token a token a la decodificacion voraz sin la cabeza.
- Integracion con el modelo base LFM3-1.7B: requiere el estado oculto y la capa de salida del modelo; no es un modelo autonomo.
- Soporte multilingue heredado del modelo base (13 idiomas listados: en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi, tr).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento propios: es exclusivamente una cabeza de prediccion.
- Incluye `tokens.txt` con 79.813 ids de token ordenados por frecuencia de eleccion del modelo base, pensado para motores que calculan menos filas de la capa de salida.

## Casos de uso

- Aceleracion de decodificacion voraz de LFM3-1.7B en Raspberry Pi 5: la cabeza se integra en el motor llm.asm-pi5 (rama lfm3-mtp) para proponer tokens en la misma pasada que el modelo; en la primera medicion sin ajustar dio entre un 16 y un 23 % de mejora en dos prompts y entre un 14 y un 18 % de empeoramiento en dos conversaciones, frente a una linea base que ya aprovecha repeticiones.
- Investigacion en decodificacion especulativa: sirve como referencia abierta y completamente especificada (config.json, formas de tensores y descripcion del calculo) para comparar cabezas MTP frente a borradores separados como DSpark o DFlash2.
- Desarrollo de motores de inferencia alternativos: al no usar atencion ni cache propia y tener solo 136 millones de parametros, es un candidato manejable para implementar en motores de bajo nivel o en entornos con recursos muy limitados.
- Validacion de implementaciones: el motor llm.asm-pi5 coincide bit a bit con una referencia en NumPy sobre 96 estados registrados, lo que permite usar la cabeza como caso de prueba de correctitud numerica en nuevas implementaciones.
- Experimentos de prediccion de tokens frecuentes: el fichero `tokens.txt` permite limitar el calculo de la capa de salida a las filas mas probables, util en entornos con presupuesto de computo reducido.
- Evaluacion comparativa de cuantizaciones: permite estudiar como cambia la tasa de acierto de las predicciones al variar la cuantizacion del modelo base, dado que el entrenamiento se hizo sobre QAD-Q4_0 en llama.cpp.

## Benchmarks y rendimiento

Los datos publicados en la model card son:

| Metrica | Valor |
|---|---|
| Acierto del primer token predicho | 57 % (sobre texto no visto y estados de llama.cpp) |
| Tokens aceptados por pasada | Aproximadamente 2, con 3 predicciones enviadas por pasada |
| Tokens aceptados por pasada (DSpark, referencia del autor) | 5 a 6 en el runtime del fabricante (no medido cara a cara) |
| Mejora en Raspberry Pi 5 (primera medicion, sin ajustar) | +16 a +23 % en dos prompts; -14 a -18 % en dos conversaciones |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que la cabeza no se comparo con los borradores DSpark y DFlash2 de Liquid AI y que fue entrenada sin conocimiento de ellos.

## Requisitos de hardware

- VRAM estimada: la cabeza ocupa 136,4 millones de parametros en float32 (unos 0,55 GB, coherente con el tamano de repo de 0,5 GB); el modelo base LFM3-1.7B debe cargarse aparte con su propia cuantizacion (QAD-Q4_0 en el caso de referencia).
- GPU recomendadas: no disponible; el unico entorno medido es una Raspberry Pi 5 en CPU con el motor llm.asm-pi5.
- Cabe en GPU de consumo: no disponible; no se han publicado mediciones en GPU.
- Opciones de despliegue: llm.asm-pi5 (rama lfm3-mtp, sin fusionar) es el unico motor conocido que la ejecuta. El modelo base dispone de ficheros GGUF para llama.cpp; los borradores de Liquid AI (DSpark, DFlash2) incluyen ficheros para llama.cpp.
- Latencia y throughput: en Raspberry Pi 5, entre un 16 y un 23 % mas rapido en dos prompts y entre un 14 y un 18 % mas lento en dos conversaciones, sin ajustar. No hay cifras de latencia absoluta publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Mecanismo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-1.7B-MTP-head | Cabeza MTP aditiva | 136,4 M | 2 bloques shortconv, sin atencion ni cache | No disponible | LFM Open License v1.0 | Hugging Face (experimental) |
| LFM3-1.7B-DSpark | Borrador separado de Liquid AI | No disponible | Lee estados ocultos de varias capas, propone bloque de tokens | No disponible | No disponible | Hugging Face, con ficheros para llama.cpp |
| LFM3-1.7B-DFlash2 | Borrador separado de Liquid AI | No disponible | Lee estados ocultos de varias capas, propone bloque de tokens | No disponible | No disponible | Hugging Face, con ficheros para llama.cpp |

Segun la model card, DSpark reporta 5 a 6 tokens aceptados por pasada frente a unos 2 de esta cabeza con 3 predicciones; no se midieron cara a cara. La ventaja de la MTP-head es un calculo menor (136 millones de parametros, sin atencion ni cache) y una especificacion escrita completa.

## Limitaciones y advertencias

- Estado experimental: publicada tal cual el 23 de diciembre de 2026, sin scripts de entrenamiento ni de evaluacion publicados.
- Dependencia estricta del modelo base: sin LFM3-1.7B (estado oculto y capa de salida) no funciona; no es un modelo independiente.
- Resultados ligados a una cuantizacion concreta: entrenada y medida sobre LFM3-1.7B-QAD-Q4_0.gguf con llama.cpp en CPU; con otra cuantizacion o con el modelo sin cuantizar las cifras no son trasladables sin medicion.
- Un solo motor: solo se ha ejecutado en llm.asm-pi5 (rama lfm3-mtp, no fusionada), un motor para Raspberry Pi 5 escrito en ensamblador A64.
- No es una aceleracion neta: en la primera medicion sin ajustar empeoro entre un 14 y un 18 % en dos conversaciones frente a una linea base que ya explota repeticiones.
- Menos tokens aceptados por pasada que los borradores del fabricante (aproximadamente 2 frente a 5-6 de DSpark), aunque no se compararon directamente.
- Licencia LFM Open License v1.0: es una licencia "other" con condiciones propias; debe revisarse antes de cualquier uso comercial. El autor la califica como obra derivada de LFM3-1.7B.
- Riesgo de alucinacion: inherente al modelo base; la cabeza no lo mitiga, solo acelera la decodificacion voraz sin alterar el texto.
- Sesgos: no se documentan sesgos especificos de la cabeza; los del modelo base no se detallan en la informacion disponible.
- No se especifican la longitud de contexto ni el rendimiento en GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FyrbyAdditive/LFM3-1.7B-MTP-head
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Borrador DSpark: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Borrador DFlash2: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Motor llm.asm-pi5 (rama lfm3-mtp): https://github.com/FyrbyAdditive/llm.asm-pi5
