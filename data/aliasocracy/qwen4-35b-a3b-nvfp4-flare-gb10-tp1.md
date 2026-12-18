# aliasocracy/Qwen4-35B-A3B-NVFP4-Flare-GB10-TP1

## Resumen

Qwen4-35B-A3B-NVFP4-Flare-GB10-TP1 es un "runtime core" preparado por el usuario aliasocracy para el motor de inferencia Hyperflare (`flare`) de NVIDIA, construido a partir del checkpoint cuantizado local-inference-lab/Qwen4-35B-A3B-NVFP4. No es un modelo entrenado desde cero, sino un empaquetado optimizado para ejecutar el modelo base Qwen4-35B-A3B (arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador) en hardware NVIDIA DGX Spark con GPU GB10 (`sm_121`).

El paquete esta orientado a despliegue local en un unico dispositivo con tensor parallel TP=1, una longitud de contexto declarada de 1.048.576 tokens, chunk de prefill de 4.096 tokens, hasta 32 peticiones concurrentes y decodificacion especulativa con anchos de 1 a 6. Su relevancia radica en que ofrece pesos y configuracion verificables criptograficamente (firma Ed25519) para un modelo MoE de gran contexto sobre hardware de escritorio de NVIDIA, un escenario historicamente limitado por VRAM y ancho de banda.

La licencia declarada es Apache 2.0 y el repositorio ocupa 45,1 GB, con un payload de 42,0 GiB distribuido en 48 blobs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura del modelo base Qwen4-35B-A3B; detalles de capas no disponibles |
| Parametros totales | 35.000 millones (segun identificador Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (segun identificador Qwen4-35B-A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits de NVIDIA en el checkpoint base); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Payload propietario de Hyperflare (42,0 GiB en 48 blobs) con verificacion Ed25519; safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts de 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce del identificador. El checkpoint base ha sido cuantizado a NVFP4, un formato de punto flotante de 4 bits disenado por NVIDIA para acelerar la inferencia en sus GPU manteniendo precision razonable. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

El paquete Flare anade una capa de runtime especifica para GB10 (`sm_121`) con tensor parallel de un solo rango, prefill en bloques de 4.096 tokens, soporte para 32 peticiones concurrentes y decodificacion especulativa configurable con anchos de 1 a 6. La integridad del payload se garantiza mediante firma Ed25519 con huella `dc259b77079e483dca2e23214648330e383bfa25c159d0c57763b3189f4b52b2`, verificada por `flare` antes de descargar los blobs de pesos.

## Capacidades

- Generacion de texto autoregresiva con contexto largo de hasta 1.048.576 tokens.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan resultados especificos.
- Decodificacion especulativa con anchos de 1 a 6 para reducir la latencia en generacion.
- Servicio concurrente de hasta 32 peticiones simultaneas mediante el runtime Flare.
- Prefill en chunks de 4.096 tokens, adecuado para prompts extensos.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en DGX Spark: el paquete esta disenado para ejecutarse con `flare run` en un unico dispositivo GB10 con TP=1, lo que permite desplegar un MoE de 35.000 millones de parametros en hardware de escritorio de NVIDIA sin cluster.
- Analisis de documentos extensos: el contexto de 1.048.576 tokens permite cargar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, con prefill en bloques de 4.096 tokens para gestionar prompts masivos.
- Asistentes de codigo en estacion local: el modelo base Qwen4-35B-A3B esta orientado a generacion de codigo; ejecutado en local evita enviar codigo propietario a servicios en la nube.
- Servicio multiusuario de baja concurrencia: con hasta 32 peticiones concurrentes, puede atender un pequeno equipo de desarrollo mediante una API compatible con el runtime Flare.
- Prototipado de agentes con contexto largo: la combinacion de contexto de un millon de tokens y decodificacion especulativa permite mantener historiales de conversacion extensos y reducir la latencia de respuesta.
- Evaluacion de cuantizacion NVFP4: util para investigadores que quieran medir la degradacion de calidad de NVFP4 frente a BF16/FP8 en un MoE de 35B sobre GB10.
- Reproducibilidad y cadena de suministro: la firma Ed25519 y el manifiesto `publisher.json` permiten verificar la integridad de los pesos antes de desplegarlos en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: NVIDIA DGX Spark con GPU GB10 (`sm_121`), rama `gb10` del runtime Hyperflare.
- Tamano del payload: 42,0 GiB en 48 blobs; el repositorio completo ocupa 45,1 GB, por lo que se necesita al menos ese espacio en disco mas margen para cache y verificacion.
- VRAM estimada: no disponible de forma explicita; el payload de 42,0 GiB sugiere que la memoria unificada del DGX Spark (128 GB en la configuracion estandar del dispositivo) es el entorno previsto.
- Tensor parallel: TP=1, un solo rango; no esta pensado para repartirse entre varias GPU.
- GPU consumer: no disponible; el paquete esta compilado para `sm_121` (GB10) y no se declara compatibilidad con RTX 4090, A100, H100 u otras arquitecturas.
- Opciones de despliegue: exclusivamente el runtime Hyperflare (`flare run aliasocracy/Qwen4-35B-A3B-NVFP4-Flare-GB10-TP1`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; se declaran 32 peticiones concurrentes maximas y decodificacion especulativa con anchos de 1 a 6, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aliasocracy/Qwen4-35B-A3B-NVFP4-Flare-GB10-TP1 | 35B totales / 3B activos | 1.048.576 | NVFP4 + runtime Flare | Apache 2.0 | Hugging Face, runtime `flare` |
| local-inference-lab/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | no disponible | Hugging Face (checkpoint base) |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | BF16/FP8 (no confirmado) | no disponible | no disponible en la informacion |

La comparativa se limita al linaje directo del modelo; no se dispone de datos de benchmarks ni de especificaciones de alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta compilado especificamente para GB10 (`sm_121`); no funcionara en GPU NVIDIA de generaciones anteriores ni en aceleradores de otros fabricantes.
- Requiere el runtime Hyperflare (`flare`); no es un checkpoint generico cargable en vLLM, llama.cpp u otros motores sin conversion.
- La cuantizacion NVFP4 de 4 bits puede introducir degradacion de calidad frente al modelo en BF16/FP16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 18 de diciembre de 2026; se trata de un paquete muy reciente y sin validacion comunitaria.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar que el checkpoint base local-inference-lab/Qwen4-35B-A3B-NVFP4 y el modelo original Qwen4-35B-A3B tengan condiciones compatibles antes de uso comercial.
- Riesgo de alucinacion: no disponible; es un riesgo generico de los modelos de lenguaje y no hay evaluaciones especificas en la informacion proporcionada.
- El contexto declarado de 1.048.576 tokens no viene acompanado de benchmarks de recuperacion en contexto largo (needle-in-a-haystack u similares).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aliasocracy/Qwen4-35B-A3B-NVFP4-Flare-GB10-TP1
- Checkpoint base: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
