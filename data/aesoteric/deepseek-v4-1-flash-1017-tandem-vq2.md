# aesoteric/DeepSeek-V4.1-Flash-1017-Tandem-VQ2

## Resumen

DeepSeek-V4.1-Flash-1017-Tandem-VQ2 es una cuantizacion de 2 bits en formato VQ2 (vector-quantized) del modelo DeepSeek-V4.1-Flash, publicada por el usuario aesoteric. El modelo base es un MoE (mixture of experts) de DeepSeek con 127.460.775.394 parametros totales, segun los tensores safetensors del repositorio. La publicacion aplica una capa de "abliteration" (eliminacion de rechazos) sobre los pesos densos, comercializada como version "uncensored", y empaqueta los expertos MoE en un layout vectorizado de 2 bits pensado para servir el modelo en una sola GPU con expertos transmitidos desde RAM.

El objetivo declarado es ejecutar un modelo de clase frontier de forma local en GPUs NVIDIA asequibles (Ampere sm_86, Hopper sm_90, Blackwell sm_100 y sm_120) mediante el runtime `aesoteric-labs/tandem`, con cache KV paginada de hasta 1M de tokens de contexto. El repositorio ocupa 313,6 GB (el autor indica ~292 GB de descarga) y requiere 192 GiB o mas de RAM de sistema para fijar los planos de expertos VQ2 en memoria del host.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion agresiva (2 bits vectorizados) aplicada a un MoE de gran tamano; por otro, es un ejemplo de publicacion derivada con modificaciones de alineamiento y un runtime propietario, lo que plantea cautelas claras para uso en produccion. No hay descargas ni likes registrados en el momento de la consulta, y la model card no aporta datos de benchmarks, idiomas ni composicion del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, segun tags `moe` y `deepseek_v41`; detalles de capas no disponibles |
| Parametros totales | 127.460.775.394 (127,46 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (1M) segun la model card, con cache KV paginada en el runtime Tandem; ejemplo de configuracion con MAX_LEN=262144 |
| Tipos de cuantizacion | VQ2 (vector-quantized de 2 bits) en planos de expertos; pesos densos en 8-bit/fp8 segun tags; el autor menciona FP4_TOP como parametro del runtime |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tags), con layout VQ2 propietario para expertos |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash |
| Tamano del repositorio | 313,6 GB (el autor indica ~292 GB de descarga) |
| Modificaciones | Abliteration `pqhaz` / `OBLITERATUS` sobre los pesos densos (version "uncensored") |
| Runtime recomendado | `aesoteric-labs/tandem` (Docker) |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo MoE de la familia DeepSeek-V4.1, con 127,46 mil millones de parametros totales almacenados en safetensors. No se dispone del numero de parametros activos por token, del numero de expertos, de la profundidad ni de los detalles de atencion (si usa atencion lineal, MLA u otra variante). El modelo base es DeepSeek-V4.1-Flash, pero la model card no reproduce la arquitectura original ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La innovacion tecnica de esta publicacion es el formato VQ2: los planos de expertos se cuantizan a 2 bits mediante cuantizacion vectorial, lo que permite mantener los expertos en RAM del host (132,45 GiB de planos VQ2) y transmitirlos a la GPU bajo demanda, mientras las capas densas se sirven en 8 bits/fp8. El runtime Tandem gestiona el streaming de expertos, una cache KV paginada unificada y, opcionalmente, tablas "Engram" transmitidas desde disco (`ENGRAM=files`) o cargadas en RAM (`ENGRAM=ram`). Sobre los pesos densos se aplico abliteration, una tecnica de edicion de pesos que elimina direcciones de rechazo, lo que produce el comportamiento "uncensored" anunciado. No hay informacion sobre el proceso de cuantizacion (calibracion, tamano de codebook, error de reconstruccion).

## Capacidades

- Generacion de texto autoregresiva, segun el pipeline `text-generation`.
- Razonamiento y codigo: heredados del modelo base DeepSeek-V4.1-Flash, aunque la model card no detalla tareas concretas.
- Contexto largo: el runtime permite configurar MAX_LEN hasta 1.048.576 tokens con cache KV paginada.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Modo "uncensored": los pesos densos han sido ablacionados para reducir rechazos, lo que cambia el perfil de comportamiento respecto al modelo base.
- Inferencia local en una sola GPU con expertos en RAM, orientada a estaciones de trabajo.

## Casos de uso

- Servicio local de contexto largo: con MAX_LEN configurable hasta 1M tokens, el modelo puede procesar documentos extensos (expedientes, codigo fuente de repositorios completos) en una unica pasada, siempre que se ajusten BASE_GB y KV_GB a la memoria disponible.
- Investigacion sobre cuantizacion extrema: el pack VQ2 permite estudiar la degradacion de calidad de un MoE de 127 B a 2 bits por experto frente al modelo base en fp8 o bf16, comparando salidas en tareas controladas.
- Evaluacion de abliteration: util para medir el efecto de la eliminacion de direcciones de rechazo sobre seguridad, sesgos y utilidad, en un entorno aislado y con supervision.
- Prototipado en estacion de trabajo: con una RTX PRO 6000 de 96 GiB y 214 GiB de RAM, segun el ejemplo del autor, se puede levantar un endpoint compatible con la API de Tandem para pruebas internas sin depender de la nube.
- Generacion de codigo en pipelines internos: si el modelo base conserva las capacidades de codigo de DeepSeek-V4.1, puede integrarse en flujos de revision o generacion de parches, aunque la falta de datos de benchmarks impide garantizar calidad.
- Experimentos de serving con streaming de expertos: el runtime Tandem y el layout VQ2 sirven como banco de pruebas para arquitecturas de inferencia que combinan VRAM y RAM del host, midiendo latencia y throughput con NUM_SEQS y STEP_T configurables.
- Analisis de documentos confidenciales on-premise: al ejecutarse localmente, evita enviar datos a APIs externas, condicion adecuada para entornos con requisitos de residencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones numericas con el modelo base, y tampoco se aportan medidas de latencia o throughput del runtime Tandem.

## Requisitos de hardware

- Almacenamiento: ~292 GB de SSD NVMe rapido (repositorio de 313,6 GB).
- RAM de sistema: 192 GiB o mas recomendados para fijar los 132,45 GiB de planos de expertos VQ2; hosts con menos RAM pueden usar `RAM_GB=<n>`.
- GPU: NVIDIA Ampere (sm_86), Hopper (sm_90) o Blackwell (sm_100 / sm_120). Ejemplos del autor: 1x RTX PRO 6000 de 96 GiB con `BASE_GB=56 KV_GB=8 MAX_LEN=262144 NUM_SEQS=16`; 1x H200 con `BASE_GB=90 KV_GB=12 MAX_LEN=1048576`; 3x RTX A6000 (sm_86).
- VRAM estimada: depende de `BASE_GB` y `KV_GB`; con la configuracion de ejemplo para RTX PRO 6000 se reservan 56 GiB de base y 8 GiB de cache KV, es decir, 64 GiB de VRAM.
- GPU de consumo: no cabe en GPUs consumer convencionales (RTX 4090 de 24 GiB) segun los ejemplos; el autor menciona "smaller workstation GPU examples" sin detallarlos.
- Despliegue: exclusivamente mediante el runtime `aesoteric-labs/tandem` en Docker; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, pese al tag `vllm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Tandem-VQ2 | 127,46 B (MoE) | hasta 1M (runtime) | VQ2 expertos + 8-bit densos | MIT | Hugging Face, runtime Tandem |
| DeepSeek-V4.1-Flash (base) | no disponible en esta ficha | no disponible | original (no disponible) | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V3 / R1 (referencia de familia) | ~671 B (MoE) | 128K aprox. | bf16, fp8, GGUF | MIT / licencia de modelo | Hugging Face |

La comparacion con el modelo base es la mas directa: este pack reduce el peso en disco y VRAM a costa de cuantizar los expertos a 2 bits y de modificar los pesos densos con abliteration, lo que lo aleja del modelo original en comportamiento. No se dispone de datos de rendimiento para cuantificar la perdida de calidad. Frente a otros MoE grandes de la familia DeepSeek, el atractivo es el despliegue en una sola GPU con RAM de host, pero la falta de soporte en runtimes estandar y la ausencia de benchmarks limitan la comparacion objetiva.

## Limitaciones y advertencias

- La cuantizacion VQ2 a 2 bits en los expertos puede degradar la calidad de forma significativa; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- La abliteration sobre los pesos densos elimina mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inseguro sin filtros, lo que lo desaconseja para aplicaciones orientadas al publico sin capas de moderacion externas.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin informacion de alineamiento posterior, se heredan los sesgos del entrenamiento original.
- Riesgo de alucinacion no evaluado; sin benchmarks no se puede estimar la fiabilidad factual.
- Idiomas soportados no disponibles; el comportamiento multilingue es incierto.
- El contexto de 1M depende del runtime y de la VRAM/RAM disponibles; configuraciones menores reducen MAX_LEN.
- Dependencia de un runtime propietario (`aesoteric-labs/tandem`) y de un formato VQ2 no estandar; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, pese al tag `vllm`.
- La licencia MIT se hereda del modelo base, pero conviene verificar los terminos del modelo DeepSeek original y del runtime antes de un uso comercial.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026; la madurez y el mantenimiento del proyecto no estan contrastados.
- El ejemplo de la model card promociona un servicio de API de pago (aesoteric.ai); la ficha no avala ni verifica ese servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1017-Tandem-VQ2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Runtime Tandem (aesoteric-labs): https://github.com/aesoteric-labs/tandem
- Runtime Tandem (ewhacc): https://github.com/ewhacc/tandem
- Servicio promocionado por el autor: https://aesoteric.ai
