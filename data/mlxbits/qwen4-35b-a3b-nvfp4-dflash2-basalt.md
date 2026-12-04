# MLXBits/Qwen4-35B-A3B-NVFP4-DFlash2-basalt

## Resumen

Qwen4-35B-A3B-NVFP4-DFlash2-basalt es un empaquetado en un unico fichero del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, distribuido en formato propietario de la libreria basalt. Lo publica el usuario MLXBits como build comunitario, tomando los expertos enrutados del checkpoint NVFP4 calibrado de RadixArk (RadixArk/Qwen4-35B-A3B-NVFP4) sin recuantizar desde BF16, e incorporando el drafter de bloques DFlash 2 del mismo autor, ademas de una torre de vision que habilita el pipeline image-text-to-text.

El modelo resuelve el problema de desplegar un MoE grande de Qwen4 en hardware de consumo con una perdida de calidad minima: los expertos se almacenan en NVFP4 con los codigos y escalas calibrados de RadixArk, mientras que las matrices de atencion, GDN y expertos compartidos se guardan en Q6_K o Q8_0. Frente al empaquetado principal de basalt (jesdga/Qwen4-35B-A3B-Basalt), este build reduce la divergencia KL respecto a BF16 de 0,0230 a 0,0196 y mejora el top-1 del 95,19 % al 95,69 %, con un ratio de perplejidad de 1,0009.

Es relevante ahora porque demuestra que la calibracion especifica por experto (frente al redondeo generico de Model Optimizer) produce mejoras medibles en un MoE de este tamano, y porque incluye decodificacion especulativa con DFlash 2 y un drafter MTP alternativo, alcanzando velocidades de decodificacion de en torno a 580 tok/s ponderados en una RTX 5090. Requiere basalt 0.7.0 o posterior (o `main` desde el commit `fb5945a3`, compilado con `qwen4exp`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, capas GDN (gated delta net) e hiperconexiones; torre de vision incluida |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token; top-8 de 256 expertos enrutados en 40 capas |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); por defecto 8.192 |
| Tipos de cuantizacion | Expertos en NVFP4; atencion/GDN/experto compartido en Q6_K o Q8_0; router, GDN alpha/beta e indexer en BF16; hiperconexiones int8; n-gram table, embedding y head en Q8_0; drafter MTP en Q8_0/BF16 con expertos Q2_0; drafter DFlash 2 en BF16; torre de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero unico, 46,2 GB / 43,0 GiB); SHA-256 `a8c0c5152164e85b984f69cf30a79727e06ccb36b8a3a35f6ccd57a5328ca85e` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer MoE con 40 capas, 256 expertos enrutados por capa y top-8 activos, complementado con capas GDN (gated delta net) e hiperconexiones. La torre de vision se conserva byte a byte del empaquetado principal de basalt, igual que el tokenizador (vocabulario tiktoken de Qwen4, protocolo de chat `qwen4`) y los drafters. El empaquetado incorpora dos mecanismos de decodificacion especulativa: DFlash 2 (drafter de bloques, por defecto en una sola tarjeta) y un drafter MTP alternativo seleccionable con `--drafter mtp`.

No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada. Lo que si documenta la model card es el proceso de construccion del empaquetado: se parte del checkpoint NVFP4 calibrado de RadixArk (revision `7d83fac3c8f038eebf69d6373e332853fb5001a7`) y del drafter DFlash 2 (revision `cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7`), y se convierten con `tools/convert/convert.py` de basalt (unos 100 segundos con 8 workers, generando 17 secciones). El convertidor copia los codigos y escalas NVFP4 de los expertos tal como estan almacenados, sin redondear desde BF16. La innovacion tecnica destacable es precisamente esa: usar escalas de experto calibradas en lugar del redondeo generico de Model Optimizer, lo que produce la mejora de KLD y top-1 documentada en la model card.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision BF16.
- Generacion de codigo y edicion de ficheros, con categorias de benchmark especificas (`code`, `file_edit`) que alcanzan 638 y 632 tok/s respectivamente.
- Razonamiento matematico (`math`: 757 tok/s) y razonamiento general (`reasoning`: 437 tok/s).
- Salida estructurada en JSON (`json`: 793 tok/s, la categoria mas rapida).
- Resumen de documentos largos (`summarization`: 570 tok/s) y generacion de prosa (`prose`: 409 tok/s).
- Decodificacion especulativa con DFlash 2 o MTP, y posibilidad de desactivarla con `--spec 0`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de JSON estructurado en produccion: es la categoria mas rapida del benchmark (793 tok/s en una sola peticion), lo que lo hace adecuado para APIs que devuelven objetos JSON validados en pipelines de extraccion de datos o enrutamiento.
- Edicion de ficheros asistida: la categoria `file_edit` rinde a 632 tok/s, por lo que encaja en herramientas de refactorizacion o parcheo automatico de codigo donde la latencia por operacion es critica.
- Resumen de documentos largos: con 1.048.576 tokens de contexto maximo y velocidad de lectura de prompt de hasta 18.528 tok/s en prompts de 47.058 tokens, puede procesar actas, informes o expedientes completos en una sola pasada.
- Atencion al cliente con contexto extendido: la ventana de hasta 1M tokens permite mantener historiales de conversacion muy largos; con 8 peticiones concurrentes el sistema sostiene 862 tok/s totales y 119 tok/s por peticion con TTFT p50 de 85 ms.
- Razonamiento matematico y analisis cuantitativo: la categoria `math` a 757 tok/s lo hace viable para tutoria o verificacion de calculos en flujos interactivos.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer informacion de capturas, formularios escaneados o diagramas combinando la torre de vision con la generacion de texto.
- Despliegue en estacion de trabajo con GPU de consumo: con 46,2 GB en disco y cuantizacion NVFP4, esta pensado para servir en una unica RTX 5090, lo que habilita prototipado local de asistentes sobre documentos sensibles sin salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. Si se documentan metricas de fidelidad frente a BF16 y de velocidad.

Calidad frente a BF16 (referencia: modelo BF16 en transformers, 28 conversaciones escritas, 12.383 filas de asistente, decodificacion con `--kv fp16`):

| Empaquetado | Expertos de | KLD media | KLD mediana | KLD p99 | Top-1 | Ratio PPL |
|---|---|---:|---:|---:|---:|---:|
| Mainline (jesdga/Qwen4-35B-A3B-Basalt) | BF16 de Qwen redondeado a NVFP4 | 0,0230 ± 0,0028 | 0,0033 | 0,260 | 95,19 ± 0,29 % | 1,0015 |
| Este empaquetado | NVFP4 calibrado de RadixArk | 0,0196 ± 0,0022 | 0,0027 | 0,223 | 95,69 ± 0,28 % | 1,0009 |

Velocidad en RTX 5090 (limite 500 W, CUDA 13.5, `--kv int8 --max-context 262144`, DFlash 2, temperatura 0,7, top-p 0,95, top-k 20, 20 pasadas por categoria tras 3 de calentamiento, cache de prefijo fria):

| Categoria | tok/s | Categoria | tok/s |
|---|---:|---|---:|
| json | 793 | summarization | 570 |
| math | 757 | chat | 494 |
| code | 638 | reasoning | 437 |
| file_edit | 632 | prose | 409 |

Mezcla ponderada: aproximadamente 580 tok/s con 69 ms de mediana hasta el primer token.

Peticiones concurrentes (48 peticiones en cada nivel):

| Simultaneas | tok/s totales | Por peticion (mediana) | TTFT p50 |
|---:|---:|---:|---:|
| 1 | 500 | 600 | 78 ms |
| 2 | 548 | 304 | 82 ms |
| 4 | 660 | 182 | 96 ms |
| 8 | 862 | 119 | 85 ms |

Lectura de prompt (cache fria, mediana):

| Tokens de prompt | tok/s |
|---:|---:|
| 1.526 | 10.373 |
| 5.930 | 14.777 |
| 11.798 | 17.044 |
| 23.581 | 18.006 |
| 47.058 | 18.528 |

## Requisitos de hardware

- Tamano del fichero de pesos: 46,2 GB (43,0 GiB), que debe residir en disco o en memoria segun el backend; la VRAM necesaria depende de la gestion de cache KV y del contexto configurado.
- GPU de referencia del benchmark: una unica RTX 5090 con limite de 500 W y CUDA 13.5, con DFlash 2 activo por defecto en configuracion de una sola tarjeta.
- Cabe en GPU de consumo: si, la RTX 5090 es la tarjeta validada en la model card. No se documentan resultados en otras GPU de consumo.
- GPU de datacenter (A100, H100): no disponible en la informacion proporcionada.
- Despliegue: exclusivamente mediante `basalt serve` (libreria basalt 0.7.0 o superior, o `main` desde `fb5945a3` compilado con `-DBASALT_MODELS=qwen4exp`, CUDA 13.5, Linux). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Contexto por defecto de 8.192 tokens; ampliable hasta 1.048.576 con `--max-context`. La cache KV se configura con `--kv int8` o `--kv fp16`.
- Latencia y throughput: 69 ms de mediana hasta el primer token en mezcla ponderada; 580 tok/s ponderados en una peticion; 862 tok/s totales con 8 peticiones concurrentes; lectura de prompt de hasta 18.528 tok/s.
- Perfil de experto `qwen4exp-40x256` incluido en el motor, por lo que no hace falta pasar `--expert-profile`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este empaquetado (MLXBits/Qwen4-35B-A3B-NVFP4-DFlash2-basalt) | 35B totales, 3B activos | Hasta 1.048.576 | 0,0196 / 95,69 % | Apache 2.0 | Hugging Face, formato basalt |
| Mainline basalt (jesdga/Qwen4-35B-A3B-Basalt) | 35B totales, 3B activos | No disponible | 0,0230 / 95,19 % | Apache 2.0 | Hugging Face, formato basalt |
| RadixArk/Qwen4-35B-A3B-NVFP4 (checkpoint fuente) | 35B totales, 3B activos | No disponible | No disponible | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los empaquetados de la misma familia Qwen4-35B-A3B documentados en la model card. No se dispone de datos de otros modelos de tamano o categoria similares en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad de este fichero no se ha medido de forma independiente: la model card indica que no ha sido puntuado por si mismo y que la fila de RadixArk se aplica por construirse con el mismo convertidor desde el mismo checkpoint. La referencia BF16 requiere el checkpoint de 114 GB en vLLM o transformers.
- La diferencia de calidad frente al empaquetado principal es pequena: los intervalos de error de KLD se solapan y el top-1 difiere medio punto. Si se busca el build que prueba el mantenedor de basalt, la model card recomienda el empaquetado principal.
- Dependencia estricta de basalt 0.7.0 o posterior; hasta su publicacion, hay que compilar `main` desde el commit `fb5945a3` con `qwen4exp`. No hay soporte documentado para otros motores de inferencia.
- El formato `.basalt` es propietario y de fichero unico, lo que limita la portabilidad frente a safetensors o GGUF.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El rendimiento medido corresponde a una unica configuracion de hardware (RTX 5090, 500 W, CUDA 13.5); no se documenta su comportamiento en otras GPU.
- El contexto por defecto es de 8.192 tokens; usar la ventana maxima de 1.048.576 requiere configuracion explicita y consume recursos adicionales de cache KV.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que es un build comunitario sin validacion de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MLXBits/Qwen4-35B-A3B-NVFP4-DFlash2-basalt
- Checkpoint fuente (RadixArk NVFP4): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Empaquetado principal de basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio de basalt: https://github.com/jesdga95/basalt
- Documentacion de precision de Qwen4-35B-A3B en basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
- BetterBench: https://github.com/GGZ14/BetterBench
