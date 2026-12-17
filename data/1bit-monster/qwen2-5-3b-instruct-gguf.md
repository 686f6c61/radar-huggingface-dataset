# 1bit-MONSTER/Qwen2.5-3B-Instruct-GGUF

## Resumen

Qwen2.5-3B-Instruct-GGUF es un re-host del repositorio oficial Qwen/Qwen2.5-3B-Instruct-GGUF publicado por el usuario 1bit-MONSTER. No se trata de una cuantizacion propia ni de un modelo derivado: el autor declara haber re-alojado los bytes originales de Qwen sin modificar, en la revision 7dabda4d, con el unico anadido de mediciones de rendimiento para su motor de inferencia (1bit engine) sobre hardware Strix Halo. El archivo incluido es `qwen2.5-3b-instruct-q4_k_m.gguf`.

El modelo base, Qwen2.5-3B-Instruct, es un transformer denso de 3.397.103.616 parametros desarrollado por Alibaba Cloud, disenado para instrucciones conversacionales y con una ventana de contexto de 32.768 tokens (128K en configuraciones extendidas). Su relevancia practica radica en que es un modelo pequeno, ejecutable en GPU de consumo, pero con la particularidad de que la variante de 3B se distribuye bajo la Qwen Research License, no bajo Apache 2.0 como el resto de la familia Qwen2.5, lo que restringe su uso a investigacion y evaluacion.

Este repositorio concreto es relevante para desarrolladores que quieran integrar el modelo en el motor 1bit o consultar metricas de calidad de la cuantizacion Q4_K_M. El propio autor advierte de que la cuantizacion no alcanza su umbral de calidad interno (88,5 % de coincidencia top-1 frente a FP16, con KLD media de 0,0411, por debajo del 95 % que exigen para una cuantizacion "anunciada").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), segun el modelo base Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 (3,4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-3B-Instruct (128K en configuracion extendida); no especificado en esta ficha |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido) |
| Idiomas soportados | no disponibles (la ficha del re-host no los declara) |
| Licencia | Qwen Research License (etiquetada como "other" en el Hub); uso no comercial |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 3,4B parametros de la familia Qwen2.5, entrenado por Alibaba Cloud con un pipeline que incluye preentrenamiento sobre un corpus multilingue amplio (el modelo base Qwen2.5 declara 29 idiomas) seguido de ajuste por instrucciones y preferencias. No se dispone en la informacion proporcionada de datos concretos sobre numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF, DPO u otra tecnica de alineacion en la variante 3B-Instruct.

La innovacion tecnica destacable de este repositorio no esta en el modelo, sino en la medicion de calidad de la cuantizacion: el autor compara el archivo Q4_K_M contra la referencia FP16 con `llama-perplexity --kl-divergence` (8 ventanas de 512 tokens sobre wikitext-2, en CPU, con un fork de llama.cpp), obteniendo 88,5 % de coincidencia top-1 y KLD media de 0,0411. Es una metodologia reproducible y poco habitual en repositorios de cuantizaciones, aunque el resultado queda por debajo del umbral de calidad del propio autor.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones (modelo Instruct).
- Razonamiento y resolucion de problemas de complejidad moderada, acorde a un modelo de 3,4B parametros.
- Generacion de codigo y matematicas basicas (capacidad heredada del modelo base Qwen2.5-3B-Instruct).
- Soporte multilingue segun el modelo base (29 idiomas declarados por Qwen; no detallado en esta ficha).
- Ejecucion local en CPU y GPU via GGUF (llama.cpp, Ollama, 1bit engine).
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.

## Casos de uso

- Prototipado rapido en local: cargar el GGUF Q4_K_M con llama.cpp u Ollama en un portatil con GPU de consumo para validar prompts y flujos conversacionales antes de pasar a un modelo mayor.
- Evaluacion de cuantizaciones: usar las metricas publicadas (88,5 % top-1, KLD 0,0411) como referencia para comparar otras cuantizaciones del mismo modelo base con la misma metodologia.
- Integracion en el motor 1bit: el repositorio incluye el comando `1bit serve -m qwen2.5-3b-instruct-q4_k_m.gguf --device hrx`, pensado para ejecutar el modelo en la ruta HRX GPU del motor del autor.
- Investigacion academica y evaluacion: al estar bajo Qwen Research License, es adecuado para experimentos de investigacion, benchmarks y estudios comparativos sin animo comercial.
- Asistente de texto offline: generar resumenes, reescrituras y respuestas a preguntas sobre documentos cortos en entornos sin conexion, aprovechando el tamano reducido del modelo.
- Generacion de codigo asistida en entornos de desarrollo locales: autocompletado y explicacion de fragmentos de codigo en editores con integracion GGUF, siempre que el uso sea no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion y de rendimiento de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs FP16 | 88,5 % | 8 x 512 tokens wikitext-2, CPU, 2026-12-16 |
| KLD media vs FP16 | 0,0411 | misma configuracion |
| Prompt processing (pp512) | 2995 tok/s | Strix Halo, backend Vulkan, medido en 2026-09 |
| Generacion (tg128) | 91,7 tok/s | Strix Halo, backend Vulkan, medido en 2026-09 |

Nota: el autor indica que el backend Vulkan fue eliminado del motor y que las cifras HRX estan pendientes de re-medicion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para el archivo Q4_K_M (tamano del repo), mas overhead de contexto; cabe holgadamente en GPUs de 4 GB o superiores.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien ejecutable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, 1bit engine (ruta HRX GPU); compatible con endpoints por el tag `endpoints_compatible`.
- Latencia y throughput estimados: 2995 tok/s de prompt processing y 91,7 tok/s de generacion en Strix Halo con Vulkan (mediciones del autor, backend ya retirado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct (GGUF Q4_K_M, este repo) | 3,4B | 32.768 | Qwen Research License | GGUF | Re-host con metricas de cuantizacion |
| Qwen2.5-3B-Instruct-GGUF (oficial) | 3,4B | 32.768 | Qwen Research License | GGUF | Repositorio original de Qwen, multiples cuantizaciones |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | GGUF, safetensors | Alternativa de tamano similar, licencia con restricciones |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | GGUF, safetensors | Licencia permisiva, contexto mayor |

Los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 88,5 % de coincidencia top-1 frente a FP16, cuando su criterio es 95 %. Para uso con requisitos de calidad, el propio autor recomienda Q8_0 o superior.
- Licencia no comercial: la Qwen Research License restringe el uso a investigacion y evaluacion; el uso comercial requiere una licencia separada de Alibaba Cloud.
- Riesgo de alucinacion: inherente a un modelo de 3,4B parametros; no apto para tareas de alta precision sin verificacion.
- Contexto limitado a 32.768 tokens en la configuracion estandar, inferior a alternativas como Llama 3.2 3B o Phi-3.5-mini (128K).
- Idiomas soportados no declarados en esta ficha; consultar la model card del modelo base para el detalle.
- Las mediciones de rendimiento del autor corresponden a un backend (Vulkan) ya eliminado del motor; las cifras actuales en HRX estan pendientes de re-medicion.
- Repositorio con muy baja traccion (324 descargas, 1 like) y sin pipeline declarado; no es un canal oficial de distribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER
