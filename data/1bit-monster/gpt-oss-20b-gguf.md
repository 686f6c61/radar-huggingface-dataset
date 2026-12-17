# 1bit-MONSTER/gpt-oss-20b-GGUF

## Resumen

`1bit-MONSTER/gpt-oss-20b-GGUF` es un repositorio espejo (re-host) del archivo GGUF cuantizado de OpenAI `gpt-oss-20b`, concretamente la variante `UD-Q4_K_XL` de Dynamic 2.0 generada por Unsloth. El autor, 1bit-MONSTER, no ha recuantizado ni convertido los pesos: replica los bytes del repositorio `unsloth/gpt-oss-20b-GGUF` en la revision `d449b42d` y anade mediciones de rendimiento propias orientadas a su motor de inferencia (1bit engine) sobre hardware Strix Halo.

El modelo base es un transformer de mezcla de expertos (MoE) de aproximadamente 21B parametros totales, publicado por OpenAI bajo licencia Apache 2.0. El repo ocupa 11,9 GB y contiene un unico archivo GGUF de 4 bits, pensado para ejecutarse en equipos con memoria unificada o GPUs de gama alta mediante llama.cpp.

Su relevancia practica es doble: por un lado ofrece una ruta de despliegue local de un MoE de 21B en formato GGUF; por otro, el propio autor advierte explicitamente de que la cuantizacion UD-Q4_K_XL no alcanza su umbral de calidad (70,3 % de coincidencia top-1 y KLD medio de 0,1244 frente al F16 de referencia), recomendando Q8_0 o superior para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 20.914.757.184 (~21B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Dynamic 2.0, 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (un unico archivo `gpt-oss-20b-UD-Q4_K_XL.gguf`) |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer con arquitectura de mezcla de expertos (MoE) de aproximadamente 21B parametros totales. La model card del repositorio espejo no detalla el numero de expertos, los parametros activos por token, la longitud de contexto soportada, el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio en si no es un entrenamiento nuevo: es una replica byte a byte de la cuantizacion Dynamic 2.0 UD-Q4_K_XL de Unsloth, en la revision `d449b42d93e1c2c7bda5312f5c25c8fb91dfa9b4`. La unica aportacion tecnica del autor es la medicion de calidad de la cuantizacion mediante `llama-perplexity --kl-divergence` (fork 345dbad3c) sobre 8 x 512 de wikitext-2 en CPU, comparando contra el `gpt-oss-20b-F16.gguf` de Unsloth (sha256 de referencia `4e4f9cd88d6456e4...`), y la medicion de throughput con el backend Vulkan de su motor sobre Strix Halo (posteriormente retirado en favor de la ruta HRX GPU).

## Capacidades

- Generacion de texto conversacional (el repo esta etiquetado como `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion en rutas de inferencia basadas en llama.cpp mediante el motor 1bit (comando `1bit serve -m gpt-oss-20b-UD-Q4_K_XL.gguf --device hrx`).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada; dependen del modelo base `openai/gpt-oss-20b`, cuya model card no se incluye en este repositorio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local en equipos con memoria unificada (Strix Halo y similares): el archivo GGUF de 4 bits permite cargar un MoE de ~21B en un unico dispositivo mediante el motor 1bit o llama.cpp, con un throughput medido de 66,9 tok/s en generacion (tg128) y 1591 tok/s en prefill (pp512) en el backend Vulkan.
- Prototipado rapido de aplicaciones conversacionales: el tag `conversational` y la compatibilidad con endpoints permiten exponer el modelo como servicio HTTP para pruebas de chatbots y asistentes antes de migrar a cuantizaciones de mayor calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KLD y coincidencia top-1 frente al F16, lo que lo convierte en una referencia util para estudiar el impacto de 4 bits en un MoE de 21B antes de decidir el nivel de cuantizacion en produccion.
- Inferencia en entornos sin GPU dedicada de gran VRAM: al ser un GGUF de 4 bits, puede ejecutarse en CPU con llama.cpp en maquinas con suficiente RAM, a costa de latencia mayor.
- Integracion en pipelines de experimentation con motores alternativos: la model card documenta el uso con el motor 1bit y su ruta HRX GPU, util para equipos que evaluan backends no estandar de llama.cpp.
- Banco de pruebas de calidad de cuantizaciones: los scripts y parametros documentados (`llama-perplexity --kl-divergence`, 8 x 512 wikitext-2 en CPU) sirven como metodologia reproducible para auditar otros GGUF del mismo modelo base.

## Benchmarks y rendimiento

El autor publica mediciones de calidad de la cuantizacion y de throughput, no benchmarks de tareas (MMLU, HumanEval, GSM8K no aparecen).

| Metrica | Valor | Referencia |
|---|---|---|
| Coincidencia top-1 | 70,3 % | vs. `gpt-oss-20b-F16.gguf` de Unsloth @ `d449b42d` |
| KLD medio | 0,1244 | vs. F16 de referencia |
| Umbral de calidad del autor | 95 % | no alcanzado por este archivo |
| pp512 (prefill) | 1591 tok/s | Strix Halo, Vulkan, 2026-09 |
| tg128 (generacion) | 66,9 tok/s | Strix Halo, Vulkan, 2026-09 |

Nota: el propio autor indica que el backend Vulkan fue retirado y que las cifras de HRX GPU estan pendientes de re-medicion.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo GGUF pesa aproximadamente 11,9 GB (tamano del repo), por lo que se necesita al menos esa cantidad de memoria mas overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor documenta ejecucion en Strix Halo (memoria unificada) con backend Vulkan y, actualmente, ruta HRX GPU.
- Cabe en GPU de consumo: no se especifica; con ~12 GB de pesos, encaja en GPUs de 16 GB o superiores si el contexto es moderado, pero este dato no esta confirmado en la model card.
- Opciones de despliegue: llama.cpp (formato GGUF), motor 1bit (`1bit serve ... --device hrx`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 1591 tok/s de prefill (pp512) y 66,9 tok/s de generacion (tg128) en Strix Halo con Vulkan; cifras de HRX pendientes de re-medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `1bit-MONSTER/gpt-oss-20b-GGUF` (UD-Q4_K_XL) | ~21B MoE | no disponible | GGUF 4 bits | Apache 2.0 | Espejo de Unsloth; 70,3 % top-1 vs F16 |
| `unsloth/gpt-oss-20b-GGUF` | ~21B MoE | no disponible | GGUF (incluye F16, Q8_0 y Dynamic 2.0) | Apache 2.0 | Fuente original de la cuantizacion; referencia F16 usada en la medicion |
| `openai/gpt-oss-20b` | ~21B MoE | no disponible | safetensors (pesos originales) | Apache 2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral declarado por el autor: 70,3 % de coincidencia top-1 y KLD medio de 0,1244 frente al F16; el autor recomienda Q8_0 o superior para uso con calidad.
- Es un re-host sin modificaciones: cualquier problema del GGUF original de Unsloth se hereda tal cual.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion proporcionada.
- Longitud de contexto y parametros activos no disponibles; hay que consultar la model card de `openai/gpt-oss-20b` para planificar despliegues con contexto largo.
- Las mediciones de throughput corresponden a un backend (Vulkan) ya retirado del motor 1bit; las cifras actuales en HRX GPU no estan publicadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del modelo base y de la cuantizacion original.
- El repositorio tiene pocas descargas (908) y cero likes en el momento de la consulta; no es un artefacto ampliamente validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Cuantizacion original: https://huggingface.co/unsloth/gpt-oss-20b-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
