# EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4

## Resumen

Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4 es una cuantizacion de 4 bits (W4A8) del checkpoint de 16 bits Muse-Glimmer-1.5-30B de Meta, publicada por EliovpAI. El objetivo es ejecutar el modelo en una unica GPU AMD Radeon AI PRO R9700 (32 GB, `gfx1201`/RDNA4) mediante el contenedor Paiton, que integra un plugin de vLLM para ROCm. No existe afiliacion ni aval de Meta.

El repositorio ocupa 19,5 GB y combina capas lineales en INT4 con activaciones cuantizadas a 8 bits (E4M3) en una base Hadamard-128, un esquema GPTQ propio. El modelo procesa texto y, con el flag `--vision` del servidor, tambien imagenes: la parte visual se conserva en BF16 (`vision.safetensors`, 3,8 GB). La ventana de contexto por defecto es de 262.144 tokens y se apoya en un drafter de decodificacion especulativa alojado en un repositorio separado.

Es relevante porque demuestra que un modelo de 30B puede servirse en hardware de consumo profesional AMD con velocidad de decodificacion superior a 180 tok/s por peticion y una perdida de calidad medida y pequena frente al original (KL 0,032 en texto general; HumanEval 98,8 % frente a 99,1 %). La licencia Apache 2.0 y la disponibilidad publica de pesos y scripts lo hacen directamente evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Meta con vision; capas lineales en 52 bloques) |
| Parametros totales | no disponible (el recuento del repositorio figura sin verificar; no se debe inferir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (por defecto) |
| Tipos de cuantizacion | W4A8: INT4 (niveles -8 a 7) con una escala de 16 bits por cada 128 pesos de una fila; matriz de salida y embeddings en int8 con escala float32; normas y parte visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` del modelo base) |
| Formato de pesos | safetensors (formato propio Paiton; no cargable por otros programas) |

## Arquitectura y entrenamiento

El modelo base tiene 52 bloques con proyecciones de atencion q, k, v y gate, y proyecciones gate y up del MLP. En esta cuantizacion, las entradas de esas proyecciones se almacenan en una base Hadamard-128 en diagonal por bloques; en tiempo de ejecucion las activaciones se transforman a esa base, se cuantizan a 8 bits (E4M3) por token y se multiplican. Las capas lineales de los 52 bloques usan INT4 con una escala de 16 bits por cada grupo de 128 pesos de una fila, la matriz de salida y el embedding usan filas int8 con una escala float32 cada una, y las normas y la parte visual permanecen en BF16 sin cambios. La cuantizacion se realizo con una ejecucion propia de GPTQ (W4A8) sobre el checkpoint de 16 bits en la revision `4bc2b405`.

La calibracion empleo 2 millones de tokens procedentes de FineWeb-Edu, OASST2, CodeFeedback, NuminaMath-CoT, Hermes function calling, Aya, Cosmopedia (los seis ultimos bajo Apache 2.0) y trayectorias de SWE-Gym (MIT). No se documentan detalles de RLHF, DPO ni fases de postentrenamiento en la informacion disponible. La decodificacion cuenta con un drafter especulativo separado (`Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4`) que solo percibe los ultimos 2.048 tokens. La parte multimodal esta soportada por una torre de vision independiente en BF16.

## Capacidades

- Generacion de texto conversacional con pipeline `text-generation` y ajustes de muestreo recomendados: temperatura 1,0, top-p 0,95, top-k 64.
- Razonamiento con niveles configurables mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Codigo y matematicas: los benchmarks declarados incluyen HumanEval (98,8 %) y GSM8K (97,0 %).
- Vision: procesa imagenes cuando el servidor se arranca con `--vision`; la parte visual pesa 3,8 GB en BF16.
- Uso de herramientas y function calling: la calibracion incluye Hermes function calling y el modelo se evalua en pruebas con herramientas de QualityBench.
- Salida estructurada mediante `response_format` con esquemas JSON.
- Multilingue: no disponible (el repositorio no declara idiomas; la calibracion incluye el dataset Aya).
- Decodificacion especulativa mediante drafter externo (DFlash2).

## Casos de uso

- Atencion al cliente automatizada: gracias a los 262.144 tokens de contexto por defecto, el modelo puede sostener conversaciones multi-turno muy largas con historial completo y documentacion de soporte adjunta sin truncar.
- Servicio de codigo en produccion con function calling: HumanEval de 98,8 % y soporte de herramientas lo hacen apto para asistencia de codigo e integracion en pipelines de CI/CD que necesiten invocar herramientas externas.
- Analisis de documentos multimedia: al activar `--vision`, el modelo puede describir, resumir y responder preguntas sobre imagenes en el mismo flujo textual (p. ej. revision de capturas, tickets con adjuntos o diagramas).
- Razonamiento de largo alcance con modo thinking: `reasoning_effort` en `low`, `medium`, `high` o `xhigh` permite ajustar el coste por consulta segun la dificultad, util en agentes multi-paso.
- Agentes autonomos con salida estructurada: el soporte de `response_format` con esquemas JSON permite orquestar agentes; debe ponerse `maxLength` en las cadenas y tratar `finish_reason` `length` como error.
- Despliegue en un solo nodo AMD de gama profesional: encaja en una Radeon AI PRO R9700 de 32 GB, lo que sirve para prototipos, demos y entornos con GPU AMD donde no se dispone de NVIDIA.
- Evaluacion academica de cuantizacion 4-bit: el repositorio incluye metricas KL y comparativas con el modelo de 16 bits, por lo que es util como caso de estudio reproducible.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Decodificacion ponderada, 1 peticion (BetterBench, prompts cortos), con / sin thinking | 183,6 / 217,6 tok/s |
| Throughput total con 1 / 2 / 4 / 8 peticiones simultaneas (prompts cortos) | 161,7 / 297,1 / 459,7 / 649,9 tok/s |
| Lectura de prompt (47K tokens) | 3.091 tok/s |
| KL frente al modelo de 16 bits (127 textos, misma token mas probable) | 0,032 (94,0 % de coincidencia) |
| KL en 359 textos de razonamiento | 0,024 |
| GSM8K, modelo de 16 bits / este | 97,0 % / 97,0 % (perdio 10, gano 10 de 2.638 respuestas) |
| HumanEval, modelo de 16 bits / este | 99,1 % / 98,8 % (perdio 3, gano 2 de 328 respuestas) |
| MMLU-Pro | 81,8 % frente a 83,8 % (ejecutado en MI355X con kernels estandar) |
| Preguntas de vision en R9700 (1.000 preguntas), 16 bits en MI355X | 780 correctas frente a 774-781 |
| Preguntas adicionales (3.000) en MI355X | 2.347 correctas frente a 2.318 |
| QualityBench, `reasoning_effort` `low` | Sin diferencia estadistica frente al de 16 bits |
| QualityBench, `reasoning_effort` `xhigh` | Perdida de 0,6 puntos globales (1,4 con GSM8K segun su graduacion) |

Las pruebas se ejecutaron en una R9700 a 300 W con la imagen `muse-glimmer-1.5-30b-rocm10-vllm033-20261225-r1.1` (las velocidades de texto, en la build anterior `20261224-r1`, con los mismos pesos). El brote de calidad de QualityBench y MMLU-Pro se ejecuto en MI355X, no en la R9700. Los prompts de BetterBench rondan los 180-320 tokens; con prompts largos la velocidad decae.

## Requisitos de hardware

- VRAM: el repositorio pesa 19,5 GB; el drafter y el estado KV anaden consumo adicional. Cabe en una sola Radeon AI PRO R9700 de 32 GB (gfx1201, RDNA4).
- GPU objetivo: AMD Radeon AI PRO R9700 (32 GB). No se declara soporte para otras GPU ni para NVIDIA.
- Cabe en GPU de consumo: no disponible (solo se documenta la R9700).
- Despliegue: contenedor Paiton con vLLM (`paiton-vllm-plugin`), clone del repositorio y script `models/Muse-Glimmer-1.5-30B/run-muse-glimmer.sh --weights 4bit`; el launcher descarga automaticamente el modelo y el drafter. Otros programas no pueden cargar el formato.
- Latencia y throughput: 183,6 tok/s con thinking y 217,6 tok/s sin thinking por peticion; 649,9 tok/s con 8 peticiones concurrentes en prompts cortos; 3.091 tok/s leyendo un prompt de 47K tokens, todo a 300 W.
- Descarga manual verificable: `hf download` mas `sha256sum -c SHA256SUMS`; `trunk/w3rot-manifest.json` enumera tamano y checksum de cada pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Q4 (este) | no disponible (recuento sin verificar) | 262.144 | HumanEval 98,8 %; GSM8K 97,0 %; MMLU-Pro 81,8 % | Apache 2.0 | HF, formato Paiton (solo plugin vLLM para ROCm/RDNA4) |
| Muse-Glimmer-1.5-30B (16 bits) | 30B (segun nombre) | 262.144 | HumanEval 99,1 %; GSM8K 97,0 %; MMLU-Pro 83,8 % | Apache 2.0 | Checkpoint original de Meta |
| Muse-Glimmer-1.5-30B W3A8 Paiton | no disponible | 262.144 | Mas rapido; KL 0,055 | Apache 2.0 | Mismo repositorio de EliovpAI |
| Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4 | no disponible | drafter: ultimos 2.048 tokens | Drafter complementario | Apache 2.0 | Repositorio separado en EliovpAI |

## Limitaciones y advertencias

- Riesgo de seguridad no evaluado: el autor declara que no ha ejecutado pruebas de seguridad sobre el modelo modificado; los resultados de seguridad de Meta corresponden a los pesos originales.
- Formato propietario: solo el plugin Paiton de vLLM puede cargar estos pesos; no es portable a llama.cpp, TGI, Ollama ni a GPU NVIDIA sin reconversion.
- Alucinacion en salida estructurada: con un esquema JSON (`response_format`), la respuesta puede desbordar una cadena hasta el limite de tokens y dejar el JSON incompleto; debe ponerse `maxLength` y tratar `finish_reason` `length` como error.
- Corte de conocimiento: el 28 de febrero de 2026, segun la model card de Meta.
- Perdida de calidad en modo `xhigh`: 0,6 puntos en QualityBench y 1,4 en GSM8K en su graduacion; use `low` si se busca paridad estadistica con el modelo de 16 bits.
- Degradacion con prompts largos: el drafter solo ve los ultimos 2.048 tokens, de modo que cuando la respuesta repite texto mas antiguo, se aceptan menos borradores.
- Idiomas: no declarados en el repositorio, por lo que no se puede garantizar un rendimiento multilingue concreto.
- Uso comercial: la licencia Apache 2.0 cubre los pesos, pero `USAGE_POLICY.md` de Meta impone restricciones adicionales, entre ellas la prohibicion de uso por personas menores de 18 anos.
- Cuidado con el recuento de parametros del repositorio: figura sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4
- Checkpoint original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (revision `4bc2b405`)
- Variante 3 bits: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4
- Drafter DFlash2: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4
- Plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo (opciones, JSON schemas, QualityBench): https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B
- Instrucciones de imagenes: https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B#pictures
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/
