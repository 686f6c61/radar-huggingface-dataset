# johnlockejrr/Inkling-2-Mini-Cyber-GGUF

## Resumen

Inkling-2-Mini-Cyber-GGUF es una cuantizacion GGUF del fine-tune de ciberseguridad y red team `sergiogmn/Inkling-2-Mini-Cyber`, que a su vez deriva del modelo base `thinkingmachines/Inkling-2-Mini`. El repositorio lo publica el usuario `johnlockejrr` y su proposito no es ofrecer una cuantizacion generica, sino un layout de tensores compatible con UD-Q4_K_XL pensado especificamente para ejecutarse en AMD Loom sobre hardware Strix Halo (gfx1151). Se trata, por tanto, de un artefacto de despliegue muy orientado a un stack concreto, no de un checkpoint de proposito general.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26.070.390.272 parametros totales (unos 26.000 millones), segun los metadatos de safetensors del modelo original. La arquitectura declarada en los metadatos GGUF es `inkling2_loop`, una variante con tensores de bucle (loop controllers) que muchos builds de llama.cpp no reconocen. El checkpoint publicado contiene unicamente la parte de texto: el proyector de vision `mmproj` del repo Cyber original no se incluye.

La relevancia de este repositorio es acotada pero clara: permite ejecutar un fine-tune de ciberseguridad de ~26B en una maquina consumer con GPU integrada AMD Strix Halo, mediante el runtime Loom, con un reparto de cuantizacion hibrido (Q8_0 en atencion y embeddings, NVFP4 en los expertos de las capas 0-19 y Q8_0 en las capas 20-23). La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (`inkling2_loop` segun metadatos GGUF) |
| Parametros totales | 26.070.390.272 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL compatible: Q8_0 (atencion, embeddings, salida seleccionada y expertos de capas 20-23), NVFP4 con escalas F32 (expertos de capas 0-19), F32/BF16 (norms, routers, loop controllers, queries) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de ~16,4 GiB, 734 tensores) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con un mecanismo de bucle interno, identificado en los metadatos como `inkling2_loop`. La model card del repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible. Lo que si se documenta es la cadena de derivacion: el fine-tune Cyber parte del modelo base de Thinking Machines, se publico primero como GGUF Q8_0/IQ en `sergiogmn/Inkling-2-Mini-Cyber-GGUF` y despues se recuantizo aqui.

La innovacion tecnica de este repositorio es el layout de cuantizacion y el renombrado de tensores. Se parte del Q8_0 de origen, se aplica `llama-quantize --allow-requantize` con un fichero de tipos por tensor al estilo Unsloth y se ejecuta un script (`align_ud_for_loom.py`) que renombra los tensores de bucle a los nombres que espera loom-fun y ajusta las escalas de los expertos. El resultado es un checkpoint alineado con el conjunto de tensores UD-Q4_K_XL que usan las tarjetas Loom de Inkling, con los expertos de las capas iniciales en NVFP4 y escalas F32 inicializadas a uno (la magnitud la portan las escalas de bloque). El borrador especulativo (DFlash/DSpark) no se incluye en este repo: debe tomarse de `unsloth/Inkling-2-Mini-GGUF`.

## Capacidades

- Generacion de texto conversacional en ingles, con el pipeline declarado `text-generation`.
- Razonamiento y asistencia en tareas de ciberseguridad y red team, heredadas del fine-tune Cyber.
- Capacidad de codigo y analisis tecnico, propia del modelo base, aunque no cuantificada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Vision: no incluida en este repositorio (el `mmproj` del repo Cyber no se distribuye aqui); el checkpoint es solo backbone de texto.
- Decodificacion especulativa: posible con el drafter externo `dspark-Inkling-2-Mini-Q8_0.gguf` de Unsloth, no incluido.

## Casos de uso

- Analisis de vulnerabilidades asistido: el fine-tune Cyber esta orientado a red team, por lo que puede emplearse para revisar configuraciones, trazas y fragmentos de codigo en busca de patrones de riesgo, con supervision humana en todo momento.
- Formacion y simulacros de seguridad: generacion de escenarios, explicaciones de tecnicas y material didactico para equipos de seguridad, aprovechando el ajuste especifico del modelo.
- Despliegue en estaciones de trabajo con GPU integrada AMD: el layout UD-Q4_K_XL y el tama\u00f1o de ~16,4 GiB permiten ejecutar un MoE de ~26B en Strix Halo mediante Loom, sin GPU dedicada.
- Laboratorios de investigacion con hardware AMD: validacion de pipelines de cuantizacion hibrida NVFP4/Q8_0 y del runtime Loom en un caso real de modelo MoE con bucles.
- Generacion de informes tecnicos de seguridad en ingles: redaccion de hallazgos, resumenes de incidencias y recomendaciones, dado el soporte de idioma unico.
- Prototipado de asistentes conversacionales especializados: integracion en un servicio `loom-serve` para conversaciones multi-turno en dominios de seguridad, siempre que el contexto configurado sea suficiente (longitud no documentada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa ~16,4 GiB; se necesita al menos esa cantidad de memoria grafica o compartida, mas overhead de runtime y cache KV (no cuantificado en la informacion disponible).
- GPU recomendadas: AMD Strix Halo (gfx1151) es el objetivo declarado. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU consumer: si, en APUs AMD Strix Halo con memoria unificada; no hay evidencia de que funcione en GPUs consumer NVIDIA con los runtimes habituales.
- Opciones de despliegue: `loom-serve` de hrx-loom (>=0.3.0) con `--pool_backing=fixed` y dispositivo `amdgpu://`. Los builds estandar de llama.cpp y lemonade no cargan la arquitectura `inkling2_loop`; se requiere el paquete Loom o un fork que la soporte.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-GGUF (este repo) | ~26B (MoE) | no disponible | UD-Q4_K_XL hibrido NVFP4/Q8_0, ~16,4 GiB | Apache 2.0 | GGUF para AMD Loom |
| sergiogmn/Inkling-2-Mini-Cyber-GGUF | ~26B (MoE) | no disponible | Q8_0 / IQ | Apache 2.0 | GGUF generico (incluye mmproj de vision) |
| thinkingmachines/Inkling-2-Mini | ~26B (MoE) | no disponible | safetensors originales | no disponible | Modelo base |
| unsloth/Inkling-2-Mini-GGUF | ~26B (MoE) | no disponible | UD-Q4_K_XL y otras | no disponible | GGUF generico + drafter DSpark |

## Limitaciones y advertencias

- Compatibilidad restringida: la arquitectura `inkling2_loop` no la cargan los builds estandar de llama.cpp ni lemonade; sin el paquete Loom o un fork compatible el modelo no arranca.
- Solo texto: el proyector de vision del repo Cyber no se incluye, por lo que se pierden las capacidades multimodales del fine-tune original.
- Idioma unico: metadatos declaran solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Dominio sensible: es un fine-tune de ciberseguridad y red team; su uso debe acompanarse de revision humana y de controles de uso aceptable. La model card remite a las notas de uso del repo Cyber.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en dominios tecnicos.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del fine-tune Cyber antes de desplegar en produccion.
- Longitud de contexto no documentada: planificar el dimensionado de cache KV con margen y validar en el hardware objetivo.
- Artefacto muy especifico: el layout esta optimizado para Strix Halo y Loom; migrarlo a otro stack requerira reconversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-Cyber-GGUF
- Tarjeta Loom companera: https://huggingface.co/johnlockejrr/Inkling-2-Mini-Cyber-loom
- Fine-tune Cyber GGUF (origen): https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth (drafter DSpark): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
