# gizai/Ornith-1.5-9B-Gizlang-Q4

## Resumen

Ornith-1.5-9B-Gizlang-Q4 es una cuantizacion de 4 bits en formato de codebook con transformada de Hadamard (denominado `cb4`) del modelo multimodal ornith-ai/Ornith-1.5-9B, un modelo hibrido DeltaNet de 9B orientado a agentes de programacion, con cabeza LM de 6 bits, cabeza MTP nativa para decodificacion especulativa y torre de vision. Lo publica el usuario gizai (el paquete original procede de vok-sh) y su objetivo es reducir el peso a 7,43 GB para que el modelo quepa en una GPU de consumo de 8 GB junto con una cache KV de 4 bits de 118K-122,5K posiciones.

La relevancia inmediata es practica: permite ejecutar localmente un modelo de 9B con vision, tool calling y decodificacion especulativa integrada en hardware como una RTX 4060 Laptop, con 193 tok/s en decodificacion de un solo flujo y hasta 409 tok/s en tareas repetitivas de agente. El precio a pagar es de compatibilidad: usa el formato de pesos de Vok (`quant_method: gizstack`) y no es cargable directamente con `transformers`, vLLM, SGLang ni llama.cpp; requiere el runtime `vok >= 0.4.6`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida DeltaNet (transformer + estado recurrente lineal) con torre de vision y cabeza MTP nativa |
| Parametros totales | 5.425.826.960 (segun metadatos del Hub; el nombre comercial indica 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens en configuracion de 8 bits de KV; 65.536 en la configuracion verificada de 8 GB; pool KV de 118,1K-122,5K posiciones en 4 bits |
| Tipos de cuantizacion | Lineales en codebook 4 bits con Hadamard (`cb4`), cabeza LM en 6 bits, KV cache configurable en 4 u 8 bits |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | MIT (pesos); runtime `vok` y `@vok/llm` bajo Apache-2.0 |
| Formato de pesos | safetensors con layout Vok (`quant_method: gizstack`); rama `cb4` |

## Arquitectura y entrenamiento

El modelo base es un hibrido DeltaNet de 9B con torre de vision, pensado para agentes de programacion. La cuantizacion aplica un codebook de 4 bits precedido de una transformada de Hadamard a las capas lineales, mantiene la cabeza LM en 6 bits y conserva una cabeza MTP (multi-token prediction) nativa que actua como drafter de decodificacion especulativa, activada por defecto y desactivable con `--drafts 0`. La torre de vision se distribuye aparte (`visual.safetensors`, 912,1 MB) y se carga bajo demanda; con `--no-vision` el modelo funciona solo en texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla el procedimiento de calibracion de la cuantizacion `cb4`. El paquete ocupa 7,43 GB (6,92 GiB): 6,51 GB de modelo, 912,1 MB de torre de vision y 9,11 MB de tokenizer y configuraciones.

## Capacidades

- Generacion de texto y codigo, con enfasis en tareas de agente de programacion (edicion multi-turno con salidas largas de herramientas).
- Razonamiento multi-paso y uso de herramientas mediante function calling.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con la torre de vision cargable de forma opcional.
- Decodificacion especulativa nativa mediante cabeza MTP, con tasas de aceptacion del 56 % en prompts de codigo estructurado.
- Compatibilidad de API con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y con Anthropic (`/v1/messages`), ademas de MCP (`/mcp`).
- Multilingue declarado en ingles, chino, coreano y japones.
- Gestion de VRAM en caliente: `POST /v1/sleep` y `/v1/wake` en Linux CUDA, `/api/models/unload` en cualquier sistema.
- Endpoint local `/monitor` para observabilidad.

## Casos de uso

- Agente de programacion local en portatil con GPU de 8 GB: el modelo cabe en una RTX 4060 Laptop con 1,4 GB de VRAM libre y sostiene seis turnos de agente con salidas de herramienta de 1.500 palabras por turno a 409 tok/s, sin OOM.
- Asistente de codigo integrado en Claude Code: el servidor expone `/v1/messages` nativo de Anthropic y `vok connect claude` configura el cliente contra `http://127.0.0.1:8000`, de modo que se puede sustituir un backend remoto por inferencia local.
- Edicion asistida de repositorios con contexto largo: la cache KV de 4 bits admite 118K-122,5K posiciones en 8 GB, suficiente para cargar varios ficheros y el historial de herramientas en una misma sesion.
- Atencion al cliente o soporte tecnico multilingue: cubre ingles, chino, coreano y japones, y la API compatible con OpenAI permite enchufarlo a frameworks de orquestacion existentes sin adaptadores.
- Procesamiento de documentos con imagenes: la torre de vision permite pasar capturas de pantalla, diagramas o tablas escaneadas junto al texto; se puede desactivar con `--no-vision` cuando solo se necesita texto y ahorrar 912 MB de descarga.
- Despliegue en hardware AMD con ROCm: verificado en Radeon 8060S (Strix Halo, `gfx1151`) con 48,0 tok/s en decodificacion greedy y 886-895 tok/s en prefill de 1K, util para estaciones de trabajo sin GPU NVIDIA.
- Servicio multiusuario de baja concurrencia: con `--slots 16 --context 131072 --kv 8` en GPUs de 12-24 GB se aumenta la concurrencia y se pasa la cache KV a 8 bits para mayor fidelidad.
- Automatizacion con MCP: el endpoint `/mcp` permite conectar el modelo a servidores de herramientas del protocolo de contexto de Anthropic en flujos de agente.

## Benchmarks y rendimiento

Rendimiento medido por el autor en el runtime Vok con `temperature=0`. La RTX 4060 Laptop ejecutaba con un compositor de escritorio ocupando 0,8 GB de sus 8 GB de VRAM.

| Carga de trabajo | Configuracion | Resultado |
|---|---|---|
| Decodificacion de un flujo (MTP nativo, 56 % de aceptacion) | `--slots 4 --kv 4` | 193 tok/s (3,8x frente a 51 tok/s con `--drafts 0`) |
| Dos flujos concurrentes | `--slots 4 --kv 4` | 359 tok/s agregados |
| Prefill de 1.024 tokens | `--kv 4`, `--rows` 2048/1024/512/256 | 1.532 / 1.532 / 1.530 / 1.492 tok/s |
| VRAM libre restante | `--kv 4`, `--rows` 2048/512/256 | 856 / 1.398 / 1.470 MiB |
| Capacidad del pool KV compartido | `--slots 4 --kv 4` | 122,5K (por defecto) / 118,1K posiciones |
| Agente de codigo de 6 turnos (1 / 2 agentes) | `--slots 4 --context 65536 --kv 4` | 409 / 314 tok/s por respuesta, TTFT de 3,3-3,6 s en turnos tardios |
| MTP frente a DFlash externo (batch 1 / batch 4) | `--kv 4` | 122 vs 90 tok/s (b1); 357 vs 162 tok/s (b4) |
| Radeon 8060S (Strix Halo, ROCm) | decodificacion greedy / prefill 1K | 48,0 tok/s / 886-895 tok/s |

El rango de throughput con MTP depende de la aceptacion del prompt: 122 tok/s en prosa y chat mixtos, 193 tok/s en codigo estructurado y hasta 409 tok/s en ediciones repetitivas de agente.

Calidad: el modelo base en BF16 declara 70,6 % en SWE-bench Verified y 47,0 % en Terminal-Bench 2.1. El autor indica explicitamente que esas cifras no se han re-evaluado sobre esta cuantizacion `cb4` de 4 bits con cabeza LM de 6 bits, por lo que no deben atribuirse al paquete cuantizado.

## Requisitos de hardware

- VRAM minima: 8 GB, verificado en RTX 4060 Laptop con 0,8 GB de compositor y 1,47 GB libres.
- GPU de consumo compatibles: RTX 4060, RTX 3060 Ti, RTX 4070 Mobile (8 GB); en GPUs de 12-24 GB se recomienda `--slots 16 --context 131072 --kv 8`.
- AMD: verificado en Radeon 8060S (Strix Halo, `gfx1151`) con ROCm/HIP; en ese caso se usa `--context 32768 --kv 4`.
- Almacenamiento: 7,43 GB de descarga; la torre de vision (912,1 MB) se baja bajo demanda.
- Runtime obligatorio: `vok >= 0.4.6` (Apache-2.0), disponible para Linux x86-64 y ARM64, macOS Apple Silicon e Intel, y Windows x64. No es cargable con `transformers`, vLLM, SGLang ni llama.cpp.
- Despliegue: `vok serve` con API OpenAI, Anthropic y MCP; `vok pull` para predescarga; `vok chat` para CLI interactiva; `vokbench run --suite full --concs 1,2,4` para reproducir mediciones.
- Throughput de referencia: 193 tok/s en un flujo y 359 tok/s en dos flujos en RTX 4060 Laptop; 48,0 tok/s en Radeon 8060S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Runtime |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Gizlang-Q4 (este) | 5,43B en pesos (9B nominal) | Hasta 131K (8 bits KV) | 70,6 % SWE-bench Verified y 47,0 % Terminal-Bench 2.1 en BF16 upstream, no re-evaluado en `cb4` | MIT | Solo `vok` |
| ornith-ai/Ornith-1.5-9B (BF16 upstream) | 9B | no disponible | 70,6 % SWE-bench Verified; 47,0 % Terminal-Bench 2.1 | MIT | Ecosistema estandar (no confirmado en la informacion) |
| vok-sh/Ornith-1.5-9B-Vok-Q4 | Iguales pesos `cb4` | Igual | Igual | MIT | `vok` |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio Ornith-1.5-9B.

## Limitaciones y advertencias

- Compatibilidad restringida: el layout Vok (`quant_method: gizstack`) impide cargar el modelo con `transformers`, vLLM, SGLang o llama.cpp; obliga a usar `vok >= 0.4.6`.
- Fidelidad de la cuantizacion no verificada: las cifras de SWE-bench Verified y Terminal-Bench 2.1 corresponden al BF16 upstream y no se han re-evaluado sobre `cb4` de 4 bits con cabeza LM de 6 bits.
- Riesgo de alucinacion en generacion de codigo y llamadas a herramientas, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles; el entrenamiento y la composicion del dataset no se documentan.
- Cobertura de idiomas limitada a ingles, chino, coreano y japones; el espanol no figura entre los idiomas declarados.
- La decodificacion especulativa depende de la aceptacion del prompt: el throughput cae a 122 tok/s en prosa mixta frente a 193-409 tok/s en codigo estructurado.
- La torre de vision anade 912,1 MB y consume VRAM adicional; en 8 GB conviene usar `--no-vision` si no se necesita.
- El contexto maximo de 131K exige 8 bits de KV y GPUs de 12-24 GB; en 8 GB el limite practico es 65.536 tokens.
- El paquete tiene 182 descargas y 0 likes, con publicacion reciente (diciembre de 2026); no hay validacion independiente de la comunidad.
- La licencia MIT cubre los pesos, pero el runtime `vok` es Apache-2.0 y hay que cumplir ambas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Ornith-1.5-9B-Gizlang-Q4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Paquete original Vok: https://huggingface.co/vok-sh/Ornith-1.5-9B-Vok-Q4
- Rama `cb4`: https://huggingface.co/vok-sh/Ornith-1.5-9B-Vok-Q4/tree/cb4
- Documentacion del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalacion de Vok: https://vok.sh/install
- Paquetes de Vok: https://vok.sh/packages
- Releases de Vok en GitHub: https://github.com/vok-sh/vok/releases/latest
- GizAI (sitio del autor, resultados de busqueda): https://www.giz.ai/ai-video-generator/ y https://www.gizai.com/
