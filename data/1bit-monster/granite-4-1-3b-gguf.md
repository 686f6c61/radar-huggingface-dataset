# 1bit-MONSTER/granite-4.1-3b-GGUF

## Resumen

`1bit-MONSTER/granite-4.1-3b-GGUF` es un repositorio espejo que redistribuye sin modificaciones el archivo `granite-4.1-3b-Q4_K_M.gguf` publicado por IBM en `ibm-granite/granite-4.1-3b-GGUF`. No se ha recuantizado, convertido ni reescrito la model card original: el autor del espejo declara explicitamente que los bytes son identicos a los de la revision `ab4701481089b58a082ef63cc1cee738887293ff` del repositorio oficial. El modelo subyacente es Granite 4.1 3B de IBM, un modelo conversacional de 3.402.836.480 parametros con licencia Apache 2.0.

La relevancia de este repositorio es acotada: sirve como punto de descarga alternativo del GGUF Q4_K_M oficial y aporta mediciones propias de rendimiento en hardware Strix Halo con el motor 1bit. El propio autor advierte que la calidad de esta cuantizacion queda por debajo de su umbral interno: el archivo mide un 82,9 % de coincidencia top-1 (KLD media de 0,1879) frente al bf16 de referencia, cuando su criterio para una cuantizacion publicitada es del 95 %. Para uso en produccion, recomienda un Q8_0 o superior del repositorio de IBM.

Al tratarse de un espejo, toda la informacion tecnica del modelo (arquitectura, datos de entrenamiento, capacidades, benchmarks) procede del modelo base `ibm-granite/granite-4.1-3b`, no de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Granite 4.1; no se detalla en la informacion proporcionada) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en el repo); el autor recomienda Q8_0 o superior del repo oficial |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`granite-4.1-3b-Q4_K_M.gguf`) |
| Tamano del repositorio | 2,1 GB |
| Modelo base | `ibm-granite/granite-4.1-3b` |
| Revision de referencia | `ab4701481089b58a082ef63cc1cee738887293ff` |
| Descargas / likes | 270 descargas, 0 likes |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO) de Granite 4.1 3B en la documentacion proporcionada. Este repositorio no aporta datos propios al respecto: es un espejo byte a byte del GGUF oficial de IBM.

La unica informacion tecnica adicional es la evaluacion de cuantizacion realizada por el autor del espejo: sobre 8 muestras de 512 tokens de wikitext-2, en CPU, con `llama-perplexity --kl-divergence` (fork `345dbad3c`), el Q4_K_M obtiene un 82,9 % de coincidencia top-1 y una KLD media de 0,1879 frente al `granite-4.1-3b-bf16.gguf` de referencia (sha256 `e5fc3d677f42a9cb…`). El autor califica explicitamente este resultado como por debajo de su estandar de calidad del 95 %.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio y la etiqueta `endpoints_compatible` indican uso como modelo de chat.
- Compatibilidad con endpoints de inferencia: el repositorio esta marcado como `endpoints_compatible`.
- Ejecucion en el motor 1bit: soporta la ruta GGUF de llama.cpp dentro del motor 1bit sobre GPU HRX.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en hardware Strix Halo: el repositorio incluye mediciones especificas para el motor 1bit con backend Vulkan (2688 tok/s de prompt processing a 512 tokens y 74,5 tok/s de generacion a 128 tokens), lo que permite estimar el rendimiento en ese tipo de equipo antes de descargar.
- Prototipado rapido de asistentes conversacionales: al ser un GGUF Q4_K_M de 2,1 GB, cabe en memoria de GPU consumer y permite levantar un chat local con llama.cpp sin infraestructura adicional.
- Evaluacion comparativa de cuantizaciones: los datos de KLD y coincidencia top-1 publicados sirven para decidir entre este Q4_K_M y un Q8_0 del repositorio oficial en funcion del presupuesto de memoria y la tolerancia a perdida de calidad.
- Integracion en pipelines con endpoints compatibles: la etiqueta `endpoints_compatible` facilita servirlo detras de una API compatible con OpenAI mediante herramientas como llama.cpp server.
- Descarga desde un espejo verificado: para entornos donde el acceso al repositorio de IBM sea problematico, este repo ofrece los mismos bytes con la revision de referencia documentada.
- Base para pruebas de rendimiento en Vulkan: las cifras publicadas permiten reproducir benchmarks de prompt processing y generacion en GPUs integradas de gran ancho de banda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Unicas metricas publicadas, correspondientes a la cuantizacion y al rendimiento en hardware:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs bf16 | 82,9 % | 8 x 512 tokens wikitext-2, CPU |
| KLD media vs bf16 | 0,1879 | `llama-perplexity --kl-divergence`, fork 345dbad3c |
| Umbral de calidad del autor | 95 % | Criterio interno para cuantizaciones publicitadas |
| pp512 | 2688 tok/s | Strix Halo, backend Vulkan (retirado posteriormente) |
| tg128 | 74,5 tok/s | Strix Halo, backend Vulkan (retirado posteriormente) |

Nota: el autor indica que las cifras de Vulkan se midieron en 2026-09 con un backend ya eliminado del motor, y que las mediciones sobre la ruta HRX estan pendientes de repetirse.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 2,1 GB en disco; la VRAM necesaria para inferencia sera algo superior al incluir el contexto KV, cuyo tamano exacto no esta disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor documenta ejecucion sobre GPU HRX en Strix Halo.
- GPU consumer: por tamano (2,1 GB), es compatible con GPUs consumer de gama media y alta con al menos 4 GB de VRAM, aunque no hay confirmacion explicita en la documentacion.
- Opciones de despliegue: motor 1bit (`1bit serve -m granite-4.1-3b-Q4_K_M.gguf --device hrx`), ruta GGUF de llama.cpp, y por el tag `endpoints_compatible`, servidores de endpoints compatibles.
- Latencia y throughput: 2688 tok/s en pp512 y 74,5 tok/s en tg128 sobre Strix Halo con backend Vulkan (mediciones de 2026-09, backend retirado; cifras HRX pendientes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `1bit-MONSTER/granite-4.1-3b-GGUF` (este repo) | 3.402.836.480 | no disponible | GGUF Q4_K_M | Apache 2.0 | Espejo del GGUF oficial; calidad medida 82,9 % top-1 vs bf16 |
| `ibm-granite/granite-4.1-3b-GGUF` | 3.402.836.480 | no disponible | GGUF (incluye Q8_0 y bf16) | Apache 2.0 | Repositorio oficial de IBM; fuente original de los bytes |
| `ibm-granite/granite-4.1-3b` | 3.402.836.480 | no disponible | safetensors (pesos completos) | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de rendimiento de tareas para comparar con otros modelos de 3B, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del propio autor: 82,9 % de coincidencia top-1 frente al 95 % exigido; se recomienda Q8_0 o superior para uso con requisitos de calidad.
- Es un espejo sin modificaciones: cualquier problema del archivo oficial de IBM se hereda tal cual; el autor no ha recuantizado ni corregido nada.
- Mediciones de rendimiento obsoletas: las cifras de Vulkan corresponden a un backend retirado del motor 1bit y no se han vuelto a medir en la ruta HRX.
- Contexto, idiomas y capacidades no documentados en este repositorio: al no incluir la model card completa del modelo base, faltan datos criticos para produccion (ventana de contexto, idiomas, tool calling).
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Repositorio de terceros: para trazabilidad y soporte, conviene referenciar el repositorio oficial de IBM como fuente primaria.

## Enlaces

- Repositorio del espejo: https://huggingface.co/1bit-MONSTER/granite-4.1-3b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- GGUF oficial de IBM: https://huggingface.co/ibm-granite/granite-4.1-3b-GGUF
- Revision de referencia: `ab4701481089b58a082ef63cc1cee738887293ff`
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
