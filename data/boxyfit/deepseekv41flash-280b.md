# BoxyFit/DeepSeekV41Flash-280B

## Resumen

DeepSeekV41Flash-280B es un paquete de cuantización publicado por BoxyFit sobre el checkpoint Groot-280B-A16B-261023 de GrootTeam, un derivado podado y refrescado de la familia DeepSeek V4.1 Flash. El modelo base es un transformer de mezcla de expertos (MoE) con 476,7 mil millones de parámetros totales en el header GGUF, de los cuales 16 mil millones se activan por token, y una longitud de contexto declarada de hasta 1.048.576 tokens (1M). BoxyFit no ha entrenado ni ajustado los pesos: solo distribuye el contenedor cuantizado y las notas de prueba.

La relevancia del paquete está en su estrategia de cuantización por roles (receta FIQ) y en el soporte de dos motores de inferencia: un contenedor `.basalt` propio y un GGUF plano para llama.cpp. Según las mediciones del autor, el pack cabe en una GPU consumer de 16 GB (RTX 5070 Ti) con 48 GB de RAM de sistema, alcanzando unos 21 tok/s en decodificación con el motor Basalt, y escala hasta unos 76-105 tok/s en una GPU Blackwell de 72 GB con contexto de 1M. El modelo incluye una capa de razonamiento que emite `reasoning_content` antes de `content`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con hyper-connections, capa de razonamiento y cabecera draft DSpark |
| Parametros totales | 476.664.407.664 (incluye tabla PLE de 196,9B valores) |
| Parametros activos | 16B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Receta FIQ: IQ2_XXS (expertos gate/up), IQ3_XXS (expertos down), IQ4_NL (tabla PLE), Q8_0 (denso), F32 (matrices hyper-connection), BF16 (compresor/indexador) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (contenedor Basalt, 211.676.412.855 bytes) y `.gguf` (201.063.366.368 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 476,7B parámetros totales y 16B activos por token. Incorpora una tabla PLE (probablemente *per-layer embeddings* o equivalente) de 196,9B valores, matrices de hyper-connection en F32, un compresor/indexador en BF16 y una cabecera draft DSpark entrenada para decodificación especulativa. El checkpoint procede de GrootTeam/Groot-280B-A16B-261023, descrito por el autor como una poda del 50 % de expertos con la tabla PLE reconstruida, derivada de deepseek-ai/DeepSeek-V4.1-Flash-1017.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. BoxyFit declara explícitamente que no ha entrenado, ajustado ni editado el modelo: solo cuantiza y empaqueta. La innovación técnica destacable del paquete es la cuantización por roles (distintos tipos de cuantización según el rol de cada tensor) y el contenedor `.basalt`, que integra modelo, cabecera DSpark y proyector mmproj en un único fichero con un *hot-expert tier* de 5,9 GB (15 de 192 expertos por capa) residente en GPU mientras el resto se transmite desde RAM.

## Capacidades

- Generación de texto conversacional con capa de razonamiento: el motor Basalt emite `reasoning_content` antes de `content`, por lo que los clientes deben recoger ambos campos.
- Razonamiento multi-paso (etiquetas think gestionadas por el motor, con razonamiento activado en las pruebas).
- Capacidades multimodales parciales: el contenedor incluye un proyector mmproj, aunque no se detallan las modalidades soportadas.
- Decodificación especulativa mediante la cabecera DSpark entrenada (no obstante, en esta cuantización aceptó 0 de 255 borradores, por lo que el autor recomienda `--spec 0`).
- Contexto largo de hasta 1M tokens con caché KV en fp8 (aproximadamente 1 GiB en el techo de 1M).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp vía GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente con contexto largo: el modelo gestiona conversaciones multi-turno de hasta 1M tokens con una caché KV fp8 de ~1 GiB, lo que permite mantener historiales extensos sin agotar VRAM.
- Análisis de documentos extensos: con 1M de contexto y prefill que escala hasta 4,4k tok/s en prompts de ~510k tokens, es adecuado para resumir o consultar contratos, informes o bases de código completas.
- Razonamiento asistido en local: la capa de razonamiento (`reasoning_content`) permite integrarlo en flujos donde se necesita justificación explícita antes de la respuesta final.
- Despliegue en estaciones de trabajo con GPU consumer: con 16 GB de VRAM y 48 GB de RAM de sistema (configuración 16V48D), el pack sirve a ~21 tok/s en decodificación, suficiente para asistentes interactivos en local.
- Investigación sobre cuantización MoE: el paquete sirve como referencia de prueba para evaluar recetas FIQ (IQ2_XXS/IQ3_XXS/IQ4_NL) y estrategias de *expert offloading* en llama.cpp y Basalt.
- Evaluación de motores de inferencia: el autor publica líneas de rendimiento comparando Basalt y llama.cpp sobre las mismas ponderaciones y la misma tarjeta, útil para decidir motor según presupuesto de memoria.
- Procesamiento por lotes de prompts largos en GPU Blackwell de 72 GB: con prefill de ~4,4k tok/s y decode de ~76 tok/s a 500k tokens de contexto, es viable para pipelines de análisis masivo de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta mediciones de rendimiento del motor:

| Escenario | Motor | Prefill | Decode |
|---|---|---|---|
| RTX 5070 Ti 16 GB + 48 GB RAM, 32k contexto | Basalt (`--kv fp8 --spec 0`) | 68 tok/s | 21,4 tok/s |
| RTX 5070 Ti 16 GB + 48 GB RAM | llama.cpp (`-ngl 99 --n-cpu-moe 999`) | 11,8 tok/s (512 tok) / 15,2 tok/s (2048 tok) | 8,07 tok/s |
| GPU Blackwell 72 GB, prompt de ~510k tokens | Basalt | 4.467 tok/s (TTFT 114,4 s) | 76,4 tok/s |
| GPU Blackwell 72 GB, prompt corto | Basalt | no disponible | 92-105 tok/s |
| GPU Blackwell 72 GB, 16k contexto | Basalt | 4,1k tok/s (prompt 16,4k) | 76,6 tok/s |

Escalado de prefill en la GPU de 72 GB según tamaño de prompt: 866 tok → 1,1k tok/s; 2.200 tok → 1,4k tok/s; 3.900 tok → 2,1k tok/s; 8.200 tok → 3,1k tok/s; 16.400 tok → 4,1k tok/s. El autor advierte que son peticiones en vivo, no un benchmark de protocolo fijo.

## Requisitos de hardware

- VRAM mínima: 16 GB de VRAM más 48 GB de RAM de sistema (configuración 16V48D). Con 32 GB de RAM el modelo arranca pero cae a ~8 tok/s; 48 GB es el suelo medido.
- GPU recomendadas: RTX 5070 Ti (16 GB, sm_120) para el modo mínimo; RTX PRO Blackwell o RTX 50-series para Basalt (requiere sm_120); GPU Blackwell de 72 GB para el modo de alto rendimiento.
- En consumer GPU: sí cabe en tarjetas de 16 GB con *expert streaming* desde RAM; llama.cpp usa 9,4 GB de los 16 GB con `--n-cpu-moe 999` y deja ~7 GB sin usar, mientras Basalt aprovecha ese espacio con el *hot-expert tier*.
- Opciones de despliegue: Basalt (`basalt serve ... --max-context 1048576 --kv fp8 --spec 0`) y llama.cpp (`-ngl 99 --n-cpu-moe 999`, flash-attn, KV q8_0).
- Latencia y throughput: ver tabla de benchmarks; TTFT de ~114-116 s para prompts de ~510k tokens en la GPU de 72 GB; decode de 21,4 tok/s en 16 GB y 76-105 tok/s en 72 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoxyFit/DeepSeekV41Flash-280B (este pack) | 476,7B | 16B | 1M | MIT | Hugging Face (2.377 descargas) |
| GrootTeam/Groot-280B-A16B-261023 | ~280B (denominación) | 16B | no disponible | no disponible | Hugging Face (checkpoint base) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | MIT (según license_link) | Hugging Face (modelo fuente) |

No se dispone de datos de rendimiento comparativo entre estos tres modelos en la información proporcionada.

## Limitaciones y advertencias

- El paquete es una cuantización agresiva (IQ2_XXS/IQ3_XXS en expertos) de un checkpoint ya podado al 50 % de expertos, por lo que la calidad puede degradarse respecto al modelo original; el autor lo describe como referencia de prueba, no como afirmación final de calidad.
- La decodificación especulativa con la cabecera DSpark aceptó 0 de 255 borradores en esta cuantización; usar `--spec 0` salvo que se esté depurando.
- Los clientes que solo lean el campo `content` verán respuestas parciales: es obligatorio recoger también `reasoning_content`.
- El motor Basalt exige GPU sm_120 (RTX PRO Blackwell o RTX 50-series) para su tarjeta principal.
- El GGUF está repackado con offsets contiguos para que el loader de llama.cpp lo acepte; no es un GGUF estándar generado por las herramientas habituales.
- Licencia MIT heredada del modelo fuente DeepSeek, pero el checkpoint Groot es un derivado de terceros: el repositorio no ostenta la propiedad de los pesos.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Sesgos y riesgo de alucinación: no disponible en la información proporcionada.
- En el modo de 16 GB, llama.cpp usa solo 9,4 GB de VRAM y la GPU queda al 5-15 % de utilización porque la decodificación espera al streaming de expertos desde CPU.

## Enlaces

- Hugging Face: https://huggingface.co/BoxyFit/DeepSeekV41Flash-280B
- Modelo base (GrootTeam): https://huggingface.co/GrootTeam/Groot-280B-A16B-261023
- Modelo fuente (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Licencia del modelo fuente: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
