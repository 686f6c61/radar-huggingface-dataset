# 1bit-MONSTER/phi-4-GGUF

## Resumen

phi-4-GGUF es un repositorio de espejo (mirror) del modelo Phi-4 de Microsoft en formato GGUF, publicado por el usuario 1bit-MONSTER. No se trata de una nueva cuantización ni de un modelo entrenado por este autor: el repositorio re-aloja sin modificaciones los bytes originales de `microsoft/phi-4-gguf` en una revisión concreta, con el objetivo de servir de soporte medido para el motor de inferencia "1bit engine" sobre hardware Strix Halo (GPU HRX).

El modelo subyacente es Phi-4, un transformer denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) desarrollado por Microsoft Research, orientado a razonamiento, matemáticas y generación de código. El repositorio contiene un único archivo `phi-4-Q4_K.gguf` cuantizado en Q4_K_M, con un tamaño total de 9,1 GB.

Su relevancia es limitada pero práctica: proporciona un artefacto GGUF listo para usar con llama.cpp y motores compatibles, junto con métricas de rendimiento medidas en hardware concreto (Strix Halo con backend Vulkan) y una evaluación explícita de calidad de la cuantización frente al modelo en bf16. El propio autor advierte que la calidad de esta cuantización queda por debajo de su umbral interno del 95 % de coincidencia top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: microsoft/phi-4) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido: `phi-4-Q4_K.gguf`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no aporta informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Lo unico documentado es que se trata de un espejo de `microsoft/phi-4-gguf` en la revision `6edc2ef6664b739a8e11e62f2672ff6afe0c15ac`, re-alojado sin cuantizar, convertir ni re-elaborar la model card original. El archivo incluido es la cuantizacion Q4_K_M producida por Microsoft.

El autor si documenta el proceso de evaluacion de la cuantizacion: comparo `phi-4-Q4_K.gguf` frente a `phi-4-bf16.gguf` de `microsoft/phi-4-gguf` (revision `6edc2ef6`, sha256 de referencia `c0cdb8adae6864ae…`) usando 8 ventanas de 512 tokens sobre wikitext-2 en CPU, con `llama-perplexity --kl-divergence` (fork `345dbad3c`), en fecha 2026-12-16. El resultado fue un 93,4 % de coincidencia top-1 y una KLD media de 0,0203. El umbral de calidad declarado por el autor para una cuantizacion anunciada es del 95 %, por lo que este archivo queda por debajo de su estandar y recomienda usar Q8_0 o superior si se prioriza la calidad.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Razonamiento, matematicas y generacion de codigo, heredados de las capacidades del modelo base Phi-4.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Ejecucion mediante llama.cpp y motores que consuman GGUF.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, modo de razonamiento explicito ni soporte multilingue especifico.

## Casos de uso

- Inferencia local en equipos con GPU de gama alta para consumo (Strix Halo y similares): el archivo Q4_K_M de 9,1 GB cabe en memoria unificada y permite ejecutar un modelo de ~14,7B con throughput medido de 19,4 tok/s de generacion, adecuado para asistentes interactivos de un solo usuario.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas reproducibles (top-1 y KLD frente a bf16) que permiten a un equipo decidir si Q4_K_M es suficiente para su caso o si necesita Q8_0.
- Prototipado de pipelines de generacion de codigo y matematicas en entornos sin acceso a la nube, aprovechando las capacidades del modelo base Phi-4 en tareas de razonamiento.
- Despliegue en servidores de desarrollo con llama.cpp para pruebas de integracion de aplicaciones conversacionales antes de pasar a un modelo en precision completa.
- Benchmarking de hardware: las cifras pp512 (543 tok/s) y tg128 (19,4 tok/s) sirven como referencia para validar el rendimiento de un motor o backend concreto (Vulkan en Strix Halo) frente a otros.
- Reproduccion de experimentos: al ser un espejo con revision fijada y sha256 de referencia, permite reproducir resultados de evaluacion de cuantizaciones de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de evaluacion de la cuantizacion y las cifras de inferencia medidas por el autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 frente a bf16 | 93,4 % | 8 x 512 tokens, wikitext-2, CPU |
| KLD media frente a bf16 | 0,0203 | mismo protocolo |
| pp512 (prefill) | 543 tok/s | Strix Halo, backend Vulkan (2026-09) |
| tg128 (generacion) | 19,4 tok/s | Strix Halo, backend Vulkan (2026-09) |

Nota: el autor indica que el backend Vulkan se ha eliminado del motor y que las cifras sobre la ruta HRX GPU estan pendientes de volver a medirse.

## Requisitos de hardware

- VRAM/memoria estimada: alrededor de 9,1 GB para el archivo Q4_K_M, mas la memoria de contexto (KV cache) que dependa de la longitud de contexto configurada.
- GPU recomendadas: el autor reporta mediciones en Strix Halo (GPU HRX) con backend Vulkan; no se documentan cifras para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con al menos ~10 GB de VRAM o en sistemas con memoria unificada de 16 GB o mas; no se confirma compatibilidad con tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (ruta GGUF estandar), el motor 1bit engine (`1bit serve -m phi-4-Q4_K.gguf --device hrx`) y cualquier runtime compatible con GGUF.
- Latencia y throughput: 543 tok/s de prefill y 19,4 tok/s de generacion medidos en Strix Halo con Vulkan; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phi-4-GGUF (este repo) | 14,7B | No disponible | GGUF Q4_K_M | MIT | Hugging Face (espejo) |
| microsoft/phi-4-gguf | 14,7B | No disponible | GGUF (incluye bf16 y varias cuantizaciones) | MIT | Hugging Face (oficial) |
| microsoft/phi-4 | 14,7B | No disponible | Safetensors | MIT | Hugging Face (oficial) |

La comparativa se limita al propio modelo base y su distribucion oficial, ya que la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria (por ejemplo, otros modelos de ~14B en GGUF). No disponible informacion de rendimiento comparado frente a terceros.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 93,4 % de coincidencia top-1 frente al 95 % exigido; el propio autor recomienda Q8_0 o superior para uso donde la calidad sea critica.
- Es un espejo, no un modelo propio: cualquier limitacion, sesgo o riesgo de alucinacion del modelo base Phi-4 aplica integramente; el repositorio no documenta sesgos conocidos.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje de esta familia.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada; conviene consultar la model card oficial de `microsoft/phi-4` antes de usarlo en produccion.
- Las metricas de rendimiento (pp512/tg128) corresponden a un backend (Vulkan) que el autor ha eliminado del motor; las cifras sobre la ruta actual (HRX GPU) estan pendientes de remedicion, por lo que no deben tomarse como rendimiento vigente.
- Licencia MIT: permite uso comercial, pero al heredarse del modelo base conviene verificar los terminos de Microsoft para Phi-4.
- Repositorio con muy baja adopcion (251 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento ni de actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- GGUF oficial de Microsoft: https://huggingface.co/microsoft/phi-4-gguf
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Perfil del autor y familias de modelos: https://huggingface.co/1bit-MONSTER#families
