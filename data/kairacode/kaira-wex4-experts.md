# KairaCode/Kaira-WEX4-Experts

## Resumen

Kaira-WEX4-Experts no es un modelo de IA en el sentido habitual, sino un repositorio de contenedores de pesos para ocho modelos de mezcla de expertos (MoE) de terceros. Lo publica el usuario KairaCode bajo el identificador `KairaCode/Kaira-WEX4-Experts` y su proposito es empaquetar los pesos de los expertos de cada modelo en un formato propio denominado WEX4, con codecs opcionales de compresion sin perdida (WNR3, WNR4 y WBP1) que reducen el tamano en disco entre un 9 y un 22 por ciento respecto al contenedor sin comprimir. El repositorio ocupa 1.505,9 GB y esta pensado para servir los expertos desde SSD en lugar de mantenerlos en memoria, un patron habitual en la inferencia de modelos MoE de gran tamano.

Los modelos empaquetados son Qwen3.8-Flash-Next 125B-A6B (MXFP4 de AMD, INT4-g64 y una variante GGUF de 2 bits), DeepSeek-V4.1-Flash-1017 REAP-192 y DeepSeek-V4-Flash-0731, NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4, Cyber-Tiel-Coder-35B-A3B-MTP, LFM2.5-24B-A2B, Inkling-2-Mini y Mellum2.1-12B-A2.5B-Thinking. La relevancia actual del proyecto es logistica: facilita el almacenamiento y la carga por demanda de pesos MoE ya cuantizados por sus autores originales, sin volver a cuantizarlos.

Conviene subrayar que la compresion de WEX4 es sin perdida: descomprimir devuelve exactamente los mismos bytes (o los mismos numeros, con la salvedad del cero canonico `-0` a `+0` en los modelos DeepSeek). La perdida de precision ocurrio antes, cuando AMD, DeepSeek, NVIDIA, Thinking Machines o los publicadores de los GGUF cuantizaron los pesos a 4, 2 o 6 bits. El repositorio no incluye pesos en precision original ni un modelo entrenado por KairaCode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Contenedor de pesos MoE (WEX4) para modelos transformer MoE de terceros; no es una arquitectura de modelo propia |
| Parametros totales | No disponible como cifra unica; los modelos empaquetados van de 12B a 125B (p. ej. Qwen3.8-Flash-Next 125B-A6B) |
| Parametros activos | No disponible como cifra unica; los modelos empaquetados incluyen variantes A2B, A2.5B, A3B, A6B y A12B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4, NVFP4, MXFP8, INT4-g64 (int4 simetrico con 1 escala F32 cada 64 pesos), GGUF Q2_0/IQ4_NL, Q4_K_XL, Q6_K; la compresion WEX4 en si es sin perdida |
| Idiomas soportados | No disponible |
| Licencia | `other` / `per-file-see-readme` (licencia por fichero, definida en el README del repositorio) |
| Formato de pesos | Contenedores WEX4 con codecs RAW, WNR3 (codec 5), WNR4 (codec 8: MX, NV, I4, GG) y WBP1 (codec 6); contenedores GGUF completos empaquetados de forma sin perdida |

## Arquitectura y entrenamiento

WEX4 es un formato de fichero, no un modelo entrenado. Su unidad de organizacion es el experto: cada bloque de pesos de un modelo MoE se almacena en su propio slot para que pueda leerse del disco en una sola operacion, lo que encaja con el patron de inferencia en el que solo unos pocos expertos se activan por token y el resto se recupera de SSD. Los codecs WNR3 y WNR4 aplican compresion entropica sin perdida; WNR4-MX usa mosaicos rANS de 32 carriles paralelizados en GPU (hasta 209 GB/s de decodificacion de kernel en una RTX 5090 y 188 GB/s en el caso de DeepSeek-V4.1 REAP-192), mientras que WNR4-I4 esta orientado a baja latencia en produccion con `G=4`. WNR4-GG empaqueta contenedores GGUF completos (por ejemplo `qwen38_flash_next_gsq_iq1m.wnr4gg.wex`, `lfm25_24b_a2b_q4kxl.wex4` y `mellum21_12b_a25b_q6k.wex4`) de modo que la herramienta `gguf2wex4.py unpack` reconstruye el GGUF original exacto.

No hay datos de entrenamiento, tokens procesados, composicion del dataset ni fases de RLHF o DPO atribuibles a este repositorio, porque KairaCode no entrena ningun modelo. La innovacion tecnica se limita al layout de fichero y a los codecs: compresion sin perdida verificada byte a byte (24.576/24.576 registros en el caso INT4-g64 de Qwen3.8-Flash-Next), cero canonico para los pesos DeepSeek y contenedores que preservan los bytes originales de AMD, NVIDIA, DeepSeek, Thinking Machines y los publicadores de GGUF. El repositorio tambien incluye una build previa de referencia de DeepSeek-V4.1-Flash-1017 REAP-192 en WNR3.

## Capacidades

- Almacenamiento y servido de pesos MoE de ocho modelos distintos en un unico layout de fichero.
- Compresion sin perdida con cuatro codecs (WNR3, WNR4-MX, WNR4-I4, WNR4-GG) y contenedores RAW sin comprimir.
- Decodificacion acelerada en GPU de los mosaicos rANS de WNR4 (hasta 209 GB/s en RTX 5090).
- Reconstruccion exacta de contenedores GGUF completos mediante `gguf2wex4.py unpack`.
- Preservacion byte a byte de los pesos cuantizados por terceros (MXFP4, NVFP4, MXFP8, INT4-g64, GGUF de 2, 4 y 6 bits).
- No incluye generacion de texto, razonamiento, codigo, vision ni tool calling por si mismo: esas capacidades pertenecen a los modelos subyacentes empaquetados.
- No dispone de modo thinking, vision ni audio propios; cualquier capacidad de ese tipo depende del modelo cuyos pesos contiene.

## Casos de uso

- Despliegue de modelos MoE grandes en maquinas con RAM limitada: los expertos se sirven desde SSD en una sola lectura por slot, lo que permite ejecutar modelos de 125B con parametros activos de 6B sin cargar todos los pesos en memoria.
- Reduccion del espacio en disco de un catalogo de modelos: los codecs WNR3 y WNR4 recortan entre un 9 y un 22 por ciento el tamano de los contenedores, util en granjas de inferencia con muchos modelos en almacenamiento caliente.
- Distribucion de pesos cuantizados ya publicados: al preservar los bytes originales de AMD, NVIDIA o DeepSeek, el repositorio sirve como espejo fiable para equipos que no quieren volver a cuantizar.
- Reproduccion exacta de un GGUF: empaquetar y descomprimir con `gguf2wex4.py` devuelve el fichero GGUF original, util para auditar pipelines de cuantizacion o para archivar versiones.
- Servido de baja latencia en produccion con WNR4-I4 (`G=4`): pensado para repacks de INT4-g64 donde prima el tiempo de decodificacion sobre la maxima ratio de compresion.
- Evaluacion comparativa de variantes cuantizadas de un mismo modelo: al convivir MXFP4, INT4-g64 y GGUF de 2 bits del mismo Qwen3.8-Flash-Next, se pueden medir diferencias de calidad y rendimiento entre cuantizaciones.
- Archivado a largo plazo de pesos MoE: la compresion sin perdida permite almacenar los pesos originales ocupando menos, con verificacion byte a byte en la descompresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README unicamente aporta cifras de compresion y de velocidad de decodificacion del codec, no de calidad del modelo:

| Metrica | Valor |
|---|---|
| WNR3 sobre Qwen3.8 MXFP4 | 88,0 % del fichero sin comprimir |
| WNR4-MX sobre Qwen3.8 MXFP4 | 88,5 % del fichero sin comprimir |
| WNR4-I4 sobre Qwen3.8 INT4-g64 | 79,4 % (68,0 GB RAW a 54,0 GB, -14,0 GB / -20,6 %) |
| WNR4-MX sobre DeepSeek-V4.1 REAP-192 | 85,1 % (122,87 GB, -21,52 GB frente a safetensors) |
| WNR3 sobre DeepSeek-V4.1 REAP-192 | 85,4 % |
| Decodificacion de kernel WNR4-MX | Hasta 209 GB/s en RTX 5090; 188 GB/s en DeepSeek-V4.1 REAP-192 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra unica; depende del modelo empaquetado y de cuantos expertos se mantengan en memoria frente a SSD. Los modelos van de 12B a 125B totales con 2B a 12B activos.
- GPU recomendadas: RTX 5090 para la decodificacion acelerada de WNR4 (209 GB/s medidos); A100 y H100 para servido de los modelos subyacentes de mayor tamano.
- Cabe en GPU de consumo: si, para los modelos pequenos del catalogo (LFM2.5-24B-A2B, Mellum2.1-12B-A2.5B-Thinking, Cyber-Tiel-Coder-35B-A3B-MTP) segun cuantizacion y expertos en memoria; no para los de 120B-125B en una sola GPU de consumo.
- Opciones de despliegue: el formato WEX4 requiere su propia libreria (`library_name: wex4`) y la herramienta `gguf2wex4.py`; los GGUF empaquetados pueden descomprimirse y servirse con llama.cpp u Ollama.
- Almacenamiento: el repositorio completo ocupa 1.505,9 GB, por lo que se recomienda almacenamiento NVMe para el servido de expertos desde disco.
- Latencia y throughput: solo se publican cifras del codec (209 GB/s y 188 GB/s de decodificacion de kernel); no hay datos de latencia de inferencia de los modelos.

## Comparativa con modelos similares

No disponible. No hay en la informacion proporcionada modelos comparables de la misma categoria (contenedores comprimidos sin perdida de pesos MoE) ni datos de rendimiento de los modelos subyacentes que permitan una comparacion justa.

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado: no genera texto por si mismo y no debe evaluarse como un LLM.
- La cuantizacion a 4, 2 o 6 bits ocurrio antes de llegar a estos ficheros y su perdida de precision es irreversible; el repositorio solo comprime sin perdida.
- El modelo DeepSeek-V4.1-Flash-1017 REAP-192 ha perdido 192 de 384 expertos por poda de un tercero, lo que degrada la calidad respecto al original.
- El cero canonico convierte `-0` en `+0` en los pesos DeepSeek: mismo numero, pero no byte exacto.
- La licencia es `other` / `per-file-see-readme`: cada fichero puede tener condiciones distintas y el uso comercial exige revisar el README y las licencias de los modelos originales.
- El repositorio pesa 1.505,9 GB y no cabe en almacenamiento convencional de portatil; el servido desde SSD introduce latencia dependiente del disco.
- El formato WEX4 es propio y poco extendido (0 descargas, 1 like en el momento de la consulta), con soporte limitado fuera de su propia libreria.
- No se declaran idiomas soportados ni sesgos conocidos; cualquier evaluacion de sesgo o alucinacion debe hacerse sobre el modelo subyacente, no sobre el contenedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KairaCode/Kaira-WEX4-Experts
- Licencias del repositorio: https://huggingface.co/KairaCode/Kaira-WEX4-Experts/blob/main/README.md#licenses
- Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Qwen3.8-Flash-Next Quark MXFP4 de AMD: https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash-1017 REAP-192 MXFP4: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-MXFP4
