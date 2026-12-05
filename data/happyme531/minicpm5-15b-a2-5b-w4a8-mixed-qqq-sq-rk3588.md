# happyme531/MiniCPM5-15B-A2.5B-W4A8-Mixed-QQQ-SQ-RK3588

## Resumen

MiniCPM5-15B-A2.5B-W4A8-Mixed-QQQ-SQ-RK3588 es un checkpoint cuantizado de forma mixta del modelo MiniCPM5-15B-A2.5B de OpenBMB y ModelBest, publicado por el usuario independiente happyme531. Su proposito no es otro que permitir la inferencia del modelo original en hardware de borde basado en la NPU Rockchip RK3588, mediante el runtime open_rknpu2_lm_infer desarrollado por el mismo autor. El checkpoint ocupa 7,97 GiB y combina cuantizacion W4A8 para los expertos enrutados con W8A8 para atencion, expertos compartidos, la primera capa MLP densa y el lm_head.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 15B parametros totales y 2,5B activos por token. Esta version cuantizada mantiene el tokenizador y la plantilla de chat originales, y esta pensada para ejecutarse con el driver RKNPU v0.9.6 o superior, con soporte de carga de expertos en streaming desde almacenamiento NVMe para placas con RAM limitada. La relevancia actual reside en que demuestra que un MoE de 15B puede desplegarse en una SBC con NPU de 6 TOPS, un escenario hasta hace poco reservado a modelos mucho mas pequenos.

La cuantizacion usa QQQ para los expertos enrutados y SmoothQuant offline con alpha 0.5 para la atencion, con escalas FP32 por canal de salida y activaciones dinamicas por token. El resultado es una degradacion moderada: la perplejidad en WikiText-2 sube un 5,0 % relativo frente a BF16, mientras que en CMMLU y AIME 2025 el rendimiento se mantiene o incluso mejora ligeramente en el caso de AIME.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion y expertos compartidos |
| Parametros totales | 3.111.704.800 (segun safetensors del checkpoint cuantizado); el modelo base declara 15B totales y 2,5B activos |
| Parametros activos | 2,5B (modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de inferencia usa --ctx-size 1024 |
| Tipos de cuantizacion | W4A8 (expertos enrutados: gate, up, down), W8A8 (atencion, expertos compartidos, primera capa MLP densa, lm_head), BF16 (embeddings, routers, norms) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (grupos pack-quantized e int-quantized) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer de mezcla de expertos con 15B parametros totales y 2,5B activos por token, desarrollado por OpenBMB y ModelBest. La arquitectura incluye expertos enrutados (12.960 proyecciones lineales en el checkpoint cuantizado) y expertos compartidos, ademas de una primera capa MLP densa. Esta version cuantizada no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre los pesos originales.

La cuantizacion combina dos tecnicas. Para los expertos enrutados se emplea QQQ (una variante de cuantizacion de pesos a 4 bits con escalas por canal de salida en FP32). Para la atencion se aplica SmoothQuant offline con alpha 0,5, plegado en la RMSNorm de entrada y en los pesos Q/K/V, de modo que las activaciones se cuantizan de forma dinamica por token con maxabs/127. El resto de pesos (embeddings, routers, norms) se mantienen en BF16. El calibrado uso 416 muestras y 221.875 tokens, con datasets como COIG-CQIA, smoltalk, wikitext, self-oss-instruct-sc2-exec-filter-50k, hermes-function-calling-v1 y gsm8k. El checkpoint incluye ademas un draft de decodificacion especulativa compatible (DSpark) para acelerar la generacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con plantilla de chat incluida.
- Razonamiento matematico basico y de competicion (evaluado en AIME 2025).
- Conocimiento en chino evaluado mediante CMMLU.
- Soporte de tool calling y function calling (el dataset de calibracion incluye hermes-function-calling-v1).
- Capacidad de decodificacion especulativa mediante el draft DSpark, con aceptacion de tokens propuestos.
- Inferencia en NPU RK3588 con carga de expertos en streaming desde NVMe.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible; la evaluacion de AIME se realizo con thinking desactivado.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede ejecutarse en una placa RK3588 con NPU, permitiendo un chatbot local sin conexion a la nube, adecuado para privacidad y bajo consumo.
- Automatizacion industrial embebida: integracion en equipos con RK3588 para generar respuestas o resumir datos de sensores en tiempo real, aprovechando la NPU y el bajo consumo del SoC.
- Prototipado de agentes con tool calling en hardware barato: el soporte de function calling permite construir agentes que invoquen APIs locales o controlen actuadores en un entorno embebido.
- Educacion y demostraciones de IA en el aula: un MoE de 15B ejecutandose en una SBC de bajo coste sirve para ensenar conceptos de cuantizacion, MoE y aceleracion por NPU.
- Procesamiento de texto en chino e ingles en entornos con recursos limitados: traduccion, resumen o clasificacion de documentos en dispositivos sin GPU dedicada.
- Investigacion en cuantizacion y despliegue: el checkpoint incluye logits de referencia y herramientas de reproduccion, util para estudiar el impacto de W4A8/W8A8 y SmoothQuant en modelos MoE.
- Inferencia con decodificacion especulativa en borde: el uso del draft DSpark permite acelerar la generacion en RK3588, util para aplicaciones interactivas con latencia ajustada.

## Benchmarks y rendimiento

| Pesos | WikiText-2 PPL (menor es mejor) | CMMLU (subconjunto fijo) | AIME 2025 |
|---|---:|---:|---:|
| BF16 original | 9,7887 | 162/201 | 14/30 |
| W8A8 referencia | 10,2807 | 164/201 | 16/30 |
| Esta release W4A8/W8A8 | 10,2780 | 162/201 | 16/30 |

La perplejidad en WikiText-2 se evalua sobre 142.545 tokens objetivo en 559 ventanas completas de 512 tokens. CMMLU usa puntuacion por eleccion del siguiente token. AIME 2025 usa la plantilla de chat con thinking desactivado y generacion greedy hasta EOS, con puntuacion exact-match mediante LM Evaluation Harness 0.4.13; las 30 respuestas se completaron sin truncamiento. Los resultados cuantizados se obtuvieron con el runtime de referencia entero en CUDA.

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint ocupa 7,97 GiB; el almacen de expertos preparado ocupa unos 6,5 GiB adicionales en modo streaming.
- Hardware objetivo: placas con SoC Rockchip RK3588 y driver RKNPU v0.9.6 o superior (probado con v0.9.8).
- Almacenamiento: para modo streaming se recomienda un filesystem NVMe local con soporte de I/O directo.
- No cabe en GPU consumer de forma estandar como checkpoint completo si se busca ejecucion nativa en NPU; para CUDA se usa el runtime de referencia entero (requiere GPU con soporte de operaciones enteras, no se especifica VRAM concreta).
- Opciones de despliegue: open_rknpu2_lm_infer con la feature model-minicpm5-moe (incluida en el build por defecto desde el commit 3196fd1). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; solo se reporta que en modo residente el ejemplo devolvio 42 y que en la prueba con streaming el modelo acepto los 23 tokens propuestos por el draft DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base, BF16) | 15B totales / 2,5B activos | No disponible | Apache-2.0 | Hugging Face (openbmb) | Referencia de calidad; requiere mas memoria |
| Este checkpoint W4A8/W8A8 | 15B totales / 2,5B activos | No disponible | Apache-2.0 | Hugging Face (happyme531) | Optimizado para RK3588; PPL +5,0 % relativo |
| MiniCPM5-15B-A2.5B-DSpark | No disponible | No disponible | No disponible | Hugging Face (openbmb) | Draft para decodificacion especulativa, no es un modelo autonomo comparable |

No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada para establecer una comparativa de rendimiento mas amplia.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: la perplejidad en WikiText-2 sube un 5,0 % relativo frente a BF16, lo que puede afectar a tareas sensibles a la precision.
- El checkpoint esta disenado especificamente para RK3588 y el runtime open_rknpu2_lm_infer; no es un checkpoint generico para transformers estandar pese a la libreria declarada.
- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La longitud de contexto no se especifica; el ejemplo usa 1024 tokens, lo que sugiere que contextos largos pueden no ser viables en hardware de borde.
- El modo streaming requiere almacenamiento NVMe con I/O directo; sin el, la RAM puede ser insuficiente en placas RK3588.
- Aunque la licencia es Apache-2.0, se recomienda revisar LICENSE y NOTICE del repositorio para obligaciones de atribucion del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- No se documentan capacidades multimodales ni modo thinking en esta version.

## Enlaces

- Hugging Face: https://huggingface.co/happyme531/MiniCPM5-15B-A2.5B-W4A8-Mixed-QQQ-SQ-RK3588
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Draft DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Runtime open_rknpu2_lm_infer: https://github.com/happyme531/open_rknpu2_lm_infer
- Commit del runtime con soporte: https://github.com/happyme531/open_rknpu2_lm_infer/tree/3196fd1236ea6a7a5f1c98e91d481108063dcfdd
- Guia de almacenamiento de expertos: https://github.com/happyme531/open_rknpu2_lm_infer#moe-expert-storage-and-prefetching
- Registro de evaluacion: evaluation.json (en el repositorio)
- Guia de reproduccion: quantization/README.md (en el repositorio)
