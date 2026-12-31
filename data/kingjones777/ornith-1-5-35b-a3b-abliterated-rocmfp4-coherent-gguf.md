# kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF es una cuantización GGUF de 4 bits del modelo Ornith-1.5-35B-A3B en su variante "abliterated" (con los mecanismos de rechazo suprimidos), publicada por el usuario kingjones777. No es un entrenamiento nuevo: el trabajo original de abliteración es de huihui-ai, el GGUF en BF16 del que se parte es de PocketAiHub y el modelo base es de ornith-ai. Este repositorio aporta únicamente la escalera de cuantización ROCmFP4/ROCmFPX, un build de doble backend (ROCm/HIP y Vulkan) y las mediciones de rendimiento.

Se trata de un modelo de arquitectura MoE (mixture of experts) de 34.660.610.688 parámetros totales, con nomenclatura 35B-A3B que indica aproximadamente 3.000 millones de parámetros activos por token. Su relevancia práctica radica en que está optimizado específicamente para hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) y para el motor Super Roc, e incluye una cuantización con protección del cabezal de salida y de los embeddings en q6_K para preservar la coherencia del texto generado a 4,58 bits por peso.

El archivo pesa 18,5 GiB y ocupa unos 20-21 GiB de VRAM/GTT con 32K de contexto, lo que permite ejecutar un MoE de ~35B en un equipo con memoria unificada de 128 GB sin GPU dedicada de gama alta. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capas recurrentes; modo de pensamiento ("thinking") opcional mediante etiquetas think |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3B (indicado por la nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones); ejemplo de servidor con 32.768 |
| Tipos de cuantizacion | Q4_0_ROCMFP4_COHERENT (ROCmFP4, 4,5 bpw en expertos/atención/capas recurrentes), q6_K en output head y token embeddings, FP32 en routers y capas recurrentes; incluye mmproj F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con tipos de tensor ROCmFP4 no reconocidos aún por Hugging Face) |

Precisión por componentes: 4,58 bits por peso de media; expertos, atención, capas recurrentes y expertos compartidos en ROCmFP4 (4,5 bpw, 18,91 GB); output head e input embedding en Q6_K (6,56 bpw, 0,83 GB); routers y capas recurrentes en FP32 (32 bpw, 89 MB). Archivo adicional `mmproj-Ornith-1.5-35B-A3B-Abliterated-F16.gguf` de 0,9 GB.

## Arquitectura y entrenamiento

El modelo es un MoE de ~35B parámetros totales con ~3B activos, con capas recurrentes identificadas en el archivo de pesos (los routers y las capas recurrentes se almacenan en FP32). El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que el autor no realizó entrenamiento alguno: solo cuantizó versiones existentes.

La innovación técnica del repositorio es el formato ROCmFP4, un esquema de 4 bits diseñado para GPUs AMD con dos escalas por cada 32 pesos, junto con un binario único que soporta dos backends (ROCm/HIP y Vulkan) seleccionables en tiempo de ejecución con el flag `-dev`. La cuantización protege el cabezal de salida (`output.weight`) y los embeddings de tokens (`token_embd.weight`) en q6_K, verificados por lectura del archivo, lo que la convierte en la única variante de 4 bits de esta familia que mantiene ambos componentes en 6 bits. El modo de pensamiento del modelo está desactivado por defecto en el comando de servicio y se activa por petición mediante `chat_template_kwargs.enable_thinking`.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, con plantilla Jinja).
- Modo de razonamiento ("thinking") activable por petición.
- Soporte de tool calling / function calling: en las mediciones del autor, 7 de 8 correctos en modo requerido y 7 de 8 en modo automático.
- Bucles agénticos y de chat multi-turno, con caché de prompt (6.962 de 6.986 tokens cacheados al segundo turno).
- Generación de código: 70,0 tok/s de media en dos prompts de código en las mediciones publicadas.
- Variante "abliterated"/uncensored: reducción de los mecanismos de rechazo del modelo base.
- Multilingüismo: no disponible, los idiomas no están declarados.
- Visión: el archivo mmproj F16 existe, pero la build publicada no soporta visión según la tabla de mediciones.

## Casos de uso

- Asistente conversacional local en equipos Strix Halo: con 131.072 tokens de contexto y 64-70 tok/s de decodificación, un Ryzen AI Max+ 395 con 128 GB puede mantener conversaciones largas sin servidor externo.
- Automatización de agentes con tool calling: la tasa de 7/8 llamadas correctas y el soporte de `--jinja` permiten encadenar llamadas a herramientas en bucles multi-paso sobre el endpoint local.
- Generación de código integrada en herramientas de desarrollo local: los 70 tok/s en prompts de código y el prefill de ~1.700-1.800 tok/s permiten completar archivos de código en un flujo interactivo.
- Experimentación con modelos sin restricciones de rechazo: la abliteración hace este modelo adecuado para investigación sobre seguridad de LLM y para tareas de red-teaming, con la salvedad de que se pierde el comportamiento de rechazo original.
- Inferencia en GPUs AMD no Strix Halo: el build de vista previa admite RDNA 3, RDNA 3.5 y RDNA 4 (gfx1100-1153, gfx1200-1201), útil para validar despliegues en otros aceleradores AMD.
- Despliegue con Lemonade y Super Roc: la integración documentada permite usar el modelo como backend de una interfaz de chat local con configuración mínima.
- Benchmarking de cuantización: el repositorio publica escalera de seis cuantizaciones y rendimiento de ambos backends, útil para estudiar el impacto de ROCmFP4 en coherencia y velocidad frente a otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de rendimiento en Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0, con una petición a la vez, el 2026-11-23:

| Métrica | Valor |
|---|---|
| Decodificación (Vulkan) | 64,51 tok/s |
| Decodificación (ROCm) | 56,38 tok/s |
| Mejora con Vulkan | +14,4 % sobre ROCm (la mayor de la familia) |
| Prefill (ROCm) | 395 tok/s |
| Prefill (Vulkan) | 249 tok/s |
| Tamaño / BPW | 18,5 GiB / 4,58 |
| VRAM/GTT a 32K de contexto | ~20-21 GiB |
| Tiempo de carga (Super Roc) | 3 s |
| Prompt tok/s (p1k / p8k, Super Roc) | 1.738,8 / 1.835,3 |
| Generación tok/s (p1k / p8k, Super Roc) | 69,92 / 64,48 |
| Generación de código | 70,0 tok/s (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt (turno 2) | 6.962 / 6.986 tokens |

## Requisitos de hardware

- VRAM/GTT: ~20-21 GiB con 32K de contexto; el archivo pesa 18,5 GiB.
- Hardware objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.
- Otras GPUs soportadas (build de vista previa, sin velocidades publicadas): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).
- GPUs con menos memoria que el modelo pueden mantener algunas capas en memoria del sistema a menor velocidad.
- No cabe en GPUs de consumo con 8-12 GB de VRAM; con 24 GB (RTX 4090) encajaría el archivo, pero el backend documentado es AMD y el rendimiento en esas tarjetas no está publicado.
- Opciones de despliegue: Super Roc (motor del autor, con `superroc serve`), llama-server de llama.cpp con `-dev Vulkan0` o backend HIP/ROCm, y Lemonade con el binario ROCm configurado.
- Latencia y throughput: los publicados en la tabla anterior (64,51 tok/s en Vulkan, 69,92-70 tok/s con Super Roc, prefill 395 tok/s en ROCm).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF | 34,66B totales, ~3B activos (MoE) | 131.072 | 64,51 tok/s (Vulkan, Strix Halo) | apache-2.0 | GGUF (ROCmFP4) |
| Ornith-1.5-35B-A3B (base, ornith-ai) | ~35B, A3B | no disponible | no disponible | no disponible | pesos originales |
| Huihui-Ornith-1.5-35B-A3B-abliterated | ~35B, A3B | no disponible | no disponible | no disponible | safetensors/GGUF (no confirmado) |
| PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF | ~35B, A3B | no disponible | no disponible | no disponible | GGUF BF16 |

La diferencia práctica del repositorio de kingjones777 frente a las otras tres variantes es la cuantización a 4,58 bpw con cabezal y embeddings en q6_K, el doble backend ROCm/Vulkan y las mediciones publicadas; los datos de los modelos base no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo abliterated: se han suprimido los mecanismos de rechazo, por lo que puede generar contenido inapropiado o dañino; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación: no hay datos de benchmarks que permitan estimar su fiabilidad; la cuantización a 4 bits puede degradar tareas sensibles a precisión comparado con BF16.
- Los idiomas soportados no están declarados; no hay garantía de calidad fuera del idioma del entrenamiento original.
- La visión no está soportada en la build publicada pese a incluirlo el archivo mmproj.
- Los tipos de tensor ROCmFP4 no los reconoce Hugging Face, por lo que las etiquetas de la plataforma pueden mostrar cifras erróneas de tamaño o precisión.
- El rendimiento está medido en un chip concreto (Ryzen AI Max+ 395); en otras GPUs AMD no hay velocidades publicadas y el build de vista previa es experimental.
- La licencia Apache 2.0 cubre este repositorio, pero las condiciones de las variantes base no están documentadas en la información disponible; conviene verificar antes de uso comercial.
- El ejecutable Super Roc y el formato ROCmFP4 son herramienta propia del autor, con soporte limitado fuera de Strix Halo.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante abliterated (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- GGUF BF16 de partida (PocketAiHub): https://huggingface.co/PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super Roc: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
