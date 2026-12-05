# CanadaApollo6/Ornith-1.5-35B-A3B-DFlash

## Resumen

Ornith-1.5-35B-A3B-DFlash es un checkpoint borrador (draft model) de decodificacion especulativa disenado para acelerar la inferencia del modelo objetivo Ornith-1.5-35B-A3B, un modelo de mezcla de expertos de la familia Ornith-1.5 desarrollada por ornith-ai. No es un modelo de lenguaje autonomo: se ejecuta junto al modelo objetivo bajo un stack de inferencia compatible con DFlash (vLLM o SGLang) y su funcion es proponer bloques de tokens especulativos que el modelo grande verifica.

El componente DFlash emplea un modelo borrador ligero basado en difusion de bloques (block-diffusion) que genera multiples tokens en paralelo, en lugar de de forma autorregresiva secuencial. El modelo objetivo verifica esas propuestas, preservando la distribucion de salida original mientras se incrementa el throughput de decodificacion. El repositorio incluye unicamente el checkpoint borrador y la configuracion de serving; el modelo objetivo debe descargarse por separado.

Este repositorio concreto (CanadaApollo6/Ornith-1.5-35B-A3B-DFlash) es un espejo sin modificaciones del original ornith-ai/Ornith-1.5-35B-A3B-DFlash, mantenido para que el catalogo M3TiS descargue solo desde esa cuenta. El checkpoint borrador contiene 385.906.176 parametros (aproximadamente 386M) en formato safetensors, con un tamano de repositorio de 0,8 GB y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de difusion de bloques (block-diffusion) para decodificacion especulativa, sobre base Qwen3/Qwen3.5 |
| Parametros totales | 385.906.176 (checkpoint borrador DFlash) |
| Parametros activos | No aplica al borrador; el modelo objetivo Ornith-1.5-35B-A3B activa aproximadamente 3B por token (MoE) |
| Longitud de contexto | No disponible para el borrador; el ejemplo de serving del modelo objetivo usa max-model-len 32768 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, requiere trust-remote-code) |

## Arquitectura y entrenamiento

El checkpoint DFlash es un modelo borrador ligero de aproximadamente 386M de parametros que utiliza difusion de bloques para proponer multiples tokens de forma paralela. Se acopla al modelo objetivo Ornith-1.5-35B-A3B, que actua como verificador: las propuestas del borrador se aceptan o rechazan segun la verificacion del modelo grande, de modo que la distribucion de salida final se mantiene fiel a la del modelo objetivo. El tamano de bloque especulativo recomendado en los ejemplos de serving es de 8 tokens.

El modelo objetivo Ornith-1.5-35B-A3B pertenece a la familia Ornith-1.5, construida sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales. Ornith-1.5 amplia el bucle de auto-mejora de Ornith-1.0 optimizando conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo. Es un modelo de mezcla de expertos de tamano medio que activa aproximadamente 3B parametros por token.

No se dispone de informacion detallada sobre el dataset de entrenamiento del borrador DFlash (numero de tokens, composicion, si hubo RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Aceleracion de decodificacion especulativa: propone bloques de tokens en paralelo para que el modelo objetivo los verifique, incrementando el throughput sin alterar la distribucion de salida.
- Integracion con vLLM (metodo `dflash`, `num_speculative_tokens` configurable) y SGLang (algoritmo `DFLASH`, `speculative-dflash-block-size` configurable).
- No es un modelo de lenguaje autonomo: no genera texto por si mismo fuera del stack de decodificacion especulativa.
- El modelo objetivo asociado soporta modo de razonamiento con etiquetas think, tool calling con bloques de llamada a herramientas y razonamiento multi-paso para agentes.
- Capacidades multilingues del modelo objetivo: no disponibles en la informacion proporcionada.

## Casos de uso

- Serving de baja latencia en produccion: desplegar Ornith-1.5-35B-A3B con el borrador DFlash en vLLM o SGLang para reducir la latencia por token en cargas interactivas, manteniendo la calidad del modelo objetivo gracias a la verificacion.
- Reduccion de coste por token en APIs: al aumentar el throughput de decodificacion con el mismo hardware, se reduce el coste computacional por peticion en servicios de generacion de texto a gran escala.
- Asistentes de codigo en IDE: acelerar la generacion de codigo del modelo objetivo en escenarios de autocompletado y refactorizacion donde la latencia perceptible es critica, aprovechando las capacidades de codigo y agenticas de Ornith-1.5-35B-A3B.
- Pipelines de agentes multi-paso: acelerar bucles de razonamiento y tool calling donde se encadenan muchas llamadas al modelo y la latencia acumulada es determinante.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: usar este checkpoint como referencia para medir ganancias de throughput frente a decodificacion autorregresiva estandar en un mismo hardware.
- Despliegue con contexto largo: combinado con el modelo objetivo configurado a 32768 tokens de contexto, sirve para tareas de resumen y analisis de documentos extensos donde el coste de decodificacion domina.
- Investigacion en difusion de bloques para LLMs: estudiar el comportamiento de un borrador de difusion de bloques acoplado a un verificador MoE en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una imagen de resultados de evaluacion del modelo objetivo Ornith-1.5-35B-A3B, pero no se proporcionan cifras numericas en el texto. Tampoco se documentan mediciones de speedup o throughput del borrador DFlash.

## Requisitos de hardware

- El borrador DFlash ocupa aproximadamente 0,8 GB en safetensors, por lo que su huella de memoria es reducida en comparacion con el modelo objetivo.
- El requisito dominante es el modelo objetivo Ornith-1.5-35B-A3B (MoE de 35B totales, ~3B activos); la VRAM necesaria depende de su cuantizacion, no disponible en la informacion proporcionada.
- El ejemplo de serving de vLLM usa `--tensor-parallel-size 1` y `--gpu-memory-utilization 0.85`, lo que sugiere despliegue en una unica GPU de gran capacidad; no se especifica el modelo de GPU concreto.
- Opciones de despliegue documentadas: vLLM >= 0.20.2 (probado con 0.28.0) y SGLang 0.5.18, ambos con `--trust-remote-code`. Transformers >= 5.8.1 para uso via libreria.
- No se proporcionan datos de latencia ni throughput estimados.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos borradores de decodificacion especulativa comparables con datos de parametros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- El checkpoint no es un modelo autonomo: ejecutarlo sin el modelo objetivo Ornith-1.5-35B-A3B y sin un stack compatible con DFlash no produce resultados validos.
- Requiere versiones recientes y especificas de runtime (Transformers >= 5.8.1, vLLM >= 0.20.2, SGLang 0.5.18) y `trust-remote-code` por el codigo personalizado, lo que implica ejecutar codigo no auditado.
- Este repositorio es un espejo no oficial mantenido por CanadaApollo6; la fuente canonica y el soporte corresponden a ornith-ai. Sin descargas ni likes registrados en el momento de la ficha.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue del borrador; al heredar la distribucion del modelo objetivo, cualquier sesgo de este se preserva por diseno.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo objetivo Ornith-1.5-35B-A3B, que se distribuye por separado.
- El tamano de bloque especulativo (8 en los ejemplos) debe ajustarse segun el hardware; un valor inadecuado puede degradar la ganancia de throughput.
- No hay informacion sobre cuantizaciones soportadas del borrador ni sobre su interoperabilidad con llama.cpp u Ollama.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/CanadaApollo6/Ornith-1.5-35B-A3B-DFlash
- Repositorio original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-DFlash
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
