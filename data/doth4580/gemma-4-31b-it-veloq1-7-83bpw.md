# doth4580/Gemma-4-31B-it-VeloQ1-7.83bpw

## Resumen

Gemma-4-31B-it-VeloQ1-7.83bpw es un paquete de cuantizacion de alta fidelidad del modelo multimodal `google/gemma-4-31b-it`, un VLM denso de 31.000 millones de parametros y 60 capas publicado por Google. Lo desarrolla el usuario independiente doth4580 y aplica la receta propietaria VeloQ1 (`7,83 bpw`), que cuantiza unicamente las 180 matrices densas de las capas MLP con CHALICE-NVFP4 y mantiene intactos en BF16 la atencion, el encoder de vision ViT, los embeddings, las normas y el `lm_head`.

El objetivo de la ficha es ofrecer una alternativa de memoria reducida sin degradacion apreciable de calidad, orientada a servidores con GPU Blackwell (DGX Spark GB10, RTX PRO 6000 Blackwell) mediante el runtime VeloEngine `v0.9.0+`. Con la compresion `bf12` sin perdida que aplica VeloEngine en tiempo de servicio, los pesos ocupan 27,34 GiB en una sola GPU (8,50 GiB por rango en TP=4) y admiten una ventana de contexto de 256K tokens.

Es relevante ahora porque demuestra que un VLM de 31B denso puede servirse con cuantizacion selectiva por capas y decodificacion especulativa (drafters DFlash) en hardware Blackwell de un solo nodo, alcanzando 24,1 tok/s en TP=1 y 73,7 tok/s en TP=4 con temperatura 0,8. El repo ocupa 32,7 GB en 16 shards safetensors y se distribuye bajo licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM) con vision ViT y 60 capas |
| Parametros totales | 31B (modelo denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (`--max-seq-len 262144`) |
| Tipos de cuantizacion | VeloQ1 `7,83 bpw`: CHALICE-NVFP4 (MLP) + BF16 (atencion, ViT, embeddings, `lm_head`); `bf12` sin perdida en servicio |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors ModelOpt-compatible (tripletas NVFP4 `weight`, `weight_scale`, `weight_scale_2`), 16 shards |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31b-it` es un transformer denso de 60 capas con codificador de vision ViT y entrenamiento multimodal; la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El paquete VeloQ1 no modifica la arquitectura: reduce el peso de los 180 matrices MLP a 4 bits NVFP4 con calibracion Hessiana CHALICE en dos barridos (`--calib-seqs 128`, 131.072 tokens por capa, 0/180 fallbacks QDA), obteniendo un H-SNR de 25,9–32,0 dB y `max_rel_l2` de 0,0250–0,0509. Las 60 capas de atencion, el ViT de vision, los embeddings, las normas y la cabeza de salida permanecen en BF16 exacto, lo que limita la perdida acumulada al tramo MLP.

En tiempo de servicio, VeloEngine empaqueta los 231 tensores BF16 de 19,77 GB a 14,87 GB (-24,8%, 0 ULP) en una arena de memoria virtual CUDA con paginas de 2 MiB de 27,34 GiB y un arranque por cache O_DIRECT de 3,43 s en caliente. El modelo esta pensado para combinarse con un drafter especulativo DFlash (`z-lab/gemma-4-31B-it-DFlash` o `RedHatAI/gemma-4-31B-it-speculator.dflash2`), lo que reporta 3,38x de aceleracion en TP=1 y una escalabilidad TP4 de 3,05x.

## Capacidades

- Generacion de texto y razonamiento conversacional multimodal (`image-text-to-text`, con vision).
- Procesamiento de imagenes junto a texto: el encoder ViT y el template de chat se mantienen en BF16 sin cuantizar.
- Ventana de contexto de 256K tokens para conversaciones largas y documentos extensos.
- Generacion de codigo en calidad alta (mencionada de forma explicita en las mediciones del autor, con el modelo de 60 capas de base).
- Modo de decodificacion especulativa via drafter DFlash para aumentar throughput.
- KV cache `bf12` y prefix cache opcionales en VeloEngine, con pools lazy.
- Multi-idioma heredado del base Gemma-4, aunque la ficha no enumera idiomas concretos.

## Casos de uso

- Servicio de chat multimodal en una sola GPU Blackwell GB10 (TP=1): el pack cabe en 27,34 GiB y sirve conversaciones con imagenes a 19,5–24,1 tok/s segun el modo de muestreo, suficientemente rapido para uso interactivo con un unico proceso.
- Despliegue en 4 nodos TP=4 para inferencia de produccion: los 8,50 GiB por rango permiten repartir el modelo entre 4 DGX Spark y alcanzar 73,7 tok/s en muestreo T=0,8, adecuado para endpoints concurrentes con `--max-batch 32`.
- Generacion asistida de codigo con DFlash: la decodificacion especulativa acelera 3,38x en TP=1 y se ejemplifica con tareas de generacion de codigo en modo greedy y con temperatura 0,8.
- Analisis de documentos largos con imagenes: los 262.144 tokens de contexto combinados con la vision ViT en BF16 permiten procesar informes extensos o capturas de pantalla con preguntas multi-turno.
- Pipeline de evaluacion de calidad de imagen-texto: el paquete VeloQ1 sirve como sustituto casi exacto del base para comparar respuestas sobre imagenes sin costo de GPU H100 ni A100, con un diferencial de cuantizacion de 7,83 bpw.
- Prototipado de agentes conversacionales: la cache de prefijos y la ventana larga reducen el costo de reenvio de contexto en sesiones multirrueda con el mismo prompt de sistema.
- Plataforma de demostracion multilingue sobre infraestructura de borde: un solo nodo GB10 soporta el modelo y el drafter, con `--max-batch 32` y 65.536 tokens maximos de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones propias de throughput con VeloEngine v0.9.0 sobre DGX Spark GB10 con drafter DFlash:

| Topologia | KV cache | T=0 greedy (codigo) | T=0.8, top_p=0.95 (codigo) | T=0.8, top_p=0.95 (prosa) | Notas |
|---|---|---|---|---|---|
| TP=1 | bf12 (256K) | 25,8 tok/s | 24,1 tok/s | 19,5 tok/s | 27,34 GiB VMM, 3,38x DFlash |
| TP=4 | bf12 (256K) | 71,4 tok/s | 73,7 tok/s | 51,3 tok/s | 8,50 GiB/rango, 3,05x escalabilidad TP4 |

## Requisitos de hardware

- VRAM estimada: 27,34 GiB en TP=1 con `bf12` sin perdida; 8,50 GiB por rango en TP=4. El repo en disco ocupa 32,7 GB (30,42 GiB en 16 shards).
- GPU objetivo: DGX Spark GB10 y RTX PRO 6000 Blackwell (96 GB); el runtime VeloEngine `v0.9.0+` depende de operaciones NVFP4 disponibles en Blackwell.
- Compatibilidad con GPU de consumidor: no disponible en la informacion; el formato NVFP4 y el runtime requieren arquitectura Blackwell, por lo que no se garantiza ejecucion en RTX 4090.
- Despliegue: VeloEngine (`velo_inference --server`), con opciones `--kv-cache bf12`, `--kv-pool lazy`, `--prefix-cache on`, `--max-batch 32`, `--max-seq-len 262144`, `--max-tokens 65536`. El formato de pesos safetensors con tripletas NVFP4 es compatible con ModelOpt, por lo que otros frameworks compatibles pueden leerlo.
- Latencia y throughput: 19,5–25,8 tok/s en TP=1 y 51,3–73,7 tok/s en TP=4 segun el modo de muestreo; arranque de la cache en caliente de 3,43 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| doth4580/Gemma-4-31B-it-VeloQ1-7.83bpw | 31B denso (7,83 bpw) | 256K | Apache-2.0 | Hugging Face, runtime VeloEngine | 24,1 tok/s TP=1, 73,7 tok/s TP=4 (DGX Spark) |
| google/gemma-4-31b-it (base) | 31B denso, BF16 | 256K | Apache-2.0 | Hugging Face | No disponible |
| z-lab/gemma-4-31B-it-DFlash | Drafter especulativo | No disponible | No disponible | Hugging Face | No disponible (seudocomplementario) |
| RedHatAI/gemma-4-31B-it-speculator.dflash2 | Drafter especulativo | No disponible | No disponible | Hugging Face | No disponible (seudocomplementario) |

No se dispone de datos de comparacion con otras cuantizaciones del modelo base.

## Limitaciones y advertencias

- Los pesos modificados provienen de una cuantizacion selectiva: las capas MLP se almacenan en NVFP4 de 4 bits y, aunque el H-SNR es alto, no son identicas al original en BF16.
- El runtime de referencia es VeloEngine `v0.9.0+`; aunque el formato es safetensors con tripletas NVFP4 compatibles con ModelOpt, el rendimiento medido y la compresion `bf12` son especificos del autor y no estan verificados por terceros.
- La informacion proporcionada no incluye idiomas soportados ni resultados de evaluacion de calidad de razonamiento, matematica o vision comparados con el base.
- La longitud de contexto de 256K declarada en el script de despliegue no aparece en una ficha oficial de especificaciones; conviene validarla contra el modelo base.
- El stack de cuantizacion (NVFP4 + `bf12` + VMM) esta ligado a GPUs Blackwell; no hay confirmacion de ejecucion en generaciones anteriores.
- La licencia Apache-2.0 proviene del modelo base; se debe conservar el aviso de copyright de Google al redistribuir.
- El modelo tiene descargas y likes nulos en el momento del analisis; no hay evidencia de adopcion ni de pruebas independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Gemma-4-31B-it-VeloQ1-7.83bpw
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Runtime VeloEngine: https://github.com/sf-stav/VeloEngine
- Drafter especulativo recomendado: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter alternativo: https://huggingface.co/RedHatAI/gemma-4-31B-it-speculator.dflash2
- Licencia del paquete: https://huggingface.co/doth4580/Gemma-4-31B-it-VeloQ1-7.83bpw/blob/main/LICENSE
