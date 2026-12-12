# Maxkuo/Qwen3-ASR-1.7B-zh-TW-W4

## Resumen

Qwen3-ASR-1.7B-zh-TW-W4 es una version cuantizada a 4 bits del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-1.7B-zh-TW, un ajuste fino de Qwen3-ASR-1.7B orientado a mandarin de Taiwan y a la alternancia de codigo mandarin-ingles. Lo publica el usuario Maxkuo y su proposito es servir el modelo en vLLM con un consumo de memoria notablemente menor: el fichero de pesos pasa de 4,7 GB a 2,6 GB.

La cuantizacion afecta unicamente a las capas lineales del decodificador de texto, que quedan en 4 bits con GPTQ y formato compressed-tensors, mientras que el codificador de audio, los embeddings y la cabeza de salida se mantienen en BF16. Segun el autor, la latencia por enunciado baja aproximadamente un 16 % respecto al modelo base servido en fp8, y la perdida de precision es moderada en la mayoria de conjuntos de prueba.

El modelo conserva la licencia Apache 2.0 del modelo base y esta pensado para despliegues de transcripcion en produccion sobre GPU de gama media, incluidas tarjetas de consumo como la RTX 3060 Ti empleada en las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (codificador de audio + decodificador de texto transformer); decodificador con 28 capas cuantizadas |
| Parametros totales | 2.349.217.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits simetrico (W4A16), una escala por cada 128 canales de entrada, empaquetado en compressed-tensors `pack-quantized`; resto de componentes en BF16 |
| Idiomas soportados | zh (mandarin de Taiwan, chino tradicional), en; alternancia de codigo mandarin-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2.606.663.080 bytes, SHA-256 `50260e502934379a8bd732fa8dc0c45662ec3e1d499eab8f00061ae36b62ec26`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un sistema de reconocimiento automatico del habla con un codificador de audio y un decodificador de texto de tipo transformer. El ajuste fino original de Maxkuo adapta el modelo al mandarin de Taiwan y a la alternancia de codigo entre mandarin e ingles. La version W4 no modifica la arquitectura: cuantiza las proyecciones q/k/v/o y gate/up/down de las 28 capas del decodificador de texto (196 capas lineales en total), dejando el codificador de audio, los embeddings y `lm_head` en BF16, ya que vLLM no cuantiza el codificador de audio de Qwen3-ASR.

El proceso de cuantizacion uso GPTQ simetrico de 4 bits con damping 0,01 y sin reordenamiento de activaciones, calibrado con 256 clips de mandarin de Taiwan procedentes de corpus con licencia de uso comercial; para cada clip el modelo genero primero su propia transcripcion y el prompt junto con esa transcripcion se paso por el decodificador para recoger las entradas de cada capa. Los enteros y escalas se empaquetaron en compressed-tensors W4A16 con llm-compressor 0.10.0.5 y compressed-tensors 0.14.0.1. El autor comprobo que mantener al 8 bits el 10 % de los grupos de capas mas sensibles no aportaba ninguna mejora medible, por lo que todas las capas quedaron en 4 bits. Los ficheros de configuracion, generacion, preprocesado, plantilla de chat y tokenizador son identicos a los del modelo base, salvo la adicion de `quantization_config` en `config.json`.

## Capacidades

- Transcripcion de voz a texto en mandarin de Taiwan con salida en chino tradicional.
- Reconocimiento de alternancia de codigo mandarin-ingles dentro de un mismo enunciado.
- Transcripcion de audio en ingles.
- Manejo de audio de distintas duraciones, desde enunciados cortos de 3 a 10 segundos hasta sesiones de reunion.
- Integracion directa con vLLM sin necesidad de indicar ningun flag de cuantizacion: el motor detecta la configuracion desde `config.json`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo se ha evaluado sobre sesiones de reunion (4 sesiones, CER medio), por lo que puede emplearse para generar actas automaticas de reuniones en entornos taiwaneses con terminologia tecnica y cambios de idioma.
- Subtitulado de contenido audiovisual en chino tradicional: el buen resultado en Common Voice 19 zh-TW (3,35 % de tasa de error) lo hace adecuado para generar subtitulos de material hablado espontaneo.
- Transcripcion de clases y ponencias: el resultado en el conjunto NTUML2021 (5,42 % de error) respalda su uso en la transcripcion de clases universitarias y conferencias largas.
- Monitorizacion de sesiones parlamentarias o administrativas: el conjunto Legislative Yuan IVOD (6,03 % de sustituciones y eliminaciones) indica que puede usarse para generar registros textuales de sesiones oficiales en mandarin formal.
- Atencion al cliente con voz en Taiwan: al soportar alternancia de codigo mandarin-ingles, puede transcribir llamadas donde el cliente mezcla ambos idiomas, paso previo a su analisis o enrutamiento automatico.
- Despliegue en hardware de gama media: con 2,6 GB de pesos y un consumo de VRAM reducido, puede servirse en una unica GPU de 8 GB como la RTX 3060 Ti, lo que facilita prototipos y despliegues de bajo coste con vLLM.

## Benchmarks y rendimiento

Tasas de error en porcentaje sobre los mismos conjuntos, servidor y metodo de puntuacion que la model card del modelo de precision completa. Las dos columnas de la izquierda se sirven con cuantizacion en linea fp8; la ultima columna corresponde a este modelo con sus pesos de 4 bits.

| Conjunto de prueba | Enunciados | Qwen3-ASR-1.7B (fp8) | Qwen3-ASR-1.7B-zh-TW (fp8) | Este modelo (4 bits) |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 3,75 | 3,23 | 3,35 |
| NTUML2021 lectures | 2.000 | 8,87 | 5,53 | 5,42 |
| Legislative Yuan IVOD, sustituciones + eliminaciones | 947 | 5,85 | 5,87 | 6,03 |
| ASCEND test (alternancia de codigo) | 439 | 10,13 | 8,49 | 8,54 |
| GigaSpeechBench mandarin, 12 dominios | 5.222 | 3,93 | 3,94 | 4,07 |
| Reuniones, 4 sesiones, CER medio | no disponible | 23,63 | 23,45 | 23,75 |
| Frases en ingles, media de 3 conjuntos | 2.513 | 16,16 | 14,59 | 15,27 |

Frente al Qwen3-ASR-1.7B base, la cuantizacion a 4 bits conserva la mayor parte de la mejora del ajuste fino: la media sobre mandarin de Taiwan, alternancia de codigo y reuniones queda 1,30 puntos por debajo (IC del 95 % de 1,10 a 1,52) y el ingles 0,88 puntos por debajo; GigaSpeechBench e IVOD quedan dentro de 0,2 puntos.

En velocidad, medido en una RTX 3060 Ti (8 GB) con vLLM y una peticion a la vez (100 enunciados ASCEND de 3 a 10 segundos, dos rondas intercaladas): mediana de 0,101 s por enunciado, frente a 0,121-0,123 s del modelo base en fp8. La fraccion de memoria de GPU preasignada por vLLM fue la misma en ambos casos, de modo que la memoria de pesos ahorrada se destina a la cache KV.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 2,6 GB; con la cache KV y el resto de componentes en BF16 el modelo cabe holgadamente en 8 GB.
- GPU recomendadas: el autor probo el kernel de 4 bits en una GPU Ampere (RTX 3060 Ti); otras generaciones no fueron probadas. Para produccion con concurrencia alta se recomienda una GPU con mas memoria (A100, H100 o similares), aunque no se han publicado mediciones en esas tarjetas.
- Cabe en GPU de consumo: si, al menos en la RTX 3060 Ti de 8 GB empleada en las pruebas.
- Opciones de despliegue: vLLM con soporte de Qwen3-ASR, sin flag de cuantizacion adicional (`vllm serve Maxkuo/Qwen3-ASR-1.7B-zh-TW-W4`). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 0,101 s por enunciado de 3 a 10 segundos en RTX 3060 Ti con una peticion a la vez. El rendimiento con muchas peticiones concurrentes no fue medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW-W4 (este modelo) | 2.349.217.408 | no disponible | 3,35 % en Common Voice 19 zh-TW; 0,101 s por enunciado en RTX 3060 Ti | Apache 2.0 | Hugging Face, pesos safetensors de 2,6 GB |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW (fp8) | no disponible | no disponible | 3,23 % en Common Voice 19 zh-TW; 0,121-0,123 s por enunciado en RTX 3060 Ti | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B (fp8) | no disponible | no disponible | 3,75 % en Common Voice 19 zh-TW; 8,87 % en NTUML2021 | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida de precision medible: 1,30 puntos de media en mandarin de Taiwan, alternancia de codigo y reuniones, y 0,88 puntos en ingles respecto al modelo ajustado en fp8.
- El rendimiento en reuniones es bajo en terminos absolutos (CER medio de 23,75 %), por lo que no es adecuado para transcripcion de reuniones sin revision humana.
- El kernel de 4 bits solo se probo en una GPU Ampere (RTX 3060 Ti); el comportamiento en otras generaciones de GPU no esta verificado.
- No se midio el throughput con muchas peticiones concurrentes, por lo que el rendimiento en produccion con alta carga es desconocido.
- El modelo esta especializado en mandarin de Taiwan y alternancia de codigo mandarin-ingles; no se documenta soporte para otras variedades de chino ni para otros idiomas.
- Los datos de entrenamiento del modelo base incluyen corpus con licencia CC BY-SA 4.0, lo que puede imponer obligaciones adicionales segun el uso; conviene revisar la model card del modelo base.
- No se documentan sesgos especificos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los datos de entrenamiento subyacentes deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-W4
- Modelo base (precision completa): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
