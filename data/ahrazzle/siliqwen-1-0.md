# ahrazzle/SiliQwen-1.0

## Resumen

SiliQwen 1.0 es un ajuste derivado de Qwen2.5-1.5B desarrollado por ahrazzle (Moissanite Labs / Foundation-0) que combina una cuantizacion en retícula con una adaptacion mediante estrategias de evolucion sin retropropagacion. Se distribuye en el formato propietario `siliquant-hf-v1`, cargable con `transformers` mediante `from_pretrained`, y su objetivo declarado es mejorar simultaneamente la perplejidad y el razonamiento respecto al ancla cuantizada de 4,5 bits por peso, manteniendo cero errores de sindrome en el codigo de Hamming extendido y cero deriva en recarga en frio.

El modelo parte de los 28 capas y 1.543.714.304 parametros de Qwen2.5-1.5B, aunque el artefacto publicado contiene 1.092.610.852 parametros en safetensors tras deduplicar el `lm_head` atado. Empaqueta 182 capas lineales internas en la retícula Extended Hamming [16, 11, 4] a 5,2339 bits por peso y protege las capas de entrada y salida (L0 y L27) en MXFP8 a 8,25 bits por peso, con una densidad efectiva de 5,4494 bits por peso en las lineales cuantizadas.

Es relevante ahora como ejemplo de pipeline de cuantizacion con correccion de errores algebraica y adaptacion por estrategias de evolucion sobre un modelo pequeno, orientado a inferencia en una sola GPU de consumo. La model card reporta evaluaciones en una RTX 3080 Laptop de 8 GiB con un pico de 4.662,1 MiB de VRAM asignada, lo que lo situa en el rango de equipos portatiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B), con capas lineales cuantizadas en retícula A_16 Block-H4 y proteccion MXFP8 en bordes |
| Parametros totales | 1.543.714.304 (modelo base); 1.092.610.852 en safetensors publicados (lm_head atado deduplicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B, no confirmada en la model card) |
| Tipos de cuantizacion | Retícula A_16 Extended Hamming [16, 11, 4] a 5,2339 bpw (182 capas) y MXFP8 e4m3fn con escalas ue8m0 a 8,25 bpw (14 capas L0/L27); densidad efectiva 5,4494 bpw en lineales cuantizadas |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada de Qwen2.5-1.5B) |
| Formato de pesos | safetensors con formato `siliquant-hf-v1` (recipe `hA16_QuadLPT_G1G4_MXFP8Cliff_L10_26_QO_Valves_FT_PIWL_16Step`, seed 1753) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B, un transformer decoder-only de 28 capas. Sobre ella, SiliQwen 1.0 aplica cuatro transformaciones descritas en la model card. Primero, una cuantizacion reticular estratificada que empaqueta 182 capas lineales interiores en la retícula Extended Hamming [16, 11, 4] con permutacion de canales QuadLPT-SharedNorm y rotacion de bloques Walsh-Hadamard de orden 4 (Block-H4), codificando cada vector de 16 elementos como 11 bits de informacion sistematica, cocientes empaquetados y tuplas CSR de desbordamiento. Segundo, un grupo de gauge algebraico (G1..G4) que aplica escalado exacto y permutaciones con signo en las fronteras de atencion y MLP. Tercero, una proteccion de borde MXFP8 que mantiene las capas L0 y L27 en 8,25 bpw para evitar el colapso por cuantizacion en los extremos. Cuarto, una adaptacion sin retropropagacion (FT_PIWL) que congela el prefijo L0..L9, cachea sus activaciones una vez por lote y cooptimiza valvulas de atencion en las capas superiores mediante estrategias de evolucion, sin grafo de activaciones de entrenamiento.

El proceso de adaptacion se ejecuta en 16 pasos con la semilla 1753. La model card declara una aceleracion de rollout de 1,5640x en el sufijo y 1,4915x en perfilado multi-rollout con 2P=16, ademas de cero deriva en recarga en frio y cero bytes de sidecar en inferencia. No se detalla la composicion del dataset de adaptacion ni el volumen de tokens utilizado, y no se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento aritmetico basico, evaluado en GSM8K y Countdown con Pass@1 reportado.
- Cuantizacion con correccion de errores: cero errores de sindrome en el 100% de los bloques empaquetados.
- Carga directa con `transformers` mediante `from_pretrained` en una sola GPU.
- Compatibilidad con cuantizacion de 8 bits (etiqueta `8-bit` en el repositorio).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles sobre portatiles con GPU de 8 GiB: el modelo cabe con un pico de 4.662,1 MiB de VRAM asignada, lo que permite iterar en local sin infraestructura dedicada.
- Evaluacion de pipelines de cuantizacion con correccion de errores: util para investigadores que quieran reproducir el formato `siliquant-hf-v1` y comparar la densidad de 5,4494 bpw frente a alternativas como GPTQ o AWQ.
- Investigacion en adaptacion sin retropropagacion: el esquema FT_PIWL con prefijo congelado y cooptimizacion de valvulas sirve como banco de pruebas para estrategias de evolucion en modelos pequenos.
- Generacion de texto en entornos con restricciones de memoria: la reduccion del artefacto a 1,27 GiB y la ausencia de sidecar en inferencia facilitan el despliegue en dispositivos con almacenamiento limitado.
- Tareas de razonamiento aritmetico de un solo paso: los resultados en GSM8K (9,38% Pass@1) y Countdown (5,47% Pass@1) lo hacen adecuado para experimentos controlados, no para produccion de alta exigencia.
- Docencia y divulgacion sobre cuantizacion reticular: la model card documenta con detalle el codigo Hamming, las rotaciones Hadamard y el grupo de gauge, lo que lo convierte en material didactico para cursos de compresion de modelos.
- Pruebas de regresion de carga en frio: la afirmacion de cero deriva en recarga permite usarlo como referencia en tests de pipelines de serializacion.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados en una NVIDIA GeForce RTX 3080 Laptop GPU (8 GiB, sm_86) con 4.662,1 MiB de pico asignado y 526,1 s de tiempo de GPU:

| Configuracion | WT2 NLL | WT2 PPL | GSM8K Gold NLL | GSM8K Pass@1 | CD GT NLL | CD Pass@1 |
|---|---|---|---|---|---|---|
| V0_Shipped_45bpw (ancla 4,5 bpw) | 2,64225 | 14,0448 | 0,64160 | 7,81% | 0,53489 | 7,03% |
| V1_SuperBase_F1b | 2,63809 | 13,9864 | 0,62831 | 9,38% | 0,54155 | 6,25% |
| V2_F1b_L10_23_QO_16step (seed 1753) | 2,63621 | 13,9602 | 0,62775 | 6,25% | 0,53497 | 7,03% |
| SiliQwen 1.0 (V3, seed 1753) | 2,63750 | 13,9783 | 0,62318 | 9,38% | 0,52415 | 5,47% |
| Follow-up 48 pasos (best_step=44) | 2,64330 | 14,0595 | 0,62541 | 7,81% | 0,51340 | no disponible |

La model card indica que, en 3 de 3 semillas independientes (1751, 1752, 1753), la configuracion de 16 pasos mejoro simultaneamente WikiText-2 (-0,00437 NLL medio), GSM8K fuera de distribucion (-0,01709 NLL medio) y Countdown (0,52614 NLL medio) respecto al ancla de 4,5 bpw. No se reportan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4.662,1 MiB de pico asignado y 4.988,0 MiB de pico reservado en la evaluacion reportada, con el modelo cargado en una GPU de 8 GiB.
- GPU recomendadas: NVIDIA GeForce RTX 3080 Laptop (8 GiB, sm_86) validada por el autor; previsiblemente cualquier GPU consumer con al menos 6-8 GiB de VRAM.
- Cabe en GPU consumer: si, segun la evaluacion en RTX 3080 Laptop.
- Opciones de despliegue: `transformers` con `from_pretrained` (requiere `custom_code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles; la model card solo reporta 526,1 s de tiempo total de GPU para el conjunto de evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SiliQwen 1.0 | 1.092.610.852 en safetensors (base 1.543.714.304) | no disponible | Apache 2.0 | safetensors `siliquant-hf-v1` | Cuantizacion reticular 5,4494 bpw, adaptacion sin retropropagacion |
| Qwen2.5-1.5B | 1.543.714.304 | no disponible en esta ficha | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar |
| Ancla V0_Shipped_45bpw | no disponible | no disponible | Apache 2.0 (heredada) | safetensors `siliquant-hf-v1` | Cuantizacion A_16 a 4,5 bpw, 1.319.757.780 B |

No se dispone de datos de benchmarks de Qwen2.5-1.5B ni de otras alternativas en la informacion proporcionada para establecer una comparacion de rendimiento completa.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Los resultados de razonamiento son bajos en terminos absolutos: 9,38% Pass@1 en GSM8K y 5,47% Pass@1 en Countdown, insuficientes para tareas de produccion que exijan precision aritmetica.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- El formato `siliquant-hf-v1` requiere `custom_code` y no es compatible con herramientas estandar de cuantizacion como GPTQ, AWQ o GGUF; esto limita las opciones de despliegue a `transformers` y ecosistemas que soporten el formato.
- La licencia Apache 2.0 se hereda de Qwen2.5-1.5B; conviene revisar los terminos originales para uso comercial.
- El repositorio tiene 0 likes y 717 descargas en el momento de la consulta, lo que sugiere una validacion externa limitada.
- La model card incluye afirmaciones tecnicas muy especificas (cero errores de sindrome, cero deriva en recarga) que no han sido verificadas de forma independiente en la informacion disponible.
- No se detalla la composicion del dataset de adaptacion ni el volumen de tokens, lo que dificulta evaluar la robustez fuera de distribucion.
- El contexto maximo no se confirma en la model card; no debe asumirse el de Qwen2.5-1.5B sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-1.0
- Coleccion SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliqwen
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Perfil del autor: https://huggingface.co/ahrazzle
