# kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-FLARE es un paquete de despliegue firmado del modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, un modelo multimodal de 30.000 millones de parametros cuantizado en NVFP4 (formato de 4 bits de NVIDIA). Lo publica el usuario kil0rk bajo licencia Apache-2.0 y no es un modelo nuevo, sino un empaquetado de runtime optimizado para GPUs Blackwell `gb203` / SM120 (RTX PRO 4500 de 32 GiB), con dos variantes: `gb203-tp1` (una GPU) y `gb203-tp2` (dos GPUs en paralelo de tensores).

La relevancia del paquete reside en que incluye la torre de vision multimodal estilo Pixtral, un asistente de decodificacion especulativa DFlash2 en NVFP4 y una ventana de contexto de 1.048.576 tokens con concurrencia maxima de 8 peticiones. El modelo base es de tipo transformer multimodal, con vocabulario de 202.048 tokens, y el paquete preserva el contrato de servicio W4A16/W4A4 del checkpoint original. No es un export BF16 ni es intercambiable con nucleos `gb10` (DGX Spark) o `gb202` (RTX PRO 6000 / RTX 5090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision estilo Pixtral) con decodificacion especulativa DFlash2 |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16/W4A4) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (payload nativo Flare) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B con torre de vision estilo Pixtral (ventana deslizante) que procesa entradas `text+image->text`. La cuantizacion NVFP4 reduce los pesos a 4 bits con escalas de 16 bits, manteniendo el contrato de servicio W4A16/W4A4 del checkpoint original. El paquete FLARE no altera los pesos: es un empaquetado de runtime con grafo de ejecucion precompilado (98 grafos por rango) y asignaciones fijas de memoria por GPU.

La innovacion principal es la decodificacion especulativa DFlash2, con anchos de especulacion 1 y 16, profundidad 15, capacidad de tokens 128 y presupuesto de grafo 64. El asistente de borrador es `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`, tambien en NVFP4. La propuesta usa `shortlist_only=True`, `vocabulary_top_k=64` y `block_proposal_broadcast=True`. El chunk de prefill es de 4.096 tokens. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: acepta texto e imagen y produce texto.
- Razonamiento y generacion de codigo: el benchmark `tool-eval-bench` hardmode obtiene 98/100 en TP1 y 96/100 en TP2, lo que indica buen desempeno en tareas de uso de herramientas.
- Soporte de tool calling / function calling: validado por `tool-eval-bench` hardmode.
- Contexto largo: ventana de 1.048.576 tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Concurrencia: hasta 8 peticiones simultaneas.
- Decodificacion especulativa DFlash2 para acelerar la generacion.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Analisis de documentos con imagenes: al aceptar `text+image->text`, puede procesar capturas, diagramas o paginas escaneadas junto con texto para extraer informacion estructurada.
- Generacion de codigo en produccion: el soporte de tool calling validado por `tool-eval-bench` hardmode (98/100 en TP1) permite integrarlo en pipelines de CI/CD para generar, revisar o corregir codigo con llamadas a herramientas.
- Agentes multi-paso: la combinacion de tool calling y contexto de 1M tokens facilita agentes que mantienen estado extenso entre pasos y consultan herramientas externas.
- Procesamiento de documentos largos: resumen, extraccion y respuesta sobre contratos, informes o libros completos gracias a la ventana de 1M tokens.
- Despliegue en estaciones de trabajo con GPU Blackwell: la variante `gb203-tp1` cabe en una RTX PRO 4500 de 32 GiB (23,37 GiB de GPU, 3,58 GiB de host mapeado), adecuada para entornos de desarrollo local.
- Servicio de alta concurrencia en dos GPUs: la variante `gb203-tp2` alcanza 540,3 tok/s en decode C8 a 0k y 468,6 tok/s a 128k, pensada para cargas con muchas peticiones simultaneas.

## Benchmarks y rendimiento

| Benchmark | gb203-tp1 | gb203-tp2 |
|---|---|---|
| `lil-bench` prefill 32k (tok/s) | 4.051 | 3.359 |
| `lil-bench` prefill 128k (tok/s) | 2.902 | 2.905 |
| `lil-bench` decode C1 0k (tok/s) | 75,3 | 131,5 |
| `lil-bench` decode C1 64k (tok/s) | 89,6 | 152,7 |
| `lil-bench` decode C1 128k (tok/s) | 66,5 | 156,8 |
| `lil-bench` decode C8 0k (tok/s) | 407,1 | 540,3 |
| `lil-bench` decode C8 64k (tok/s) | 360,0 | 518,2 |
| `lil-bench` decode C8 128k (tok/s) | no medido | 468,6 |
| `tool-eval-bench` hardmode | 98/100 (214/218) | 96/100 (209/218) |

Notas del autor: el hardmode de TP1 se midio en el nucleo predecesor `gb203-tp1-202612192309` con los mismos pesos y ajustes de decodificacion; el de TP2 se midio en el predecesor `gb203-tp2-202612221423` (no DMA) y no se repitio tras anadir DMA prefill. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: `gb203` / SM120 Blackwell de 32 GiB (RTX PRO 4500, 82 SMs). No es compatible con `gb10` (DGX Spark) ni `gb202` (RTX PRO 6000 / RTX 5090).
- Variante `gb203-tp1`: una GPU, 23,37 GiB de GPU, 3,58 GiB de host mapeado para pesos de vision, 0 B de peer, 98 grafos.
- Variante `gb203-tp2`: dos GPUs sobre PCIe, 13,52-13,59 GiB de GPU por rango, 0 B de host, vistas peer de 0,80/0,95 GiB, 98 grafos por rango.
- Despliegue: runtime Flare (`flare run`), con scripts `try-gb203-tp1.sh` y `try-gb203-tp2.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 4.051 tok/s (TP1, 32k) y decode C1 entre 66,5 y 156,8 tok/s segun variante y contexto; decode C8 entre 360,0 y 540,3 tok/s.
- Tamano del repo: 62,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-FLARE (TP1) | 30B | 1.048.576 | NVFP4 | Apache-2.0 | 1x gb203 32 GiB |
| Muse-Glimmer-1.5-30B-NVFP4-FLARE (TP2) | 30B | 1.048.576 | NVFP4 | Apache-2.0 | 2x gb203 32 GiB |
| Muse-Glimmer-1.5-30B-NVFP4 (base) | 30B | no disponible | NVFP4 | Apache-2.0 | no disponible |
| Nucleos `gb10` / `gb202` de Muse Glimmer | 30B | no disponible | NVFP4 | Apache-2.0 | DGX Spark / RTX PRO 6000 |

No se dispone de datos de rendimiento de los modelos base ni de los nucleos `gb10`/`gb202` para una comparativa numerica completa.

## Limitaciones y advertencias

- El paquete solo funciona en GPUs `gb203` / SM120; no es compatible con `gb10` ni `gb202`.
- No es un export BF16: es un payload nativo Flare con cuantizacion NVFP4, por lo que no puede cargarse en runtimes genericos sin soporte NVFP4/Flare.
- La ventana de contexto de 1M tokens no implica que el modelo mantenga calidad en todos los rangos; no hay benchmarks de calidad a contexto largo.
- Los resultados de `tool-eval-bench` hardmode se midieron en nucleos predecesores, no en los nucleos finales publicados.
- No se especifican idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base tiene una politica de uso en `USAGE_POLICY.md` que debe revisarse.
- El modelo tiene 120 descargas y 0 likes en el momento de la consulta; es un paquete reciente y poco validado por la comunidad.
- La concurrencia maxima es de 8 peticiones; cargas superiores requieren escalado horizontal.

## Enlaces

- Hugging Face: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Rama TP1: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE/blob/gb203-tp1/README.md
- Rama TP2: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE/blob/gb203-tp2/README.md
- Runtime TP2 (NVIDIA/hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference/commit/93e364880904bc54a4276884cb95db15ea88933e
- Recetas TP2: https://github.com/kilork/hyperflare-recipes/commit/460572ac16932c1d71a8a858694583f1983bec
- Runtime TP1: https://github.com/kilork/hyperflare-inference/commit/a7d56b87ae907ddf92d86f2ef8cd77d43134b701
- Recetas TP1: https://github.com/kilork/hyperflare-recipes/commit/90ce5edd5cd2a02dc660252af8cad67ef9ba7145
