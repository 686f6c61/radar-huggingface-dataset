# marcelo25/Qwen4-35B-A3B-Basalt-Ampere

## Resumen

Qwen4-35B-A3B-Basalt-Ampere es un paquete autocontenido en formato `.basalt` del modelo Qwen4-35B-A3B, publicado por el usuario marcelo25. Se construye a partir de la cuantizacion UD-Q4_K_XL en GGUF de unsloth, con el tower de vision (mmproj-BF16) y el drafter DFlash 2 de RadixArk integrados en un unico fichero de 35,7 GiB. El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos, arquitectura `qwen4exp` y una ventana de contexto de hasta 400.000 tokens.

La relevancia tecnica del paquete reside en que almacena las hyper-connections en int8 (`hc8`), lo que permite ejecutarlo en GPUs Ampere (sm_86, como una RTX 3090) y arquitecturas posteriores, a diferencia de los packs NVFP4 y MXFP8 de Basalt que exigen Ada o Blackwell (sm_89+). Con decodificacion especulativa DFlash 2, el autor reporta unos 145 tokens/s en un solo stream sobre una RTX 3090, colocando unos 19,6 GiB de pesos en VRAM con un pequeno complemento en RAM.

El paquete esta pensado para servirse mediante Basalt (o su fork Basalt-Ampere para sm_86), exponiendo una API compatible con OpenAI y Anthropic en el puerto 8080. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE, Qwen4-35B-A3B) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | hasta 400.000 tokens |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen), hyper-connections en int8 (`hc8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack autocontenido construido desde GGUF) |
| Tamano del fichero | 35,7 GiB (`Qwen4-35B-A3B-UD-Q4_K_XL.basalt`) |
| SHA-256 | `c85268b46af480b6bc00db249bd76b17947da5b1864a6ad051433e77620c7027` |
| Modelo servido (id) | `Qwen4-35B-A3B UD-Q4_K_XL` |
| Libreria | basalt |
| Vision tower | mmproj-BF16 integrado |
| Drafter especulativo | DFlash 2 (RadixArk) integrado con su vocabulario |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token, identificado en la model card con la arquitectura `qwen4exp`. El paquete no incluye informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base Qwen/Qwen4-35B-A3B y no se detallan en la informacion disponible.

La innovacion del pack es de despliegue, no de entrenamiento: las hyper-connections se almacenan en int8 para habilitar ejecucion en Ampere (sm_86), y el fichero integra en un solo contenedor los pesos cuantizados UD-Q4_K_XL (dos shards GGUF de origen), el tokenizer, el protocolo de chat, el tower de vision en BF16 y el drafter DFlash 2 con su vocabulario. La decodificacion especulativa se configura con `"drafter": "dflash2"` y `"spec": 8`. El motor admite KV cache en int8 (`"kv": "int8"`), vision dinamica (`"vision": "dynamic"`) y expertos residentes en VRAM (`"resident-experts": true`).

## Capacidades

- Generacion de texto y razonamiento con el modelo base Qwen4-35B-A3B (35B totales, 3B activos).
- Capacidades de vision: el pack incluye el tower mmproj-BF16 y soporta vision dinamica configurable.
- Contexto largo de hasta 400.000 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa mediante DFlash 2, con factor de especulacion configurable (`spec: 8`).
- Servidor con API compatible con OpenAI (`/v1/chat/completions`) y con Anthropic en el puerto 8080.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 400.000 tokens de contexto, el modelo puede procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin troceado agresivo, manteniendo coherencia entre secciones.
- Inferencia local en estaciones de trabajo con RTX 3090: el pack esta disenado para Ampere (sm_86) y coloca unos 19,6 GiB de pesos en una GPU de 24 GB, permitiendo servir el modelo en local con unos 145 tokens/s en un solo stream.
- Asistentes con entrada visual: el tower de vision integrado permite enviar imagenes junto al texto en la misma API compatible con OpenAI, util para extraccion de datos de capturas o diagramas.
- Servicio de chat compatible con OpenAI y Anthropic: al exponer ambos formatos de API en el puerto 8080, se puede conectar a clientes y frameworks existentes sin adaptadores personalizados.
- Procesamiento por lotes de alta concurrencia con expertos residentes: la opcion `resident-experts` mantiene los expertos en VRAM con un pequeno complemento en RAM, adecuada para despliegues con `max-running` controlado.
- Evaluacion y prototipado de decodificacion especulativa: el drafter DFlash 2 integrado y el parametro `spec` permiten medir el impacto de la especulacion en latencia y throughput sin montar infraestructura adicional.
- Despliegue en entornos con GPUs Ampere o superiores: al usar hyper-connections en int8, el mismo fichero sirve en sm_86 y en arquitecturas mas nuevas, simplificando la gestion de artefactos en flotas heterogeneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento reportado por el autor es de inferencia: aproximadamente 145 tokens/s en un solo stream con especulacion DFlash 2, medido en una RTX 3090, con unos 19,6 GiB de pesos colocados en una GPU de 24 GB.

## Requisitos de hardware

- VRAM estimada: unos 19,6 GiB de pesos en VRAM en una GPU de 24 GB, con un pequeno complemento en RAM para los expertos no residentes. El fichero completo ocupa 35,7 GiB en disco.
- GPU recomendadas: RTX 3090 (sm_86, Ampere) es el caso de referencia del autor; cualquier GPU Ampere o posterior con al menos 24 GB de VRAM. Los packs NVFP4 y MXFP8 de Basalt, en cambio, requieren Ada o Blackwell (sm_89+).
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 3090, con el reparto de pesos descrito.
- Opciones de despliegue: Basalt (`basalt serve --config qwen4-400k.json`) o el fork Basalt-Ampere para sm_86. El fichero es un pack `.basalt` autocontenido; no se mencionan otras rutas de despliegue en la informacion disponible.
- Latencia y throughput: aproximadamente 145 tokens/s por stream con DFlash 2 en RTX 3090; el resto de metricas no esta disponible.
- Configuracion de referencia: `kv: int8`, `drafter: dflash2`, `spec: 8`, `max-context: 400000`, `max-running: 1`, `vision: dynamic`, `ple-io: direct`, `resident-experts: true`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt-Ampere | 35B totales / 3B activos | 400.000 tokens | `.basalt` (desde UD-Q4_K_XL) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors (base) | Apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF (UD-Q4_K_XL) | Apache-2.0 | Hugging Face |
| Packs NVFP4 / MXFP8 de Basalt | 35B totales / 3B activos | no disponible | `.basalt` | Apache-2.0 | requieren Ada o Blackwell (sm_89+) |

La diferencia clave frente a los packs NVFP4 y MXFP8 de Basalt es la compatibilidad con Ampere (sm_86) gracias a las hyper-connections en int8. Frente al GGUF de unsloth, el pack `.basalt` integra tokenizer, protocolo de chat, tower de vision y drafter DFlash 2 en un unico fichero.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en Hugging Face; es un artefacto reciente sin validacion de la comunidad.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad; no hay benchmarks publicados.
- Los idiomas soportados no estan disponibles en la informacion proporcionada.
- Requiere un build de Basalt con soporte Ampere (por ejemplo, Basalt-Ampere para sm_86); un build estandar puede no ejecutar el pack en GPUs Ampere.
- El despliegue esta ligado al ecosistema Basalt: no se documentan rutas alternativas como llama.cpp, vLLM u Ollama para este fichero.
- La cuantizacion UD-Q4_K_XL introduce perdida de precision frente al modelo base en BF16; no se cuantifica su impacto.
- El rendimiento reportado (145 tokens/s) corresponde a una RTX 3090 con `max-running: 1`; no hay datos de concurrencia superior.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los artefactos de origen (unsloth, RadixArk) deben verificarse por separado.
- El paquete ocupa 35,7 GiB en disco y exige al menos 24 GB de VRAM para el reparto descrito.

## Enlaces

- Hugging Face: https://huggingface.co/marcelo25/Qwen4-35B-A3B-Basalt-Ampere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ampere (sm_86): https://github.com/dunkman/Basalt-Ampere
