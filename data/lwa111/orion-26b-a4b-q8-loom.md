# lwa111/Orion-26B-A4B-Q8-loom

## Resumen
Orion-26B-A4B-Q8-loom es un paquete de distribucion (bundle) para el runtime AMD Loom (libreria `hrx-loom`) que permite ejecutar el modelo Orion-26B-A4B-v1.1 de TheDrummer sobre hardware AMD Strix Halo. No contiene pesos propios: referencia mediante `model.json.lock` un GGUF Q8_0 alojado en el repositorio de bartowski, que la herramienta Lemonade descarga automaticamente al hacer `pull`. El modelo subyacente es un transformer de arquitectura MoE de tipo gemma4 con 26.000 millones de parametros totales y 4.000 millones activos por token.

La relevancia de este paquete es de infraestructura mas que de modelado: demuestra que un MoE de 26B en cuantizacion Q8_0 (26,9 GB) puede servirse en un SoC con memoria unificada como Strix Halo con mejoras medidas del 11 % en decodificacion, del 17 % en decodificacion con contexto de 2k y del 59 % en prefill frente a llama.cpp con backend ROCm. Es un port solo de texto: la entrada de imagen (mmproj) no esta soportada todavia porque las capas deslizantes de gemma4 requieren atencion bidireccional sobre los tokens de imagen, no implementada en los kernels de atencion de Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia gemma4) |
| Parametros totales | 26B |
| Parametros activos | 4B (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF de 26,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF Q8_0 referenciado externamente; bundle con `model.json.lock` |
| Runtime | hrx-loom (AMD Loom), via Lemonade |
| Modelo base | TheDrummer/Orion-26B-A4B-v1.1 |

## Arquitectura y entrenamiento
El modelo subyacente, Orion-26B-A4B-v1.1, es un MoE de la familia gemma4 con 26B de parametros totales y 4B activos por token, lo que reduce el coste computacional por token a aproximadamente una sexta parte del total. La model card del port no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; esos datos corresponden a la ficha del modelo base, no incluida en la informacion disponible.

La innovacion tecnica de este repositorio es el port a Loom: kernels de atencion y de prefill optimizados para el acelerador grafico integrado de AMD Strix Halo, con validacion contra llama.cpp mediante comparacion token a token (PASS) y prueba de consistencia (PASS). El bundle no incrusta el GGUF; lo referencia por revision y hash sha256 para garantizar reproducibilidad.

## Capacidades
- Generacion de texto en modo solo texto; la entrada de imagen no esta soportada en este port.
- Razonamiento y generacion de codigo heredados del modelo base gemma4 MoE (no detallados en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Ejecucion local en hardware AMD Strix Halo mediante el runtime Loom y la herramienta Lemonade.

## Casos de uso
- Inferencia local en equipos con APU AMD Strix Halo: el paquete permite servir un MoE de 26B en Q8_0 (26,9 GB) sobre memoria unificada, con 48 tok/s de decodificacion y 2042 tok/s de prefill, sin depender de GPU discreta.
- Asistentes de codigo en estacion de trabajo: con 4B de parametros activos por token, el coste por token es bajo y el prefill rapido (2042 tok/s) reduce la latencia percibida al pegar ficheros grandes en el prompt.
- Procesamiento de documentos largos en local: el prefill de 2042 tok/s frente a 1282 tok/s de llama.cpp ROCm hace viable ingerir prompts extensos en un portatil o mini-PC con Strix Halo.
- Prototipado de pipelines de agentes en entornos sin GPU NVIDIA: el runtime Loom se integra con Lemonade mediante una receta declarativa (`recipe: loom`), lo que simplifica el despliegue reproducible.
- Evaluacion comparativa de runtimes: el repositorio sirve como referencia validada (comparacion token a token contra llama.cpp) para medir el rendimiento de Loom frente a ROCm en el mismo hardware.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del modelo base facilita su uso comercial y su redistribucion interna.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo con cuantizacion Q8_0:

| Metrica | Loom | llama.cpp ROCm | Ganancia |
|---|---|---|---|
| Decodificacion | 48,0 tok/s | 43,0 tok/s | +11 % |
| Decodificacion con contexto de 2k | 44,8 tok/s | 38,2 tok/s | +17 % |
| Prefill | 2042 tok/s | 1282 tok/s | +59 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: el GGUF Q8_0 ocupa 26,9 GB, por lo que se necesita al menos 32 GB de memoria unificada o VRAM para dejar margen a la cache KV y al runtime.
- Hardware objetivo: AMD Strix Halo (APU con memoria unificada); es el unico hardware para el que se publican metricas.
- GPU discretas (A100, H100, RTX 4090): no disponible; el runtime Loom esta orientado a AMD Strix Halo y no se documenta soporte para otras GPU.
- Despliegue: Lemonade con `recipe: loom` o `lemonade pull lwa111/Orion-26B-A4B-Q8-loom`; el GGUF se descarga automaticamente desde `bartowski/TheDrummer_Orion-26B-A4B-v1.1-GGUF`.
- Latencia y throughput: 48,0 tok/s de decodificacion, 44,8 tok/s con contexto de 2k y 2042 tok/s de prefill en Strix Halo con Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Orion-26B-A4B-Q8-loom (este) | 26B totales / 4B activos | no disponible | MIT | Bundle Loom para Strix Halo |
| TheDrummer/Orion-26B-A4B-v1.1 | 26B totales / 4B activos | no disponible | no disponible | Modelo base en Hugging Face |
| bartowski/TheDrummer_Orion-26B-A4B-v1.1-GGUF | 26B totales / 4B activos | no disponible | no disponible | GGUF para llama.cpp y similares |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye alternativas de otros autores con datos verificables.

## Limitaciones y advertencias
- Port solo de texto: la entrada de imagen (mmproj) no funciona porque gemma4 requiere atencion bidireccional sobre tokens de imagen en capas deslizantes, no implementada en los kernels de Loom.
- Dependencia de un GGUF externo: el bundle no contiene los pesos; requiere acceso al repositorio de bartowski en la revision fijada y descarga de 26,9 GB.
- Hardware restringido: las metricas y el soporte se limitan a AMD Strix Halo; no hay datos de rendimiento en otras plataformas.
- Contexto maximo, idiomas y sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el comportamiento tipico de un modelo de 26B con 4B activos.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del modelo base TheDrummer/Orion-26B-A4B-v1.1, no incluida en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de terceros sin validacion comunitaria amplia.

## Enlaces
- Bundle en Hugging Face: https://huggingface.co/lwa111/Orion-26B-A4B-Q8-loom
- Modelo base: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- GGUF referenciado: https://huggingface.co/bartowski/TheDrummer_Orion-26B-A4B-v1.1-GGUF (revision `ecc1d958b6b4a83445ab80262965e151e00d97ac`)
