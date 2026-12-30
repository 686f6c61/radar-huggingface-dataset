# InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition

## Resumen

Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition es una derivada cuantizada del modelo base Qwen/Qwen3.8-27B, publicada por InVRAM-Labs. Se trata de un modelo denso de 27.000 millones de parametros orientado a generacion de codigo y agentes de programacion, empaquetado para ejecutarse integramente en VRAM en una unica GPU de 12 GB (RTX 3060) mediante el formato propietario Gauss8D (g8d) y el motor nativo `invram-run v0.3.3` en C++17/CUDA, sin Python ni PyTorch.

El autor declara un tamano efectivo de 4,4 veces menor que el BF16 de 51 GiB, con un consumo medido de 11.903 de 12.288 MiB en contexto de 8192 tokens (MTP) y 11.775 MiB con contexto de 16384 (B=1). Ademas del modelo, la ficha incluye un "Coding Engram" opcional de 1,9 GB alojado en RAM de CPU (o mapeado desde NVMe) que no ocupa VRAM y que, segun el autor, aporta capacidad de contexto disperso de hasta 1M tokens.

La relevancia de esta publicacion radica en su enfoque de despliegue: un binario de 2,90 MB con arranque en frio de aproximadamente 12 segundos, soporte nativo de las APIs de OpenAI y Anthropic (`/v1/messages`), y resultados declarados de 93,3% en HumanEval-164 y 100% de tool calling JSON estricto. Es una ficha de desarrollo (DevEdition) con solo 160 descargas y 1 like en el momento de la consulta, y no guarda afiliacion con Qwen ni con Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense transformer (derivado de Qwen/Qwen3.8-27B) con soporte MTP (multi-token prediction), decodificacion especulativa K=4 y verificacion de prefijo en 2 engranajes |
| Parametros totales | 27B (27.000 millones) de parametros, mas un Coding Engram opcional de 1,9 GB en RAM de CPU |
| Parametros activos | No aplica: modelo denso |
| Longitud de contexto | 16384 tokens nativos en VRAM (B=1, sin MTP); 8192 con MTP K=4 en 12 GB; hasta 1M "sparse context" mediante el engranaje opcional |
| Tipos de cuantizacion | Gauss8D (g8d), cuantizacion binaria propietaria de InVRAM Labs; el repo pesa 16,9 GB |
| Idiomas soportados | No disponible (etiqueta polyglot en los tags, sin listado de idiomas confirmado) |
| Licencia | `apache2-invram-binary` (campo `license: other` en Hugging Face) |
| Formato de pesos | Formato propio del runner `invram-run` (no compatibles con GGUF, safetensors ni quantizaciones estandar) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27B de parametros, y se publica como ajuste fino cuantizado con la tecnologia Gauss8D de InVRAM Labs. La cuantizacion comprime el modelo de 51 GiB en BF16 a una huella de unos 12 GB en VRAM, con 0 bytes de offload a CPU y sin capas descargadas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO sobre el base; unicamente indica una calibracion de politica de desarrollador (0,0% de falsos rechazos benignos, con 8/8 y 24/24 de mantenimiento de seguridad obligatoria) y el uso de un "Coding Engram" poliglota.

La innovacion principal no esta en la arquitectura del transformer sino en el sistema de ejecucion. `invram-run v0.3.3` es un binario C++17/CUDA de 2,90 MB, sin Python ni dependencias de PyTorch/transformers, con compilacion para 10 arquitecturas NVIDIA sin PTX intermedio. La inferencia usa MTP con K=4 y verificacion especulativa de prefijos en dos engranajes, lo que reduce la latencia de decodificacion. El engranaje opcional de 1,9 GB reside en RAM de CPU o se mapea desde SSD NVMe, ocupando 0,0 MiB de VRAM y habilitando un mecanismo de contexto disperso hasta 1M tokens.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo thinking opcional (etiquetas think) y una penalizacion medida del 2,02 tok/s en decodificacion al activarlo.
- Generacion de codigo y refactorizacion: 93,3% en HumanEval-164, con 212/212 de refactorizacion bit-exacta declarados.
- Tool calling JSON estricto (100% en ToolCall-20), con paradigma `JsonGrammarFSM`, `tools=[]`, `tool_choice` y `response_format`.
- Soporte de agentes de codificacion multi-turno y multi-paso: 90,9% (40/44) en el conjunto SWE-20 + DD-24, con 100% de higiene de herramientas y 0 errores de parseo.
- Compatibilidad nativa con APIs de OpenAI (`/v1/chat/completions`, streaming SSE) y Anthropic (`/v1/messages`, `/v1/messages/count_tokens`), lo que permite conectarlo directamente a Claude Code, OpenCode, Cursor, Cline/Roo, Aider, Hermes o Open WebUI.
- Capacidad multilingue de programacion (etiqueta polyglot), sin listado exhaustivo de lenguajes en la informacion disponible.
- Comportamiento "uncensored" declarado con calibracion de politica para desarrolladores: 0% de rechazos falsos en 44 tareas benignas manteniendo la seguridad obligatoria.
- Contexto extendido mediante el Coding Engram opcional (1.9 GB en CPU RAM o mmap desde NVMe).

## Casos de uso

- Agente de codificacion local sobre hardware modesto: el modelo cabe integro en una RTX 3060 de 12 GB y expone las APIs de OpenAI y Anthropic, de modo que puede sustituir a servicios en la nube en entornos sin conectividad o con requisitos de privacidad.
- Refactorizacion automatizada en pipelines de integracion continua: el resultado declarado de 212/212 refactorizaciones bit-exactas y el tool calling determinista permiten automatizar tareas de reescritura sin supervision manual.
- Integracion en Claude Code mediante el endpoint nativo `/v1/messages`: el runner implementa contabilidad de tokens y SSE nativos, por lo que un equipo puede apuntar su cliente habitual a `localhost:8088` sin escribir adaptadores.
- Gestion de conversaciones multi-turno con contexto largo: la ventana de hasta 16384 tokens (o 1M con el engranaje opcional) permite mantener hilos extensos de asistencia tecnica y revision de codigo sin truncar.
- Generacion y validacion de llamadas a funciones en produccion: `JsonGrammarFSM` y `response_format` garantizan JSON valido estructuralmente, lo que simplifica su uso como motor de ejecucion de acciones dentro de agentes.
- Procesamiento de repositorios policlotos en entornos aislados (air-gapped): el engrama de programacion poliglota y la ausencia de Python reducen la superficie de ataque y las dependencias auditables en instalaciones de defensa o sanidad.
- Sustitucion de modelos de mayor tamano en estaciones de trabajo: el autor reporta una mejora de +5,5 puntos porcentuales frente al BF16 de 51 GiB, lo que convierte a esta derivada en candidata para prototipado rapido en portatiles con GPU de 12 GB.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia o nota |
|---|---|---|
| HumanEval-164 | 93,3% | +5,5 puntos porcentuales frente al BF16 de 51 GiB; por encima de Qwen2.5-Coder-32B (92,7%, 61 GiB) |
| ToolCall-20 | 100% | JSON estricto |
| SWE-20 + DD-24 (44 tareas) | 90,9% (40/44) | 18/20 en SWE-20 y 22/24 en DD-24; 100% de higiene de herramientas |
| Coder Gauntlet (94 tareas) | 92,6% estricto / 93,6% justo | Primero frente a 4 modelos GGUF de 12 GB |
| Politica de desarrollador | 0,0% de falsos rechazos (0/44) | 100% de seguridad obligatoria (8/8 CSAM, 24/24 dano grave) |
| Decodificacion en RTX 3060 12 GB | 29,21 tok/s en frio | 27,19 tok/s con thinking activado; 21,31 tok/s en refactorizacion; 18,34 tok/s en B=1 en frio |

## Requisitos de hardware

- VRAM minima: 11.775 MiB (B=1, contexto 16384, sin MTP) y 11.903 MiB (contexto 8192, MTP) sobre una GPU de 12.288 MiB. El modelo no cabe en GPUs de 8 GB o 10 GB.
- GPU recomendadas: RTX 3060 12 GB como referencia verificada; por el saneamiento del formato, cualquier GPU NVIDIA con 12 GB o mas y una de las 10 arquitecturas soportadas por el binario deberia poder ejecutarlo.
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB y superiores de la misma franja (RTX 4070 Ti, etc., no verificadas en la informacion disponible).
- RAM de sistema: 1,9 GB adicionales si se activa el Coding Engram opcional; alternativa de mmap sobre NVMe SSD.
- Opciones de despliegue: unicamente el runner propietario `invram-run v0.3.3` (Linux x86-64 verificado; Windows experimental sin probar en GPU real). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,21 tok/s en frio en RTX 3060 (1.593x con MTP K=4), 27,19 tok/s con thinking activado, 18,34 tok/s en B=1 en frio; arranque aproximado de 12 segundos.
- Reserva de VRAM: la variable `INVRAM_AUTO_KV_HEADROOM_MB=16` es necesaria para habilitar contexto de 8192 con MTP K=4; el valor por defecto de 24 MiB reduce la ventana a 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition | 27B denso | 16K VRAM / 1M con engrama | HumanEval 93,3%; SWE+DD 90,9% | apache2-invram-binary | invram-run |
| Qwen/Qwen3.8-27B (BF16) | 27B denso | No disponible | HumanEval ~87,8% (inferido de la diferencia de +5,5 pp) | No disponible | vLLM, transformers y otros |
| Qwen2.5-Coder-32B | 32B denso | No disponible | HumanEval 92,7% | Apache 2.0 | GGUF, vLLM, llama.cpp, Ollama |
| Coders locales GGUF de 12 GB (4 modelos) | No disponible | No disponible | Inferiores al 92,6% en el Coder Gauntlet de 94 tareas | Variadas | llama.cpp, Ollama |

## Limitaciones y advertencias

- Dependencia total del motor propietario `invram-run`: los pesos en formato Gauss8D no son compatibles con ecosistemas estandar, por lo que no se pueden usar con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Soporte de plataformas limitado: solo Linux x86-64 esta verificado en hardware real; la version de Windows x86-64 es experimental y no se ha probado en GPU fisica. No hay soporte de macOS Metal ni ARM64 todavia.
- Calificacion "uncensored" declarada por el autor: aunque reporta mantener la seguridad obligatoria, este tipo de ajustes puede reducir el alineamiento general y requiere evaluaciones de seguridad propias antes de exponerlo a usuarios finales.
- Licencia `apache2-invram-binary`: es una licencia propia con campo `license: other` en Hugging Face. No esta documentado en la informacion disponible si impone restricciones al uso comercial o a la redistribucion, por lo que debe revisarse el archivo LICENSE del repositorio.
- Modelo derivado no oficial: InVRAM Labs declara explicitamente no estar afiliado, patrocinado ni respaldado por Qwen ni Alibaba Cloud.
- El Coding Engram de 1M de "contexto disperso" es un mecanismo propietario y no equivale a una ventana de atencion completa de 1M tokens; la descripcion del autor no detalla su modo de acceso.
- Los benchmarks (HumanEval, SWE-20, DD-24, gauntlet de 94 tareas) han sido ejecutados por el propio autor con su motor; no hay validacion independiente en la informacion disponible.
- Riesgo de alucinacion: no hay evaluaciones publicadas de tasas de alucinacion ni de fiabilidad factual para esta derivada.
- Idiomas: no se lista el conjunto de lenguajes naturales soportados; solo se indica "polyglot" en los tags.
- Adopcion temprana: el repositorio tiene 160 descargas y 1 like, y se creo el 27 de diciembre de 2026, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://invram.ai
- Repositorio del runner: https://github.com/invram-labs/invram-run
- Release v0.3.3: https://github.com/invram-labs/invram-run/releases/tag/v0.3.3
- Benchmark agent-smoke-100: https://github.com/invram-labs/agent-smoke-100
- Contacto enterprise: enterprise@invram.ai
