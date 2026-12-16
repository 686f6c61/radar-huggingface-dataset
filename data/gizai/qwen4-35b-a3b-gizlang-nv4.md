# gizai/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es una cuantizacion empaquetada del modelo Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos por token) publicada por el usuario gizai en Hugging Face. Se distribuye como paquete del formato gizstack, con la rama `fp4` en `main` (34,15 GB) y una rama `fp8` (49,79 GB), y se sirve mediante la herramienta `giz serve` de GizStack, construida sobre el proyecto de codigo abierto Gizlang.

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de Qwen, con soporte de vision y video, tool calling y APIs compatibles con OpenAI, Anthropic y MCP. La cuantizacion a FP4 (valores E2M1 con escalas de bloque E4M3) permite ejecutarlo desde portatiles con 8 GB de VRAM hasta configuraciones multi-GPU, con decodificacion especulativa incluida (DFlash 2 y MTP nativo de Qwen4).

Su relevancia actual reside en que demuestra una via de despliegue local de un MoE de 35B con contexto largo (hasta 262K en H100) y rendimiento verificado entre motores (114,5 tok/s en un portatil de 8 GB y 439,1 tok/s en una RTX 5090). La advertencia principal es que no es un checkpoint estandar: ni vLLM, ni Transformers, ni llama.cpp pueden cargarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | Hasta 262K en H100; 77K verificado en NIAH; configurable por presets (8192 en portatil de 8 GB) |
| Tipos de cuantizacion | FP4 (E2M1 + escalas de bloque E4M3, rama `main`) y FP8 E4M3 (rama `fp8`); KV seleccionable `--kv 16\|8\|4\|2\|nv4` |
| Idiomas soportados | en, zh, ko, ja, multilingue |
| Licencia | Apache-2.0 (pesos); `@giz/llm` es binario cerrado gratuito bajo GizStack Inference Free License |
| Formato de pesos | safetensors en formato gizstack (`quant_method: gizstack`), no compatible con vLLM, Transformers ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incluye un modulo visual (`visual.safetensors`) para entradas de imagen y video multifotograma, y soporta decodificacion especulativa mediante dos borradores incluidos en el paquete: DFlash 2 (396 MB, por defecto) y el MTP nativo de Qwen4 (503 MB, con `--draft mtp`). Tambien ofrece modo autoregresivo puro (`--drafts 0`) y drafting por recuperacion de contexto.

La cuantizacion gizstack aplica FP4 con valores E2M1 y escalas de bloque E4M3 en un orden de carriles propio, con una escala por fila. El paquete incluye `ngrams.safetensors` en Q4_0 y una gestion automatica de memoria VRAM/RAM entre 8 GB y 32 GB+, con soporte para NVIDIA CUDA, AMD ROCm/HIP, Apple Silicon Metal, CPU y multi-GPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con etiquetas think para razonamiento interno.
- Capacidades multimodales de vision y video: entradas de imagen bajo demanda y video multifotograma.
- Tool calling y function calling, con endpoints compatibles con OpenAI, Anthropic (Claude Code) y MCP.
- Soporte de agentes y razonamiento multi-paso mediante las APIs de agente integradas.
- Capacidades multilingues en ingles, chino, coreano, japones y otros idiomas.
- Prevencion integrada de fuga de caracteres chinos (`--script-guard`, activada por defecto), que reduce los deslizamientos entre escrituras de 6/11 a 0/11 sin coste de velocidad.
- Decodificacion especulativa con DFlash 2 y MTP nativo de Qwen4.
- Contexto largo con cache de prefijo compartido en RAM/disco (77K NIAH en caliente en 251 ms).
- Endpoint `/monitor` local y `/v1/models` con informacion de capacidades; sin telemetria.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 262K en H100) y soporta APIs compatibles con OpenAI y Anthropic, lo que facilita integrarlo en backends existentes sin reescribir clientes.
- Generacion de codigo en produccion: el tool calling y los endpoints MCP permiten conectarlo a pipelines de CI/CD y a agentes de codigo como Claude Code, con decodificacion especulativa para reducir latencia.
- Analisis de imagenes y video en local: el modulo visual (`visual.safetensors`) permite procesar imagenes y video multifotograma sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Despliegue en portatiles y equipos de gama media: el preset para 8 GB de VRAM (RTX 4060 Laptop) con contexto 8192 y 2 slots hace viable ejecutar un MoE de 35B en hardware consumer.
- Asistentes de agentes con razonamiento multi-paso: las etiquetas think y el soporte de tool calling permiten construir flujos de agente que planifican y ejecutan acciones encadenadas.
- Servicio multiusuario en una sola GPU: con `--slots 64` en una RTX 5090 se alcanzan 9.170 tok/s a 32x concurrencia, adecuado para equipos internos o demos.
- Traduccion y procesamiento multilingue: el soporte de en, zh, ko, ja y multilingue, junto con la proteccion `--script-guard`, lo hace adecuado para tareas entre escrituras latinas y CJK.

## Benchmarks y rendimiento

Datos de GizBench publicados en la model card:

| Escenario | Rendimiento |
|---|---|
| Portatil de 8 GB (RTX 4060 Laptop) | 114,5 tok/s |
| RTX 5090 en solitario | 439,1 tok/s |
| RTX 5090 a 32x concurrencia | 9.170 tok/s |
| NIAH 77K en caliente | 251 ms |
| Contexto maximo en H100 | 262K |

La model card indica que el rendimiento se ha comparado con Basalt, llama.cpp, vLLM, SGLang, Strata y MLX. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM del sistema: 32 GB+ como minimo.
- Descarga: 34,15 GB (31,8 GiB) para la rama `fp4`; 49,79 GB para `fp8`.
- VRAM: desde 8 GB (RTX 4060 Laptop) con `--context 8192 --kv 4 --rows 512 --reserve 0`; 16 GB (RTX 4070 Ti SUPER, 5080) con `--kv 4`; 24 GB (RTX 4090) con `--kv 8`; 32 GB (RTX 5090) con `--slots 64 --kv 8`.
- GPUs recomendadas: RTX 4060 Laptop, RTX 4070 Ti SUPER, RTX 5080, RTX 4090, RTX 5090; AMD Strix Halo (ROCm UMA); Apple Silicon M4 Pro 48 GB (Metal); multi-GPU (por ejemplo, 2x 16 GB). La rama `fp8` esta pensada para 48-96 GB (RTX PRO 6000, H100/H200, L40S, multi-GPU).
- Opciones de despliegue: exclusivamente `giz serve` de GizStack (binario `@giz/llm`, gratuito pero cerrado). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 114,5 tok/s en 8 GB, 439,1 tok/s en RTX 5090 en solitario y 9.170 tok/s a 32x concurrencia; 77K NIAH en 251 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 (fp4) | 35B totales, 3B activos | Hasta 262K (H100) | gizstack / `giz serve` | Apache-2.0 (pesos) | Hugging Face, rama `main` |
| Qwen4-35B-A3B-Gizlang-NV4 (fp8) | 35B totales, 3B activos | Hasta 262K (H100) | gizstack / `giz serve` | Apache-2.0 (pesos) | Hugging Face, rama `fp8` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | safetensors estandar | Apache-2.0 | Hugging Face |
| Motores comparados en GizBench (Basalt, llama.cpp, vLLM, SGLang, Strata, MLX) | No disponible | No disponible | Formatos propios | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los motores comparados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint estandar: vLLM, Transformers y llama.cpp no pueden cargarlo; `config.json` declara `quant_method: gizstack`.
- Dependencia de un binario cerrado: `@giz/llm` es gratuito pero no es codigo abierto (GizStack Inference Free License), aunque la herramienta `giz` si es Apache-2.0.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se han documentado sesgos especificos en la model card.
- Limitaciones de contexto: el contexto maximo depende del hardware (8192 en 8 GB, hasta 262K en H100).
- Fuga de caracteres chinos: es un problema conocido del modelo base que se mitiga con `--script-guard`, activado por defecto, pero que conviene verificar en produccion.
- Descarga y RAM elevadas: 34,15 GB de descarga y 32 GB+ de RAM del sistema como minimo, incluso para la rama FP4.
- Restricciones de licencia: los pesos son Apache-2.0, pero el uso del binario `@giz/llm` esta sujeto a la GizStack Inference Free License; revisar sus terminos antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Rama fp4: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4/tree/fp4
- Rama fp8: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4/tree/fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de formatos GizStack: https://gizstack.com/docs/platform/llm-formats
- Inferencia GizStack: https://gizstack.com/inference
- Repositorio Gizlang: https://github.com/gizai/gizlang
- GizBench: https://bench.gizstack.com/models/qwen4-35b-a3b
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- Releases de Gizlang: https://github.com/gizai/gizlang/releases/latest
- Paquetes GizStack: https://gizstack.com/packages
- Demo en video: https://youtu.be/SxB13uQ-HUg
