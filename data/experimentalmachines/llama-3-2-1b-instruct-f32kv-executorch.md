# experimentalmachines/Llama-3.2-1B-Instruct-f32kv-ExecuTorch

## Resumen

Llama-3.2-1B-Instruct-f32kv-ExecuTorch es una distribucion cuantizada y empaquetada para ExecuTorch del modelo meta-llama/Llama-3.2-1B-Instruct (revision `9213176726f5`), publicada por experimentalmachines. El objetivo es ejecutar el modelo en el CPU de un telefono Android mediante el backend XNNPACK, con una cache KV en punto flotante de 32 bits (fp32) y pesos cuantizados a 4 bits (esquema 8da4w con GPTQ). Los archivos `.pte` incluidos cubren ventanas de contexto de 2k, 4k, 8k, 16k y 32k tokens, con tamanos de entre 0,96 GB y 0,98 GB.

La relevancia de esta publicacion es que forma parte de un estudio comparativo sobre el impacto de la cache KV en int8 frente a fp32 en aplicaciones Android reales. Los archivos corresponden exactamente a los usados en el experimento "The 8-bit KV cache in two Android apps", verificados por SHA-256 contra los del telefono, lo que permite reproducir las mediciones de velocidad, memoria y fidelidad de distribucion. El modelo base es un transformer denso de 1.230 millones de parametros, con capacidad de generacion de texto y modo instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, modelo base meta-llama/Llama-3.2-1B-Instruct) |
| Parametros totales | 1.230 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens segun archivo `.pte` |
| Tipos de cuantizacion | Pesos a 4 bits con esquema 8da4w y GPTQ; cache KV en fp32 (32 bits) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.2 (derivado cuantizado de meta-llama/Llama-3.2-1B-Instruct, mismos terminos) |
| Formato de pesos | `.pte` (ExecuTorch), backend XNNPACK para CPU |
| Ventana de contexto | Hasta 32.768 tokens (archivo de 32k) |
| Tamano por archivo | 0,96 GB (2k, 4k, 8k), 0,97 GB (16k), 0,98 GB (32k) |
| Runtime | ExecuTorch 1.5.1, con custom ops LLM y kernels cuantizados |
| Plataforma objetivo | Android, CPU (XNNPACK) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Llama 3.2, en su variante Instruct de 1.230 millones de parametros. Esta ficha no aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no se detalla aqui. La innovacion tecnica de esta distribucion es el empaquetado para ExecuTorch con pesos cuantizados a 4 bits (8da4w-GPTQ) y cache KV en fp32, con cinco variantes de ventana de contexto que comparten los mismos codigos de peso.

La model card indica que los archivos se construyeron con ExecuTorch 1.5.1 y que, para ejecutarlos fuera de ExecuServe u OpenWeights, el runtime necesita las custom ops LLM de ExecuTorch y sus kernels cuantizados. El modelo base se distribuye bajo licencia Llama 3.2 y esta derivacion mantiene los mismos terminos, con los archivos `LICENSE.txt`, `USE_POLICY.md` y `NOTICE` incluidos.

## Capacidades

- Generacion de texto en modo instruct (modelo base Llama-3.2-1B-Instruct).
- Ejecucion en dispositivo (on-device) en CPU de Android mediante XNNPACK, sin GPU ni aceleradores dedicados.
- Ventanas de contexto configurables de 2k a 32k tokens, seleccionables por archivo `.pte`.
- Cuantizacion de pesos a 4 bits para reducir huella de memoria en telefono.
- Cache KV en fp32, pensada para comparar fidelidad frente a la variante int8 del mismo estudio.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; deben asumirse las del modelo base Llama-3.2-1B-Instruct, no verificadas aqui.

## Casos de uso

- Inferencia local en telefono Android: ejecutar un LLM instruct de 1B en CPU con XNNPACK, sin conexion a red, usando los archivos `.pte` de 0,96-0,98 GB y la app ExecuServe o el runtime OpenWeights.
- Estudio comparativo de cache KV: reproducir el experimento de la model card comparando estos archivos fp32 con los de cache int8 (experimentalmachines/Llama-3.2-1B-Instruct-q8kv-ExecuTorch) en velocidad de escritura/lectura, memoria y recall.
- Evaluacion de fidelidad numerica: usar los archivos de 2k para medir KL y tasa de coincidencia del primer token frente al modelo fp32 de Hugging Face, segun la metodologia del autor (141 prompts retenidos, 1143 tokens).
- Asistentes ligeros offline: tareas de generacion de texto corto en dispositivo donde no se quiere depender de la nube, con ventanas de 2k-8k para mantener latencias de 7,5-18 tok/s en el hardware medido.
- Pruebas de integracion en pipelines Android: validar el runtime ExecuTorch con custom ops LLM y kernels cuantizados en un dispositivo real antes de desplegar en produccion.
- Benchmarking de hardware movil: usar los archivos de 16k y 32k para medir el coste de memoria (hasta 3118 MB en fp32 en el dispositivo del estudio) y la caida de throughput con ventanas largas.
- Reproducibilidad de experimentos: los archivos coinciden por SHA-256 con los registrados en el telefono del estudio, lo que permite replicar las mediciones publicadas.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son mediciones de velocidad, memoria y fidelidad de distribucion en un POCO X8 Pro Max (Dimensity 9500s, 12 GB), ExecuServe 0.1.2, solo CPU, con la ventana casi llena. Cada velocidad es la mediana de cuatro prompts emparejados; el recall es sobre seis prompts.

| Ventana | Escritura tok/s (32-bit / 8-bit) | Ganancia | Ganancia lectura | Recall de 6 (32-bit / 8-bit) | Memoria MB (32-bit / 8-bit) |
|---|---|---|---|---|---|
| 2k | 18,0 / 24,5 | 1,36x | 1,07x | 6 / 6 | no registrada |
| 4k | 12,9 / 20,7 | 1,60x | 1,05x | 5 / 5 | 1322 / 1134 |
| 8k | 7,5 / 13,1 | 1,75x | 1,08x | 3 / 3 | 1577 / 1203 |
| 16k | 3,3 / 7,6 | 2,31x | 1,10x | 2 / 2 | 2071 / 1325 |
| 32k | 1,4 / 4,0 | 2,89x | 1,13x | 6 / 6 | 3118 / 1612 |

Calidad medida en los dos archivos de 2k (mismos codigos de peso, cache int8 y fp32) frente al modelo fp32 de Hugging Face, en x86 con ExecuTorch 1.5.1: 141 prompts retenidos (primer token) y 1143 tokens a lo largo de las respuestas del modelo fp32. KL se calcula respecto al modelo fp32; menor es mejor. Las ventanas mas largas comparten los mismos pesos y no se evaluaron por separado.

| Metrica | Cache int8 | Cache fp32 |
|---|---|---|
| Retenidos: primer token de fp32 conservado | 91,5% | 92,9% |
| Retenidos: KL medio | 0,166 | 0,161 |
| A lo largo de respuestas: token de fp32 conservado | 95,2% | 94,9% |
| A lo largo de respuestas: KL medio | 0,091 | 0,095 |

El autor advierte que son mediciones de primera eleccion y de distribucion sobre un conjunto pequeno, no de precision en tareas.

## Requisitos de hardware

- Inferencia en CPU de telefono Android con XNNPACK; el estudio uso un POCO X8 Pro Max (Dimensity 9500s, 12 GB de RAM).
- Tamano de archivo: 0,96-0,98 GB por `.pte` segun ventana (2k-32k).
- Memoria en dispositivo medida con cache fp32: 1322 MB a 4k, 1577 MB a 8k, 2071 MB a 16k y 3118 MB a 32k. Con cache int8: 1134, 1203, 1325 y 1612 MB respectivamente (2k no registrada).
- No se documentan requisitos de VRAM para GPU ni GPU recomendadas; el despliegue descrito es solo CPU.
- No cabe en el sentido de "consumer GPU" en el estudio: no se probo GPU. En telefono cabe en un dispositivo con 12 GB de RAM a partir de 4k; a 32k con fp32 requiere unos 3,1 GB solo para el modelo y la cache.
- Opciones de despliegue: ExecuServe 0.1.2 y OpenWeights (github.com/ExperimentalMachines/openweights). Fuera de esas herramientas, el runtime necesita las custom ops LLM de ExecuTorch y sus kernels cuantizados, con ExecuTorch 1.5.1.
- Throughput medido con cache fp32: 18,0 tok/s a 2k, 12,9 a 4k, 7,5 a 8k, 3,3 a 16k y 1,4 a 32k. Con cache int8: 24,5, 20,7, 13,1, 7,6 y 4,0 tok/s. No se reporta latencia por token separada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-f32kv-ExecuTorch (este) | 1.230 M | 2k-32k por archivo | `.pte`, ExecuTorch, XNNPACK CPU | llama3.2 | Cache KV fp32, pesos 4 bits 8da4w-GPTQ |
| Llama-3.2-1B-Instruct-q8kv-ExecuTorch | 1.230 M | 2k-32k por archivo | `.pte`, ExecuTorch, XNNPACK CPU | llama3.2 | Mismos pesos, cache KV int8; 1,36x-2,89x mas rapido en escritura y hasta 1612 MB a 32k |
| Llama-3.2-1B-Instruct-ExecuTorch (release estandar del autor) | 1.230 M | no disponible | `.pte`, ExecuTorch | llama3.2 | Pesos de 4 bits resueltos por separado; no es el archivo de comparacion del estudio |
| meta-llama/Llama-3.2-1B-Instruct (base) | 1.230 M | 128k en el modelo base (no verificado aqui) | safetensors, fp32/bf16 | llama3.2 | Referencia de fidelidad en el estudio; no ejecutable en telefono a ese tamano |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; hereda los del modelo base Llama-3.2-1B-Instruct.
- Riesgo de alucinacion: no evaluado en la model card. Las metricas publicadas son de fidelidad de distribucion (KL y coincidencia de token) sobre un conjunto pequeno, no de precision en tareas.
- Limitaciones de contexto: cada archivo `.pte` fija una ventana (2k, 4k, 8k, 16k o 32k); no hay una unica ventana adaptable. El recall de 6 prompts cae a 3/6 a 8k y 2/6 a 16k en el dispositivo medido, aunque el autor advierte que con seis prompts un solo acierto mueve mucho el resultado.
- Idiomas soportados: no disponibles en la informacion proporcionada; conviene verificar el soporte multilingue del modelo base.
- Restricciones de licencia: licencia llama3.2, con los archivos `LICENSE.txt`, `USE_POLICY.md` y `NOTICE` incluidos; el uso comercial y las restricciones aplicables son las de la licencia Llama 3.2 del modelo base.
- Caveat de produccion: el rendimiento a 16k y 32k con cache fp32 cae a 3,3 y 1,4 tok/s en el hardware del estudio, y la memoria llega a 3118 MB a 32k. Para ventanas largas, la variante int8 es entre 1,75x y 2,89x mas rapida en escritura con menor memoria.
- Dependencia de runtime: fuera de ExecuServe u OpenWeights se requieren las custom ops LLM de ExecuTorch y kernels cuantizados; no es un `.pte` generico para cualquier runtime.
- Repositorio con 12 descargas y 0 likes en el momento de la consulta; es un artefacto de estudio, no un release con soporte garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/Llama-3.2-1B-Instruct-f32kv-ExecuTorch
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Variante con cache KV int8: https://huggingface.co/experimentalmachines/Llama-3.2-1B-Instruct-q8kv-ExecuTorch
- Release estandar del autor: https://huggingface.co/experimentalmachines/Llama-3.2-1B-Instruct-ExecuTorch
- Experimento del autor: https://experimentalmachines.org/experiments/kv-cache-apps/
- Runtime OpenWeights: https://github.com/ExperimentalMachines/openweights
