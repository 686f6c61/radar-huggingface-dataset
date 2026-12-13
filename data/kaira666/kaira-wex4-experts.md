# Kaira666/Kaira-WEX4-Experts

## Resumen

Kaira-WEX4-Experts es un repositorio de contenedores de pesos de expertos (no un modelo entrenado de forma independiente) publicado por el usuario Kaira666. Contiene los pesos de las capas de mezcla de expertos (MoE) de ocho modelos distintos, entre ellos Qwen3.8-Flash-Next 125B-A6B, DeepSeek-V4.1-Flash-1017 REAP-192, DeepSeek-V4-Flash-0731, NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4, Cyber-Tiel-Coder-35B-A3B-MTP, LFM2.5-24B-A2B, Inkling-2-Mini y Mellum2.1-12B-A2.5B-Thinking. El repositorio ocupa 1.505,9 GB.

El problema que aborda es el de almacenamiento y lectura eficiente de modelos MoE de gran tamano: en lugar de mantener los expertos en memoria, un programa puede leerlos desde SSD bajo demanda. Para ello define el formato WEX4, que empaqueta cada experto en un bloque de lectura unica y aplica codecs de compresion sin perdida (WNR3, WNR4 y WBP1) que reducen el tamano entre un 9 % y un 22 % sin alterar ningun valor de los pesos.

Es relevante ahora porque permite almacenar y servir modelos MoE de cuantizacion baja (MXFP4, NVFP4, MXFP8, INT4-g64, GGUF de 2/4/6 bits) con contenedores comprimidos byte-exactos y descompresion acelerada por GPU (hasta 209 GB/s en RTX 5090). Conviene subrayar que el repositorio no cuantiza ni entrena: la perdida de precision ocurrio antes, en los pesos originales publicados por AMD, DeepSeek, NVIDIA, Thinking Machines y los publicadores de los GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Contenedor de pesos MoE (formato WEX4); los modelos subyacentes son transformers MoE de los respectivos autores |
| Parametros totales | No disponible como cifra unica (agrega 8 modelos; p. ej. Qwen3.8-Flash-Next 125B-A6B, DeepSeek-V4.1-Flash-1017 REAP-192, Nemotron-3.5-Super-VL-120B-A12B, Cyber-Tiel-Coder-35B-A3B, LFM2.5-24B-A2B, Mellum2.1-12B-A2.5B) |
| Parametros activos | Variable por modelo (A6B, A12B, A3B, A2B, A2.5B segun el modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4, NVFP4, MXFP8, INT4-g64, INT4 simetrico (1 escala F32 por 64 pesos), GGUF 2-bit (Q2_0/IQ1_M), 4-bit (Q4_K_XL), 6-bit (Q6_K) |
| Idiomas soportados | No disponible |
| Licencia | other / per-file-see-readme (licencia por fichero, ver README) |
| Formato de pesos | WEX4 (contenedores RAW, WNR3, WNR4, WBP1); tambien contenedores GGUF completos empaquetados sin perdida |

## Arquitectura y entrenamiento

Los modelos subyacentes son arquitecturas transformer con mezcla de expertos (MoE): cada capa contiene cientos de bloques de pesos (expertos) de los que solo unos pocos se activan por token. El repositorio no entrena ni ajusta ningun modelo; su aportacion es el formato de contenedor WEX4, pensado para que cada experto se lea del disco en una sola operacion. Los codecs WNR3 (codec 5) y WNR4 (codec 8) aplican compresion sin perdida tipo rANS; WNR4 dispone de variantes por tipo de dato: MX (kind 0, tiles rANS de 32 carriles paralelizados en GPU), GG (kind 2, para slices GGUF) e I4 (kind 3, para INT4-g64). WBP1 usa el codec 6.

No hay datos de entrenamiento propios (numero de tokens, composicion del dataset, RLHF/DPO) porque el repositorio no entrena. La innovacion tecnica destacable es la descompresion paralela en GPU: el kernel de WNR4-MX alcanza hasta 209 GB/s en una RTX 5090 y 188 GB/s en el caso de DeepSeek-V4.1-Flash REAP-192, con verificacion byte-exacta (por ejemplo, 24.576/24.576 registros verificados en el contenedor INT4-g64 de Qwen3.8). Los contenedores GGUF completos (`qwen38_flash_next_gsq_iq1m.wnr4gg.wex`, `lfm25_24b_a2b_q4kxl.wex4`, `mellum21_12b_a25b_q6k.wex4`) permiten reconstruir el fichero GGUF original exacto mediante `gguf2wex4.py unpack`.

## Capacidades

- Almacenamiento y servido de pesos MoE de ocho modelos distintos en un unico formato de contenedor.
- Compresion sin perdida byte-exacta (WNR3, WNR4-MX, WNR4-I4, WNR4-GG, WBP1) con ratios del 79,4 % al 88,5 % respecto al contenedor RAW.
- Descompresion acelerada por GPU (kernel rANS de 32 carriles), pensada para lectura bajo demanda desde SSD.
- Reconstruccion exacta de ficheros GGUF completos empaquetados (2, 4 y 6 bits).
- Preservacion de los pesos originales de cada publicador (AMD, DeepSeek, NVIDIA, Thinking Machines, publicadores GGUF) sin recuantizar.
- Soporte de pesos en MXFP4, NVFP4, MXFP8, INT4-g64 y GGUF mixtos.
- No aporta capacidades de generacion propias: las capacidades linguisticas, de codigo, vision o tool calling dependen del modelo base que se cargue desde estos contenedores.

## Casos de uso

- Servido de modelos MoE grandes en hardware con VRAM limitada: mantener en memoria solo los expertos activos y leer el resto desde SSD con WEX4, reduciendo el requisito de memoria frente a cargar el modelo completo.
- Despliegue de Qwen3.8-Flash-Next 125B-A6B en 4 bits: usar `q38_experts.wnr4.wex` (WNR4-MX, 88,5 % del tamano RAW) para servir el modelo con descompresion en GPU y sin perdida adicional respecto a los pesos MXFP4 de AMD.
- Produccion de baja latencia con INT4-g64: el repack `qwen38_flash_next_int4g64.wnr4i4.wex` (79,4 % del contenedor de 68,0 GB, ahorro de 14,0 GB) esta pensado como repack de produccion con `G=4` y verificacion byte-exacta.
- Distribucion de modelos GGUF: empaquetar los shards GGUF de 2 bits (GSQ-RCO-IQ1_M), 4 bits (Q4_K_XL) o 6 bits (Q6_K) en un unico contenedor WEX4 y reconstruir el GGUF original con `gguf2wex4.py unpack` en el destino.
- Investigacion sobre compresion de pesos: comparar ratios y velocidad de descompresion entre WNR3, WNR4-MX, WNR4-I4 y WNR4-GG sobre los mismos pesos de referencia.
- Pruebas de modelos podados: evaluar DeepSeek-V4.1-Flash-1017 REAP-192 (192 de 384 expertos por capa) almacenado en WNR4-MX (85,1 %, 122,87 GB, ahorro de 21,52 GB frente a safetensors).
- Archivado a largo plazo de checkpoints MoE: conservar los pesos con compresion sin perdida y recuperarlos identicos, incluida la normalizacion de cero canonico (-0 a +0) en los modelos DeepSeek.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de compresion y descompresion:

| Metrica | Valor |
|---|---|
| WNR4-MX, decodificacion en RTX 5090 (Qwen3.8) | hasta 209 GB/s de kernel |
| WNR4-MX, decodificacion en RTX 5090 (DeepSeek-V4.1 REAP-192) | 188 GB/s de kernel |
| Ratio WNR3 (Qwen3.8 MXFP4) | 88,0 % del fichero sin comprimir |
| Ratio WNR4-MX (Qwen3.8 MXFP4) | 88,5 % del fichero sin comprimir |
| Ratio WNR4-I4 (Qwen3.8 INT4-g64) | 79,4 % de 68,0 GB (-14,0 GB, -20,6 %) |
| Ratio WNR3-CZ (DeepSeek-V4.1 REAP-192) | 85,4 % |
| Ratio WNR4-MX (DeepSeek-V4.1 REAP-192) | 85,1 % (122,87 GB, -21,52 GB frente a safetensors) |
| Verificacion byte-exacta WNR4-I4 | 24.576/24.576 registros |

## Requisitos de hardware

- VRAM: depende del modelo base y del esquema de lectura bajo demanda; no disponible una cifra unica. El contenedor INT4-g64 de Qwen3.8 ocupa 68,0 GB en RAW y 54,0 GB comprimido (79,4 %).
- GPU recomendadas: RTX 5090 para la descompresion WNR4-MX a maxima velocidad (209 GB/s); el resto de GPUs no se detalla en la informacion disponible.
- Cabe en GPU de consumo: si, al menos en el caso de los contenedores de modelos de menor tamano (LFM2.5-24B-A2B, Mellum2.1-12B-A2.5B, Cyber-Tiel-Coder-35B-A3B) sujeto a la VRAM disponible; no se especifican requisitos por modelo.
- Opciones de despliegue: libreria `wex4`, script `gguf2wex4.py` para empaquetar/desempaquetar GGUF; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: solo se publica la velocidad de kernel de descompresion (188-209 GB/s en RTX 5090); no hay datos de latencia de inferencia ni de throughput de generacion.

## Comparativa con modelos similares

| Aspecto | Kaira-WEX4-Experts | Safetensors originales (p. ej. AMD MXFP4) | GGUF cuantizado (p. ej. Q4_K_XL) |
|---|---|---|---|
| Naturaleza | Contenedor comprimido sin perdida de pesos MoE | Pesos publicados por el autor del modelo | Cuantizacion con perdida adicional |
| Perdida de precision | Ninguna respecto al origen | La del cuantizador original | Suma la de la cuantizacion GGUF |
| Tamano | 79,4-88,5 % del RAW segun codec | 100 % de referencia | Variable, menor por cuantizacion |
| Reconstruccion exacta | Si (byte-exacta; cero canonico en DeepSeek) | N/A | No (irreversible) |
| Descompresion GPU | Si, hasta 209 GB/s en RTX 5090 | N/A | N/A |
| Licencia | other / per-file-see-readme | La del modelo base | La del publicador GGUF |

No se dispone de comparativas de calidad (benchmarks) frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no genera texto por si mismo; requiere cargar los pesos en un runtime compatible con el modelo base correspondiente.
- La precision ya se perdio antes de llegar a estos ficheros (MXFP4, NVFP4, INT4-g64, GGUF de 2 bits); el repositorio no la recupera.
- DeepSeek-V4.1-Flash-1017 REAP-192 procede de una poda que elimino 192 de 384 expertos por capa; la poda reduce calidad aunque los expertos conservados esten intactos.
- Normalizacion de cero canonico en los modelos DeepSeek: un "-0" se recupera como "+0" (mismo numero, distinto byte).
- Licencia `other` con condiciones por fichero (`per-file-see-readme`): es imprescindible revisar el README antes de cualquier uso comercial, ya que cada modelo base puede tener restricciones propias.
- Repositorio de 1.505,9 GB: requiere almacenamiento considerable y lectura desde SSD para el esquema de expertos bajo demanda.
- Sin datos publicados de benchmarks de calidad, sesgos, alucinacion ni cobertura idiomatica; estas propiedades dependen exclusivamente del modelo base.
- Sin descargas ni validacion de la comunidad (0 descargas, 1 like): la verificacion byte-exacta la aporta el autor, no un tercero independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kaira666/Kaira-WEX4-Experts
- README con licencias por fichero: https://huggingface.co/KairaCode/Kaira-WEX4-Experts/blob/main/README.md#licenses
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion MXFP4 de AMD para Qwen3.8: https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4
- Modelo base DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Poda REAP-192 de DeepSeek-V4.1-Flash-1017: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-MXFP4
