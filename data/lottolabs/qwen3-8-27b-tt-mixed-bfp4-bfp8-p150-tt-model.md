# Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150-tt-model

## Resumen

Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150-tt-model es un paquete de despliegue comunitario que adapta el modelo Qwen3.8-27B (27.000 millones de parametros, arquitectura hibrida Gated DeltaNet / gated-attention con entrada de imagen y video) para ejecutarse en una unica tarjeta Tenstorrent Blackhole p150. El paquete incluye pesos cuantizados en formato mixto BFP4/BFP8, un runtime personalizado sobre tt-metal, integracion con vLLM (API compatible con OpenAI) y un drafter de decodificacion especulativa DFlash2 (z-lab/Qwen3.8-27B-DFlash2).

El modelo base resuelve tareas de chat, razonamiento, generacion de codigo, tool calling y comprension de documentos largos e imagenes/video, con una ventana de contexto nativa de 262.144 tokens. Su relevancia radica en que demuestra la viabilidad de servir un modelo de 27B con contexto de 262K en hardware de inferencia alternativo (Tenstorrent) sin GPU, mediante cuantizacion agresiva y decodificacion especulativa.

No es un lanzamiento oficial de Qwen, z-lab ni Tenstorrent: es un empaquetado de la comunidad publicado por Lottolabs bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet / gated-attention (transformer con capas de atencion lineal) |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (nativo); perfiles alternativos de 131.072 tokens |
| Tipos de cuantizacion | GPTQ BFP4 (matrices MLP) + BFP8 (resto de capas lineales); KV cache BFP8 K y V 4-bit con rotacion Hadamard (perfil 262k) o BFP8 KV (perfiles 128k) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos cuantizados para Tenstorrent Blackhole (checkpoint/ en cache HF); no se especifica safetensors ni GGUF |
| Hardware objetivo | Tenstorrent Blackhole p150 |
| Tamano del repo | 8,4 GB |
| Drafter de decodificacion especulativa | z-lab/Qwen3.8-27B-DFlash2 (Apache-2.0, block-8) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina capas Gated DeltaNet (atencion lineal con estado recurrente) y capas de gated-attention clasica, lo que permite manejar contextos muy largos (262.144 tokens) con un coste de KV cache reducido. El paquete de Lottolabs no reentrena el modelo: aplica cuantizacion GPTQ a las matrices MLP en BFP4 y al resto de capas lineales en BFP8, y anade un runtime especifico para tt-metal con kernels GDN fusionados, cache KV paginada y muestreo exacto en dispositivo.

El pipeline de inferencia incluye decodificacion especulativa DFlash2 con bloque de 8 tokens usando el drafter z-lab/Qwen3.8-27B-DFlash2 (o MTP-1/MTP-3 como alternativa), cache de prefijos exacta y soporte de hasta 16 usuarios concurrentes por paso de decodificacion en los perfiles multiusuario. La torre de vision opera en BFP8. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Generacion y analisis de codigo.
- Tool calling / function calling mediante la API compatible con OpenAI de vLLM.
- Razonamiento agentico y multi-paso (soportado por el contexto de 262K y el modo de especulacion).
- Comprension de imagen y video (pipeline image-text-to-text, torre de vision BFP8).
- Comprension de documentos largos (hasta 262.144 tokens).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Cache de prefijos exacta para reutilizacion de contexto en conversaciones largas.
- Servicio concurrente de hasta 16 usuarios (perfiles 262k-users16 / 128k-users8).

## Casos de uso

- **Atencion al cliente automatizada**: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales completos de cliente y documentacion de producto sin truncar. Los perfiles multiusuario (hasta 16 usuarios) permiten atender a varios clientes simultaneamente en una sola p150.
- **Analisis de documentos largos**: contratos, informes tecnicos o expedientes de cientos de paginas pueden procesarse en una sola pasada gracias a la ventana nativa de 262K tokens, con cache de prefijos para reutilizar el documento entre consultas.
- **Generacion de codigo en produccion**: el soporte de tool calling y la API compatible con OpenAI permiten integrar el modelo en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de diffs, con decodificacion especulativa DFlash2 para reducir latencia.
- **Agentes autonomos**: el razonamiento multi-paso y el contexto largo habilitan agentes que ejecutan cadenas de herramientas (busqueda, calculo, edicion de ficheros) manteniendo el estado de la tarea en contexto.
- **Comprension de imagen y video**: el pipeline image-text-to-text permite describir imagenes, extraer informacion de capturas o resumir video, util en moderacion de contenido o accesibilidad.
- **Asistente de investigacion sobre corpus extensos**: con 262K tokens se puede cargar un conjunto de papers o documentacion tecnica y hacer preguntas cruzadas, usando la cache de prefijos exacta para no recomputar el corpus entre preguntas.
- **Despliegue en entornos sin GPU**: organizaciones con hardware Tenstorrent Blackhole pueden servir un modelo de 27B con contexto de 262K en una sola tarjeta, evitando la dependencia de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **Hardware obligatorio**: una tarjeta Tenstorrent Blackhole p150. No se soporta ejecucion en GPU NVIDIA/AMD ni en CPU segun la informacion disponible.
- **VRAM/DRAM**: el perfil 262k por defecto deja 842 MB de DRAM libre tras la limpieza de DRAM de DFlash2 s27v12; el paquete ocupa aproximadamente 27 GB en cache de Hugging Face (checkpoint, proofs-262k, dflash-draft, vision) mas unos 23 GB de cache de tensores convertidos por cada modo de decodificacion (DFlash2, MTP-1, MTP-3, no especulativo), generados en el primer arranque.
- **GPU recomendadas**: no aplica; el hardware objetivo es Tenstorrent p150.
- **Consumer GPU**: no soportado.
- **Opciones de despliegue**: `tt serve Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150-tt-model` (CLI de Tenstorrent) o `tt-model serve`, que levantan un servidor OpenAI-compatible en el puerto 20000. Requiere Docker y el CLI `tt` (`uv tool install tenstorrent`).
- **Perfiles de servicio**: 262k (por defecto, 1 usuario, DFlash2 block-8), 262k-mtp, 262k-off, 262k-users4/8/16, 128k, 128k-mtp, 128k-off, 128k-users4/8.
- **Latencia y throughput**: no disponible. El primer arranque compila kernels para el dispositivo (varios minutos); los arranques posteriores reutilizan la cache JIT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B | 262.144 | GPU (no especificado) | Apache-2.0 | Modelo original sin cuantizar para p150 |
| Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150-tt-model | 27B | 262.144 | Tenstorrent p150 | Apache-2.0 | Paquete cuantizado BFP4/BFP8 con runtime tt-metal y DFlash2 |
| Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150 | 27B | 262.144 | Tenstorrent p150 | Apache-2.0 | Pesos de la release (s27v12-20261203) sin runtime empaquetado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- **Dependencia de hardware propietario**: solo funciona en Tenstorrent Blackhole p150; no hay soporte para GPU ni CPU.
- **Paquete comunitario, no oficial**: no es un lanzamiento de Qwen, z-lab ni Tenstorrent; el soporte y las garantias de calidad dependen de Lottolabs.
- **Cuantizacion agresiva**: BFP4 en matrices MLP y V cache de 4 bits pueden degradar la calidad frente al modelo base en tareas sensibles; no se han publicado evaluaciones comparativas.
- **Riesgo de alucinacion**: como todo LLM de 27B, puede generar contenido incorrecto, especialmente en contextos muy largos o con cuantizacion.
- **Idiomas**: no se especifican los idiomas soportados; no se garantiza cobertura multilingue mas alla del modelo base.
- **Consumo de almacenamiento**: ~27 GB en cache HF mas ~23 GB por modo de decodificacion; el primer arranque de cada modo tarda varios minutos.
- **Concurrencia limitada en 262k**: el perfil por defecto admite 1 usuario; los perfiles multiusuario usan cache V de 4 bits y decodificacion no especulativa, con posible impacto en calidad y latencia.
- **Licencia Apache-2.0**: permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion del modelo base y del drafter.
- **Sin benchmarks publicados**: no hay datos de MMLU, HumanEval, GSM8K ni latencias que permitan validar el rendimiento en produccion.

## Enlaces

- Hugging Face (paquete de runtime): https://huggingface.co/Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Pesos de la release: https://huggingface.co/Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Manifiesto de bundles: https://github.com/LottoLottoLotto/tt-model-bundles
- tt-metal (rama p150): https://github.com/LottoLottoLotto/tt-metal/tree/lottolabs/qwen3.8-27b-p150
- vLLM (rama p150): https://github.com/LottoLottoLotto/vllm/tree/lottolabs/qwen3.8-27b-p150
- tt-model-plugins (rama p150): https://github.com/LottoLottoLotto/tt-model-plugins/tree/lottolabs/qwen3.8-27b-p150
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerequisites): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
