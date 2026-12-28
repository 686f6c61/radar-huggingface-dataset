# drcain/Agent-Venus-35BA3B-NInfer-V100

## Resumen

Agent-Venus-35BA3B es un modelo multimodal de razonamiento agentico desarrollado por inclusionAI (Venus Team) como derivado de post-entrenamiento de Qwen4-35B-A3B. Esta orientado a uso de herramientas, operaciones de terminal y ficheros, navegacion web, uso de ordenador (GUI/CUA) y seguridad agentica, con una media de 64,3 en 20 benchmarks de capacidades agenticas frente a 57,3 del Qwen4-35B-A3B base.

La ficha corresponde a un artefacto cuantizado publicado por el usuario drcain, empaquetado en un unico fichero `.ninfer` v3 de 31,86 GiB (34.205.634.564 bytes) y construido especificamente para NVIDIA Tesla V100 de 32 GB (arquitectura Volta, `sm_70`) mediante el port `ninfer-volta`. La cuantizacion emplea la receta `qwen4_35b_a3b_a16`: expertos MoE enrutados en NVFP4 ejecutados en modo W4A16 (`A16Only`), proyecciones en FP8 con escalado por fila y tabla PLE de n-gramas en NF4 paginado en RAM del host.

El artefacto es relevante porque permite ejecutar un modelo MoE multimodal de 35B parametros totales con 3B activos en hardware Volta sin calibracion offline perdida, e incluye dos cabezas de decodificacion especulativa empaquetadas (DFlash2 y MTP) que aceleran la generacion. Exige la libreria propietaria `ninfer` y no es compatible con formatos estandar como GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-35B-A3B) con encoder de vision de 27 capas, GDN/QSA/HC y modulo MTP; version cuantizada con decodificacion especulativa DFlash2 |
| Parametros totales | 35B nominales (35BA3B en la nomenclatura del modelo base); desglose exacto no disponible |
| Parametros activos | 3B nominales; desglose exacto no disponible |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo con `--max-context 262144`); contexto nativo del base no confirmado en la informacion disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) para expertos MoE enrutados; FP8 E4M3FN con escala por fila; NF4 paginado (grupo 16) para tabla PLE; Q4/Q5/Q6/BF16 mixto para encoder de vision; Q4 para cabeza propuesta; opcion KV en FP8 o INT4 con RHT |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero unico de 31,86 GiB, 1.361 objetos, SHA-256 `53b3afddf412c42f62ca2a4f115181ae1d042a9d7ea0b2eb1da480d4b1042d8b`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE multimodal que procesa texto e imagenes (`image-text-to-text`). Agent-Venus-35BA3B es un derivado de post-entrenamiento orientado a agentes, con enfasis declarado en uso de herramientas, operaciones de terminal y ficheros, uso de navegador, uso de ordenador (GUI/CUA) y seguridad agentica. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF, DPO u otras tecnicas de alineamiento.

El artefacto de drcain combina el modelo base (revision `b462b7c093d38d35e2fb877cf90a160667fc4a34`, BF16) con `RadixArk/Qwen4-35B-A3B-Dflash2` y se genero con `--recipe qwen4_35b_a3b_a16 --components text,vision,mtp,dflash2 --proposal`. Los expertos MoE enrutados (40 bancos principales mas 1 banco MTP) se almacenan en NVFP4 con escalas por bloque (`batched_block_scale_k16_m128x4_v1`); las proyecciones GDN/QSA/HC, expertos compartidos, MTP, embeddings y cabeza de salida usan FP8 con escala por fila. La tabla PLE de 10M filas de n-gramas (~10,73 GiB) se pagina en RAM del host. Se incluyen dos mecanismos de decodificacion especulativa: una red DFlash2 causal de ventana deslizante de 5 capas (~410 MiB) y una cabeza MTP nativa de 1 capa. El encoder de vision (27 capas, ~0,26 GiB) usa cuantizacion mixta Q4/Q5/Q6/BF16.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen mediante el pipeline `image-text-to-text`).
- Razonamiento de multiples pasos en entornos agenticos.
- Uso de herramientas (tool calling / function calling), con 85,7% en MCP-Atlas segun la model card.
- Operaciones de terminal y ficheros (86,7% en Terminal-Bench 2.1).
- Uso de navegador y uso de ordenador (GUI/CUA), con 83,1% en OSWorld-Verified.
- Seguridad y comportamiento agentico (81,6 en evaluacion de seguridad conductual).
- Modo de razonamiento persistente mediante etiquetas think (`--preserve-thinking`).
- Capacidades multilingues en ingles, chino y otros idiomas.
- Decodificacion especulativa con DFlash2 (5 capas) y MTP (1 capa) para acelerar la generacion.

## Casos de uso

- Automatizacion de terminal y DevOps: el modelo puede planificar y ejecutar operaciones de linea de comandos y edicion de ficheros, integrandose en pipelines donde se requiere razonamiento secuencial y verificacion de estado (86,7% en Terminal-Bench 2.1).
- Agentes de uso de ordenador: control de escritorios y aplicaciones GUI para tareas repetitivas de gestion o pruebas de interfaz, aprovechando el 83,1% en OSWorld-Verified.
- Integracion con servidores MCP: exposicion como backend compatible con OpenAI o Anthropic (`ninfer-serve`) para orquestadores de agentes que consumen herramientas via MCP-Atlas (85,7%).
- Asistentes de desarrollo con tool calling: generacion de codigo y llamadas a funciones dentro de flujos de IDE o CI/CD, con el soporte de etiquetas think para respuestas verificables.
- Analisis de documentos con imagenes: procesamiento de capturas, diagramas o formularios junto con texto gracias al encoder de vision de 27 capas.
- Atencion al publico automatizada multilingue: conversaciones multi-turno en ingles y chino con ventana configurable de hasta 262.144 tokens.
- Auditoria y evaluacion de seguridad agentica: el modelo puede usarse como componente de referencia o sujeto de pruebas en entornos controlados gracias a su capacitacion explicita en seguridad conductual.

## Benchmarks y rendimiento

Datos publicados en la model card para la version base Agent-Venus-35BA3B y comparacion con Qwen4-35B-A3B base:

| Benchmark o metrica | Agent-Venus-35BA3B | Qwen4-35B-A3B base |
|---|---|---|
| Media en 20 benchmarks agenticos | 64,3 | 57,3 |
| MCP-Atlas | 85,7% | no disponible |
| Terminal-Bench 2.1 | 86,7% | no disponible |
| OSWorld-Verified | 83,1% | no disponible |
| Seguridad conductual | 81,6 | no disponible |
| Throughput con DFlash2 K=7 (V100, `9f9ac047`) | 242,1 tok/s; 3,65 tok/round | no disponible |
| Throughput con MTP K=3 (V100, `9f9ac047`) | 177,2 tok/s; 2,34 tok/round | no disponible |

No se han publicado resultados de benchmarks para la version cuantizada concreta en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 31,86 GiB, por lo que el modelo esta disenado para una Tesla V100 de 32 GB. La configuracion de ejemplo usa `--memory-headroom 512MiB`, `--vision-memory-budget 1GiB` y `--ple-placement auto`, que mueve ~10,73 GiB de tabla PLE a RAM del host para liberar VRAM.
- GPU recomendadas: NVIDIA Tesla V100 32 GB (`sm_70`); el artefacto tambien carga en objetivos Blackwell de NInfer (RTX 5090, DGX Spark) mediante fallback W4A16, pero no es optimo para W4A4.
- Consumer GPU: no esta indicado para GPUs de consumo con menos de 32 GB; en RTX 5090 puede ejecutarse en modo W4A16, aunque el autor recomienda un artefacto calibrado offline para mayor rendimiento.
- Despliegue: exclusivamente mediante la libreria `ninfer` y el port `ninfer-volta` (`drcain1/ninfer-volta`) compilado para `sm_70`; incluye servidor `ninfer-serve` compatible con OpenAI/Anthropic y CLI `ninfer`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en V100, DFlash2 K=7 logra 242,1 tok/s y 3,65 tok/round en generacion de codigo voraz; MTP K=3 logra 177,2 tok/s y 2,34 tok/round. La concurrencia de ejemplo es 4 con `--prefill-chunk 8192`. La opcion `--kv-dtype int4` con RHT amplia la capacidad de KV un ~69%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (base) | 35B totales / 3B activos | no disponible | Agentes, tool use, CUA | Apache 2.0 | Hugging Face |
| Agent-Venus-35BA3B-NInfer-V100 | 35B / 3B activos cuantizados | 262.144 configurado | Agentes, tool use, CUA, cuantizado para V100 | Apache 2.0 | Hugging Face, requiere `ninfer` |
| Qwen4-35B-A3B | 35B / 3B activos | no disponible | Modelo base multimodal | no disponible | Hugging Face |
| Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Base con DFlash2 | no disponible | Hugging Face |

No se dispone de datos de benchmarking comparativo frente a modelos de terceros de la misma clase en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona con la libreria `ninfer` (port `ninfer-volta`), lo que limita su portabilidad y crea dependencia de un build concreto del repositorio de drcain.
- El aviso de la model card indica que no se realizo calibracion offline de activaciones W4A4 para Blackwell; en esas GPUs se ejecuta en modo W4A16 y pierde rendimiento frente a un artefacto calibrado.
- La tabla PLE de ~10,73 GiB se ubica en RAM del host en la configuracion recomendada, por lo que se requiere suficiente memoria del sistema ademas de la VRAM.
- La cuantizacion NVFP4 y FP8 puede introducir degradacion frente al modelo BF16 original; no hay benchmarks de la version cuantizada publicados.
- Riesgo de alucinacion y sesgos propios de un modelo de 3B parametros activos y de sus datos de entrenamiento; no se detallan analisis de sesgo en la informacion disponible.
- Idiomas principalmente ingles y chino; el rendimiento en castellano y otros idiomas europeos no esta documentado.
- Aunque la licencia es Apache 2.0, la ejecucion depende de `ninfer`, cuyo licenciamiento y soporte no se detallan en la informacion disponible.
- La model card incluye la etiqueta `inference: false` a nivel de metadatos, aunque el resto del documento describe comandos de inferencia; conviene verificar la compatibilidad real del pipeline de Hugging Face.
- El autor advierte de que en V100 conviene usar `dflash2 --draft-tokens 7 --proposal-head optimized` como opcion por defecto sobre el modelo.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/drcain/Agent-Venus-35BA3B-NInfer-V100
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio NInfer Volta: https://github.com/drcain1/ninfer-volta
- Paper: https://arxiv.org/abs/2612.39625
