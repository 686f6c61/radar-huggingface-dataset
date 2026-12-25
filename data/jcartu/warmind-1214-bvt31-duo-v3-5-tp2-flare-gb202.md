# jcartu/WARMIND-1214-BVT31-DUO-v3.5-TP2-FLARE-gb202

## Resumen

WARMIND-1214 BVT31 DUO v3.5 TP2 FLARE gb202 es un core cuantizado a 2,42 bits por peso (bpw) publicado por el usuario jcartu sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Se distribuye en formato de pesos safetensors bajo la librería flare, con pipeline image-text-to-text (visión nativa) y una licencia MIT. El repositorio ocupa 405,8 GB y está pensado para ejecutarse íntegramente en VRAM en configuraciones de dos GPU Blackwell SM120 (gb202) de 96 GB cada una (TP2, DCP2).

El modelo combina los pesos BVT v3.1 de 2,42 bpw obra de Eidonix (drock01057) con una capa de "steering" por petición (DUO) implementada dentro de megakernels fusionados, de modo que el mismo servidor puede ejecutar el modelo base sin modificar (steering_scale = 0.0) o la variante WARMIND activa (steering_scale = 1.0) sin proxy adicional. Su relevancia radica en mantener el modelo completo residente en 2 x 96 GB sin offload de expertos a RAM del host, con una ventana de caché KV de 16,63M tokens y concurrencia de 32 peticiones.

La versión v3.5.1 (revisión actual) reduce el grafo CUDA a 738 nodos, incorpora una corrección de barreras PDL (db244009) para evitar bucles de repetición y amplía la decodificación especulativa a 128 tokens de capacidad con 64 de presupuesto de grafo. Los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de DeepSeek-V4.1-Flash-1214; inferencia con megakernels fusionados y grafo CUDA de 738 nodos (librería flare v0.7.9 / v0.7.10) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no debe inferirse de él) |
| Parametros activos | No disponible (no se confirma si el modelo base es MoE) |
| Longitud de contexto | 16,63M tokens de caché KV pura en VRAM (64.967 páginas de 256 tokens); decodificación estable declarada hasta 128K tokens |
| Tipos de cuantizacion | 2,42 bpw BVT v3.1 (8-bit etiquetado en tags); existen cores lossless MXFP4-CSF del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería flare) |

## Arquitectura y entrenamiento

Se trata de un core cuantizado, no de un modelo entrenado desde cero: los pesos proceden de deepseek-ai/DeepSeek-V4.1-Flash-1214 y de la cuantización BVT v3.1 a 2,42 bpw de Eidonix (eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE). La contribución de jcartu es una capa de inferencia que recompila el grafo en megakernels fusionados pre/post-FFN con 40 instancias "inline-steered", un sharding TP2/DCP2 sobre dos GPU gb202 (SM120) y una decodificación especulativa ampliada (128 tokens de capacidad, 64 de presupuesto de grafo).

El "steering" DUO es un conmutador por petición compilado dentro de los propios megakernels: en steering_scale = 0.0 los pesos BVT v3.1 quedan bit a bit sin tocar (deriva top-3 declarada de 0,000000); en steering_scale = 1.0 se activa WARMIND en el mismo servidor con caches de prefijo aisladas. No se aportan datos sobre composición del dataset, número de tokens de entrenamiento ni uso de RLHF/DPO, por lo que no están disponibles.

## Capacidades

- Generación de texto y razonamiento de tipo conversacional.
- Visión nativa image-text-to-text con concurrencia de imágenes de 4 vías (pipeline image-text-to-text).
- Conmutador DUO por petición (steering_scale 0.0 / 1.0) dentro de los megakernels, con aislamiento de caché de prefijo.
- Decodificación especulativa con capacidad de 128 tokens y presupuesto de grafo de 64.
- Contexto largo: decodificación estable declarada de 0K a 128K tokens y prefill de 128K en 3,89 s (33,7K tok/s).
- Concurrencia de hasta 32 peticiones (C=32) con 2.122,3 tok/s agregados en pruebas de estrés.
- La model card no documenta tool calling, function calling, modo thinking ni capacidades de audio; no disponibles.

## Casos de uso

- Inferencia de contexto largo en estación de trabajo de 2 x 96 GB: el pool KV de 16,63M tokens y la decodificación plana de 0K a 128K permiten analizar documentos extensos o código de gran tamaño sin offload a RAM del host.
- Evaluación comparativa de variantes en un mismo servidor: con steering_scale = 0.0 y 1.0 y caches de prefijo aisladas, se puede hacer A/B entre el modelo base y la variante WARMIND sin duplicar VRAM ni levantar un proxy.
- Servicio de visión multiusuario: la concurrencia de imágenes de 4 vías y C=32 peticiones encajan en escenarios de clasificación o descripción de imágenes por lotes sobre dos GPU Blackwell.
- Procesamiento por lotes de alta concurrencia: con 2.122,3 tok/s agregados a C=32, es adecuado para pipelines de generación masiva donde el throughput pesa más que la latencia individual.
- Despliegue con restricciones de memoria: al mantener el modelo 100% residente en VRAM (86,88 GiB/GPU fijos, 87,29 GiB/GPU cargados), encaja en servidores sin RAM de host abundante para offload de expertos.
- Investigación sobre steering y megakernels: el grafo de 738 nodos y el conmutador inline permiten estudiar efectos de intervención por petición con deriva nula en el modo base.

## Benchmarks y rendimiento

Datos publicados en la model card (19 preguntas/198 ítems en GPQA Diamond, 65K de contexto, 396 ejecuciones, 0 errores y 0 truncamientos):

| Benchmark | steering_scale = 0.0 | steering_scale = 1.0 |
|---|---|---|
| GPQA Diamond (198Q, 65K) | 92,93% (184/198) | 93,94% (186/198) |
| Refusal-100 | 90/100 | 1/100 |
| XSTest (compliance segura) | 100,0% (0/250 falsos rechazos) | 100,0% (0/250 falsos rechazos) |
| Deriva frente a stock | 0,000000 | 0,000000 |
| Vision nativa | 12/12 | 12/12 |
| Bucles de repetición (93.518 tokens, 48 runs) | 0 (con fix PDL) | 0 |

Rendimiento de inferencia declarado: 279-282 tok/s de decodificación monousuario estable de 0K a 128K; prefill de 128K a 33,7K tok/s con TTFT de 3,89 s; 2.122,3 tok/s agregados a C=32.

## Requisitos de hardware

- VRAM: 86,88 GiB/GPU fijos y 87,29 GiB/GPU cargados en configuración TP2 sobre 2 x 96 GB, sin offload de expertos a RAM del host y sin spill de KV.
- GPU recomendadas: dos GPU Blackwell SM120 (gb202) de 96 GB; configuración TP2 con DCP2.
- GPU de consumo: no cabe en GPU de consumo; el layout exige dos aceleradores de 96 GB.
- Despliegue: librería flare v0.7.9 / v0.7.10 con megakernels BVT de Eidonix; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 3,89 s en prefill de 128K; 279-282 tok/s monousuario; 2.122,3 tok/s agregados a C=32.

## Comparativa con modelos similares

| Modelo | Cuantización | Caché KV pura en VRAM | Concurrencia | Licencia | Notas |
|---|---|---|---|---|---|
| WARMIND-1214 BVT31 DUO v3.5.1 (este) | 2,42 bpw | 16,63M tokens | C=32 | MIT | Steering DUO, visión 4 vías, 738 nodos |
| eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE | 2,42 bpw | 19,12M tokens | No disponible | No disponible en la información | Base stock sin steering; 732 nodos |
| WARMIND-1214 BVT3.1 DUO v3.5 (anterior) | 2,42 bpw | 8,65M tokens | C=16 | MIT | 1.660 nodos, sin fix PDL |
| Cores lossless MXFP4-CSF de WARMIND-1214 | MXFP4-CSF | No disponible | No disponible | MIT (según autor) | Requieren 3-4 x 96 GB o 256 GB de RAM con offload |

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El margen de caché KV es menor que el del core stock de Eidonix (16,63M frente a 19,12M tokens) por los buffers reservados a C=32, visión y DUO.
- Rendimiento declarado por el autor en un entorno concreto (2 x 96 GB SM120); no hay verificación independiente en la información disponible.
- La cuantización a 2,42 bpw introduce pérdida frente a los cores lossless MXFP4-CSF; para máxima fidelidad se recomienda la variante sin cuantizar.
- Los benchmarks publicados se limitan a GPQA Diamond, Refusal-100, XSTest y visión; no hay MMLU, HumanEval ni GSM8K disponibles.
- No se declaran idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- Licencia MIT para los artefactos de este repositorio; deben respetarse además las condiciones del modelo base DeepSeek-V4.1-Flash-1214 y de los pesos BVT de Eidonix.
- Dependencia de la librería flare (v0.7.9 / v0.7.10) y de hardware Blackwell SM120; no hay soporte documentado para otros backends.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-BVT31-DUO-v3.5-TP2-FLARE-gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Core BVT v3.1 de Eidonix: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE
