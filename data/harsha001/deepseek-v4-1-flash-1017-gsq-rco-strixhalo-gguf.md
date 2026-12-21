# Harsha001/DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF es una cuantización GGUF de baja precisión del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, publicada por el usuario Harsha001. Se trata de una build de arquitectura Mixture-of-Experts (MoE) con poda de expertos y cuantización agresiva (1-2 bits en expertos), diseñada específicamente para ejecutarse en equipos con AMD Strix Halo de 128 GB de memoria unificada, manteniendo unos 95 GiB en memoria de GPU y delegando la tabla Engram de 110 GB a un SSD NVMe.

El modelo incorpora además una modificación "uncensored" mediante abliteration (eliminación de rechazos), un drafter MTP opcional para decodificación especulativa y tipos de cuantización propietarios ROCmIQ optimizados para Vulkan en GPU. La relevancia actual radica en que permite ejecutar localmente un modelo MoE de gran escala en hardware de consumo profesional (Strix Halo) con calidad medida mediante KL divergence frente al modelo completo.

La ficha corresponde a la versión 1017 (17 de octubre), marcada por el autor como obsoleta frente a la versión 1214, que añade entrada de visión y mejoras de velocidad y divergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 384 expertos por capa |
| Parametros totales | no disponible (el recuento del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en el comando de ejemplo con `-c 65536`) |
| Tipos de cuantizacion | ROCmIQ1_S, ROCmIQ2_XXS, IQ1_M (retirada), Q5_K, Q4_0_STRIX, Q8_0_ROCMFPX, IQ2_XXS_ROCMIQ |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multishard, 4 archivos: 3 de modelo + 1 de tabla Engram) |
| Tamano del repo | 976,9 GB (descarga recomendada ~213 GB) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Poda de expertos | 312 de 384 expertos por capa retenidos (build E312) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 384 expertos por capa. Esta cuantización aplica poda de expertos (expert pruning), reteniendo los 312 expertos más útiles por capa, y cuantiza los expertos a 1-2 bits (ROCmIQ1_S para gate/up y ROCmIQ2_XXS para down), mientras que la atención y los expertos compartidos se mantienen en Q5_K. La tabla Engram (110,6 GB) se almacena en disco y se lee por filas bajo demanda mediante `-lzm on`.

Incluye un drafter MTP (multi-token prediction) opcional en la carpeta `DStrix/` para decodificación especulativa con `--spec-type draft-dspark`, disponible en tres cuantizaciones (IQ2_XXS_ROCMIQ de 4,8 GB, Q4_0_STRIX de 8,3 GB y Q8_0_ROCMFPX de 14,7 GB). La modificación "uncensored" se realizó mediante abliteration. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto en modo conversacional y de razonamiento (thinking mode con etiquetas think).
- Razonamiento multi-paso y planificación extendida cuando el thinking está activado.
- Tool calling y function calling (se mencionan mediciones de perplejidad específicas en tool calls y código).
- Soporte de agentes mediante decodificación especulativa con drafter MTP.
- Capacidad de código (evaluada en el conjunto de chunks de tool calls y código).
- Sin entrada de visión en esta versión 1017 (la 1214 sí la añade).
- Comportamiento "uncensored": rechazos eliminados por abliteration.
- Multilingüe: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Inferencia local en estación de trabajo Strix Halo: el modelo está optimizado para ejecutarse con ~95 GiB en GPU y la tabla Engram en NVMe, permitiendo un MoE de gran escala en un equipo de 128 GB de memoria unificada sin servidores dedicados.
- Asistente de código en local: la build mantiene perplejidad de 1,671 ± 0,019 en tool calls y código, adecuada para autocompletado y generación de código en entornos sin conexión.
- Agentes autónomos con tool calling: el soporte de function calling y el drafter MTP permiten cadenas de llamadas a herramientas con latencia reducida mediante decodificación especulativa.
- Procesamiento de documentos largos: la ventana de 65.536 tokens permite analizar contratos, informes o bases de código extensas en una sola pasada.
- Investigación sobre cuantización extrema: la build sirve como referencia reproducible para estudiar el impacto de la poda de expertos y cuantización a 1-2 bits (KL divergence 0,524 frente al modelo completo).
- Despliegue con requisitos de contenido sin filtros: la abliteration permite casos de uso donde los rechazos del modelo original son un obstáculo, como generación creativa o análisis de contenido sensible en entornos controlados.
- Benchmarking de hardware AMD: los tipos ROCmIQ están diseñados para Vulkan en GPU, útiles para evaluar rendimiento de Strix Halo con llama.cpp fork ROCmFPX.

## Benchmarks y rendimiento

| Metrica | IQ1_S_ROCMIQ-E312 | IQ1_M-E320 (retirada) | Modelo completo (MXFP4) |
|---|---|---|---|
| KL divergence (wikitext-2, 32 chunks de 2048 tokens) | 0,524 ± 0,006 | 0,550 ± 0,006 | - |
| Mismo token top-1 | 78,4% | 77,7% | - |
| Perplejidad (wikitext-2) | 3,43 | 3,54 | 2,28 |
| Perplejidad en tool calls y código (16 chunks de 2048 tokens) | 1,671 ± 0,019 | 1,660 ± 0,018 | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La velocidad en Strix Halo para la versión 1017 no está medida; la 1214 alcanza ~21 tok/s según la comunidad.

## Requisitos de hardware

- VRAM estimada: 94,9 GiB para la build IQ1_S_ROCMIQ-E312; ~102 GiB con el drafter IQ2_XXS_ROCMIQ (+4,4 GiB).
- GPU recomendadas: AMD Strix Halo con 128 GB de memoria unificada (configuración objetivo). No se mencionan A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) por el tamaño del modelo.
- Almacenamiento: SSD NVMe rápido obligatorio, ya que la tabla Engram de 110,6 GB se lee bajo demanda desde disco.
- Despliegue: fork ROCmFPX de llama.cpp (upstream no soporta DeepSeek-V4.1), compilado con `-DGGML_VULKAN=ON`; se usa `llama-server` con `-lm dio -lzm on` (no usar `-lm mmap`, que puede colgar el driver de GPU).
- Latencia y throughput: no medidos para la versión 1017; la 1214 alcanza ~21 tok/s en Strix Halo.
- Los tipos ROCmIQ funcionan también en CPU, pero lentamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF (esta) | no disponible (MoE 384 expertos, 312 retenidos) | 65.536 | KL 0,524; PPL 3,43 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF | no disponible | no disponible | KL 0,478; ~21 tok/s | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (modelo base) | no disponible | no disponible | PPL 2,28 (MXFP4) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Versión obsoleta: el autor recomienda la 1214, que añade visión y mejora KL divergence y velocidad.
- Riesgo de alucinación incrementado por la cuantización a 1-2 bits y la poda de expertos (KL divergence 0,524 frente al modelo completo).
- La abliteration elimina rechazos, lo que puede producir contenido inapropiado en producción; requiere filtros externos.
- Con thinking activado, el modelo puede planificar extensamente antes de responder a peticiones que el original rechazaría; conviene ajustar el presupuesto de tokens o bajar el esfuerzo.
- Requiere el fork ROCmFPX de llama.cpp (commit `bb36a5fdb` o posterior); no funciona con llama.cpp upstream.
- El comando `-lm mmap` puede colgar el driver de GPU en GPU integradas; usar `-lm dio -lzm on`.
- La descarga completa es de ~213 GB y requiere NVMe rápido; sin SSD la inferencia será inviable.
- Idiomas soportados no declarados; no hay garantía multilingüe.
- Licencia MIT, pero el modelo base puede tener condiciones adicionales no verificadas en esta información.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-GSQ-RCO-StrixHalo-GGUF
- Versión nueva 1214: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017 (referenciado en la model card)
- Papers referenciados en tags: arxiv:2604.18556, arxiv:2605.00649
