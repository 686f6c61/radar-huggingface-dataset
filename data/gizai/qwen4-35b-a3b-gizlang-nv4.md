# gizai/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es un paquete multimodal preconvertido del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario gizai. Se trata de una mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, con torre de vision nativa, empaquetada en el formato propietario de pesos Vok en lugar de los formatos habituales de safetensors para transformers o GGUF. El repositorio ofrece tres ramas de cuantizacion: fp4 (main, 35,28 GB), cb3 (20,3 GB) y fp8 (49,79 GB).

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE multimodal de 35B en tarjetas de consumo, desde una RTX 5090 de 32 GB hasta una RTX 4060 Laptop de 8 GB mediante paginacion automatica entre VRAM y RAM, con velocidades declaradas de 19 a 23 tokens por segundo en el caso extremo. Incluye ademas dos borradores de decodificacion especulativa sin perdida (DFlash-2 por defecto y el MTP nativo de Qwen4), vision bajo demanda y un guardian de scripts activado por defecto para evitar fugas de caracteres chinos entre alfabetos.

El modelo esta licenciado bajo Apache-2.0, soporta tool calling, agentes, endpoints compatibles con OpenAI, Anthropic y MCP, y se distribuye con el runtime vok (version minima 0.4.16). No es cargable directamente por transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) con capas DeltaNet, hyper-connection y atencion en el backbone segun la model card |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible de forma explicita; los presets de hardware usan valores de contexto de 8192 tokens en configuraciones con poca memoria |
| Tipos de cuantizacion | FP4 (E2M1 con escalas de bloque E4M3) en expertos enrutados + FP8 en backbone y cabeza (rama fp4); codebook de 3 bits en expertos + FP4 en backbone + FP8 en cabeza (rama cb3); FP8 E4M3 en lineales y cabeza (rama fp8); n-gramas Q4_0 o Q2_0 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko), japones (ja), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Vok safetensors layout (quant_method: vok); no compatible con transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es una mezcla de expertos con 35B de parametros totales y 3B activos por token, acompanada de una torre de vision nativa para tareas image-text-to-text. La model card menciona capas DeltaNet, hyper-connections y capas compartidas en el backbone. En la revision del 23 de diciembre de 2026, la rama fp4 mantiene atencion, DeltaNet, hyper-connections y capas compartidas en FP8, dejando unicamente los expertos enrutados en FP4; la version anterior cuantizaba todo a FP4 y obtenia peores resultados (31 de 59 pruebas superadas frente a 57 de 59 en la version corregida).

El paquete incluye dos borradores de decodificacion especulativa: DFlash-2 (409 MB, opcion por defecto) y el MTP nativo de Qwen4 (872 MB, seleccionable con `--draft mtp`), ademas de un fichero `visual.safetensors` de 893 MB cargado bajo demanda. El modo puramente autorregresivo se activa con `--drafts 0`. El guardian de scripts (`--script-guard`) viene activado por defecto para evitar fugas de caracteres chinos entre alfabetos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) mediante torre de vision nativa.
- Tool calling y function calling, con endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`, `/v1/models`).
- Compatibilidad con la API nativa de Anthropic (`/v1/messages`) y configuracion automatica de Claude Code mediante `vok connect claude`.
- Soporte MCP (`/mcp`) para integracion con herramientas y agentes.
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingues en ingles, chino, coreano y japones.
- Decodificacion especulativa con dos borradores intercambiables (DFlash-2 y MTP nativo) y modo autorregresivo puro.
- Guardian de scripts por defecto para evitar contaminacion entre alfabetos.
- Modo de vision opcionalmente desactivable (`--no-vision`).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling y soporte MCP, integrándose en backends existentes mediante la API compatible con OpenAI sin reescribir clientes.
- Asistentes de codigo en produccion: los endpoints compatibles con Anthropic permiten conectar Claude Code directamente contra el modelo desplegado en local, con inferencia en GPU de consumo.
- Analisis de documentos con imagenes: la torre de vision nativa permite procesar capturas, diagramas y formularios en tareas image-text-to-text.
- Despliegue en portatil para desarrollo: la rama fp4 funciona en una RTX 4060 Laptop de 8 GB a 19-23 tok/s con 28 GB de RAM libre, util para prototipado sin nube.
- Servidores de alta concurrencia en una sola GPU de consumo: el preset para RTX 5090 admite 64 slots con KV de 8 bits, adecuado para entornos de prueba de carga.
- Pipelines de agentes con herramientas externas: la combinacion de tool calling, MCP y razonamiento multi-paso permite orquestar tareas con invocacion de APIs y lectura de resultados.
- Entornos sin acceso a internet: los archivos de release de vok se publican con verificacion SHA-256, lo que faculta instalaciones en redes aisladas.
- Experimentacion con decodificacion especulativa: la presencia de dos borradores intercambiables permite comparar DFlash-2 frente a MTP nativo en la misma infraestructura.

## Benchmarks y rendimiento

| Prueba | Version anterior (todo FP4) | Version actual (FP8 backbone + FP4 expertos) |
|---|---|---|
| Conjunto CAN coding, 59 pruebas (5 ejecuciones) | 31 a 35 superadas | 57 a 59 superadas (292 de 295 en total) |
| Velocidad en RTX 4060 Laptop 8 GB (fp4, DFlash-2, contexto 8192) | No disponible | 19-23 tok/s en chat individual |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada y presets documentados por el autor:
  - RTX 5090 (32 GB): 64 slots, KV de 8 bits, residente en VRAM.
  - RTX 4090 (24 GB): 4 slots, KV de 8 bits, 100 % residente en VRAM.
  - RTX 4070 Ti SUPER / 5080 (16 GB): 32 slots, KV de 4 bits, paginacion automatica VRAM/RAM.
  - RTX 4060 Laptop (8 GB): 2 slots, contexto 8192, KV de 4 bits, filas 512, 19-23 tok/s.
  - AMD Strix Halo (ROCm UMA): 8 slots, contexto 8192, KV de 8 bits, verificado en Radeon 8060S (gfx1151).
  - Apple Silicon M4 Pro 48 GB: 4 slots, KV de 8 bits, verificado por Metal.
  - Multi-GPU (2 x 16 GB): sharding por pipeline con `--device gpu:0,1`, 16 slots.
  - Rama fp8: 48-96 GB de VRAM (PRO 6000, H100/H200, L40S, multi-GPU).
  - Rama cb3: 12-16 GB de VRAM y 16-24 GB de RAM.
- Requisito de RAM: 32 GB o mas para la rama fp4; por debajo de 32 GB se recomienda la rama cb3 (20,3 GB).
- Aviso del autor: los presets de 24, 16 y 8 GB, AMD, Apple y multi-GPU se midieron con el paquete fp4 anterior, que requiere unos 0,7 GB menos de pesos; en la version actual habra menos KV o mas expertos en RAM.
- Despliegue: exclusivamente mediante el runtime vok (version 0.4.16 o superior); no es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni transformers.
- Latencia y throughput: 19-23 tok/s en RTX 4060 Laptop de 8 GB con DFlash-2; el resto de configuraciones no tienen cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Compatibilidad de runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 (este) | 35B totales / 3B activos | No disponible | Apache-2.0 | Hugging Face, formato Vok | Solo vok |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible en la informacion | Modelo base | Formatos estandar de Qwen |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible | No disponible en la informacion | Hugging Face | No disponible |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | No disponible | No disponible en la informacion | Hugging Face | No disponible |

No se dispone de datos comparativos de rendimiento entre estas variantes mas alla de las pruebas CAN coding citadas.

## Limitaciones y advertencias

- Restriccion de runtime: el formato Vok no es cargable por transformers, vLLM, SGLang ni llama.cpp; el despliegue exige vok 0.4.16 o superior.
- La revision del 23 de diciembre de 2026 corrige una degradacion de calidad de la version previa de fp4; las descargas anteriores deben actualizarse y la version 0.4.16 corrige ademas respuestas incorrectas por la cache de prompt.
- Los presets de 24, 16 y 8 GB, AMD, Apple y multi-GPU se midieron con el paquete fp4 anterior; la version actual necesita unos 0,7 GB mas, lo que reduce el margen de memoria.
- La rama cb3 (3 bits) ofrece menor calidad de respuesta segun la propia model card.
- Requiere 32 GB de RAM o mas para fp4; en hosts con menos memoria debe usarse cb3 o un modelo menor.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado cifras de evaluacion especificas.
- Sesgos conocidos no documentados en la informacion disponible.
- Idiomas confirmados: ingles, chino, coreano y japones; no se garantiza cobertura de otros idiomas, incluido el castellano.
- La longitud de contexto no esta documentada de forma explicita; los presets de poca memoria limitan a 8192 tokens.
- No se especifican datos de entrenamiento, dataset, RLHF ni DPO, lo que dificulta evaluar el origen de sesgos y capacidades.
- El tamano del repositorio es de 129,7 GB, aunque las descargas por rama son de 20,3 a 49,79 GB.
- La compatibilidad con herramientas externas (Claude Code, MCP) depende de configuracion manual o del comando `vok connect`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Documentacion del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalador de vok: https://vok.sh/install
- Paquetes offline de vok: https://vok.sh/packages
- Releases de vok en GitHub: https://github.com/vok-sh/vok/releases/latest
- Demo en video (RTX 5090, RTX 4070 Ti SUPER, Strix Halo, RTX 4060 Laptop): https://youtu.be/SxB13uQ-HUg
- Modelo menor alternativo recomendado para hosts de poca RAM: https://huggingface.co/vok-sh/Qwen3.5-9B-Vok-Q4
