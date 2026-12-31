# gizai/Qwen3.8-Flash-Next-GizStack

## Resumen
Qwen3.8-Flash-Next-GizStack es un modelo de lenguaje y vision de tipo MoE (mezcla de expertos) publicado por gizai en Hugging Face, derivado de Qwen/Qwen3.8-Flash-Next mediante la cuantizacion intermedia de nvidia/Qwen3.8-Flash-Next-NVFP4. Segun la model card del autor, el modelo cuenta con 125.000 millones de parametros totales y activa aproximadamente 6.000 millones por token, lo que reduce de forma sustancial el coste computacional por inferencia frente a un modelo denso de tamano equivalente. El alcance del recuento de parametros aparece marcado como no verificado en los metadatos de la ficha.

El modelo integra vision y texto (pipeline image-text-to-text), soporta codificacion especulativa mediante MTP (multi-token prediction) y emplea un formato de pesos especifico denominado Vok safetensors layout, cuantizado en FP4 para expertos enrutados y capas lineales. En cuanto a compatibilidad de API, expone endpoints compatibles con OpenAI, con Anthropic (incluido MCP) y un endpoint nativo de MCP, lo que facilita su integracion en entornos de desarrollo de agentes.

Su relevancia actual radica en que permite ejecutar un modelo de razonamiento multimodal de escala 125B con cuantizacion de 4 bits, bien en una unica GPU de 96 GB (RTX PRO 6000) con el modelo residente al 100 %, bien en una GPU de 32 GB (RTX 5090) con 128 GB de RAM mediante tiering automatico de expertos entre GPU y memoria del host. El repo ocupa 103,3 GB en total (72,09 GB de modelo, 28,80 GB de n-gramas Q4_0, 1,51 GB de MTP y 898 MB de vision).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, con modulo de vision y MTP para decodificacion especulativa |
| Parametros totales | 125.000 millones (125B), segun model card; alcance de recuento no verificado |
| Parametros activos | Aproximadamente 6.000 millones (6B) por token |
| Longitud de contexto | Configurable en el runtime; ejemplos de la model card: 32K y 64K con KV cache Q8/Q4 (1,30M posiciones con KV Q8 en 96 GB) |
| Tipos de cuantizacion | Vok FP4 para expertos enrutados y lineares; Q4_0 para n-gramas hasheados; KV cache Q4/Q8 configurable; se menciona "8-bit" en los tags |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko), japones (ja) y multilingue |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0 (campo license: other); runtime Vok bajo Apache-2.0 |
| Formato de pesos | Safetensors con Vok safetensors layout (no cargable directamente en transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos (MoE) con 125B parametros totales y aproximadamente 6B activos por token, derivada de la familia Qwen3.8-Flash-Next y cuantizada previamente a NVFP4 por NVIDIA antes de la conversion al formato Vok. La model card indica que el modelo ha sido convertido desde Qwen/Qwen3.8-Flash-Next pasando por nvidia/Qwen3.8-Flash-Next-NVFP4, con relacion base_model_relation: quantized. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable es la combinacion de cuantizacion FP4 en los expertos enrutados y capas lineales con un drafter MTP integrado (multi-token prediction) para decodificacion especulativa: el modelo predice varios tokens por paso y luego los verifica. En configuraciones residentes en 96 GB de VRAM se activa `--draft mtp`; en configuraciones con tiering en 32 GB se desactiva (`--drafts 0`). Ademas, el componente de vision (`visual.safetensors`) se carga bajo demanda y puede desactivarse con `--no-vision` para reducir huella de memoria. Los 28,80 GB de n-gramas Q4_0 hasheados forman parte del peso descargado y su funcion exacta no se describe en detalle en la model card. El runtime minimo requerido es Vok >= 0.4.6.

## Capacidades
- Generacion de texto conversacional multilingue en ingles, chino, coreano, japones y otros idiomas.
- Comprension de imagenes y texto (image-text-to-text): la model card indica que el modelo "tambien lee imagenes" y el modulo de vision se carga bajo demanda.
- Razonamiento en modo chat; la model card no detalla de forma explicita un modo de pensamiento, pero los tags incluyen capacidades de agentes.
- Soporte de OpenAI-compatible API (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y Anthropic-compatible API (`/v1/messages`, con configuracion via `vok connect claude`).
- Soporte de MCP (Model Context Protocol) en el endpoint `/mcp`, orientado a integracion con agentes y herramientas.
- Decodificacion especulativa integrada mediante MTP (multi-token prediction) para aumentar el rendimiento de generacion.
- Capacidades de razonamiento de multiples pasos implicitas por su uso con endpoint de agentes; no se detallan benchmarks especificos en la model card.
- No se mencionan capacidades de audio, vision 3D, ni tool calling explicito con nombre propio, aunque la compatibilidad con MCP y con APIs OpenAI/Anthropic sugiere soporte de function calling.

## Casos de uso
- Atencion al cliente con contexto largo: el modelo admite ventanas de 32K y 64K tokens con KV cache configurable (Q4/Q8), lo que permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos en una unica GPU de 96 GB o en una de 32 GB con tiering.
- Asistentes sobre imagenes y documentos escaneados: al ser image-text-to-text, puede usarse para extraer informacion de capturas, diagramas o documentos fotografiados integrando el modulo de vision junto a la conversacion.
- Generacion de codigo asistida en IDE: el soporte de API Anthropic-compatible (`/v1/messages`) y la configuracion mediante `vok connect claude` permiten integrarlo como backend de Claude Code u otros clientes compatibles para autocompletado y refactorizacion.
- Orquestacion de agentes mediante MCP: el endpoint `/mcp` expone el modelo a clientes que usan Model Context Protocol, adecuado para agentes que llaman a herramientas externas en flujos de varios pasos.
- Prototipado local de asistentes multimodales: con `vok serve` en una RTX 5090 de 32 GB y 128 GB de RAM se puede levantar un servidor local de chat con vision y API OpenAI sin depender de servicios en la nube.
- Investigacion sobre cuantizacion y decodificacion especulativa: el modelo combina FP4 con MTP y ofrece la posibilidad de comparar `--draft mtp` frente a `--drafts 0`, util para estudiar el efecto de la decodificacion especulativa en el throughput.
- Evaluacion de modelos MoE en produccion con requisitos de memoria: el tiering automatico GPU/RAM permite ejecutar un MoE 125B (6B activos) en equipos con GPU de consumo, escenario habitual para validar cargas reales antes de migrar a hardware de centro de datos.
- Multilenguaje para mercados asiaticos: el soporte de chino, coreano y japones lo hace adecuado para asistentes localizados en esos mercados.

## Benchmarks y rendimiento
La model card solo publica mediciones de velocidad de inferencia del runtime Vok (VokBench) en variedad de GPU, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.) sobre el modelo. Se incluyen a modo referencial las cifras de throughput publicadas:

| GPU | Un chat, prosa (tokens/s) | Un chat, codigo (tokens/s) | Fecha de medicion |
|---|---:|---:|---|
| RTX PRO 6000 Blackwell Server Edition | 237,4 | 255,2 | 2026-12-13 |
| RTX 5090 | 94,6 | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) del modelo en la informacion disponible. Nota: la seccion de benchmarks de la model card esta truncada en la informacion proporcionada; la cifra de RTX 5090 figura incompleta en el extracto.

## Requisitos de hardware
- VRAM estimada:
  - Configuracion residente completa: 96 GB de VRAM (modelo 100 % en GPU + MTP).
  - Configuracion con tiering: 32 GB de VRAM mas 128 GB de RAM del sistema (96 GB de RAM minimo documentado para el tiering automatico GPU + RAM del host).
  - El repo descargado ocupa 103,3 GB, repartidos en 72,09 GB de modelo, 28,80 GB de n-gramas Q4_0, 1,51 GB de MTP y 898 MB de vision.
- GPU recomendadas segun la model card:
  - 1x RTX PRO 6000 Blackwell Server Edition (96 GB): modelo completo residente con MTP y KV cache Q8 (1,30M posiciones).
  - 1x RTX 5090 (32 GB) + 128 GB de RAM: tiering automatico de expertos, hasta 64K de contexto con KV Q4.
  - Medidas en VokBench: RTX 5090, RTX 4090, RTX PRO 6000, H100 y Strix Halo.
  - Uso diario sin run publico: RTX 3090, RTX 4070 Ti SUPER, RTX 4080.
  - Reportadas por usuarios: RTX 5080, GTX 1080 Ti, RX 9070 XT, RX 6800, RTX 5060 Ti, RTX 3080 Ti, RTX 3060, A10, DGX Spark, M4 Pro.
  - Sin probar: RTX 5070/5070 Ti, RTX 4060/4070, RTX 3070/3080, RTX 20, GTX 16, A100, H200, B200, RX 9070, RX 7000 (RX 7900 XTX), RX 6000 restantes, Instinct MI300X, Apple M1 a M5 (M3 Max).
  - No soportado aun: Intel Arc, Windows on ARM. Alpine Linux e Intel Mac usan solo CPU.
- Cabida en GPU de consumo: si, mediante configuracion con tiering en RTX 5090 (32 GB) o RTX 4090, con la RAM del sistema como acompanante. No es posible en GPU de 24 GB o menos segun los requisitos indicados.
- Opciones de despliegue:
  - Runtime Vok >= 0.4.6 (Apache-2.0), multiplataforma (Linux x86-64/ARM64, Windows x64, macOS Apple Silicon/Intel).
  - Endpoints: `/v1/chat/completions`, `/v1/responses`, `/v1/completions` (OpenAI), `/v1/messages` (Anthropic), `/mcp` (MCP), `/monitor` local, `/v1/sleep` y `/v1/wake` (liberacion de VRAM en Linux CUDA) y `/api/models/unload`.
  - No es directamente cargable en `transformers`, `vLLM`, `SGLang` ni `llama.cpp` segun la model card: el formato Vok safetensors layout exige el runtime Vok.
- Latencia y throughput: 237,4 tokens/s (prosa) y 255,2 tokens/s (codigo) en RTX PRO 6000 Blackwell Server Edition; 94,6 tokens/s (prosa) en RTX 5090, con un chat en ambos casos (datos de VokBench, 2026-12-13).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GizStack (este) | 125B totales / ~6B activos | Configurable; ejemplos 32K y 64K | Safetensors Vok, requiere Vok >= 0.4.6 | NVIDIA Open Model License + Qwen Community License 1.0 | Hugging Face, 113 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 (base cuantizada intermedia) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| Vok-sh/Qwen3.8-Flash-Next-Vok (referenciado en la model card) | 125B / ~6B activos segun la model card citada | 64K segun configuracion de ejemplo | Vok safetensors, runtime Vok | NVIDIA Open Model License + Qwen Community License 1.0 | Hugging Face; enlaces a VokBench |

No se dispone en la informacion proporcionada de comparativas de rendimiento frente a modelos de arquitectura similar (otros MoE de escala ~125B-150B con activacion de ~5-10B) ni de resultados de benchmarks academicos que permitan una comparacion cuantitativa.

## Limitaciones y advertencias
- El formato de pesos Vok safetensors layout no es compatible con `transformers`, `vLLM`, `SGLang` ni `llama.cpp`, por lo que exige el runtime Vok (>= 0.4.6) y limita la portabilidad a otros ecosistemas.
- La licencia es mixta (NVIDIA Open Model License + Qwen Community License 1.0), no una licencia permisiva de uso comercial sin condiciones; deben revisarse los terminos de ambas antes de uso en produccion.
- El alcance del recuento de parametros aparece como no verificado en los metadatos; las cifras de 125B y 6B activos provienen de la model card del autor.
- La cuantizacion FP4/Q4_0 puede degradar la precision frente al modelo original en tareas sensibles (matematicas, codigo complejo, razonamiento de multiples pasos); no se muestran benchmarks para cuantificar esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de seguridad o fidelidad.
- La seccion de benchmarks de la model card esta truncada en la informacion disponible y solo cubre throughput en dos GPU, no calidad.
- No se especifican en la informacion disponible sesgos conocidos ni el compuesto exacto del dataset de entrenamiento.
- El tiering en 32 GB requiere 128 GB de RAM del sistema, un requisito poco habitual en estaciones de trabajo de consumo.
- No se han publicado resultados de evaluaciones de seguridad, sesgo o robustez del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-GizStack
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion NVFP4 intermedia: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo Vok citado en la card: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-Vok
- Repositorio Vok: https://github.com/vok-sh/vok
- Instalador Vok: https://vok.sh/install
- Paquetes Vok: https://vok.sh/packages
- Releases Vok: https://github.com/vok-sh/vok/releases/latest
- Documentacion del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- VokBench (modelo): https://bench.vok.sh/models/qwen3.8-flash-next
- VokBench (runs LLM): https://bench.vok.sh/llm
- Run RTX PRO 6000, prosa: https://bench.vok.sh/runs/run-01a26fae0624c2e98e29
- Run RTX PRO 6000, codigo: https://bench.vok.sh/runs/run-01a26fae0624e144a3fe
- Issue de Intel Arc: https://github.com/vok-sh/vok/issues/14
- Template de bug: https://github.com/vok-sh/vok/issues/new?template=bug.yml
