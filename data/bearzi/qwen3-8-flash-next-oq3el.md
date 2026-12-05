# bearzi/Qwen3.8-Flash-Next-oQ3eL

## Resumen

Qwen3.8-Flash-Next-oQ3eL es una cuantización experimental del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario bearzi. Se trata de un checkpoint de 79.730.026.259 parámetros (unos 79,7 mil millones) cuantizado con oQ, el cuantizador de oMLX, en su modo oQe a nivel 3. El resultado es un artefacto de 119 GB que solo puede cargarse con una bifurcación no oficial de oMLX y un plugin específico, por lo que no es un modelo para uso general sino una prueba de concepto de una interfaz de plugins de formato de cuantización.

El interés técnico reside en el esquema de cuantización: los expertos enrutados de las capas MoE (y de la capa MTP) se comprimen a 3 bits mediante una tabla de 8 niveles ajustada a los propios expertos de este modelo, con grupos de 16 pesos, un byte de escala E2M5 por grupo y una escala bfloat16 por fila. El resto de matrices usa el esquema afín de 8 bits de MLX, y la tabla PLE se toma en FP8 de la versión oficial de Qwen.

Es relevante ahora porque documenta una vía poco explorada de cuantización agresiva sobre arquitecturas MoE en Apple Silicon, con métricas de divergencia KL frente a BF16 y de rendimiento de decodificación en un M3 Ultra. No obstante, su naturaleza experimental, su licencia comunitaria de Qwen y la dependencia de software no upstream lo sitúan fuera de cualquier despliegue de producción convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE y capa MTP (modelo base Qwen3.8-Flash-Next); cuantización MLX |
| Parametros totales | 79.730.026.259 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQeL 3 bits en expertos enrutados (grupos de 16 pesos, escala E2M5 + bfloat16 por fila); afín MLX 8 bits en el resto; tabla PLE en FP8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, una arquitectura transformer con mezcla de expertos (MoE) que incluye además una capa de predicción multi-token (MTP). Esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; esa información no está incluida en el material proporcionado.

La innovación de este checkpoint es exclusivamente de cuantización. Los expertos enrutados (matrices gate, up y down de las capas MoE y de la capa MTP) se codifican a 3 bits con una tabla de 8 niveles ajustada a los expertos de este modelo concreto, en grupos de 16 pesos con un byte de escala E2M5 por grupo y una escala bfloat16 por fila. El `group_size: 64` del `config.json` corresponde a la receta nominal de oQ y no se lee en el layout oQeL. El resto de matrices mantiene el esquema afín de 8 bits de MLX de la build oQ3e, y la tabla PLE se toma en FP8 de la tabla oficial de Qwen. La release 4 incorpora verificación por lotes VFAST, recurrencia de commit parcial GDN, atención causal de 3 filas hasta 256 claves, transformada de Hadamard integrada (formato oQh) y un hook de escritura `encode_layer` unificado.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-Flash-Next; las capacidades concretas del base no se detallan en la información disponible.
- Decodificación especulativa mediante la capa MTP, con verificación por lotes y commits parciales.
- Soporte de decodificación adaptativa multi-stream (1, 2 y 4 flujos) con MTP activado o desactivado.
- Servido mediante API compatible con OpenAI a través de oMLX en el puerto 8000.
- Capacidades de tool calling, agentes, visión, audio o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de formatos de cuantización: sirve para medir la divergencia KL frente a BF16 de un esquema de 3 bits sobre expertos MoE, comparándolo con la build oQ3e del mismo origen.
- Investigación en decodificación especulativa: la capa MTP y el modo de verificación VFAST permiten estudiar la aceptación de borradores por ciclo de verificación en hardware Apple Silicon.
- Pruebas de interfaces de plugins de cuantización: valida el diseño de oMLX para registrar formatos y kernels externos sin modificar el núcleo.
- Inferencia local en Mac con memoria unificada grande: con 128 GB de RAM es posible servir el checkpoint manteniendo la tabla PLE en SSD mediante `qwen4_ple_ssd_offload`.
- Benchmarking de latencia en Apple Silicon: permite reproducir las cifras de tokens por segundo en prefill y decode sobre un M3 Ultra con MTP adaptativo.
- Desarrollo de servidores compatibles con OpenAI en entornos de investigación: el despliegue con `omlx serve` expone el modelo por HTTP para integrarlo en prototipos y pipelines de evaluación.

## Benchmarks y rendimiento

| Metrica | oQ3eL | oQ3e |
|---|---|---|
| KL a BF16, codigo / prosa (M5 Max) | 0,03689 / 0,06506 | 0,04383 / 0,07933 |
| KL verify vs decode (N1/N2, suelo 4,505e-3 / 1,336e-2) | dentro del suelo entre chips | 0,00136 / 0,00228 (M5 oQ3e) |
| Borradores MTP aceptados por ciclo de verificacion (32 prompts), M3 Ultra | 1,600 [1,447; 1,757] | 1,572 [1,425; 1,730] |
| Decode tok/s, 1 / 2 / 4 flujos, MTP off, M3 Ultra | 77,58 / 62,71 / 45,71 | 77,85 / 62,72 / 45,90 |
| Decode tok/s, 1 / 2 / 4 flujos, MTP adaptativo, M3 Ultra | 112,74 / 74,56 / 43,50 | 113,59 / 72,94 / 42,15 |
| Prefill tok/s 2k / 8k, M3 Ultra | 1.286 / 1.409 | 1.299 / 1.423 |
| Tiempo al primer token, frio / caliente, M3 Ultra | 1,81 / 1,60 s | 1,80 / 1,58 s |

Las celdas de M5 Max para velocidad y tiempo al primer token figuran como no medidas; la aceptación MTP se midió únicamente en el M3 Ultra. Las filas de decode se miden en tokens/s del lado del servidor (completions contabilizadas por usage), no en frames SSE como en la release 3. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El checkpoint ocupa 119 GB en disco; se necesita espacio libre suficiente para la descarga y la conversión.
- Requiere un Mac con Apple Silicon y Python 3.11 a 3.13; no hay soporte para GPU NVIDIA ni para CUDA.
- Con 128 GB de memoria unificada se recomienda mantener la tabla PLE en SSD (`qwen4_ple_ssd_offload: true`); sin esa opción el modelo no cabe holgadamente en esa configuración.
- GPU recomendadas: no aplica; el hardware de referencia de las mediciones es un M3 Ultra y un M5 Max.
- Despliegue: exclusivamente mediante la bifurcación `yohann-bearzi/omlx` (etiqueta `oqel-poc-r4`) y el plugin `omlx-oqel` 0.3.0. oMLX estándar, mlx-lm y mlx-vlm no pueden cargarlo.
- Rendimiento medido en M3 Ultra: 112,74 tok/s en decode con un flujo y MTP adaptativo, 1.409 tok/s de prefill a 8k y 1,60 s de tiempo al primer token en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ3eL | 79,73 mil millones | no disponible | 3 bits oQeL en expertos + 8 bits MLX | qwen-community-1.0 | Hugging Face, requiere fork de oMLX |
| Qwen3.8-Flash-Next-oQ3e | 79,73 mil millones (mismo origen) | no disponible | 8 bits afín MLX | qwen-community-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | 79,73 mil millones (según safetensors del derivado) | no disponible | BF16 / FP8 oficial | qwen-community-1.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento de estos tres artefactos más allá de la divergencia KL y las métricas de velocidad recogidas en la tabla anterior.

## Limitaciones y advertencias

- Checkpoint experimental: el layout oQeL y los kernels del plugin pueden cambiar, y una versión posterior del plugin podría rechazar este checkpoint.
- No carga con oMLX estándar, mlx-lm ni mlx-vlm; exige una bifurcación no upstream y un plugin concreto.
- Solo funciona en Apple Silicon; no hay ruta de despliegue en GPU NVIDIA ni en CPU convencional.
- La licencia qwen-community-1.0 impone condiciones adicionales para uso comercial que deben revisarse en el enlace oficial antes de cualquier explotación.
- La cuantización a 3 bits de los expertos introduce divergencia respecto a BF16 (KL de 0,03689 en código y 0,06506 en prosa), con el riesgo asociado de degradación en tareas sensibles.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinación específicos de este artefacto; deben evaluarse sobre el modelo base.
- Las métricas de velocidad solo se midieron en un M3 Ultra; el rendimiento en otros chips Apple no está caracterizado.
- El repositorio tiene 152 descargas y ningún "me gusta", lo que refleja una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ3eL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Build de referencia oQ3e: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ3e
- Fork de oMLX: https://github.com/yohann-bearzi/omlx (etiqueta `oqel-poc-r4`)
- Plugin omlx-oqel: https://github.com/yohann-bearzi/omlx-oqel (etiqueta `v0.3.0`)
