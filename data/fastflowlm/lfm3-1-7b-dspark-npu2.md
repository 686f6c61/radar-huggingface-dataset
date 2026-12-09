# FastFlowLM/LFM3-1.7B-DSpark-NPU2

## Resumen

LFM3-1.7B-DSpark-NPU2 es un modelo borrador (draft model) de decodificacion especulativa empaquetado por FastFlowLM para ejecutarse en la NPU AMD Ryzen AI (arquitectura XDNA2). No es un modelo de lenguaje autonomo: es el drafter que acelera la decodificacion del modelo objetivo LiquidAI/LFM3-1.7B dentro del runtime FastFlowLM. El drafter propone hasta 7 tokens por paso y el modelo objetivo los verifica en una sola pasada de 8 filas sobre la NPU, de modo que cada token comprometido es el que LFM3-1.7B habria elegido.

El paquete contiene unicamente el borrador (unos 0,3B parametros, 4 capas, block size 8) y el runtime descarga aparte el paquete del modelo objetivo. La innovacion clave es el esquema DSpark de decodificacion especulativa con una cabeza de confianza que incorpora un termino de Markov, condicionada a los estados ocultos de las capas 3, 11, 19 y 23 de LFM3-1.7B.

Es relevante ahora porque demuestra aceleracion real de inferencia en hardware de consumo con NPU integrada (Ryzen AI MAX+ PRO 395), con una mejora media de 1,45x en velocidad de decodificacion y picos de hasta 2,3x en tareas de matematicas, codigo y JSON, manteniendo la fidelidad del modelo objetivo. Requiere FastFlowLM 1.0.16 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa (4 capas) condicionado a estados ocultos de LFM3-1.7B; block size 8; cabeza de confianza con termino de Markov |
| Parametros totales | ~0,3B (solo el drafter) |
| Parametros activos | no disponible |
| Longitud de contexto | Especulacion activa por debajo de 16.384 tokens; por encima, decodificacion token a token como lfm3:1.7b |
| Tipos de cuantizacion | Matrices Q4_K (convertidas desde bfloat16 upstream); resto en bf16 |
| Idiomas soportados | no disponible (heredados del modelo objetivo LFM3-1.7B) |
| Licencia | Apache 2.0 (drafter); el modelo objetivo LFM3-1.7B usa LFM Open License v1.0; el runtime FastFlowLM tiene licencia propia |
| Formato de pesos | dspark_weight.q4nx y config.json (formato propietario FastFlowLM) |

## Arquitectura y entrenamiento

El drafter es un modelo pequeno de 4 capas y aproximadamente 0,3B parametros que opera como cabecera de especulacion sobre LFM3-1.7B. Su vocabulario de borrador es de 32.000 tokens mapeado al vocabulario objetivo de 128.000 tokens, y se condiciona a los estados ocultos de las capas 3, 11, 19 y 23 del modelo objetivo. Incorpora una cabeza de confianza con un termino de Markov para decidir la aceptacion de propuestas. El entrenamiento lo realizo rasyosef con la libreria speculators del proyecto vLLM, partiendo del checkpoint bfloat16 upstream y convirtiendo las matrices a Q4_K.

La verificacion se ejecuta en una pasada de 8 filas en bf16 sobre la NPU, equivalente a la decodificacion de un token. Segun la model card, en continuaciones forzadas por teacher forcing los logits del pase de verificacion son mas cercanos a una referencia en host que los de la decodificacion de un token (divergencia KL top-100 de 0,0004-0,0018 frente a 0,005-0,02). La especulacion se desactiva automaticamente cuando el contexto supera los 16.384 tokens o cuando las propuestas rara vez se aceptan.

## Capacidades

- Aceleracion de decodificacion del modelo objetivo LFM3-1.7B mediante decodificacion especulativa DSpark.
- Propuesta de hasta 7 tokens por paso, con una media de 3,2 tokens comprometidos por paso (3,7-4,6 en matematicas).
- Verificacion garantizada por el modelo objetivo: cada token emitido es el que LFM3-1.7B habria elegido.
- Compatibilidad con thinking mode, tool calling y ajustes de muestreo del modelo objetivo.
- Soporte de servidor compatible con la API de OpenAI a traves de `flm serve`.
- Ejecucion exclusiva en NPU AMD Ryzen AI (XDNA2) mediante el runtime FastFlowLM.
- No aporta capacidades propias de generacion, vision ni audio: hereda las del modelo objetivo.

## Casos de uso

- Despliegue local de asistentes conversacionales en portatiles con Ryzen AI: el drafter acelera la respuesta en NPU sin GPU dedicada, reduciendo la latencia percibida en dialogos multi-turno.
- Generacion de codigo en estaciones de trabajo AMD: la aceleracion de 1,3-2,3x en tareas de codigo y JSON permite iteraciones mas rapidas en autocompletado y refactorizacion asistida.
- Razonamiento matematico interactivo: con 3,7-4,6 tokens comprometidos por paso en tareas GSM8K, resulta adecuado para tutores o calculadoras explicadas que requieren baja latencia.
- Servicio de inferencia compatible con OpenAI en entornos de borde: `flm serve` expone una API estandar para integrar el modelo en aplicaciones existentes sin reescribir clientes.
- Procesamiento de resumenes de documentos de hasta 2.3K tokens: aunque la ganancia es menor (0,92-1,13x), sigue siendo valida para pipelines de extraccion y sintesis en local.
- Traduccion y explicaciones en local con thinking mode: el drafter mantiene el comportamiento del modelo objetivo, incluida la cadena de razonamiento, con aceleracion moderada.
- Prototipado de pipelines de agentes con tool calling en hardware de consumo: la NPU libera la CPU y la GPU para otras tareas del sistema.

## Benchmarks y rendimiento

Datos de la model card en FastFlowLM sobre AMD Ryzen AI MAX+ PRO 395, solo NPU, decodificacion greedy, 20 prompts, hasta 512 tokens nuevos:

| Metrica | lfm3:1.7b | lfm3-dspark:1.7b | Aceleracion |
|---|---:|---:|---:|
| Decodificacion media (tokens/s) | 42,9 | 62,1 | 1,45x |
| Matematicas, GSM8K, codigo, JSON (tokens/s) | 42,8-43,9 | 57-98 | 1,3-2,3x |
| Explicacion, traduccion, resumen 2.3K (tokens/s) | 40,8-43,8 | 38-48 | 0,92-1,13x |
| Tokens comprometidos por paso | no aplica | 3,2 (media) | no aplica |

La velocidad de prefill es la misma que la de lfm3:1.7b. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU AMD Ryzen AI con arquitectura XDNA2 (probado en Ryzen AI MAX+ PRO 395); no se soportan otras plataformas segun la informacion disponible.
- Runtime FastFlowLM 1.0.16 o superior, obligatorio.
- Tamano del repositorio: 0,2 GB para el drafter; el paquete del modelo objetivo se descarga aparte.
- VRAM estimada: no disponible; el modelo se ejecuta en NPU, no en GPU.
- GPU recomendadas: no aplica; el diseno es exclusivo para NPU.
- Cabe en consumer: si, en equipos con NPU Ryzen AI compatibles.
- Opciones de despliegue: `flm run lfm3-dspark:1.7b` (CLI) y `flm serve lfm3-dspark:1.7b` (servidor compatible con OpenAI).
- Latencia y throughput: 62,1 tokens/s de media en decodificacion sobre Ryzen AI MAX+ PRO 395; el prefill no se acelera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DSpark-NPU2 | ~0,3B (drafter) | Especulacion <16.384 tokens | Acelerar LFM3-1.7B en NPU AMD | Apache 2.0 | Hugging Face |
| rasyosef/LFM3-1.7B-DSpark | ~0,3B (drafter) | no disponible | Acelerar LFM3-1.7B (upstream) | Apache 2.0 | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | Modelo objetivo de generacion | LFM Open License v1.0 | Hugging Face |
| FastFlowLM/LFM3-1.7B-NPU2 | 1,7B | no disponible | Modelo objetivo empaquetado para NPU | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el paquete LFM3-1.7B y el runtime FastFlowLM 1.0.16 o superior.
- Exclusivo para NPU AMD Ryzen AI XDNA2; no funciona en GPU, CPU ni otras NPU.
- La especulacion se desactiva por encima de 16.384 tokens de contexto, volviendo a la velocidad de lfm3:1.7b.
- En tareas de explicacion, traduccion y resumenes largos la ganancia puede ser inferior a 1x (hasta 0,92x).
- El texto greedy puede diferir de lfm3:1.7b cuando dos tokens candidatos estan dentro del redondeo bf16.
- La licencia Apache 2.0 cubre solo el drafter; el modelo objetivo esta bajo LFM Open License v1.0 y el runtime FastFlowLM tiene su propia licencia, lo que condiciona el uso comercial del conjunto.
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo, no evaluados en la informacion disponible.
- Idiomas soportados no declarados de forma explicita para el drafter.
- El formato de pesos es propietario (q4nx) y no es portable a otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/LFM3-1.7B-DSpark-NPU2
- Modelo borrador upstream: https://huggingface.co/rasyosef/LFM3-1.7B-DSpark
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo objetivo empaquetado para NPU: https://huggingface.co/FastFlowLM/LFM3-1.7B-NPU2
- Runtime FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Libreria de entrenamiento speculators: https://github.com/vllm-project/speculators
