# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw es una cuantización GGUF del modelo Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B), publicada por el usuario karwin7664. Se trata de una adaptación en formato de cuantización FITQ-128 sin calibración (zero-imatrix), con 3,4 bits por peso efectivos, orientada al ecosistema de motores de inferencia Xceed (CUDAXceed y sus bifurcaciones por arquitectura de GPU, en particular VoltaXceed para Tesla V100). El motivo de su relevancia es doble: reduce el peso del modelo a 28,7 GB de repositorio y añade una adaptación de idioma coreano (KO-LoRA) junto con un drafter MTP incrustado para decodificación especulativa.

El modelo base es un MoE de 56.376.690.560 parámetros en pesos completos, con 256 expertos enrutados y 8 activos más 1 compartido, 40 capas y dimensión oculta 2048. Los idiomas declarados son coreano, inglés y chino (ko, en, zh). La licencia es Apache-2.0. El repositorio presenta 1542 descargas y cero "likes", y fue creado el 8 de diciembre de 2026, con última actualización el 26 de diciembre de 2026.

La model card enfatiza la compatibilidad con GPUs Volta (V100 de 16 y 32 GB) mediante la variante de motor VoltaXceed, lo que sitúa este modelo en el nicho de despliegues sobre hardware Volta de segunda mano o centros de datos con V100 aún en producción, con parte de los pesos (el shard PLE, 11,52 GB) residentes en RAM del host.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (modelo base `qwen4exp`: 40 capas, H = 2048, 256 expertos enrutados, 8 activos + 1 compartido, d_ff = 512) |
| Parametros totales | 56.376.690.560 (pesos completos del modelo base según metadatos del Hub) |
| Parametros activos | 8 expertos activos + 1 compartido por token (valor numérico exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ_T3 (gate/up) + FITQ_T3P5 (down) + Q8_0 en proyecciones densas; routers en BF16; shard PLE en IQ4_NL; drafter MTP con densas Q8_0 y expertos IQ4_NL; media de 3,4 bpw (tipos GGUF nativos FITQ_T2..FITQ_T5, ids 58..63) |
| Idiomas soportados | ko, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con tipos de tensor FITQ propios del ecosistema Xceed) |

## Arquitectura y entrenamiento

El modelo es una cuantización de Qwen4-35B-A3B, un MoE con 40 capas, dimensión oculta 2048, 256 expertos enrutados de los cuales 8 se activan por token más un experto compartido, y dimensión de feed-forward de 512. La receta de cuantización es FITQ-128 sin calibración (zero-imatrix): los tensores de gate y up usan FITQ_T3, los de down usan FITQ_T3P5, las proyecciones densas se mantienen en Q8_0 y los routers se conservan en BF16, con un SQNR indicado de 15,88 / 19,19 dB. Incluye un shard PLE (probablemente embeddings o capas de salida de vocabulario) de 11,52 GB en IQ4_NL pensado para residir en RAM del host.

Además, las proyecciones densas Q8_0 incorporan una LoRA para coreano (m = 0,15) que, según el autor, reduce la probabilidad de fuga de tokens extranjeros sin protección en un factor de 87,7 (de 1,9206 % a 0,0219 %). Se incrusta el drafter MTP oficial actualizado de Qwen/Qwen4-35B-A3B (revisión e45bb95 del 7 de diciembre de 2026): la capa blk.40 con densas Q8_0 y expertos IQ4_NL, junto con un vocabulario de borrador de 64K que preserva Hangul (archivo `qwen4_ko_vocab64k_ids.txt`). Como opción, el motor puede emparejarse con un drafter auxiliar de 770 MiB publicado aparte (karwin7664/Qwen4-35B-A3B-KO-DMTP-v3) que toma taps de atención en las capas L20/24/28/32/36 sobre una V100 auxiliar. La model card no detalla los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Cuantización optimizada para inferencia MoE de bajo coste con 3,4 bits por peso efectivos.
- Decodificación especulativa mediante el drafter MTP oficial incrustado (capa blk.40) y, opcionalmente, un segundo drafter auxiliar de múltiples capas.
- Preservación de Hangul en el vocabulario de borrador de 64K, con control de fugas de tokens foráneos mediante la LoRA y la opción `--lang-guard auto` del motor VoltaXceed.
- Comprimido como GGUF, con tipos de tensor FITQ nativos que requieren el motor VoltaXceed/CUDAXceed.
- Compatible con peticiones estructuradas (JSON/GBNF) según la model card, sin que el filtro de idioma las altere.
- Soporte de tool calling y agentes: no disponible en la información provided.
- Capacidad de visión o audio: no disponible.

## Casos de uso

- Inferencia en GPUs Volta existentes (Tesla V100 de 16 o 32 GB): el modelo está cuantizado para caber en 1× V100-32GB, 2× V100-16GB o 4× V100-16GB con el shard PLE en RAM, lo que permite reutilizar hardware de centros de datos que no admite formatos más nuevos.
- Asistente y generación de texto en coreano: la LoRA KO y el vocabulario de borrador con Hangul están orientados a reducir fugas de caracteres extranjeros, útil para atención al cliente y contenido editorial en coreano.
- Servicio multilingüe ko/en/zh: el modelo acepta prompts en los tres idiomas declarados y se puede desplegar en un único motor gestionando las peticiones por idioma.
- Salidas estructuradas en pipelines: la model card indica que las peticiones JSON o GBNF no se ven afectadas por el filtro de idioma, por lo que puede integrarse en backends que consumen respuestas JSON.
- Aceleración mediante decodificación especulativa: el drafter MTP incrustado y el auxiliar permiten aumentar el throughput en GPUs V100 sin añadir memoria de pesos adicional relevante.
- Investigación y evaluación de cuantización: por su receta documentada (FITQ_T3/T3P5, perplejidad y KL frente a Q8_0), sirve como referencia para estudiar el impacto de compresión 3,4 bpw en modelos MoE.
- Despliegue en entornos con poca VRAM y abundante RAM del host: el diseño separa el núcleo de GPU (17,16 GB) del shard PLE en RAM (11,52 GB), útil para nodos donde la memoria de vídeo es limitada.

## Benchmarks y rendimiento

La model card reporta calidad frente a la variante Q8_0 del mismo autor (`karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0`), con KL teacher-forced sobre N = 27 prompts (bench12 + komix15), 4946 posiciones y bootstrap por prompt con 10.000 remuestreos al 95 %:

| Metrica | Valor |
|---|---|
| KL_mean | 0,17944 [0,1566; 0,2062] |
| KL_med | 0,04414 |
| p95 KL | 0,68834 |
| Argmax agreement | 85,83 % (4245/4946) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La línea de benchmarks con 4× V100-16GB NVLink a 877,5 MHz aparece truncada en el material proporcionado, por lo que no se dispone de cifras de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: núcleo de GPU de 17,16 GB en el formato FITQ 3,4 bpw, más 11,52 GB de shard PLE en RAM del host (no en VRAM).
- Configuraciones recomendadas por el autor: 1× V100-32GB, 2× V100-16GB o 4× V100-16GB (con NVLink, 0 misses) más 11,52 GB de RAM de host.
- GPU objetivo: Tesla V100 / Titan V (Volta, sm_70) mediante VoltaXceed; el ecosistema CUDAXceed declara compatibilidad con Volta, Turing, Ampere, Ada Lovelace y Blackwell a través de sus bifurcaciones.
- ¿Cabe en GPU de consumo? No hay datos para tarjetas consumer en la información disponible; el autor indica V100 como hardware recomendado.
- Opciones de despliegue: VoltaXceed o CUDAXceed (obligatorio por los tipos de tensor FITQ 58..63). Para llama.cpp estándar se remite a una variante Q8_0 publicada aparte.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw | 56.376.690.560 (MoE, 8+1 activos) | no disponible | KL_mean 0,17944 frente a Q8_0; 85,83 % argmax | apache-2.0 | Hugging Face, 1542 descargas |
| VX-Qwen4-35B-A3B-KO-Q8_0 | mismo base (Qwen4-35B-A3B) | no disponible | referencia Q8_0 (más calidad, más peso) | apache-2.0 | Hugging Face (karwin7664) |
| Qwen/Qwen4-35B-A3B (base) | 56.376.690.560 | no disponible | pesos completos | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | ~770 MiB | no aplica | drafter complementario | no disponible | Hugging Face (karwin7664) |

## Limitaciones y advertencias

- Los tipos de tensor FITQ (`FITQ_T2..FITQ_T5`, ids 58..63) son GGUF-nativos propios del ecosistema Xceed; el modelo no se ejecutará en llama.cpp estándar sin la variante Q8_0 mencionada.
- El repositorio está asociado a descargas de 1542 y 0 likes, lo que indica un proyecto de nicho con validación externa limitada.
- La cuantización a 3,4 bpw implica pérdida de calidad; la `KL_mean` de 0,17944 y un 14,17 % de desacuerdo en argmax respecto a Q8_0 son el compromiso aceptado.
- El shard PLE (11,52 GB) debe residir en RAM del host; infraestructuras con poca memoria RAM pueden fallar o degradar el rendimiento.
- La adaptación KO-LoRA prioriza coreano; el autor indica que la reducción de fugas afecta al inglés o chino si no se usa el guard de idioma, por lo que se recomienda `--lang-guard auto`.
- La documentación de la model card es bilingüe inglés/coreano con tablas de ecosistema extensas, pero no incluye detalles sobre datos de entrenamiento, sesgos o contexto máximo.
- Aunque la licencia declarada es Apache-2.0, la ejecución depende de repositorios de terceros (CUDAXceed y bifurcaciones) cuyas condiciones no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter auxiliar: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante Q8_0: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Sponsorship: https://github.com/sponsors/wjsghk7664
