# gizai/Qwen4-35B-A3B-Gizlang-NV4

## Resumen
Qwen4-35B-A3B-Gizlang-NV4 es una cuantizacion en 4 bits del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario gizai y orientada al motor de inferencia local Vok. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite ejecutarlo con baja latencia en una sola GPU. Ademas de texto, procesa imagenes mediante un componente visual separado (`visual.safetensors`, 893 MB).

La variante NV4 redistribuye la precision: los expertos se almacenan en 4 bits (FP4) y el resto de las capas en 8 bits, con ramas alternativas `cb3` (expertos en 3 bits) y `fp8` (8 bits completos). El paquete incluye borradores de decodificacion especulativa (DFlash-2 y MTP) y soporte de tool calling, MCP y APIs compatibles con OpenAI y Anthropic. El repositorio pesa 129,7 GB y registra 1.506 descargas y 14 likes en el momento de redactar esta ficha.

Su relevancia radica en que ofrece un modelo MoE multimodal de 35B en un formato empaquetado para consumo de memoria moderado (8-32 GB de VRAM mas 32 GB de RAM), con licencia Apache-2.0 y pesos abiertos. La contrapartida es que el formato de pesos es propietario de Vok y no es cargable directamente por `transformers`, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | No disponible (las tablas de despliegue mencionan configuraciones de 8.192 a 65.536 tokens segun memoria) |
| Tipos de cuantizacion | 4 bits FP4 (expertos) + 8 bits (resto) en rama `fp4`; 3 bits (expertos) + 4 bits en rama `cb3`; 8 bits en rama `fp8` |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con layout propietario de Vok (no compatible con transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La variante publicada por gizai es una cuantizacion post-entrenamiento: los expertos se almacenan en FP4 y el resto de las matrices en 8 bits, con un componente visual independiente de 893 MB para tareas image-text-to-text.

El paquete incorpora dos mecanismos de decodificacion especulativa: DFlash-2 (409 MB, activo por defecto) y MTP (872 MB, seleccionable con `--draft mtp`), que proponen varios tokens por adelantado para que el modelo los verifique, acelerando la generacion sin cambiar la calidad. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional y razonamiento multi-turno.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`), con carga opcional del modulo visual.
- Soporte de tool calling y function calling.
- Integracion con MCP y APIs compatibles con OpenAI y Anthropic.
- Capacidades multilingues en ingles, chino, coreano y japones.
- Decodificacion especulativa mediante DFlash-2 y MTP para acelerar la inferencia.
- Modo de despliegue con multiples slots concurrentes y gestion de KV cache en 8 o 4 bits.
- Capacidad de ejecucion en memoria mixta GPU/RAM cuando la VRAM es insuficiente.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto configurable (8.192 a 65.536 tokens segun despliegue) y varias sesiones simultaneas mediante `--slots`, lo que encaja en un asistente de atencion con historial largo.
- Asistente con imagenes en escritorio local: al cargar `visual.safetensors` el modelo puede responder preguntas sobre capturas, documentos escaneados o fotografias, ejecutandose en una GPU de 16-24 GB sin depender de la nube.
- Agente con herramientas (MCP): el soporte de tool calling y MCP permite conectar el modelo a herramientas externas en flujos multi-paso, por ejemplo consultas a bases de datos o automatizacion de tareas.
- Generacion de codigo asistida en local: la decodificacion especulativa con DFlash-2 reduce la latencia percibida, y la model card reporta que la rama `fp4` actual supera entre 57 y 59 de 59 pruebas de codigo de un usuario (frente a 31-35 de la version anterior).
- Despliegue multiusuario en servidor de 24-32 GB: con `--slots 32` o `--slots 64` se pueden atender decenas de conversaciones concurrentes usando KV cache en 4 u 8 bits.
- Procesamiento de documentos en idiomas asiaticos: el soporte de chino, coreano y japones permite extraccion y resumen de documentos tecnicos o contractuales en esos idiomas.
- Prototipado e investigacion offline: el formato empaquetado y las verificaciones SHA-256 de las distribuciones permiten entornos sin conexion con un runtime reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento reportados son:

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad | 591,0 tokens/s | RTX 5090, un chat, Vok 0.6.7 pre-release (2026-12-31) |
| Pruebas de codigo superadas | 57-59 de 59 | Rama `fp4` actual; la version anterior superaba 31-35 |

## Requisitos de hardware
- VRAM minima y recomendada: la rama `fp4` (35,28 GB en disco) funciona con 8-32 GB de VRAM mas 32 GB de RAM; con 16 GB de VRAM y 32 GB de RAM es la configuracion recomendada, y desde 24 GB es mas rapida.
- Rama `cb3` (23,34 GB): requiere 12-16 GB de VRAM y 16-24 GB de RAM, con menor calidad de respuesta.
- Rama `fp8` (49,79 GB): requiere 48-96 GB de VRAM (PRO 6000, H100/H200, L40S o multi-GPU).
- Configuracion de 8 GB de GPU: posible con `--slots 2 --context 8192 --kv 4 --rows 512`, pero la mayor parte del modelo reside en RAM (unos 28 GB libres).
- GPU de consumo: cabe en RTX 5090 (medido a 591 tokens/s) y en GPUs de 16-24 GB con el perfil adecuado; en Mac con 48 GB o mas tambien es ejecutable; en AMD Strix Halo con `--slots 8 --context 8192 --kv 8`.
- Opciones de despliegue: exclusivamente el motor Vok (version >= 0.4.16) mediante `vok serve`; no es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni transformers.
- Latencia y throughput: un dato medido, 591,0 tokens/s en RTX 5090 con un chat; no hay cifras publicadas para el resto de configuraciones.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 | 35B totales / 3B activos | No disponible | 591 tokens/s en RTX 5090 (un chat) | Apache-2.0 | Solo Vok (formato propietario) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face (formato estandar) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar el rendimiento frente a modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias
- El formato de pesos es propietario de Vok: no se puede cargar directamente en transformers, vLLM, SGLang ni llama.cpp, lo que bloquea su uso en infraestructuras estandar.
- Requiere la version de runtime `vok >= 0.4.16`; versiones anteriores presentan respuestas incorrectas con la cache de prompt.
- La rama `cb3` tiene menor calidad de respuesta de forma explicita segun la model card.
- Con 32 chats concurrentes en 24 GB, la vision debe desactivarse (`--no-vision`) porque el borrador no cabe junto a las sesiones.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos o VRAM a partir de el.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad.
- La longitud maxima de contexto no esta documentada de forma fija; depende de la configuracion de despliegue.
- No hay informacion sobre el proceso de entrenamiento ni sobre posibles sesgos derivados de los datos del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias del runtime Vok deben revisarse por separado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante Dflash2 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Vok: https://github.com/vok-sh/vok
- Documentacion del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Benchmarks VokBench del modelo: https://bench.vok.sh/models/qwen4-35b-a3b
- Ejecucion de referencia en RTX 5090: https://bench.vok.sh/runs/run-01a2ca66a21ff13a68b9
- Paquetes de instalacion: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
