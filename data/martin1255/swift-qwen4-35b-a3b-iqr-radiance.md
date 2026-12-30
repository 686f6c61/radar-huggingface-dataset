# Martin1255/Swift-Qwen4-35B-A3B-IQR-Radiance

## Resumen

Swift-Qwen4-35B-A3B-IQR-Radiance es una familia de checkpoints cuantizados en formato nativo `.rad` del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos), publicada por el usuario Martin1255 y orientada exclusivamente al motor de inferencia Radiance sobre GPU AMD RDNA4 (`gfx1200` y `gfx1201`). No es un checkpoint compatible con `transformers` ni con `llama.cpp`: requiere Radiance 2.14.0 o 2.11.0, ROCm, Linux, al menos 32 GB de RAM de sistema y unos 43 GiB de NVMe con caché en DRAM.

La variante principal, Artel v1, es un merge de varias ramas de la comunidad: el armazón de expertos y valores atípicos IQ3R-V4 de StillDeadcode, el tronco de razonamiento Swift de UkisAI, el parche multilingüe LPFchan v3.2, el drafter especulativo DFlash2-Agent de quant-mind, la abliteración de modo «thinking» Heretic-44 de OS-Software y un LoRA `pi-adapted` (`r=32`, `alpha=64`) sin sobrecoste de VRAM. El resultado pesa 37,95 GiB en disco (unos 18,88 GiB excluyendo PLE) y está pensado para ejecutarse en GPUs AMD de 16 GB como la RX 9060 XT o la RX 9070 XT.

Su relevancia ahora es doble: por un lado, demuestra una vía práctica de servir un MoE de 35B en 16 GB de VRAM con cuantización mixta IQ3R/IQ4R y decodificación especulativa; por otro, es un ejemplo de cadena de derivación comunitaria muy profunda (once modelos base encadenados) con licencia Apache-2.0 y soporte de visión, multilingüismo y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con expertos de valores atípicos preservados en BF16 y mezcladores HyperConnection cuantizables a E4M3 |
| Parametros totales | 35B (nombre del modelo Qwen4-35B-A3B) |
| Parametros activos | 3B (nombre del modelo Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3R-V4 (variante de 16 GB, 37,95 GiB en disco) e IQ4R-V4 (variante de 24-32 GB, 40,52 GiB en disco); tronco rotado INT8 en IQ4R; BF16 para expertos super-outlier protegidos; E4M3 opcional para mezcladores HC |
| Idiomas soportados | en, ru, uk, bg, kk, el, zh y multilingüe (etiqueta de la ficha: en y ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (formato nativo del motor Radiance); no compatible con safetensors, GGUF ni `transformers` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B de parámetros totales y 3B activos por token. Sobre esa base, la familia IQR-V4 de StillDeadcode aplica una cuantización por expertos: mantiene 32 expertos super-outlier protegidos en BF16 (el README espera 64 líneas `cast dtype=bf16` y 88 entradas en `rad-info`) y cuantiza el resto con esquemas IQ3R-V4 o IQ4R-V4. En RDNA4 se recomienda activar `RADIANCE_HC_QUANT_E4M3=1`, que cuantiza a E4M3 los mezcladores BF16 HyperConnection en tiempo de carga (de 640 a 320 MiB por paso).

El entrenamiento y la construcción de Artel v1 son un merge de once modelos base: Qwen/Qwen4-35B-A3B como origen, más las ramas Swift de ukisai, IQ3R-V4 de StillDeadcode, Radiance de dbstraffin, DFlash2 con IQ8R de davetha, el LoRA Multilingual-Fix de LPFchan, DFlash2-Agent de quant-mind, DFlash2 de RadixArk, la abliteración Heretic de OS-Software, FreeHand-LoRA de jamesarslan y pi-adapted de harness-hub. La variante Artel combina el tronco Swift, el parche multilingüe v3.2, el drafter especulativo DFlash2-Agent, la abliteración de modo «thinking» Heretic-44 y el LoRA `pi-adapted` (`r=32`, `alpha=64`). No se detallan en la ficha el número de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo «thinking» (la rama Artel incorpora la abliteración Heretic-44 sobre las etiquetas think).
- Entrada de imagen y texto: el pipeline declarado es `image-text-to-text`, con capacidades de visión.
- Multilingüismo con foco en inglés, ruso, ucraniano, búlgaro, kazajo, griego y chino (según etiquetas del repositorio).
- Soporte para agentes y razonamiento multi-paso: la variante Artel incluye el LoRA `pi-adapted` y el drafter DFlash2-Agent; el README reporta 83/93 en su «API Suite» para Artel v1 y 79/93 para Titan-Z v3.
- Decodificación especulativa mediante DFlash2, integrada en el motor Radiance.
- Uso sin filtrado editorial: el modelo figura etiquetado como `uncensored` y `abliterated`.
- Ejecución orientada a codificación asistida por agentes: el autor menciona compatibilidad de flujo con Claude Code, Codex, OpenCode, Cursor, Pi y Antigravity a través de `AGENTS.md`.

## Casos de uso

- Asistente de programación en local sobre GPU AMD de 16 GB: con 3B de parámetros activos y decodificación especulativa DFlash2, el modelo puede servir completado y revisión de código en un entorno sin NVIDIA, usando Radiance con la configuración `qwen4-artel-v1-16gb-example.yaml`.
- Agentes de múltiples pasos en pipelines de desarrollo: la combinación de `pi-adapted` y DFlash2-Agent permite encadenar llamadas a herramientas y pasos de planificación dentro de flujos tipo IDE agéntico.
- Atención al cliente multilingüe para mercados de Europa del Este y Asia Central: las ramas LPFchan v3.2 y Swift están orientadas a ruso, ucraniano, búlgaro, kazajo y griego, lo que permite atender consultas en esos idiomas sin un modelo adicional.
- Análisis de documentos con imágenes: al declarar pipeline `image-text-to-text`, sirve para extraer información de capturas, formularios o diagramas y responder preguntas sobre ellos en inglés o ruso.
- Inferencia sin censura para investigación en seguridad y evaluación de sesgos: la abliteración de modo «thinking» Heretic-44 permite estudiar el comportamiento del modelo sin capas de rechazo aprendidas, algo útil para auditorías de alineamiento.
- Despliegue en clústeres ROCm con contenedores: el README proporciona un `docker run` con `stilldeadcode/radiance:2.14.0`, `--device /dev/kfd --device /dev/dri` y `RADIANCE_HC_QUANT_E4M3=1`, lo que facilita reproducir el entorno en nodos AMD RDNA4.
- Banco de pruebas de cuantización IQ3R/IQ4R: las cuatro variantes publicadas (Artel v1, Titan-Z v3, IQ3R base e IQ4R base) permiten comparar calidad frente a tamaño en el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. El README solo aporta una métrica interna de la suite de API del autor:

| Modelo | Puntuación en «API Suite» del autor |
|---|---|
| Artel v1 | 83/93 |
| Titan-Z v3 | 79/93 |

Esta métrica no es comparable con benchmarks públicos estándar y no se detalla su composición.

## Requisitos de hardware

- VRAM: las variantes IQ3R-V4 (Artel v1, Titan-Z v3 y base IQ3R) ocupan 37,95 GiB en disco, con unos 18,88 GiB excluyendo PLE, y están dimensionadas para GPUs de 16 GB. La variante IQ4R-V4 ocupa 40,52 GiB (unos 21,45 GiB sin PLE) y apunta a GPUs de 24-32 GB.
- GPU recomendadas: AMD RDNA4 con ROCm. El README cita `gfx1200` (RX 9060 XT, 32 CU) y `gfx1201` (RX 9070 XT y R9700). La variante IQ4R se probó, según el autor, sin verificar en hardware de 32 GB.
- Alternativas fuera de RDNA4: para NVIDIA RTX 50xx (Blackwell) el propio autor remite a `svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt`; para RTX 30/40, RDNA3, macOS, Windows y CPU remite a `unsloth/Qwen4-35B-A3B-GGUF`.
- RAM de sistema y disco: mínimo 32 GB de RAM y al menos 43 GiB libres de NVMe con caché en DRAM.
- Software: Linux, ROCm, Radiance 2.14.0 o 2.11.0 (2.13.0 no validado); las bases v4 también funcionan con 2.9.0 o superior.
- Despliegue: contenedor Docker `stilldeadcode/radiance:2.14.0` o ejecución nativa con `radiance --config ...`. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin reconvertir a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Orientación |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQR-Radiance (Artel v1) | 35B totales, 3B activos | no disponible | Apache-2.0 | `.rad` / Radiance | AMD RDNA4, 16 GB |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 | 35B totales, 3B activos | no disponible | no disponible | `.rad` / Radiance | Cuantizaciones base iq2r-iq8r |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | no disponible | no disponible | GGUF / llama.cpp | RTX 30/40, CPU, macOS |
| svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt | 35B totales, 3B activos | no disponible | no disponible | Basalt | RTX 50xx, 12-16 GB |

Los cuatro derivan de la misma familia Qwen4-35B-A3B; la diferencia está en el formato de empaquetado y el hardware objetivo, no en la arquitectura.

## Limitaciones y advertencias

- Exclusividad de hardware y software: sin GPU AMD RDNA4, ROCm y el motor Radiance en la versión adecuada, el modelo no es utilizable tal cual. El parche `patches/artel-gfx1200-32cu-2.14.0.patch` solo debe aplicarse en `gfx1200` (RX 9060 XT, 32 CU), según advierte el propio README.
- Cadena de derivación muy larga: el modelo fusiona once bases distintas, lo que dificulta la trazabilidad de la calidad y de posibles sesgos introducidos en cualquiera de las ramas.
- Abliteración: la variante Artel está etiquetada como `uncensored` y `abliterated` mediante Heretic-44; esto puede aumentar el riesgo de contenido sensible, de alucinación en temas delicados y de respuestas no fiables en aplicaciones comerciales con requisitos de moderación.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo hereda posibles restricciones de las ramas no detalladas en la ficha; conviene revisar cada base.
- Idiomas: el foco declarado es inglés y ruso; las etiquetas adicionales (ucraniano, búlgaro, kazajo, griego, chino) no garantizan un rendimiento uniforme.
- Verificación de integridad: el README exige comprobar `SHA256SUMS` y las 88 entradas de `rad-info` (64 líneas `cast dtype=bf16`); saltarse esta comprobación puede dejar los expertos super-outlier corruptos.
- Rendimiento no verificado: la variante IQ4R-V4 sobre 32 GB no está verificada por el autor, y la puntuación 83/93 de Artel v1 corresponde a una suite propia sin descripción pública.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Martin1255/Swift-Qwen4-35B-A3B-IQR-Radiance
- Motor Radiance: https://radiance.stilldeadco.de/
- Cuantizaciones base IQ3R/IQ4R de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Alternativa Basalt para RTX 50xx: https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt
- Alternativa GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Perfiles R9700 de willc0de4food: https://huggingface.co/willc0de4food
- Perfiles R9700 de davetha: https://huggingface.co/davetha
