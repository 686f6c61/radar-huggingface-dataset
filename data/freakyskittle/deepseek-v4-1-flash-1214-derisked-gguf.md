# freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-GGUF es la escalera de cuantizaciones GGUF para llama.cpp del modelo Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 (revision `aa41973`), un transformer de tipo Mixture of Experts (MoE) de la familia `deepseek41`. El repositorio lo mantiene el usuario `freakyskittle` bajo la marca Zapdev Labs y ofrece ocho niveles de cuantizacion que van de 448,18 GB (Q4_K_M) a 298,13 GB (Q2_K_S), todos construidos con `llama.cpp` master `0da2b846c`.

La propuesta diferencial es el rung insignia MXFP4, que copia los expertos del modelo base sin recuantizar ni aplicar imatrix (bit-exact) y conserva los 26 tensores DERISK `attn_output_b` de las capas 14 a 39, de modo que la edicion DWM del modelo original sobrevive en cada archivo. El paquete incluye ademas un proyector de vision `mmproj-F16` (971 MB) y un borrador especulativo DSpark MTP de tres etapas en Q8_0 (8,51 GB) para decodificacion especulativa.

Con 748.494.643.824 parametros totales segun los metadatos del Hub y un repositorio de 2.686,4 GB, el modelo esta claramente orientado a despliegues de gran escala en servidores multi-GPU; la licencia MIT y la disponibilidad de pesos abiertos en formato GGUF lo hacen relevante para equipos que quieren ejecutar inferencia multimodal en llama.cpp sin depender de un runtime propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `deepseek41`), con proyector de vision y modulo MTP para decodificacion especulativa |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K, Q2_K_S |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); pesos densos en Q8_0, normas/router/hyper-connection en F32, tabla Engram en Q4_K, expertos segun rung |
| Tamano del repo | 2.686,4 GB |
| Pipeline | image-text-to-text |
| Modelo base | Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 (revision `aa41973`) |
| Descargas / likes | 26.520 / 1 |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-19 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia `deepseek41` con expertos enrutados y un experto compartido. En las cuantizaciones de este repositorio, los pesos densos (atencion y experto compartido) se desquantizan desde FP8 y se almacenan como Q8_0; las normas, el router y los tensores de hyper-connection permanecen en F32; la tabla Engram (`per_layer_token_embd.weight`) se guarda en Q4_K en todos los rungs. Los 26 tensores DERISK `attn_output_b` de las capas 14 a 39 se copian directamente del origen Blackfrost, por lo que la edicion DWM (derisked weight modification) se preserva en cada archivo.

El rung MXFP4 es el unico que mantiene los expertos en MXFP4 bit-exact, copiados sin recuantizacion y sin imatrix; el resto de rungs (Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K y Q2_K_S) se recuantizan desde MXFP4, y los cuatro ultimos aplican imatrix. El paquete incorpora dos componentes auxiliares: un proyector de vision `mmproj-F16` de 971 MB para entrada de imagen, y un borrador especulativo DSpark MTP Q8_0 de 8,51 GB con tres etapas (`mtp.0..2`), convertido con `convert_hf_to_gguf.py --dspark`, que se usa con el flag `-md` de llama.cpp. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (`conversational`, `image-text-to-text`).
- Procesamiento multimodal de imagen y texto mediante el proyector `mmproj-F16` (flag `--mmproj`).
- Razonamiento y generacion de codigo: el tag `deepseek` y la familia `deepseek41` apuntan a un modelo de proposito general con enfasis en tareas tecnicas, aunque la model card no detalla capacidades concretas.
- Decodificacion especulativa mediante el borrador DSpark MTP de tres etapas (`-md`), pensada para reducir la latencia en generacion autoregresiva.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en llama.cpp: cargando el rung MXFP4 junto con `mmproj-F16` y `--mmproj`, el modelo puede procesar imagenes y texto en un runtime unico sin dependencias de frameworks propietarios, lo que simplifica el despliegue en entornos con requisitos de auditoria.
- Servicio de chat de gran escala en servidores multi-GPU: con 408,54 GB en MXFP4 repartidos en nueve shards, el modelo cabe en nodos con varias GPU de 80 GB y puede servir conversaciones de proposito general en ingles con la maxima calidad de la escalera.
- Decodificacion especulativa para reducir latencia: el borrador DSpark MTP Q8_0 de 8,51 GB permite generar varios tokens por paso de verificacion, adecuado para aplicaciones interactivas donde la latencia percibida es critica.
- Despliegue en hardware con restricciones de memoria: el rung Q2_K_S de 298,13 GB (seis shards) permite ejecutar el modelo en configuraciones con menos VRAM agregada, a costa de la menor calidad de la escalera; los rungs Q3_K_M y Q3_K_S ofrecen un punto intermedio con imatrix.
- Evaluacion comparativa de cuantizaciones: al ofrecer ocho rungs del mismo modelo base con distintos esquemas, el repositorio sirve para medir el impacto de la cuantizacion en calidad y throughput sobre una misma arquitectura.
- Integracion en pipelines de investigacion sobre MoE y DWM: los tensores DERISK preservados permiten reproducir experimentos de edicion de pesos (derisked weight modification) sobre el modelo base sin perder la modificacion al cuantizar.
- Prototipado de aplicaciones vision-lenguaje: con el proyector F16 y el pipeline `image-text-to-text`, se pueden construir demos de descripcion de imagenes o respuesta a preguntas visuales sobre el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de humo (smoke tests) ejecutadas en CPU (Ryzen 7 6850H, 23 GB de RAM, modelo mapeado desde disco con `--no-repack`, decodificacion greedy, prompt `The capital of France is`):

| Quant | Salida | Resultado |
|---|---|---|
| MXFP4 | `The capital of France is Paris. [end of text]` | PASS |
| Q3_K_M | `The capital of France is Paris. [end of text]` | PASS |
| Q3_K_S | `The capital of France is Paris.` | PASS |
| Q2_K | `The capital of France is Paris. The population is 2 million` | PASS (fragmento) |

Cinco de los ocho rungs pasaron el smoke test; Q4_K_M, Q4_K_S e IQ4_XS no se cargaron ni ejecutaron por falta de espacio en la maquina de compilacion. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 298,13 GB (Q2_K_S) y 448,18 GB (Q4_K_M) solo para los pesos, mas overhead de contexto y de los companions (971 MB para `mmproj-F16` y 8,51 GB para el borrador MTP Q8_0).
- GPU recomendadas: nodos multi-GPU con GPU de 80 GB (A100 80GB, H100 80GB) o superiores; el rung MXFP4 de 408,54 GB requiere al menos seis GPU de 80 GB solo para pesos.
- Cabe en GPU consumer: no. Ningun rung de la escalera cabe en una GPU consumer (RTX 4090 con 24 GB), ni siquiera combinando varias unidades en un equipo convencional.
- Opciones de despliegue: llama.cpp (libreria declarada, `master` `0da2b846c`), con soporte de `--mmproj` para vision y `-md` para el borrador especulativo MTP. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. La unica referencia es el smoke test en CPU con mmap desde disco, que no es representativo de un despliegue en produccion.
- Nota de despliegue: los archivos estan divididos en shards (de 6 a 10 segun el rung); llama.cpp debe apuntar al shard `00001`. MXFP4 reside en la raiz del repositorio y el resto de rungs en subcarpetas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion interna posible es entre los rungs de la propia escalera:

| Rung | Tamano (GB) | Shards | Expertos (gate/up / down) | Smoke test |
|---|---:|---:|---|---|
| MXFP4 (insignia) | 408,54 | 9 | MXFP4 / MXFP4 (bit-exact) | PASS |
| Q4_K_M | 448,18 | 10 | Q4_K / Q5_K | no probado |
| Q4_K_S | 425,53 | 9 | Q4_K / Q4_K | no probado |
| IQ4_XS | 408,54 | 9 | IQ4_XS / IQ4_XS | no probado |
| Q3_K_M | 377,40 | 8 | Q3_K / Q4_K | PASS |
| Q3_K_S | 353,34 | 7 | Q3_K / Q3_K | PASS |
| Q2_K | 316,53 | 7 | Q2_K / Q3_K | PASS |
| Q2_K_S | 298,13 | 6 | Q2_K / Q2_K | PASS |

Comparativa con modelos externos: no disponible.

## Limitaciones y advertencias

- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los rungs de baja precision (Q2_K, Q2_K_S) degradan la calidad de forma mas acusada, como admite la propia model card ("Lowest quality of the ladder").
- Tres rungs sin probar: Q4_K_M, Q4_K_S e IQ4_XS se construyeron y subieron shard a shard sin cargarse ni ejecutarse; deben tratarse como no validados.
- Companions sin probar: tanto `mmproj-F16` como el borrador DSpark MTP Q8_0 se convirtieron pero no se han ejecutado.
- Requisitos de hardware extremos: incluso el rung mas pequeno (298,13 GB) exige infraestructura multi-GPU de centro de datos; no es viable en equipos de desarrollo.
- Licencia MIT: permisiva para uso comercial, pero el modelo base es de Blackfrost-Research y la model card no detalla condiciones adicionales de atribucion mas alla de la licencia declarada.
- Longitud de contexto y parametros activos no documentados: impide estimar coste por token y planificacion de memoria de contexto.
- Dependencia de una version concreta de llama.cpp: los archivos se generaron con `master` `0da2b846c`; versiones anteriores pueden no soportar MXFP4, DSpark MTP o los tensores DERISK.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF
- Modelo base FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Proyector de vision: https://huggingface.co/freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF/blob/main/mmproj-DeepSeek-V4.1-Flash-1214-DERISKED-F16.gguf
- Borrador especulativo DSpark MTP: https://huggingface.co/freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF/blob/main/DeepSeek-V4.1-Flash-1214-DERISKED-DSpark-MTP-Q8_0.gguf
- Rung MXFP4 (primer shard): https://huggingface.co/freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF/blob/main/DeepSeek-V4.1-Flash-1214-DERISKED-MXFP4-00001-of-00009.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
