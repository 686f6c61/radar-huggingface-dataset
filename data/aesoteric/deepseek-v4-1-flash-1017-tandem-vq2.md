# aesoteric/DeepSeek-V4.1-Flash-1017-Tandem-VQ2

## Resumen

DeepSeek-V4.1-Flash-1017-Tandem-VQ2 es una cuantizacion de 2 bits en formato VQ2 (vector-quantized) del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario aesoteric. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por DeepSeek, y esta version concreta reempaqueta los planos de expertos en un layout vectorial de 2 bits para permitir su servicio local en GPUs NVIDIA de gama profesional, con streaming de expertos desde RAM y decodificacion especulativa DFly2.

La publicacion incluye ademas pesos densos "uncensored" mediante la tecnica de ablacion `pqhaz` / `OBLITERATUS`, orientada a eliminar rechazos en las respuestas. El runtime asociado, `aesoteric-labs/tandem`, expone una API compatible con OpenAI y soporta cache KV paginada unificada de hasta 1M de tokens de contexto. El repositorio ocupa 313,6 GB en disco y esta pensado para equipos con al menos 192 GiB de RAM y GPUs Ampere, Hopper o Blackwell.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion extrema (2 bits) sobre un modelo frontera de tipo MoE, con un enfoque de despliegue hibrido GPU+RAM. No obstante, la informacion publicada es escasa en cuanto a especificaciones del modelo base, datos de entrenamiento y resultados de benchmarks, por lo que muchos campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con layout VQ2 de 2 bits en los planos de expertos |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (1M) segun el runtime Tandem con cache KV paginada unificada |
| Tipos de cuantizacion | VQ2 (vector quantization de 2 bits) para expertos; pesos densos en 8 bits / fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio con pesos en safetensors; runtime propio Tandem) |

## Arquitectura y entrenamiento

El modelo base, DeepSeek-V4.1-Flash-1017, es un transformer de mezcla de expertos (MoE) de DeepSeek. Esta publicacion no entrena el modelo desde cero: aplica una cuantizacion vectorial de 2 bits (VQ2) sobre los planos de expertos y conserva los pesos densos en 8 bits / fp8. Ademas, los shards densos han sido sometidos a una ablacion "uncensored" mediante las tecnicas `pqhaz` / `OBLITERATUS`, que elimina comportamientos de rechazo en las respuestas.

El runtime `aesoteric-labs/tandem` implementa streaming de expertos desde RAM o disco (parametros `ENGRAM=ram` o `ENGRAM=files`), decodificacion especulativa DFly2 (`SPEC_METHOD=dfly2`) y cache KV paginada unificada que permite contextos de hasta 1M de tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Razonamiento de varios pasos y soporte de contexto largo (hasta 1M tokens con el runtime Tandem).
- Servicio local con streaming de expertos, adecuado para despliegues en una o varias GPUs.
- Decodificacion especulativa DFly2 para acelerar la generacion.
- Pesos densos "uncensored" que eliminan rechazos en las respuestas.
- Compatibilidad con GPUs NVIDIA Ampere (`sm_86`), Hopper (`sm_90`) y Blackwell (`sm_100` / `sm_120`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local de un modelo frontera en una unica GPU profesional: con una RTX PRO 6000 (96 GiB) y 192+ GiB de RAM, el runtime Tandem permite servir el modelo con contexto de 262.144 tokens y 16 secuencias concurrentes, util para equipos que necesitan privacidad de datos sin depender de APIs externas.
- Analisis de documentos extensos: la cache KV paginada unificada de hasta 1M tokens permite procesar libros, expedientes o bases de codigo completas en una sola peticion, algo inviable en modelos con ventanas de 8K-32K.
- Investigacion sobre cuantizacion extrema: el layout VQ2 de 2 bits sobre expertos MoE sirve como caso de estudio para medir la degradacion de calidad frente a cuantizaciones de 4 u 8 bits en tareas de razonamiento.
- Despliegue en estaciones de trabajo con multiples GPUs: la configuracion documentada para 3x RTX A6000 (`sm_86`) permite servir el modelo en hardware de gama profesional no necesariamente de ultima generacion, reduciendo el coste de infraestructura.
- Generacion de contenido sin restricciones editoriales: los pesos ablacionados estan orientados a aplicaciones donde se requiere ausencia de rechazos, como escritura creativa o simulacion de personajes, siempre con las salvaguardas legales y eticas correspondientes.
- Evaluacion comparativa de runtimes de inferencia: DFly2 y el streaming de expertos permiten medir throughput y latencia frente a vLLM, llama.cpp u otras soluciones en el mismo hardware.
- API compatible con OpenAI para integracion en pipelines existentes: el endpoint `/v1/chat/completions` permite sustituir un proveedor externo por el servicio local sin reescribir el codigo cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 292 GiB (~314 GB) en SSD NVMe rapido. Las tablas Engram pueden transmitirse desde disco (`ENGRAM=files`) o cargarse en RAM (`ENGRAM=ram`).
- RAM del sistema: 192+ GiB recomendados para fijar los aproximadamente 132 GiB de planos de expertos VQ2 en memoria host; en equipos con menos RAM puede ajustarse `RAM_GB=<n>`.
- GPU: NVIDIA Ampere (`sm_86`), Hopper (`sm_90`) o Blackwell (`sm_100` / `sm_120`).
- Configuracion de ejemplo: 1x RTX PRO 6000 (96 GiB, `sm_120`) + 192+ GiB de RAM, con `FP4_TOP=0 BASE_GB=56 KV_GB=8 MAX_LEN=262144 NUM_SEQS=16 STEP_T=32`.
- Configuracion de contexto completo: 1x H200 para contexto de 1M segun el README de Tandem.
- Configuracion multi-GPU: 3x RTX A6000 (`sm_86`).
- Opciones de despliegue: runtime `aesoteric-labs/tandem` (imagen Docker propia, API compatible con OpenAI). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato VQ2.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Tandem-VQ2 (esta ficha) | no disponible | hasta 1M (runtime Tandem) | VQ2 (2 bits) en expertos, 8 bits/fp8 en densos | MIT | Hugging Face, runtime Tandem |
| DeepSeek-V4.1-Flash (modelo base) | no disponible | no disponible | pesos originales | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente en la documentacion proporcionada para establecer una comparativa con modelos de terceros de la misma categoria. Se recomienda consultar la model card del modelo base para obtener sus especificaciones originales.

## Limitaciones y advertencias

- La cuantizacion a 2 bits (VQ2) puede degradar la calidad de las respuestas frente a los pesos originales; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Los pesos densos han sido ablacionados para eliminar rechazos ("uncensored"), lo que implica que el modelo puede generar contenido inapropiado, ofensivo o inseguro sin filtros propios; es responsabilidad del desplegador aplicar salvaguardas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la cuantizacion.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio (313,6 GB), que incluye pesos cuantizados y tablas Engram.
- No se dispone de informacion sobre sesgos conocidos ni sobre el rendimiento por idioma.
- La licencia MIT permite uso comercial, pero el modelo base y las tecnicas de ablacion pueden estar sujetos a condiciones adicionales que conviene revisar en `LICENSE` y `DEEPSEEK_README.md`.
- El despliegue requiere hardware especifico (GPUs NVIDIA Ampere o superiores y 192+ GiB de RAM) y el runtime propietario Tandem; no es compatible con stacks de inferencia habituales como vLLM o llama.cpp.
- El modelo se publico en diciembre de 2026 y cuenta con 63 descargas y 1 like, por lo que su validacion por la comunidad es practicamente inexistente.
- La model card incluye enlaces promocionales a un servicio de API de pago; conviene tratarlos como material comercial y no como documentacion tecnica neutral.

## Enlaces

- Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1017-Tandem-VQ2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Runtime Tandem (aesoteric-labs): https://github.com/aesoteric-labs/tandem
- Formato Tandem (ewhacc): https://github.com/ewhacc/tandem
- Servicio API Aesoteric: https://aesoteric.ai
