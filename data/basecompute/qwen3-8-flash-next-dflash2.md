# basecompute/Qwen3.8-Flash-Next-DFlash2

## Resumen

Qwen3.8-Flash-Next-DFlash2 (empaquetado por basecompute como `Qwen3.8-Flash-Next-DFlash2-BF16.base`) es un modelo "drafter" de decodificacion especulativa basado en DFlash 2, originalmente publicado por incoai para el modelo objetivo Qwen/Qwen3.8-Flash-Next. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica y acepta o rechaza, acelerando la inferencia sin alterar la distribucion de salida del modelo principal.

El repositorio de basecompute no entrena ni modifica los pesos: los repaqueta en formato `.base` para el runtime baseRT (version 0.6.2 o superior), orientado a Apple Silicon. El peso del fichero es de 1,21 GB en BF16 (con vectores pequenos en F16), coherente con un drafter de pocos parametros acoplado a un modelo grande. Su relevancia es practica: permite desplegar decodificacion especulativa sobre Qwen3.8-Flash-Next en hardware Apple sin depender de infraestructura CUDA.

Al estar disenado como componente auxiliar, el drafter solo tiene sentido en combinacion con `basecompute/Qwen3.8-Flash-Next-BaseQuant-V1` como modelo objetivo y con el runtime baseRT; no debe evaluarse como modelo independiente de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash 2 (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para pesos principales y F16 para vectores pequenos; no se documentan cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.base` (formato propietario del runtime baseRT); fichero `Qwen3.8-Flash-Next-DFlash2-BF16.base` de 1,21 GB |

## Arquitectura y entrenamiento

DFlash 2 es un modulo de decodificacion especulativa: genera borradores de varios tokens que el modelo objetivo (Qwen3.8-Flash-Next) valida antes de aceptarlos. Segun la model card, el modelo objetivo "comprueba cada borrador antes de aceptarlo", lo que garantiza que la salida final coincide con la del modelo principal. La informacion disponible no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si el drafter emplea bloques densos o comparten pesos con el objetivo.

El repositorio de basecompute es una conversion de `incoai/Qwen3.8-Flash-Next-DFlash2` en la revision `a22a1744e85c17364dcc54a6a420af7135d4c7f6`, sin modificacion de precision (BF16/F16) y con empaquetado para baseRT 0.6.2 o superior. No hay informacion publica sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la propia decodificacion especulativa. El SHA-256 del fichero publicado es `ba62a6212b417af675f2830bd57eaeb35b20054d9c675218515eedbb6508c544`.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa junto a Qwen3.8-Flash-Next.
- Verificacion de borradores delegada al modelo objetivo, que acepta o rechaza cada propuesta.
- Aceleracion de la inferencia autoregresiva en hardware Apple Silicon mediante el runtime baseRT.
- No es un modelo autonomo: no genera texto por si solo ni se despliega sin el modelo objetivo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; el drafter hereda indirectamente las capacidades del modelo objetivo, no las propias.
- Soporte multilingue: no disponible (depende del modelo objetivo).

## Casos de uso

- Despliegue local en Apple Silicon: usar el drafter con `basert serve <modelo objetivo .base> --speculate dflash:./Qwen3.8-Flash-Next-DFlash2-BF16.base` para reducir la latencia de generacion en Mac con chip Apple, sin GPU dedicada.
- Servicio de chat de baja latencia en produccion: la decodificacion especulativa persigue reducir los tokens/s efectivos de un chatbot desplegado con Qwen3.8-Flash-Next, siempre que el caso de uso admita el coste de memoria extra del drafter.
- Generacion de codigo interactiva: en asistentes de autocompletado o edicion de codigo que empleen Qwen3.8-Flash-Next como base, el drafter amortiza la latencia en respuestas de varios cientos de tokens.
- Prototipado e investigacion de decodificacion especulativa: permite medir tasas de aceptacion y speedups del drafter DFlash 2 frente a decodificacion autoregresiva estandar en un entorno baseRT reproducible.
- Equipos con requisitos de soberania de datos: al ser pesos Apache-2.0 ejecutables en local en Apple Silicon, permite inferencia on-premise sin depender de APIs externas ni de GPUs CUDA.
- Integracion en pipelines de evaluacion de runtimes: verificar el rendimiento de baseRT 0.6.2 o superior y la compatibilidad del fichero `.base` antes de adoptar el stack en un entorno productivo.
- Compartir y auditar ficheros: el SHA-256 publicado y la referencia a la revision original permiten verificar la procedencia del empaquetado en cadenas de suministro internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se proporcionan tasas de aceptacion de borradores, speedups medidos ni cifras de latencia o throughput en Apple Silicon.

## Requisitos de hardware

- VRAM o memoria unificada: el fichero del drafter ocupa 1,21 GB en BF16/F16; la memoria total debe sumar la del modelo objetivo (no indicada en la informacion disponible).
- Hardware objetivo declarado: Apple Silicon (tag `apple-silicon`), ejecutado a traves de baseRT 0.6.2 o superior.
- Cabe en consumer GPU o Mac: el drafter en si cabria en cualquier GPU consumer, pero el runtime documentado es baseRT para Apple Silicon; no se documenta soporte para CUDA.
- Opciones de despliegue: `basert serve` con `--speculate dflash:<ruta al .base>`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este empaquetado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rol | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basecompute/Qwen3.8-Flash-Next-DFlash2 | Drafter DFlash 2 para baseRT | 1,21 GB (BF16/F16) | `.base` | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Drafter DFlash 2 original | no disponible | no disponible | Apache-2.0 (segun el repo derivado) | Hugging Face |
| inp y Qwen/Qwen3.8-Flash-Next (objetivo) | Modelo objetivo a acelerar | no disponible | no disponible | no disponible | Hugging Face |
| basecompute/Qwen3.8-Flash-Next-BaseQuant-V1 (objetivo) | Modelo objetivo cuantizado para baseRT | no disponible | `.base` | no disponible | Hugging Face |

No se dispone de alternativas de drafter (por ejemplo, variantes de decodificacion especulativa de otros autores) con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- No funcional por si solo: sin el modelo objetivo y baseRT, el fichero `.base` no produce texto.
- Requiere baseRT 0.6.2 o posterior; versiones anteriores no son compatibles segun la model card.
- Orientado a Apple Silicon: no se documenta soporte para CUDA, ROCm ni otros backends.
- Al ser un drafter, su rendimiento depende enteramente de la tasa de aceptacion del modelo objetivo; no se aporta medida empirica del speedup.
- Licencia Apache-2.0: permite uso comercial, pero los pesos originales son de incoai y basecompute solo los reempaqueta; conviene verificar la licencia del modelo objetivo (Qwen3.8-Flash-Next) por separado antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente (creado el 2026-12-23), sin validacion comunitaria.
- No se publican idiomas, contexto, parametros ni dataset de entrenamiento, lo que impide evaluar sesgos o riesgos de alucinacion propios del drafter.
- Riesgo inherente a su rol: los borradores erroneos se rechazan por el verificador del modelo objetivo, pero un fallo de integracion en el runtime podria degradar la calidad de la salida; procede auditar el SHA-256 y la revision referenciada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/basecompute/Qwen3.8-Flash-Next-DFlash2
- Drafter original de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo objetivo cuantizado para baseRT: https://huggingface.co/basecompute/Qwen3.8-Flash-Next-BaseQuant-V1
